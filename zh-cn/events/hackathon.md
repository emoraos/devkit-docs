# 黑客松现场指南

参加深圳科创学院 2026 极客营或深圳零一学院 2026 创业马拉松的团队，可在活动期间申请 Finnox 情绪分析 API 账号和借用硬件。具体时间与现场网络以主办方活动群公告为准。

## 账号开通与设备借用

在对应活动群联系 **边缘创智 陈霜**，以项目组为单位办理。请先说明作品希望感知什么、如何反馈，方便选择设备。

| 活动 | 联系渠道 |
| --- | --- |
| 深圳科创学院 2026 极客营 | 飞书群「2026极客营」 |
| 深圳零一学院 2026 创业马拉松 | 微信群「社会与智能学域 创业马拉松交流群」 |

- **感知位置、呼吸或声音**：借用 [RMC Module](../hardware/rmc-module.md)，用 USB 数据线把 USB1 接到电脑。测呼吸率还需要现场推理服务。
- **用灯光反馈**：借用 [LED Module](../hardware/led-module.md)。先用 USB 直连，需要无线播放时再借 [2.4G 接收机](../hardware/receiver.md)，在同一台电脑上完成双 USB 配对。

![RMC Module 的 USB1 和 USB2 接口](../../assets/rmc-back.png)

*USB1 接电脑。USB2 是电脑的 USB Hub 扩展口。*

## 现场推理服务

下列地址用于这两场活动。其他场地请使用部署方提供的[推理地址](../manager/services.md)。

1. 让运行 EmoraOS Dev Kit Manager 的电脑连接热点 `EmoraOS_Reasoning_5G`。借设备时向工作人员领取密码。
2. 打开「服务连接 → 远程推理」，将下方整行复制到「推理 WebSocket 地址」，点「测试服务」。收到配置要求后点「应用」。

   ```text
   ws://192.168.31.2:18765/emoraos/v4/radar
   ```

3. 打开 [RMC Studio](../demos/rmc-studio.md)，选择「生理信号」并启动采集。面向模块保持平稳，等页面显示有效读数。

连接超时时，先检查电脑所在的 Wi-Fi 和现场公布的端口。测试服务通过后，仍需启动采集才能看到指标。

## 现场快速上手

1. 从[发行列表](https://github.com/emoraos/dev-kit-manager-release/releases)下载 Manager。Windows x64 选 `.exe`，Ubuntu amd64 选 `.deb`。按[首次运行](../start/first-run.md)添加设备并连接 MQTT。
2. 用 [RMC Studio](../demos/rmc-studio.md) 查看点云、声音方向或生理信号。如果作品需要灯光反馈，打开 [LED Studio](../demos/led-studio.md)，先开始输出，再画图。
3. 点「打开源代码」查看随包示例。用 [Python SDK](../reference/python-sdk.md) 把设备接入作品，或通过[本地 ZIP](../guides/new-demo.md) 分享给队友。

如果你只想分析已有音视频，直接从 [Finnox 情绪分析 API 快速开始](https://developers.finnox.cn/docs/api/quickstart) 申请账号并调用接口。

## 飞书答疑群

扫码加入黑客松答疑群。反馈连接问题时，请附上操作系统、Manager 版本、出错步骤与错误码。

![黑客松答疑飞书群二维码](../../assets/hackathon-feishu.png)

---

手册 1.0 · 2026-12-15 · JBY
