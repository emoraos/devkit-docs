# List devices and UIDs

Use a viewer file to read the gateway’s device directory. The full hardware UID identifies the RMC Module or LED Module.

## Run the example

1. Add a module in EmoraOS Dev Kit Manager and check the [MQTT connection](../manager/services.md).
2. [Install the SDK](../reference/python-sdk.md) and locate `viewer-access.json`. From the repository or extracted handbook root, run [list_devices.py](../../examples/list_devices.py) with the actual path.

```bash
python examples/list_devices.py "path/to/viewer-access.json"
```

Each line shows a full UID and its roles. Match it to the complete identifier in Devices. If the list is empty, verify the gateway in your access file and check that Manager has added the module.

[Read breathing rate](radar-vitals.md) · [Light a pixel](led-pixel.md)

---

Handbook 1.0 · 2026-12-16 · JBY
