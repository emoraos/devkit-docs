# 版本说明

从 [EmoraOS Dev Kit Manager 发行列表](https://github.com/emoraos/dev-kit-manager-release/releases) 选择与系统匹配的版本。在「关于」查看已安装版本。若单独更新过示例，再到示例详情核对它的版本。

## 随包版本

| Manager | Python SDK | MQTT 主题 | RMC Studio | LED Studio |
| --- | --- | --- | --- | --- |
| 0.7.27-studio.144 | 0.4.3 | v1 | [0.5.6](https://github.com/emoraos/devkit-example-rmc-studio/releases/tag/v0.5.6) | [0.3.69](https://github.com/emoraos/devkit-example-led-studio/releases/tag/v0.3.69) |

随包固件为 RMC Module Mark2 V31、LED Module Mark2 V6、2.4G 接收机 V2。单独发布的 [RMC Studio 0.5.8](https://github.com/emoraos/devkit-example-rmc-studio/releases/tag/v0.5.8) 可在示例详情更新。查阅源码时选择和本机示例一致的标签。

## 变更摘要

| 版本 | 新增 | 删除 | 修复 | 协议变更 |
| --- | --- | --- | --- | --- |
| .144 | 示例程序正式支持独立升级。设备页支持批量移除。 | — | 修复首次添加外部 Demo 误报 `DEMO_MANIFEST`。启动失败时按来源提示原因。 | 沿用 WebSocket V3/V4 自动协商、MQTT 速率订阅及示例包格式。 |

## 重要变更

**独立升级。** 在「示例程序」打开已通过代码仓库添加的示例，点「检查代码仓库更新」。退出示例后，下次打开时启用新版本。需要回退时点「恢复上一版」。[添加自己的 Demo](../guides/new-demo.md)

**生理推理。** 已有 V3 地址和速率订阅可以继续使用。绘制波形时，选择可协商波形的 V4 服务，按通道读取实际样点。[服务地址](../manager/services.md) · [结果字段](../reference/radar-vitals.md)

**已知问题。** 关闭网页后，Demo 后台可能仍在运行。优先点页面内的「退出示例」。若仍未退出，请从系统托盘选择「退出」，再重新打开 Manager。

---

手册 1.0 · 2026-12-15 · JBY
