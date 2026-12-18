# LED Studio

LED Studio 是 LED Module 的参考 Demo。应用把每一帧图案发送到 LED Module 的 8 × 8 RGB 矩阵，USB 直连和无线连接都可选 25 Hz 或 50 Hz。无线环境有干扰时，先选 25 Hz，较低的发送频率有助于减少卡顿。

## 输入与显示刷新率

25/50 Hz 是应用发送完整画面的频率。支持倍频的配套固件可在两幅连续有效帧之间插入一个中间画面，目标为 25→50 Hz 或 50→100 Hz。实际显示节拍取决于控制路径、源帧连续性及设备负载。

## 连接并启动

1. 在 EmoraOS Dev Kit Manager 中添加并启用目标 LED Module，连接 MQTT Broker，准备当前网关的 operator 应用连接文件。详见 [GUI 使用说明](../manager/gui.md)
2. 在 LED Module 的「连接与组网」确认「当前控制方式」。有线应显示「本机 USB」，无线应显示「无线模式」且 2.4G 接收机中的目标成员在线。[切换 USB 与无线控制](../hardware/led-module.md#切换-usb-与无线控制)
3. 从「示例程序」打开 LED Studio，在「选择设备」中核对 LED Module 的完整标识，在「刷新率」中选择 25 Hz 或 50 Hz，点「一键配置并启动」。

![通过 2.4G 接收机选择真实 LED Module，设置全画面输出为 25 Hz](../../assets/wireless-frame25-launch.png)

*USB 数据线在位，实际控制路径为无线。选择模块和刷新率后启动参考示例。*

## 输出画面并关灯

打开 LED Studio 后，先点「开始输出」，在「设备状态」中确认帧率和控制权。随后在画板上绘制图案，画面会同步显示在 LED Module 的 8 × 8 RGB 矩阵上。移动画笔即可核对预览与实物的变化。[手册灯号图](../hardware/led-module.md#灯面坐标)将接口放在左侧，X 向右、Y 向上。LED Studio 画板将接口边放在下方，配套 Manager 单点界面也采用这个方向。核对实灯时，将 USB-C 和功能键一侧朝向自己。把画板视图顺时针转 90° 就是手册视图。两种视图中的 `(2,3)` 都是第 11 颗灯。

用完点「关灯」。若页面提示结果待确认，保持连接并核对本次停止操作的回执。

![LED Studio 正在通过无线连接向同一设备发送画面，右侧显示 8 × 8 预览](../../assets/wireless-frame25-output.png)

*同一次无线运行中的画板、矩阵预览与控制权。预览展示发送的图案。实际亮度和颜色以设备为准。*

## 播放中断后怎样恢复

在设备页查看 LED Module 的「当前控制方式」。保持模块通电，原播放页开着。

- **无线模式**：把模块带回已配对的 2.4G 接收机附近。超出覆盖范围后矩阵先熄灭，约 10 秒后外圈开始白色呼吸。回到接收机附近后，板边白灯先亮，原动画通常还需约 20 秒恢复。
- **本机 USB**：将同一块模块接回原 USB 口。接回后约 3 秒，原动画会继续播放。刚插电时短暂显示的灯圈表示电量。

如果图案一直没动，在原播放页查看哪一页正在控制模块。等待期间点「关灯」会取消播放。

## 用源码开发

要修改画板或在自己的程序中发送画面，使用 [LED Studio v0.3.69 源码](https://github.com/emoraos/devkit-example-led-studio/tree/v0.3.69)。源码版要求 Python 3.11 或更新版本，使用 EmoraOS Dev Kit Manager Python SDK 0.4.3。先按[安装与环境准备](../start/install.md)取得配套 SDK，再按该版本 README 配置 operator 连接文件与目标 LED Module 的完整 UID。只需在自己的程序中发帧时，可直接阅读[发送一幅 RGB 画面的 Python 示例](https://github.com/emoraos/devkit-example-led-studio/blob/v0.3.69/examples/sdk_frame.py)。

## 下一步

- [MQTT 与 EmoraOS Dev Kit Manager Python SDK 开发指南](../reference/mqtt.md)

---

手册 1.0 · 2026-12-15 · JBY
