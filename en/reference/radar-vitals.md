# Vital signs and waveforms

Match a physiological reading to the current device instance and capture session. Check `status` and each metric’s `valid` flag before displaying its value and unit. Show a dash for a missing or expired reading.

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

## Waveforms and rates

Subscribe to `radar.vitals` with a viewer file. Each metric and waveform channel has its own availability. V4 requests waveform support using `hello.waveforms_version = 1`. Confirmation arrives as `ready.waveforms_version = 1`.

| Field | How to use it |
| --- | --- |
| `waveforms.respiration` | Breathing waveform |
| `waveforms.heartbeat` | Heartbeat waveform |
| `status`, `reason` | Read samples when `available`. Leave missing segments blank and check `reason`. |
| `samples`, `unit` | Plot the received amplitudes against the device sample times and use a separate axis for rates. |

In [Connections](../manager/services.md), entering a host and port selects V4 first. Manager tries V3 only on HTTP 404 or a WebSocket close code of `1008` with reason `unexpected_path` before configuration. Explicit paths pin the version. For timeouts, authentication or configuration failures, check the original error.

[Read breathing rate](../guides/radar-vitals.md) · [MQTT topics](mqtt.md)

---

Handbook 1.0 · 2026-12-15 · JBY
