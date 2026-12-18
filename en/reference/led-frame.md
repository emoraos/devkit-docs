# LED frame format

USB and wireless use the same 192-byte RGB888 payload. Each pixel takes three bytes in red, green, blue order. Number pixels from 1 to 64 and bytes from 0 to 191. For coordinates from 1 to 8, the pixel number is `8 * (x - 1) + y`. Its first byte is `3 * (pixel_number - 1)`. For example, (2,3) is pixel 11 and uses bytes 30–32. Pixel 40 at (5,8) starts at byte 117, and pixel 61 at (8,5) starts at byte 180. [LED Module diagram](../hardware/led-module.md)

For native MQTT, Base64-encode the frame in `rgb_b64`. Use the active instance, lease and stream IDs. Increment `sequence` within the stream. Sequence and millisecond timestamps are decimal strings. The sample below shows the wire format. Supply current IDs and times when sending it.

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

[Light a pixel](../guides/led-pixel.md) · [MQTT topics](mqtt.md)

---

Handbook 1.0 · 2026-12-15 · JBY
