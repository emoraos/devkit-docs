# Devices and examples

Use EmoraOS Dev Kit Manager to connect a module and launch a Studio. On first launch choose a language and configure MQTT, or add a device first.

## Devices

Connect RMC Module to your computer through USB1 and choose Discover devices. Match the full UID, open the card, then choose Add device. Check the status on the module’s own card. For scripts, copy the complete 24-character hexadecimal UID.

Open an added device. The underlined tab shows where you are. Tabs depend on the device type and connection.

![RMC Module details and tabs on Windows](../../assets/rmc-overview-104.png)

| Goal | Where to go |
| --- | --- |
| Test radar, microphone or camera | [RMC Module](../hardware/rmc-module.md) → Diagnostics |
| Choose USB or wireless | [LED Module](../hardware/led-module.md) → Connections |
| Pair a module or inspect saved members | [2.4G Receiver](../hardware/receiver.md) → Connections |

If Ubuntu asks for USB permission, grant access and check the same device again.

![Ubuntu USB authorization prompt](../../assets/usb-authorization.png)

### Identify lighting devices

To identify an [LED Module](../hardware/led-module.md) or [2.4G Receiver](../hardware/receiver.md), compare UIDs from the left. Use the full UID for pairing and scripts.

![Devices in Manager with a receiver and two LED Modules](../../assets/devices-public.png)

## Connections

Configure the broker, application access files and optional remote inference on the [Connections page](services.md).

## Examples

Open a Studio card to choose a device and launch the example. Use Open source code for a local copy of the sources.

![Examples list with LED Studio and RMC Studio](../../assets/examples-overview.png)

In [RMC Studio](../demos/rmc-studio.md), select radar point cloud, physiological signals or stereo sound direction. Only physiological inference requires the remote service.

![Stereo input demo selection](../../assets/rmc-mic-104.png)

In [LED Studio](../demos/led-studio.md), choose a module and a frame rate. Connect MQTT and launch the demo. Start output in your browser before drawing.

![Offline example with launch disabled while MQTT is disconnected](../../assets/led-start-104.png)

### Add, update and remove

Choose Add, then Code repository URL or Local release ZIP. For a repository installation, open its details and choose Check for repository updates. Install a compatible release. Exit the example and reopen it to activate the update. The details page also lets you restore a previous version or remove the entry, with the option to delete the installed copy. [Share your own demo](../guides/new-demo.md)

## Tasks and events

Check firmware jobs and recent events. Use the device ID and time to find a specific action.

![Tasks and events with no active firmware job](../../assets/tasks-overview.png)

## Settings

Choose a language, start a local broker on launch or edit the connections.

![Language and broker settings](../../assets/settings-overview.png)

## About

Find the installed version here before looking up [compatibility](../releases/compatibility.md) or reporting a problem.

![Earlier Manager build showing version information](../../assets/about-overview.png)

---

Handbook 1.0 · 2026-12-16 · JBY
