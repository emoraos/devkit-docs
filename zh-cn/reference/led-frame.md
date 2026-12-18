# LED 帧格式

`rgb_b64` 是整幅画面的 Base64 编码。解码后恰好 192 字节，依次存放 64 组三元组，每组三个字节依次为红、绿、蓝通道，取值均为 0–255。USB 和无线使用同一种帧格式。

MQTT 三元组从 1 数到 64，字节下标从 0 开始。第 `n` 组的红、绿、蓝分别在 `3 × (n − 1)`、`3 × (n − 1) + 1`、`3 × (n − 1) + 2`。例如，第 1 组占下标 0–2，第 64 组占下标 189–191。已有 192 字节载荷可以直接交给 SDK 的 `control.frame(frame)`。例如，下面两次切片分别设置第 40 和第 61 个 MQTT 三元组，其余三元组保持黑色。

```python
frame = bytearray(192)
frame[117:120] = bytes((24, 0, 0))  # 第 40 组，红色
frame[180:183] = bytes((0, 0, 24))  # 第 61 组，蓝色
rgb = bytes(frame)                  # 交给 control.frame(rgb)
```

Mark2 灯面坐标 `x`、`y` 各取 1–8。给定 `(x,y)`，串联灯号和 MQTT 三元组序号相同，均为 **`N = 8 × (x − 1) + y`**。第一个颜色字节的下标为 `3 × (N − 1)`。例如 `(2,3)` 对应第 11 颗，R、G、B 在下标 30、31、32。方向与完整灯号分布见[LED Module 灯面坐标](../hardware/led-module.md#灯面坐标)。

| 用户坐标 `(x,y)` | 串联灯号 | MQTT 三元组 | R / G / B 字节下标 |
| --- | ---: | ---: | --- |
| (1,1) | 1 | 1 | 0 / 1 / 2 |
| (1,2) | 2 | 2 | 3 / 4 / 5 |
| (1,8) | 8 | 8 | 21 / 22 / 23 |
| (2,1) | 9 | 9 | 24 / 25 / 26 |
| (2,3) | 11 | 11 | 30 / 31 / 32 |
| (4,8) | 32 | 32 | 93 / 94 / 95 |
| (5,8) | 40 | 40 | 117 / 118 / 119 |
| (6,8) | 48 | 48 | 141 / 142 / 143 |
| (8,1) | 57 | 57 | 168 / 169 / 170 |
| (8,5) | 61 | 61 | 180 / 181 / 182 |
| (8,8) | 64 | 64 | 189 / 190 / 191 |

电量环从第 40 颗 `(5,8)`起，按顺时针方向点亮。第二颗是 `(6,8)`（灯号 48），完整一圈的最后一颗是 `(4,8)`（灯号 32）。

下面的帧将所有 64 组设为同一种低亮度琥珀色 `(24, 8, 0)`。

```json
{
  "schema": "finnox.cap.led.frame/1",
  "service_instance": "svc-demo",
  "device_id": "led-demo",
  "instance_id": "attachment-demo",
  "lease_id": "example-grant",
  "stream_id": "stream-demo",
  "sequence": "1",
  "created_at_unix_ms": "1800000000000",
  "expires_at_unix_ms": "1800000000200",
  "ttl_ms": 200,
  "rgb_b64": "GAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgAGAgA"
}
```

[点亮一颗灯](../guides/led-pixel.md) · [MQTT 主题](mqtt.md)

---

手册 1.0 · 2026-12-15 · JBY
