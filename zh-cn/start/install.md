# 安装与下载

从 [EmoraOS Dev Kit Manager 发行列表](https://github.com/emoraos/dev-kit-manager-release/releases) 选择版本，在 **Assets** 里下载对应系统的安装包。

| 系统 | 安装包后缀 | 安装后在哪里启动 |
| --- | --- | --- |
| Windows x64 | `.exe` | 开始菜单 |
| Ubuntu amd64 | `.deb` | 应用程序菜单 |

设备自检、RMC Studio 和 LED Studio 使用随包的 Python 环境。准备一根能传输数据的 USB 线，用来连接模块。

活动期间的设备借用、答疑群和现场推理地址见[黑客松指南](../events/hackathon.md)。

## 准备 MQTT

MQTT Broker 在管理软件和示例之间传递设备数据和控制指令。已有服务时，向管理员获取地址、端口与连接文件。本机运行可安装 [Eclipse Mosquitto](https://mosquitto.org/download/)。选择同时支持 MQTT 5.0 和 3.1.1 的 Broker。

准备好后，按[首次运行](first-run.md)启动管理软件并添加设备。

## 准备自己的 Python 项目

编写应用时，从安装目录的 `examples/sdk-wheels` 取得 [EmoraOS Dev Kit Manager Python SDK](../reference/python-sdk.md) 及依赖。只运行内置示例可直接进入[首次运行](first-run.md)。

---

手册 1.0 · 2026-12-16 · JBY
