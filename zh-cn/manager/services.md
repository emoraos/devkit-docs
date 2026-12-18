# 服务连接

MQTT Broker 在 EmoraOS Dev Kit Manager 和应用之间传递消息。RMC Studio 的生理信号示例还需要远程推理服务。

## 连接 MQTT Broker

1. 本机运行时先[安装 Mosquitto](../start/install.md)，再选「启动本机 Broker」。已有服务时填写管理员提供的地址、端口和认证设置，按所需权限启用 APP 调用。
2. 点「测试服务」和「应用」。要立即连接时，点「连接已保存的 Broker」。
3. 确认页面右上角显示「MQTT · 已连接」。

![MQTT 已连接状态](../../assets/mqtt-connected-badge.png)

## 为应用选择连接文件

使用本机 Broker 时，展开「APP 连接配置文件」，找到 `app-access.json`，同目录下还有 `viewer-access.json`。已有共享 Broker 的连接文件由网关管理员提供。

| 操作 | 权限 | 文件 |
| --- | --- | --- |
| 列出设备、订阅呼吸率或心率 | viewer | `viewer-access.json` |
| 申请灯光控制权、发送画面 | operator | `app-access.json` |

文件内含认证信息。运行示例时传入本地路径即可。[查看设备 UID](../guides/discover.md)

## 连接远程生理推理服务

在「远程推理」填写部署方提供的 WebSocket 地址。将下方的主机和端口换成实际值。支持 `ws://` 和 `wss://`。

参加 2026 年合作活动时，可直接复制[黑客松现场推理地址](../events/hackathon.md#现场推理服务)。

| 地址示例 | 行为 |
| --- | --- |
| `ws://radar.example.org:18765` | 先尝试 V4。配置前服务明确拒绝该路径时尝试 V3。 |
| `ws://radar.example.org:18765/emoraos/v3/radar` | 固定使用 V3，适用于已有速率服务。 |
| `ws://radar.example.org:18765/emoraos/v4/radar` | 固定使用 V4，可协商波形。 |

点「测试服务」，收到配置要求后点「应用」。再启动 [RMC Studio 生理信号](../demos/rmc-studio.md) 采集，查看实际返回的指标。

![服务连接页，左侧为 MQTT，右侧为远程推理设置](../../assets/services-overview.png)

*早期版本的设置页显示 V3 地址栏。Manager .144 也支持 V4 和自动协商。* [协商与缺测规则](../reference/radar-vitals.md)

---

手册 1.0 · 2026-12-15 · JBY
