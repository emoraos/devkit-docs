# First run

Start by adding one device to EmoraOS Dev Kit Manager. Once the device card shows Online, you can inspect the device. To run a demo, check the messaging connection as well.

## Open Manager

After [installing EmoraOS Dev Kit Manager](install.md), open it from the Windows Start menu or the Ubuntu applications menu. Choose a language. You can configure an existing MQTT broker now or connect later. Select Save and enter (保存并进入).

## Add a device

Use a USB data cable for the module you have. Pick the row that matches your device.

| Device | Connection |
| --- | --- |
| [RMC Module](../hardware/rmc-module.md#connect-and-collect-data) | Connect **USB1** on the back to your computer. This powers the module. |
| [LED Module](../hardware/led-module.md#add-over-usb) | Switch it on and connect USB-C to your computer. The status light comes on after about three seconds. |
| [2.4G Receiver](../hardware/receiver.md) | Plug it into a USB port. For wireless LED control, [pair both devices over USB](../hardware/receiver.md#pair-over-usb). |

1. In Devices, choose Discover devices. If Ubuntu asks for USB access, grant permission and run discovery again.
2. Match the device name and full identifier. Open the card and choose Add device. If the device is already listed, open its card.
3. Return to Devices and check that your device shows Online. If it is missing, check the cable and port, then see [Troubleshooting](../help/troubleshooting.md).

## Check the connection for demos

Manager uses MQTT to exchange device data and commands with demos. Open Connections and look for the MQTT connected indicator in the top right. If it is disconnected, [connect to a local or shared broker](../manager/services.md#connect-to-mqtt).

![MQTT connected indicator](../../assets/mqtt-connected-badge.png)

In Examples, open [RMC Studio](../demos/rmc-studio.md) for RMC Module or [LED Studio](../demos/led-studio.md) for LED Module. Select the device you just added.

## Development example: Display breathing rate with RMC Module

Imagine a desktop widget that shows how many breaths a seated person takes per minute. First check the reading in RMC Studio, then display the same data in your own app.

1. **Check the reading.** Aim RMC Module at your chest and [connect to remote inference](../manager/services.md#connect-to-remote-inference). Select [Physiological signals](../demos/rmc-studio.md#heart-and-breathing-rate) in RMC Studio. Start acquisition and sit still until a reading appears.
2. **Read the data in your app.** Keep the capture running. [List devices](../guides/discover.md) to find the same module, then run the [breathing rate example](../guides/radar-vitals.md).
3. **Display the result.** For example, show “15 breaths/min” for a valid reading of `15`. Show a dash while waiting for the first reading or if the last reading has expired. Stop acquisition in Manager when you finish.

[How radar picks up breathing](../hardware/rmc-module.md#how-radar-picks-up-breathing) · [How to check validity](../reference/radar-vitals.md)

## Project layout for your agent

Share a link to the page or copy the directory below and add your request. For offline use, give the agent the extracted folder and its [llms.txt](../../llms.txt) index.

```text
EmoraOS Dev Kit handbook
Handbook https://emoraos.github.io/devkit-docs/en/index.html
Guides and examples https://emoraos.github.io/devkit-docs/llms.txt

EmoraOS Dev Kit is the hardware development kit for EmoraOS.
RMC Module provides sensor input. LED Module provides visual feedback.
EmoraOS Dev Kit Manager manages devices and runs demos.

In a local copy, README.md is the overview and llms.txt lists all guides and examples.
The English (en/) and Chinese (zh-cn/) directories share the same layout.
  start/       Installation and first run
  hardware/    RMC Module, LED Module and 2.4G Receiver
  manager/     Device management and service connections
  demos/       RMC Studio and LED Studio instructions
  guides/      Application development
  reference/   Interfaces and data formats
  events/      Hackathon guide
  help/        Troubleshooting
  releases/    Versions and compatibility
At the root, examples/ contains Python examples and assets/ contains images.
```

---

Handbook 1.0 · 2026-12-18 · JBY
