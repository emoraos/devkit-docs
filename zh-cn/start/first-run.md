# 首次运行

首次使用时，先在 EmoraOS Dev Kit Manager 中添加设备。设备卡显示「在线」，说明电脑已连接设备。要运行示例，还需连接消息服务。

## 启动管理软件

[安装 EmoraOS Dev Kit Manager](install.md) 后，从 Windows 开始菜单或 Ubuntu 应用程序菜单打开它。首次启动时选择语言。已有 MQTT Broker 时可以在这里配置，也可以稍后再连接。点「保存并进入」。

## 添加设备

根据手边的设备，选择对应的连接方式。连接模块时请使用能传输数据的 USB 线。

| 设备 | 如何接到电脑 |
| --- | --- |
| [RMC Module](../hardware/rmc-module.md#连接电脑) | 把背面的 **USB1** 接到电脑，模块随即上电。 |
| [LED Module](../hardware/led-module.md#通过-usb-添加-led-module) | 打开电源开关，用 USB-C 接到电脑。约 3 秒后，状态指示灯亮起。 |
| [2.4G 接收机](../hardware/receiver.md#首次连接) | 插入电脑的 USB 口。用它无线控制 LED Module 时，按[双 USB 配对步骤](../hardware/receiver.md#双-usb-配对)完成配网。 |

1. 在「设备」页点「发现设备」。如果 Ubuntu 提示授权，点「授权 USB」，按系统提示操作后重新发现。
2. 在「发现的设备」中核对设备名称和完整标识，点开对应的卡片，选择「添加设备」。已经添加过的设备直接打开设备卡。
3. 回到「设备」页，确认刚添加的设备显示「在线」。如果找不到设备，先检查 USB 线和接口，再看[常见问题](../help/troubleshooting.md)。

## 连接消息服务

管理软件和示例通过 MQTT 传递设备数据和控制指令。打开「服务连接」，查看右上角是否显示「MQTT · 已连接」。如果还没连接，按[服务连接说明](../manager/services.md#连接-mqtt-broker)配置本机或已有的 MQTT Broker。

![服务连接页右上角的 MQTT 已连接标志](../../assets/mqtt-connected-badge.png)

连接成功后，打开「示例程序」。要查看传感器数据，选 [RMC Studio](../demos/rmc-studio.md)。要在 LED Module 上显示图案，选 [LED Studio](../demos/led-studio.md)。

## 开发范例：用 RMC Module 显示呼吸率

假设你想做一个桌面小工具，让坐在电脑前的人看到自己每分钟呼吸多少次。先用现成的示例确认能读到数值，再把同一份数据接到自己的界面。

1. **确认能取得读数。** 把 RMC Module 正面朝向胸部，连接[远程生理推理服务](../manager/services.md#连接远程生理推理服务)。在 [RMC Studio](../demos/rmc-studio.md#生理信号) 选择「生理信号」，启动采集后静坐，等页面显示呼吸率。
2. **在自己的程序里读取。** 保持采集运行。用[列出设备](../guides/discover.md)示例找到这台 RMC Module，再运行[读取呼吸率](../guides/radar-vitals.md)示例。
3. **把读数显示给用户。** 例如，收到有效值 `15` 时显示「15 次/分」。等待第一条读数或数据过期时显示「—」。用完后回到管理软件点「停止采集」。

[雷达怎样测到呼吸](../hardware/rmc-module.md#怎样隔空测到呼吸) · [如何判断读数有效](../reference/radar-vitals.md)

## 给 Agent 的项目目录

可以直接把当前页面的链接发给 Agent，也可以复制下面的目录，再补充你的需求。使用离线手册时，把解压后的文件夹交给 Agent，入口是 [llms.txt](../../llms.txt)。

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

---

手册 1.0 · 2026-12-18 · JBY
