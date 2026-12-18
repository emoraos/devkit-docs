# EmoraOS Dev Kit

**EmoraOS Dev Kit** 是 [EmoraOS](https://www.finnox.cn/zh/emora) 的硬件开发套件。EmoraOS 让应用借助情感智能模型，从声音、画面和生理信号中理解人的状态和意图。用这套硬件，你可以在电脑上搭建交互原型，验证应用何时回应用户、怎样回应。

![波形代表 RMC Module 感知信号，点阵代表 LED Module 的灯光反馈，无线电波代表 2.4G 接收机](assets/dev-kit.svg)

- [RMC Module](zh-cn/hardware/rmc-module.md) 用雷达感知人体动作和呼吸时胸部的起伏，用麦克风采集声音。装上选配摄像头后，还能采集画面。
- [LED Module](zh-cn/hardware/led-module.md) 用颜色、图案和动画呈现应用的反馈。可以用 USB 直连电脑，也可以通过 [2.4G 接收机](zh-cn/hardware/receiver.md) 无线控制。

两个模块可以单独使用，也可以配合使用。用 [EmoraOS Dev Kit Manager](zh-cn/manager/gui.md) 连接设备、运行示例，再按[编程指南](zh-cn/guides/discover.md)把设备接入自己的应用。

[中文手册](zh-cn/index.md) · [English](en/index.md) · [下载 Manager](https://github.com/emoraos/dev-kit-manager-release/releases) · [Agent 索引](llms.txt)

[安装与下载](zh-cn/start/install.md) · [首次运行](zh-cn/start/first-run.md) · [黑客松现场指南](zh-cn/events/hackathon.md) · [版本说明](zh-cn/releases/compatibility.md)

<details open>
<summary>给 Agent 的项目目录</summary>

```text
EmoraOS Dev Kit 开发手册
在线手册 https://emoraos.github.io/devkit-docs/zh-cn/index.html
文档与示例索引 https://emoraos.github.io/devkit-docs/llms.txt

EmoraOS Dev Kit 是 EmoraOS 的硬件开发套件。
RMC Module 采集信号，LED Module 提供灯光反馈。
EmoraOS Dev Kit Manager 用于管理设备和运行示例。

本地手册从 README.md 进入，llms.txt 列出全部文档和示例。
中文目录 zh-cn/ 与英文目录 en/ 结构相同。
  start/       安装与首次运行
  hardware/    RMC Module、LED Module 和 2.4G 接收机
  manager/     设备管理和服务连接
  demos/       RMC Studio 和 LED Studio 的使用方法
  guides/      应用开发步骤
  reference/   接口和数据格式
  events/      黑客松现场指南
  help/        常见问题
  releases/    版本与兼容性
根目录下的 examples/ 存放 Python 示例，assets/ 存放图片。
```

</details>

## English

**EmoraOS Dev Kit** is the hardware development kit for [EmoraOS](https://www.finnox.cn/en/emora). EmoraOS uses emotional intelligence models to help applications interpret a person’s state and intent from sound, images and physiological signals. With the kit, you can prototype an interaction on your computer and try out when and how your application should respond.

- [RMC Module](en/hardware/rmc-module.md) uses radar to detect movement, including the small movements of the chest during breathing. It also captures sound and, with the optional camera, video.
- [LED Module](en/hardware/led-module.md) displays colors, patterns and animations. Connect it over USB or use a [2.4G Receiver](en/hardware/receiver.md) for wireless control.

You can use either module on its own or combine them. Use [EmoraOS Dev Kit Manager](en/manager/gui.md) to connect devices and run demos. The [programming guide](en/guides/discover.md) shows how to use those devices in your own application.

[Installation](en/start/install.md) · [First run](en/start/first-run.md) · [Hackathon guide](en/events/hackathon.md) · [Release notes](en/releases/compatibility.md)

<details open>
<summary>Project layout for your agent</summary>

```text
EmoraOS Dev Kit handbook
Handbook https://emoraos.github.io/devkit-docs/en/index.html
Guides and examples https://emoraos.github.io/devkit-docs/llms.txt

EmoraOS Dev Kit is the hardware development kit for EmoraOS.
RMC Module provides sensor input. LED Module provides visual feedback.
EmoraOS Dev Kit Manager manages devices and runs demos.

In a local copy, README.md is the overview and llms.txt lists all guides and examples.
The English (en/) and Chinese (zh-cn/) directories share the same layout.
  start/       Installation and first run
  hardware/    RMC Module, LED Module and 2.4G Receiver
  manager/     Device management and service connections
  demos/       RMC Studio and LED Studio instructions
  guides/      Application development
  reference/   Interfaces and data formats
  events/      Hackathon guide
  help/        Troubleshooting
  releases/    Versions and compatibility
At the root, examples/ contains Python examples and assets/ contains images.
```

</details>

[Documentation index](llms.txt) · [维护与离线打包](CONTRIBUTING.md)

---

手册 1.0 · 2026-12-18 · JBY
