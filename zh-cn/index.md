# EmoraOS Dev Kit

**EmoraOS Dev Kit** 是 [EmoraOS](https://www.finnox.cn/zh/emora) 的硬件开发套件。EmoraOS 让应用借助情感智能模型，从声音、画面和生理信号中理解人的状态和意图。用这套硬件，你可以在电脑上搭建交互原型，验证应用何时回应用户、怎样回应。

![波形代表 RMC Module 感知信号，点阵代表 LED Module 的灯光反馈，无线电波代表 2.4G 接收机](../assets/dev-kit.svg)

- [RMC Module](hardware/rmc-module.md) 用雷达感知人体动作和呼吸时胸部的起伏，用麦克风采集声音。装上选配摄像头后，还能采集画面。
- [LED Module](hardware/led-module.md) 用颜色、图案和动画呈现应用的反馈。可以用 USB 直连电脑，也可以通过 [2.4G 接收机](hardware/receiver.md) 无线控制。

两个模块可以单独使用，也可以配合使用。用 [EmoraOS Dev Kit Manager](manager/gui.md) 连接设备、运行示例，再按[编程指南](guides/discover.md)把设备接入自己的应用。

[English](../en/index.md) · [安装与下载](start/install.md) · [首次运行](start/first-run.md) · [黑客松现场指南](events/hackathon.md) · [版本说明](releases/compatibility.md)

<!-- agent-map -->

[开发范例：用 RMC Module 显示呼吸率](start/first-run.md#开发范例用-rmc-module-显示呼吸率) · [Agent 文档索引](../llms.txt)

---

手册 1.0 · 2026-12-18 · JBY
