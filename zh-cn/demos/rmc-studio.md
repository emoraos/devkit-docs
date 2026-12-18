# RMC Studio

RMC Studio 是 RMC Module 的参考 Demo，包含「雷达点云」「生理信号」和「双麦声源定位」。在 EmoraOS Dev Kit Manager 中打开「示例程序」→「RMC Studio」，选择要运行的示例。

## 雷达点云

1. 将 RMC Module 接到电脑，在 EmoraOS Dev Kit Manager 中添加模块并连接 MQTT。选择「雷达点云」和目标模块。使用已有 Broker 时，按界面提示选择当前网关的应用连接文件。
2. 点「一键配置并启动」，等待页面显示「实时」。若没有数据，回到设备详情确认模块已连接且采集已开始。
3. 在雷达正前方移动一个反射物，观察点的位置是否变化。坐标以米为单位，X 向前、Y 向左、Z 向上。用完回到 EmoraOS Dev Kit Manager 点「停止采集」。

## 生理信号

如已有雷达采集，请按 EmoraOS Dev Kit Manager 提示复用兼容会话，或确认切换采集。在 EmoraOS Dev Kit Manager 中选择「生理信号」和目标 RMC Module，在「[远程推理](../manager/services.md)」填入部署方提供的 WebSocket 服务地址，点「一键配置并启动」。

| 你看到什么 | 怎么理解 |
| --- | --- |
| EmoraOS Dev Kit Manager 的设备卡显示「在线」 | 电脑已连接 RMC Module。打开示例后再看是否有波形。 |
| 服务端波形出现样点 | 当前服务提供了对应通道的波形和设备采样时标。仅有速率时，该路波形显示缺测。 |
| 出现心率或呼吸率 | Manager 收到了有效速率。RMC Studio 通过 MQTT 读取结果。 |

刚开始采集时，请面向模块，保持身体稳定，等待第一批数据。若服务正在预热，继续保持姿势，等待读数。只有服务明确报告置信度不足时，才按低置信度处理，保持身体稳定等待下一次估计。收到有效结果后再读取数值。等待或结果过期时读数显示「—」。若波形持续更新但长时间没有读数，检查本次会话的推理服务连接。用完点「停止采集」。

## 双麦声源定位

1. 在 EmoraOS Dev Kit Manager 中选择「双麦声源定位」，点「打开双麦示例」。浏览器中点「查找麦克风」，允许访问，选择 RMC Module 的 USB 双声道输入后点「开始」。
2. 确认「收到的声道数」为 2。在模块左前、正前和右前方依次发出短声，观察轨迹转向。以模块朝向为准，0° 在左侧，90° 在正前方，180° 在右侧。
3. 点页面内的「停止」释放麦克风。这个示例直接使用电脑的音频输入。

## 用源码开发

要修改点云、生理信号或双麦示例，使用 [RMC Studio v0.5.6 源码](https://github.com/emoraos/devkit-example-rmc-studio/tree/v0.5.6)。源码版支持 Python 3.10 至 3.13。雷达示例需要 `radar` 可选依赖和 `emoraos-manager>=0.4,<0.5`，使用 viewer 连接文件订阅已经启动的采集。双麦示例使用浏览器的麦克风权限。可从[按完整 UID 订阅雷达的 Python 示例](https://github.com/emoraos/devkit-example-rmc-studio/blob/v0.5.6/examples/subscribe_radar.py)开始。配套 SDK 见[安装与下载](../start/install.md)。

## 下一步

[用 Python 读取呼吸率](../guides/radar-vitals.md) · [生理指标与波形](../reference/radar-vitals.md) · [MQTT 主题](../reference/mqtt.md)

---

手册 1.0 · 2026-12-15 · JBY
