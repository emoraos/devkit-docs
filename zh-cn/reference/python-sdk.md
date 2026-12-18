# Python SDK

EmoraOS Dev Kit Manager Python SDK 通过 MQTT 连接 Manager，提供设备查询、数据订阅和灯光控制。以下调用适用于 SDK 0.4.3。

## 安装到项目环境

使用 Python 3.10 或更新版本。在已激活的项目虚拟环境中，从 Manager 安装目录的 `examples/sdk-wheels` 加载 `emoraos-manager` 和随包依赖。Ubuntu 示例：

```bash
python -m pip install --no-index --find-links "/usr/lib/EmoraOS Dev Kit Manager/examples/sdk-wheels" emoraos-manager==0.4.3
```

Windows 下把路径换成安装目录中的 `examples\sdk-wheels`。安装后用 `python -c "from emoraos_manager import Client, pixel_frame"` 检查导入。

## 常用调用

| 任务 | 调用 | 最低权限 |
| --- | --- | --- |
| [列出设备](../guides/discover.md) | `client.devices()` | viewer |
| 按完整 UID 查当前连接 | `client.device(uid).refresh()` | viewer |
| [读取呼吸率](../guides/radar-vitals.md) | `client.subscribe_stream(device.id, "radar.vitals")` | viewer |
| [点亮指定位置](../guides/led-pixel.md) | `client.led(uid)`，在 `led.control(mode="frame")` 中调用 `control.frame(frame)` | operator |

用 `Client(path)` 读取当前网关的[连接文件](../manager/services.md)。设备选择使用完整硬件 UID，订阅使用目录返回的 `device.id`。重连后重新查询设备和采集会话。其他语言可直接按 [MQTT 消息格式](mqtt.md)接入。

---

手册 1.0 · 2026-12-15 · JBY
