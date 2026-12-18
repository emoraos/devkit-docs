# Install Manager

Open the [EmoraOS Dev Kit Manager releases](https://github.com/emoraos/dev-kit-manager-release/releases), choose a version and select the installer for your system under **Assets**.

| System | Installer | Launch from |
| --- | --- | --- |
| Windows x64 | `.exe` | Start menu |
| Ubuntu amd64 | `.deb` | Applications menu |

Manager includes Python for device checks and the bundled Studios. Have a USB data cable ready for your module.

See the [hackathon guide](../events/hackathon.md) for equipment loans, on-site inference and the Q&A group.

## Prepare MQTT

An MQTT broker carries device data and commands between Manager and the demos. For a shared broker, get the address, port and access files from its administrator. To run a local broker, install [Eclipse Mosquitto](https://mosquitto.org/download/). The broker should support MQTT 5.0 and 3.1.1.

Once the broker is available, follow [First run](first-run.md) to open Manager and add your device.

## Prepare a Python project

For your own application, get the [EmoraOS Dev Kit Manager Python SDK](../reference/python-sdk.md) and its dependencies from `examples/sdk-wheels` in the installation directory. To try the bundled demos, go straight to [First run](first-run.md).

---

Handbook 1.0 · 2026-12-16 · JBY
