"""Build the two handbooks and check every local source and rendered link."""

import argparse
import ast
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from ipaddress import ip_address
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

from handbook import (BOOK, LANGUAGES, PAGES, ROOT, SAMPLES, edition_markdown, published_base,
                      read, source, task_index, write)

BUILD = ROOT / "_build"
PARSER = MarkdownIt("commonmark").enable("table")


def reference(root, origin, href):
    url = urlsplit(href)
    if url.scheme in {"http", "https", "mailto"}:
        if url.scheme != "mailto":
            validate_web_address(url, origin)
        return None
    dest = (origin.parent / unquote(url.path)).resolve() if url.path else origin
    if url.netloc or not dest.is_relative_to(root) or not dest.is_file():
        raise ValueError(f"Broken local reference in {origin}: {href}")
    return dest


def validate_web_address(url, origin):
    """A reader's machine might be on another network."""
    host = (url.hostname or "").rstrip(".")
    if not host or host == "localhost" or host.endswith((".localhost", ".local")):
        raise ValueError(f"Local or missing host in {origin}: {url.geturl()}")
    try:
        address = ip_address(host)
    except ValueError:
        return  # A hostname, not an IP literal.
    if not address.is_global:
        raise ValueError(f"Local IP in {origin}: {url.geturl()}")


def agent_maps(path):
    return [block.content.rstrip() for block in PARSER.parse(read(path))
            if block.type == "fence" and block.info == "text" and "llms.txt" in block.content]


def check_sources():
    if len(PAGES) != len(set(PAGES)) or not set(SAMPLES) <= set(PAGES):
        raise ValueError("Check page names and sample assignments in book.toml")
    if set(BOOK["tasks"]) != set(PAGES) - {"index"}:
        raise ValueError("Every chapter needs an index description in book.toml")
    maps = agent_maps(ROOT / "README.md")
    if len(maps) != len(LANGUAGES):
        raise ValueError("Expected one Agent directory map per language in README.md")
    if read(ROOT / "llms.txt") != task_index():
        raise ValueError("Update the task index with python tools/book.py index")
    assets = set()
    files = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "llms.txt"]
    for lang, directory in zip(LANGUAGES, maps):
        urls = re.findall(r"https?://\S+", directory)
        if len(urls) < 2:
            raise ValueError(f"Both the handbook and its document index need a URL in {lang}")
        for href in urls:
            validate_web_address(urlsplit(href), lang)
        if agent_maps(source(lang, "start/first-run")) != [directory]:
            raise ValueError(f"Agent directory differs between README.md and {lang}/start/first-run.md")
        for folder in {p.split("/")[0] for p in PAGES if "/" in p} | {"examples", "assets"}:
            if f"{folder}/" not in directory:
                raise ValueError(f"Missing {folder}/ from the {lang} Agent directory")
        expected = {source(lang, page) for page in PAGES}
        actual = set((ROOT / lang).rglob("*.md"))
        if expected != actual:
            raise ValueError(f"Missing or unlisted Markdown: {expected ^ actual}")
        files.extend(sorted(expected))
        versions = read(source(lang, "releases/compatibility"))
        for version in BOOK["versions"].values():
            if version not in versions:
                raise ValueError(f"Version {version} missing from {lang} compatibility table")
    for file in files:
        text = read(file)
        if not text.startswith("# "):
            raise ValueError(f"Expected a title at the start of {file}")
        for block in PARSER.parse(text):
            if block.type == "fence" and block.info == "json":
                json.loads(block.content)
            if block.type == "fence" and block.info == "python":
                ast.parse(block.content, filename=str(file))
            for token in block.children or []:
                if token.type not in {"image", "link_open"}:
                    continue
                href = token.attrGet("src") or token.attrGet("href")
                target = reference(ROOT, file, href)
                if target and target.is_relative_to(ROOT / "assets"):
                    if target.suffix.lower() not in {".png", ".jpg", ".webp"} and target.name != "dev-kit.svg":
                        raise ValueError(f"Unexpected media type: {target}")
                    assets.add(target)
    for page, script in SAMPLES.items():
        path = ROOT / script
        if path.parent != ROOT / "examples" or path.suffix != ".py":
            raise ValueError(f"Invalid sample path {script}")
        ast.parse(read(path), filename=script)
        for lang in LANGUAGES:
            relative = Path(os.path.relpath(path, source(lang, page).parent)).as_posix()
            if f"]({relative})" not in read(source(lang, page)):
                raise ValueError(f"Link {script} in {lang}/{page}.md")
    print(f"Checked {len(files) - 3} articles, {len(assets)} pictures and {len(SAMPLES)} examples.")


def check_html(site, *, public_url="", raw_url=""):
    public_url, raw_url = published_base(public_url), published_base(raw_url)
    if any(site.rglob("CONTRIBUTING.*")):
        raise ValueError("The contributor guide must stay in the source repository")
    for path in (site / "README.md", site / "searchindex.js", site / "llms.txt"):
        if "CONTRIBUTING" in read(path):
            raise ValueError(f"Unexpected contributor guide reference in {path}")
    notices = "THIRD_PARTY_NOTICES.txt"
    if (site / notices).read_bytes() != (ROOT / notices).read_bytes():
        raise ValueError(f"Third-party notices differ on {site}")
    pages = {}
    for path in site.rglob("*.html"):
        soup = BeautifulSoup(read(path), "html.parser")
        pages[path] = soup
    for path, soup in pages.items():
        if path.name != "search.html":
            document = path.with_suffix(".md")
            if path == site / "index.html":
                document = site / "README.md"
            for rel, kind, target in (("alternate", "text/markdown", document),
                                      ("index", "text/plain", site / "llms.txt")):
                link = soup.select_one(f'link[rel="{rel}"][type="{kind}"]')
                if not link or reference(site, path, link["href"]) != target:
                    raise ValueError(f"Missing {kind} source link on {path}")
        if soup.select_one('footer a[href*="sphinx-doc.org"], footer a[href*="readthedocs.org"]'):
            raise ValueError(f"Unexpected generator credit on {path}")
        for node in soup.select("a[href], img[src], script[src], link[href]"):
            href = node.get("href") or node.get("src")
            if not href:
                continue
            dest = reference(site, path, href)
            anchor = unquote(urlsplit(href).fragment)
            if dest in pages and anchor and not pages[dest].find(id=anchor):
                raise ValueError(f"Missing anchor from {path.name}: {href}")
    # A Markdown link can exist on disk but open raw text instead of its reader page.
    home = site / "README.html"
    if read(site / "README.md") != edition_markdown(read(ROOT / "README.md"), public_url, raw_url):
        raise ValueError("README download differs from this edition")
    if (site / "index.html").read_bytes() != home.read_bytes():
        raise ValueError("Homepage differs from the rendered README")
    article = pages[home].select_one('[role="main"]')
    for path in [home, *(site / lang / name for lang in LANGUAGES
                         for name in ("index.html", "start/first-run.html"))]:
        maps = [pre.get_text().rstrip() for pre in pages[path].select(".agent-map pre")]
        expected = path.with_suffix(".md")
        if path.name == "index.html":
            expected = path.parent / "start/first-run.md"
            categories = [h.get_text().strip("¶ ") for h in pages[path].select('[role="main"] h2')]
            if categories != [group[path.parent.name] for group in BOOK["sections"]]:
                raise ValueError(f"Unexpected top-level navigation on {path}: {categories}")
        languages = LANGUAGES if path == home else [expected.parent.parent.name]
        if maps != agent_maps(expected) or len(maps) != len(languages):
            raise ValueError(f"Agent copy text differs from the Markdown on {path}")
        if public_url or raw_url:
            for lang, directory in zip(languages, maps):
                page = f"{public_url}{lang}/index.html" if public_url else f"{raw_url}{lang}/index.md"
                if page not in directory or (public_url or raw_url) + "llms.txt" not in directory:
                    raise ValueError(f"Agent links point outside this edition on {path}")
        if path == home or path.name == "index.html":
            if len(pages[path].select(".handbook-start > details.agent-map[open]")) != len(languages):
                raise ValueError(f"Agent directory must be expanded on {path}")
    hrefs = {unquote(a["href"]) for a in article.select("a[href]")}
    for block in PARSER.parse(read(ROOT / "README.md")):
        for token in block.children or ():
            if token.type != "link_open":
                continue
            href = unquote(token.attrGet("href"))
            url = urlsplit(href)
            if not url.scheme and url.path.endswith(".md"):
                href = url._replace(path=url.path[:-3] + ".html").geturl()
            if href not in hrefs:
                raise ValueError(f"README link missing from the rendered page: {href}")
    for lang in LANGUAGES:
        for page in PAGES:
            path = site / lang / (page + ".html")
            article = pages[path].select_one('[role="main"]')
            if not article or not article.find("h1"):
                raise ValueError(f"No static content on {path}")
            original = source(lang, page)
            markdown = path.with_suffix(".md")
            if read(markdown) != edition_markdown(read(original), public_url, raw_url):
                raise ValueError(f"Markdown differs from source on {path}")
            copy = article.select_one("details.agent-page pre")
            if not copy or read(markdown).strip() not in copy.get_text():
                raise ValueError(f"Missing Markdown in the Agent copy on {path}")
            if page in SAMPLES and read(ROOT / SAMPLES[page]).strip() not in copy.get_text():
                raise ValueError(f"Missing example in the Agent copy on {path}")
            alternate = "en" if lang == "zh-cn" else "zh-cn"
            counterpart = site / alternate / (page + ".html")
            links = {reference(site, path, a["href"]) for a in pages[path].select("a[href]")}
            if not {markdown, counterpart} <= links:
                raise ValueError(f"Missing Markdown or translation link on {path}")
            if page in SAMPLES and not any(
                pre.get_text().strip() == read(ROOT / SAMPLES[page]).strip()
                for pre in article.select("pre")
            ):
                raise ValueError(f"No sample on {path}")
    print(f"Verified local links and anchors in {len(pages)} HTML files.")


def build(base):
    check_sources()
    BUILD.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD) as tmp:
        tmp = Path(tmp)
        site = tmp / "site"
        subprocess.run(
            [sys.executable, "-m", "sphinx", "-q", "-W", "--keep-going", "-b", "html",
             "-d", str(tmp / "doctrees"), ".", str(site)],
            cwd=ROOT, env={**os.environ, "BOOK_RAW_BASE": base}, check=True,
        )
        public_url = os.environ.get("DEVKIT_DOCS_URL") or os.environ.get("READTHEDOCS_CANONICAL_URL")
        check_html(site, public_url=public_url, raw_url=base)
        archive = tmp / "devkit-docs.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=6) as out:
            for file in sorted(site.rglob("*")):
                if file.is_file() and file != site / "llms.txt":
                    out.write(file, Path("devkit-docs") / file.relative_to(site))
            # The offline index resolves against the extracted files even after a hosted build.
            out.write(ROOT / "llms.txt", "devkit-docs/llms.txt")
        with ZipFile(archive) as bundle:
            if bundle.testzip():
                raise ValueError("ZIP integrity failure")
        old = BUILD / "site"
        if old.exists():
            old.rename(tmp / "previous")
        site.rename(old)
        archive.replace(BUILD / archive.name)
        print("Built _build/site/index.html and _build/devkit-docs.zip")


class PreviewHandler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".md": "text/plain; charset=utf-8",
        ".py": "text/plain; charset=utf-8",
        ".txt": "text/plain; charset=utf-8",
    }

    def end_headers(self):
        # A local draft can change between two visits to the same URL.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_head(self):
        # Expand relative task links only for the running preview. The same files
        # can then be copied to another host without exporting a loopback URL.
        if urlsplit(self.path).path != "/llms.txt":
            return super().send_head()
        index = read(BUILD / "site" / "llms.txt")
        data = re.sub(r"\]\(((?:zh-cn|en|examples)/)", lambda m: "](" + self.server.preview_url + m[1],
                      index).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        return BytesIO(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["index", "check", "build", "serve"])
    parser.add_argument("--port", type=int, default=8068)
    parser.add_argument("--repository", help="Published owner/repository for commit-pinned AI links")
    args = parser.parse_args()
    if args.command == "index":
        write(ROOT / "llms.txt", task_index())
        return
    if args.command == "check":
        check_sources()
        return
    base = ""
    if args.repository:
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository):
            parser.error("Expected owner/repository")
        if subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT):
            parser.error("Commit pending changes before producing permanent links")
        rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        base = f"https://raw.githubusercontent.com/{args.repository}/{rev}/"
    build(base)
    if args.command == "serve":
        server = partial(PreviewHandler, directory=str(BUILD / "site"))
        with ThreadingHTTPServer(("127.0.0.1", args.port), server) as http:
            address = f"http://127.0.0.1:{http.server_port}/"
            http.preview_url = address
            print(f"Preview at {address}", flush=True)
            http.serve_forever()


if __name__ == "__main__":
    main()
