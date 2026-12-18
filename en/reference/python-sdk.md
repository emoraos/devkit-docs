# Python SDK

The EmoraOS Dev Kit Manager Python SDK uses MQTT to list devices, subscribe to data and control lights. These calls target SDK 0.4.3.

## Install in a project

Use Python 3.10 or later. Activate your project’s virtual environment. The `examples/sdk-wheels` directory under Manager includes the `emoraos-manager` wheel and its dependency. On Ubuntu, run:

```bash
python -m pip install --no-index --find-links "/usr/lib/EmoraOS Dev Kit Manager/examples/sdk-wheels" emoraos-manager==0.4.3
```

On Windows, substitute the full path to `examples\sdk-wheels` under your installation. Check imports with `python -c "from emoraos_manager import Client, pixel_frame"`.

## Common calls

| Task | Call | Minimum scope |
| --- | --- | --- |
| [List devices](../guides/discover.md) | `client.devices()` | viewer |
| Refresh a device by full UID | `client.device(uid).refresh()` | viewer |
| [Read breathing rate](../guides/radar-vitals.md) | `client.subscribe_stream(device.id, "radar.vitals")` | viewer |
| [Light a pixel](../guides/led-pixel.md) | `client.led(uid)`, then `control.frame(frame)` inside `led.control(mode="frame")` | operator |

Pass the current gateway’s [access file](../manager/services.md) to `Client(path)`. Select a device by its full hardware UID and use the returned `device.id` for streams. Refresh the device and session after reconnecting. Other languages can use the [MQTT protocol](mqtt.md) directly.

---

Handbook 1.0 · 2026-12-15 · JBY
