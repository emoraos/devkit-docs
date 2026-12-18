# Hackathon guide

During the two 2026 events below, teams can request a Finnox Emotion Analysis API account and borrow hardware. Check the organizer’s group for dates and on-site network details.

## Accounts and equipment

Contact **边缘创智 陈霜** in your event group. Request equipment as a team and describe the input and feedback your project needs.

| Event | Contact channel |
| --- | --- |
| 深圳科创学院 2026 极客营 | Feishu group “2026极客营” |
| 深圳零一学院 2026 创业马拉松 | WeChat group “社会与智能学域 创业马拉松交流群” |

- **Position, breathing or sound** — Use an [RMC Module](../hardware/rmc-module.md). Connect USB1 to your computer with a data cable. Breathing rate also needs the venue’s inference service.
- **Light feedback** — Use an [LED Module](../hardware/led-module.md). Start with a direct USB connection. For wireless playback, borrow a [2.4G Receiver](../hardware/receiver.md) and pair both devices over USB on the same computer.

![USB1 and USB2 on the back of RMC Module](../../assets/rmc-back.png)

*USB1 connects to the computer. USB2 is an expansion port on the computer’s USB hub.*

## On-site inference

Use the settings below at these two events. Elsewhere, ask your provider for the [inference address](../manager/services.md).

1. Connect the computer that runs EmoraOS Dev Kit Manager to `EmoraOS_Reasoning_5G`. Ask for the password when borrowing the hardware.
2. In Connections → Remote inference, copy the entire line below into the WebSocket address field. Test the service and apply the settings once Manager receives the configuration requirements.

   ```text
   ws://192.168.31.2:18765/emoraos/v4/radar
   ```

3. In [RMC Studio](../demos/rmc-studio.md), start Physiological signals. Face the module and keep still while you wait for a valid reading.

If the connection times out, check the Wi-Fi network and the port announced at the venue. Start acquisition after testing the service to receive measurements.

## Try the devices

1. [Download Manager](https://github.com/emoraos/dev-kit-manager-release/releases). Choose `.exe` on Windows x64 or `.deb` on Ubuntu amd64. Follow [First run](../start/first-run.md) to add the devices and connect MQTT.
2. Use [RMC Studio](../demos/rmc-studio.md) to test point clouds, sound direction or physiological signals. For lighting feedback, open [LED Studio](../demos/led-studio.md) and start output before drawing.
3. Choose Open source code for the bundled examples. Use the [Python SDK](../reference/python-sdk.md) in your project or [share a local ZIP](../guides/new-demo.md) with teammates.

To analyze existing audio or video, see the [Finnox Emotion Analysis API quick start](https://developers.finnox.cn/docs/api/quickstart).

## Feishu Q&A group

Scan to join the hackathon Q&A group. When reporting connection problems, include your operating system, Manager version, the step that failed and the error code.

![QR code for the hackathon Q&A group on Feishu](../../assets/hackathon-feishu.png)

---

Handbook 1.0 · 2026-12-16 · JBY
