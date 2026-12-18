"""Keep the Markdown readable in Git while attaching native Sphinx directives."""

from gettext import NullTranslations
from hashlib import sha256
from ipaddress import ip_address
import os
from pathlib import Path
import re
import shutil
import tomllib
from urllib.parse import urlsplit

import mmdr
from docutils import nodes
from sphinx import addnodes
from sphinx.util.osutil import relative_uri

ROOT = Path(__file__).resolve().parents[1]
BOOK = tomllib.loads((ROOT / "book.toml").read_text(encoding="utf-8"))
LANGUAGES = ("zh-cn", "en")
PAGES = ["index"] + [p for group in BOOK["sections"] for p in group["pages"]]
SAMPLES = BOOK["samples"]


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def source(lang, page):
    return ROOT / lang / (page + ".md")


def heading(lang, page):
    return read(source(lang, page)).splitlines()[0].removeprefix("# ")


def task_index(base=""):
    """Describe repository contents without prescribing a task for the caller."""
    v = BOOK["versions"]
    lines = [
        "# EmoraOS Dev Kit",
        "",
        "> EmoraOS Dev Kit 是 [EmoraOS](https://www.finnox.cn/zh/emora) 的硬件开发套件。"
        "RMC Module 采集信号，LED Module 提供灯光反馈。EmoraOS Dev Kit Manager 管理设备和示例。",
        "",
        "> EmoraOS Dev Kit is the hardware development kit for [EmoraOS](https://www.finnox.cn/en/emora). "
        "RMC Module provides sensor input and LED Module provides visual feedback. "
        "EmoraOS Dev Kit Manager manages devices and runs demos.",
        "",
        f"> Manager {v['manager']} · Python SDK {v['sdk']} · MQTT {v['mqtt']} · "
        f"RMC Studio {v['rmc_studio']} · LED Studio {v['led_studio']}",
        "",
        "- README.md · 项目总览 / Project overview",
        "- zh-cn/ · 中文手册，与 en/ 的目录结构相同",
        "- en/ · English handbook with the same paths as zh-cn/",
        "- examples/ · 配套 Python 脚本 / Python examples",
        "- assets/ · 实物标注图和软件截图 / Hardware photos and screenshots",
        "",
    ]
    for lang in LANGUAGES:
        title = "中文手册" if lang == "zh-cn" else "English handbook"
        lines.extend([f"## [{title}]({base}{lang}/index.md)", ""])
        for group in BOOK["sections"]:
            lines.extend([f"### {group[lang]}", ""])
            for page in group["pages"]:
                url = f"{base}{lang}/{page}.md"
                line = f"- [{heading(lang, page)}]({url}) · {BOOK['tasks'][page][lang]}"
                if page in SAMPLES:
                    script = SAMPLES[page]
                    line += f" · [{Path(script).name}]({base}{script})"
                lines.append(line)
            lines.append("")
    return "\n".join(lines)


def published_base(value):
    """Only embed public, credential-free URLs in material meant for sharing."""
    if not value:
        return ""
    address = urlsplit(value)
    host = (address.hostname or "").rstrip(".")
    if (address.scheme not in {"https", "http"} or not host or address.username is not None
            or address.query or address.fragment or host == "localhost"
            or host.endswith((".local", ".localhost"))):
        raise ValueError("Set a public handbook base URL or leave it empty for local builds")
    try:
        ip = ip_address(host)
    except ValueError:
        pass
    else:
        if not ip.is_global:
            raise ValueError("Local IP addresses cannot be used as public handbook URLs")
    return value.rstrip("/") + "/"


def edition_markdown(text, site, raw):
    """Keep the shared address block in HTML, source downloads and copied text in sync."""
    if not site and not raw:
        return text

    def addresses(match):
        lang = "zh-cn" if match[2] == "开发手册" else "en"
        page = f"{site}{lang}/index.html" if site else f"{raw}{lang}/index.md"
        index = (site or raw) + "llms.txt"
        if lang == "zh-cn":
            return f"{match[1]}在线手册 {page}\n文档与示例索引 {index}\n"
        return f"{match[1]}Handbook {page}\nGuides and examples {index}\n"

    # Replace only the address paragraph at the start of the Agent directory.
    return re.sub(r"^(```text\nEmoraOS Dev Kit (开发手册|handbook)\n)(?:[^\n]+\n)+(?=\n)",
                  addresses, text, flags=re.M)


def project_directory(lang, text, *, landing=False):
    """Keep the Agent handoff accessible without adding a sidebar chapter."""
    title = "给 Agent 的项目目录" if lang == "zh-cn" else "Project layout for your agent"
    css = "agent-map" if lang == "zh-cn" else "agent-map agent-en"
    anchor = "agent" if lang == "zh-cn" else "project-layout-for-your-agent"
    name = f":name: {anchor}\n" if landing else ""
    return (f"````{{dropdown}} {title}\n:open:\n:class-container: {css}\n{name}\n"
            f"```text\n{text.strip()}\n```\n````")


def prepare_article(app, docname, source_text):
    """Attach the language link, navigation and single-source code examples."""
    site, raw = app.config.book_public_base, app.config.book_raw_base
    source_text[0] = edition_markdown(source_text[0], site, raw)
    if docname == "README":
        # GitHub renders these as <details>. Sphinx gets the same copy controls as first run.
        for lang in LANGUAGES:
            source_text[0] = re.sub(
                r"<details open>\s*<summary>[^<]+</summary>\s*```text\n(.*?)\n```\s*</details>",
                lambda match: project_directory(lang, match.group(1)),
                source_text[0], count=1, flags=re.S,
            )
        source_text[0] += """

```{toctree}
:maxdepth: 4
:hidden:

中文手册 <zh-cn/index>
English handbook <en/index>
```
"""
        return
    lang, page = docname.split("/", 1)
    zh = lang == "zh-cn"
    label, other = ("English", "en") if zh else ("中文", "zh-cn")
    original = source_text[0]
    title, body = original.split("\n", 1)
    switch = f"[{label}](/{other}/{page}.md)"
    content = f"{title}\n"
    app.env.note_dependency(str(ROOT / "book.toml"))

    sample = SAMPLES.get(page)
    body, separator, credit = body.partition("\n---\n")
    if page == "index" or not (site or raw):
        first_run = source(lang, "start/first-run")
        app.env.note_dependency(str(first_run))
        start = edition_markdown(read(first_run), site, raw)
        directory = re.search(r"```text\n(.*?)\n```", start, re.S).group(1)
    if page == "index":
        body = body.replace("<!-- agent-map -->", project_directory(lang, directory, landing=True))
    else:
        content += f"\n{switch}\n"
    content += "\n" + body
    if page == "index":
        for group in BOOK["sections"]:
            listing = "\n".join(group["pages"])
            content += f"\n## {group[lang]}\n\n```{{toctree}}\n:maxdepth: 1\n\n{listing}\n```\n"

    if sample:
        heading_text = "完整示例" if zh else "Complete example"
        content += f"\n## {heading_text}\n\n```{{literalinclude}} /{sample}\n:language: python\n```\n"

    # Keep the expandable copy in one code block, including the runnable example.
    if app.builder.name == "html":
        label = "本页 Markdown" if zh else "Page Markdown"
        if sample:
            label += " 和示例" if zh else " and example"
        source_link = f"{site}{docname}.html" if site else f"{raw}{docname}.md"
        if site or raw:
            location = f"{source_link}\n{site or raw}llms.txt"
        elif page == "start/first-run":
            location = source_link  # The complete address block is already in this article.
        else:
            location = source_link + "\n" + directory.partition("\n\n")[0]
        context = f"{app.config.project} Manager {app.config.release}\n{location}\n\n{original}"
        if sample:
            context += f"\n{sample}\n\n```python\n{read(ROOT / sample)}\n```"
        content += (f"\n````{{dropdown}} {label}\n:class-container: agent-page\n\n"
                    f"~~~text\n{context.rstrip()}\n~~~\n````\n")

    source_text[0] = content + separator + credit


def layout_home(app, doctree, docname):
    """Group introductory text and the Agent directory without changing Markdown order."""
    if app.builder.name != "html" or docname not in {"README", "zh-cn/index", "en/index"}:
        return
    root = next(doctree.findall(nodes.section))
    for section in list(doctree.findall(nodes.section)):
        for i, child in enumerate(section.children):
            if "agent-map" not in child.get("classes", []):
                continue
            # Keep Sphinx's title, section anchors and language switch in place.
            intro = nodes.container("", *section[1:i], classes=["handbook-intro"])
            section[1:i + 1] = [nodes.container("", intro, child, classes=["handbook-start"])]
            break
    if docname == "README":
        return
    chapters = [child for child in root if isinstance(child, nodes.section)]
    # The page download and credit belong below the entire directory.
    last = chapters[-1]
    end = next(i for i, child in enumerate(last) if "agent-page" in child.get("classes", []))
    trailing = last[end:]
    del last[end:]
    start = root.index(chapters[0])
    root[start:] = [nodes.container("", *chapters, classes=["handbook-chapters"]), *trailing]


def render_illustrations(app, doctree, docname):
    """Render the same Mermaid fences that code hosts display, including offline."""
    if app.builder.name != "html":
        return
    if docname.endswith("/events/hackathon"):
        for photo in doctree.findall(nodes.image):
            photo["width"] = "280px" if photo["uri"].endswith("hackathon-feishu.png") else "360px"
            photo["align"] = "center"
    for block in list(doctree.findall(nodes.literal_block)):
        if (docname.endswith("/start/first-run") and block.get("language") == "text"
                and not block.astext().startswith(f"{app.config.project} Manager ")
                and "llms.txt" in block.astext()):
            block["classes"].append("agent-map")
        if block.get("language") != "mermaid":
            continue
        diagram = block.astext()
        svg = mmdr.render(
            diagram, backend="mermaid-rs-renderer", node_spacing=32, rank_spacing=52
        ).svg()
        name = f"_images/diagram-{sha256(svg.encode()).hexdigest()[:16]}.svg"
        write(Path(app.outdir) / name, svg)
        url = relative_uri(app.builder.get_target_uri(docname), name)
        description = next((s[2:].strip() for s in diagram.splitlines() if s.startswith("%%")), "")
        if not description:
            raise ValueError(f"Provide a Mermaid %% description in {docname}")
        image = nodes.image(uri=url, alt=description, candidates={"?": url}, align="center")
        block.replace_self(nodes.reference("", "", image, refuri=url))


def stable_links(app, doctree):
    """Keep public file URLs stable instead of using hashed _downloads directories."""
    for ref in list(doctree.findall(addnodes.download_reference)):
        path = ref["reftarget"]
        if Path(path).name in {"llms.txt", "THIRD_PARTY_NOTICES.txt"} or path.endswith(".py"):
            ref.replace_self(nodes.reference("", ref.astext(), refuri=path))


def page_context(app, pagename, templatename, context, doctree):
    lang = pagename.partition("/")[0]
    if pagename == "README":
        context["source_url_prefix"] = "./"
    if lang in LANGUAGES:
        context["language"] = "zh_CN" if lang == "zh-cn" else "en"
        context["source_url_prefix"] = "../" * pagename.count("/")
        if lang == "en":
            # The theme's source strings are English. Use them for English chapters.
            context["gettext"] = NullTranslations().gettext
    if "source_url_prefix" in context and pagename in app.env.found_docs:
        prefix = context["source_url_prefix"]
        context["metatags"] += (
            f'<link rel="alternate" type="text/markdown" href="{prefix}{pagename}.md" />\n'
            f'<link rel="index" type="text/plain" href="{prefix}llms.txt" />\n'
        )


def export_sources(app, exception):
    """Keep portable Markdown and the task index next to their HTML pages."""
    if exception or app.builder.name != "html":
        return
    out = Path(app.outdir)
    # Keep the directory URL and README.html in sync, including in extracted ZIPs.
    shutil.copyfile(out / "README.html", out / "index.html")
    files = [source(lang, page) for lang in LANGUAGES for page in PAGES]
    files.extend(ROOT / sample for sample in SAMPLES.values())
    files.extend([ROOT / "README.md", ROOT / "THIRD_PARTY_NOTICES.txt"])
    # Sphinx leaves removed pages behind when rebuilding an existing output directory.
    if out.resolve() != ROOT:
        for obsolete in (out / "CONTRIBUTING.md", out / "CONTRIBUTING.html"):
            if obsolete.is_file() and "维护 EmoraOS Dev Kit 手册" in read(obsolete):
                obsolete.unlink()
    # Only export pictures used by Sphinx, even when unreviewed files are present.
    files.extend(ROOT / path for path in app.env.images if path.startswith("assets/"))
    site, raw = app.config.book_public_base, app.config.book_raw_base
    for path in files:
        dest = out / path.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix == ".md" and (site or raw):
            write(dest, edition_markdown(read(path), site, raw))
        else:
            shutil.copyfile(path, dest)
    write(out / "llms.txt", task_index(raw or site))


def setup(app):
    app.add_config_value("book_public_base", lambda cfg: published_base(cfg.html_baseurl), "env")
    app.add_config_value("book_raw_base", published_base(os.environ.get("BOOK_RAW_BASE")), "env")
    app.connect("source-read", prepare_article)
    app.connect("doctree-read", stable_links, priority=300)
    app.connect("doctree-resolved", layout_home)
    app.connect("doctree-resolved", render_illustrations)
    app.connect("html-page-context", page_context)
    app.connect("build-finished", export_sources)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
