# 制作并分享 Demo

从 [Blank Demo 模板](https://github.com/emoraos/devkit-example-blank) 开始。模板提供可运行的波形页面，只需电脑即可验证添加、启动和退出。

## 先试用离线包

从 [Blank Demo 发行页](https://github.com/emoraos/devkit-example-blank/releases/tag/v0.1.1) 下载与系统匹配的 `*-offline.zip`。Windows 选 `windows-x86_64-offline.zip` 结尾的文件，Ubuntu 选 `linux-x86_64-offline.zip`。

在 EmoraOS Dev Kit Manager 的「示例程序 → 添加 → 本地发行 ZIP」中选中该文件，确认来源，打开示例。移动频率滑块，波形应随之变化。点「退出示例」关闭后台程序。

## 把模板换成你的应用

1. 用模板创建自己的代码仓库。修改 `app.json`，填入独立的应用 ID、名称和版本，后续更新沿用同一个 ID。
2. 修改页面或 Python 代码，将新增文件纳入打包清单。运行 `python launch.py` 查看页面，完成后提交改动。打包器从已提交内容读取文件。
3. 在自己的模板仓库根目录运行下方命令，把 `dist` 中适合对方系统的 `*-offline.zip` 发给队友，按上方步骤在另一台电脑验证。

```bash
python -m unittest discover -s tests -v
python tools/package.py --output dist
```

通用 Demo 以 `standalone` 启动。读取设备或控制灯光时，由应用按需加载 [viewer 或 operator 文件](../manager/services.md)。把这些文件留在使用者电脑上。

要让用户在线更新，请按[模板分发指南](https://github.com/emoraos/devkit-example-blank/blob/v0.1.1/docs/distribution.md)发布合规的发行包，分享代码仓库地址。使用者可在[示例详情](../manager/gui.md)检查更新。

---

手册 1.0 · 2026-12-15 · JBY
