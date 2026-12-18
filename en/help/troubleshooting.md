# Troubleshooting

Start with the last step that worked and check the related device, service or demo.

| Symptom | Check | Next step |
| --- | --- | --- |
| No devices found | Power, USB data cable and filters | Use USB1 on RMC Module. On Ubuntu, grant USB access and [discover devices again](../manager/gui.md). |
| Device online, launch disabled | MQTT connection and device enabled state | [Connect to the broker](../manager/services.md), select the module and try again. |
| Empty point cloud | Selected module, capture status and frame count | Start the [point cloud demo](../demos/rmc-studio.md#radar-point-cloud) with the correct RMC Module. Move an object in front of it. |
| RMC Module online without a breathing rate | Physiological capture and inference connection | Stay still during warm-up and check the [current session](../guides/radar-vitals.md). |
| Rates appear without waveforms | Negotiated protocol and channel status | Choose a V4 service with waveform support. [Check returned fields](../reference/radar-vitals.md). |
| A demo still runs after closing the tab | Exit control on the demo page | Use the demo’s exit button. If it is still running, exit Manager from the system tray and reopen it. |
| Adding a repository fails | Public access, platform and SDK compatibility | Import the [offline ZIP](../guides/new-demo.md) for your platform. |
| Listing devices works, sending frames fails | Operator file and current owner | Stop LED Studio output and verify the control mode before [running the script](../guides/led-pixel.md). |
| Battery ring appears but animation is missing | Active path and receiver member status | Keep the original page open. Follow the [USB or wireless recovery steps](../demos/led-studio.md). |

For support, include your OS, Manager version, demo version, steps and error code. Keep access files on your computer.

---

Handbook 1.0 · 2026-12-15 · JBY
