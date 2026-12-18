"""Sphinx configuration shared by local builds and Read the Docs."""

import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
from handbook import BOOK

project = "EmoraOS Dev Kit"
author = "JBY"
release = BOOK["versions"]["manager"]
language = "zh_CN"
extensions = ["myst_parser", "sphinx_design", "sphinx_copybutton", "handbook"]
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "README"
include_patterns = ["README.md", "CONTRIBUTING.md", "zh-cn/**", "en/**"]
exclude_patterns = [".venv", "_build", ".git"]
myst_heading_anchors = 3
smartquotes = False

html_theme = "sphinx_rtd_theme"
html_static_path = ["tools/static"]
html_css_files = ["agent-copy.css"]
html_js_files = ["agent-copy.js"]
html_theme_options = {"navigation_depth": 4, "collapse_navigation": False}
html_title = project
html_baseurl = os.environ.get("DEVKIT_DOCS_URL") or os.environ.get("READTHEDOCS_CANONICAL_URL", "")
if html_baseurl:
    html_baseurl = html_baseurl.rstrip("/") + "/"
html_search_language = "zh"
html_use_index = False
html_copy_source = False
html_show_copyright = False
html_show_sphinx = False
