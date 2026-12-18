# 生理指标与波形

以下为有效消息的字段节选。`capture_session` 关联原始 IQ 采集，`stream_id` 标记此次远程连接。查看 `status` 和各指标的 `valid` 后再使用 `value`，过期或无效项请显示为空。

```json
{
  "schema": "finnox.cap.radar.vitals.sample/1",
  "device_id": "rmc-demo",
  "instance_id": "attachment-demo",
  "service_instance": "svc-demo",
  "capture_session": "capture-demo",
  "stream_id": "capture-demo_ws1",
  "result_sequence": "7",
  "last_input_sequence": "42",
  "status": "valid",
  "metrics": {
    "heart_rate": {
      "value": 72.0,
      "unit": "bpm",
      "valid": true,
      "confidence": 0.91
    },
    "respiratory_rate": {
      "value": 15.0,
      "unit": "breaths/min",
      "valid": true,
      "confidence": null
    }
  }
}
```

## 波形与速率

应用用 viewer 文件订阅 `radar.vitals`。心率与呼吸率是分开的指标，每路波形也有独立状态。V4 的 `hello.waveforms_version = 1` 请求波形，`ready.waveforms_version = 1` 表示服务确认支持。

| 字段 | 读取方式 |
| --- | --- |
| `waveforms.respiration` | 呼吸波形通道 |
| `waveforms.heartbeat` | 心搏波形通道 |
| `status`、`reason` | `available` 时读取实际样点。缺测时留空，原因见 `reason`。 |
| `samples`、`unit` | 按设备采样时标绘制返回的幅值，单位与速率分开。 |

在[服务连接](../manager/services.md)中只填主机和端口时，Manager 先尝试 V4。仅在配置前收到 HTTP 404 或 WebSocket 关闭码 `1008` 且原因为 `unexpected_path` 时改连 V3。指定完整路径会固定版本。超时、认证或配置失败时，请按原错误排查。

[读取呼吸率](../guides/radar-vitals.md) · [MQTT 主题](mqtt.md)

---

手册 1.0 · 2026-12-15 · JBY
