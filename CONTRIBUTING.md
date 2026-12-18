# 维护 EmoraOS Dev Kit 手册

原稿在 [中文目录](zh-cn/index.md) 和 [英文目录](en/index.md)。两种语言使用相同的文件路径。以下命令适用于 Git 工作副本，从仓库根目录运行。离线阅读包可直接打开 `index.html`。

## 用 Sphinx 构建

在仓库根目录使用 Python 3.11 至 3.13。Read the Docs 配置使用 Python 3.12。下方以 Linux 为例，Windows 通过 `.venv\Scripts\Activate.ps1` 激活。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m sphinx -W -b html . _build/site
python -m http.server 8068 --bind 127.0.0.1 --directory _build/site
```

在运行预览服务的电脑上打开 `http://127.0.0.1:8068/`。改稿后，在另一个已激活虚拟环境的终端重复构建命令，再刷新页面。分享给另一台电脑时，使用已发布的手册地址或离线 ZIP。

仓库根目录的 `conf.py` 是 Sphinx 配置，[README.md](README.md) 是仓库和网页共用的首页。正文由 MyST 解析，侧栏、搜索、面包屑和翻页使用官方 Read the Docs 主题。项目里的 Sphinx 扩展 `tools/handbook.py` 从同一份目录生成章节树和 AI 索引，并把示例、语言切换和 Markdown 原文接入手册。

## 链接与图示

- 文档间用相对路径链接到 `.md` 文件。网页构建时 Sphinx 自动转成 `.html` 链接。网页顶端的“查看页面源码”保留原始 Markdown。活动现场的服务地址只写在对应的活动章节。
- 流程图直接写在 Markdown 的 `mermaid` 代码块里。在首行图类型后加一行 `%%` 开头的图示描述。构建时由 mmdr 在本机生成矢量图，离线阅读也能看到。实物标注图保存在 `assets/` 下。

## 给 Agent 的目录

首页先介绍 EmoraOS 和开发套件。Agent 目录默认展开，开头列出在线手册和文档索引，后面说明本地文件的用途。更新目录时，同步修改 `README.md` 的 `<details open>` 和对应语言的 `start/first-run.md` 中的 `text` 代码块。语言首页通过 `<!-- agent-map -->` 引用该目录。

本地预览和离线阅读使用原稿中已公开的文档地址。在 Read the Docs 上，构建会根据 `READTHEDOCS_CANONICAL_URL` 生成对应版本的首页和 `llms.txt` 地址。其他静态托管平台可在构建时用 `DEVKIT_DOCS_URL` 指定手册根地址，含部署子目录。两个地址会一起写入 HTML、复制文本和下载的 Markdown。每页的 HTML 头部也标明该页的 Markdown 原文和手册索引，方便 Agent 直接读取网页链接。

在 `book.toml` 的 `sections` 中设置章节顺序，在 `tasks` 中写每篇文章的中英文用途。网页和离线包的首页按钮复制目录，文章末尾的按钮复制 Markdown 和配套脚本。

## 改稿和检查

1. 每个任务页写清所需模块、版本和权限。给出可运行的命令、预期结果及发生问题时的检查方式。图片使用相对路径，关键步骤和参数同时写进正文。
2. 新增页面时，在 `book.toml` 登记一次路径，并补齐两种语言的文章。示例脚本放到 `examples/`，在 `samples` 下关联对应文章。手册页只链接脚本，构建时会嵌入同一份源码。
3. 每次修改题目、目录、版本或任务信息后运行 `python tools/book.py index`，将生成的 `llms.txt` 一同提交。用 `python tools/book.py check` 检查原稿，用 `python tools/book.py build` 做一次干净的 Sphinx 构建并检查链接与锚点。也可用 `python tools/book.py serve` 一次完成打包和本地预览，使用 `--port` 指定端口。
4. 离线手册位于 `_build/devkit-docs.zip`。解压后打开 `index.html`，或让编程助手直接读取 `llms.txt`。原始文档、图片和脚本与 HTML 一起打包。
5. 如果更新 MQTT、其他协议或使用规则，在两种语言的版本表和对应接口页写明变化与兼容性，发行说明同步记录。示例链接使用配套版本的标签。Manager 下载链接统一指向发行列表。

## 审核与公开

网页和离线包随附[第三方版权与许可说明](THIRD_PARTY_NOTICES.txt)。更新主题、脚本、图标或字体时，核对随包资源和对应的许可文本。

提交审核时给出具体变更、预览和发布位置。用户确认后再发布指定版本。公开前检查截图来源、可见字段及链接，连接文件、内部调试记录与未审稿留在库外。

托管配置见仓库根目录的 `.readthedocs.yaml`。Read the Docs 读取同一份 Sphinx 配置，托管时会用当前版本的规范地址生成 `llms.txt`。首次导入项目和开启自动构建前，先确认公开范围及发布分支。只让已审定的提交进入公开分支。

需要固定版本的代码仓库原文链接时，在对应的干净工作副本执行 `python tools/book.py build --repository OWNER/REPO`。本地生成的站点位于 `_build/site/`，其中 AI 索引指向该次提交。离线 ZIP 始终使用相对链接。
