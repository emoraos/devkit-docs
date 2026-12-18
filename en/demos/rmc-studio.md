# RMC Studio

Plug the RMC Module into your computer. In EmoraOS Dev Kit Manager, open Examples (示例程序), select RMC Studio and choose a demo.

## Radar point cloud

Add the RMC Module in Devices and connect to your MQTT Broker. In Radar point cloud (雷达点云), select the module and launch the demo. Move an object in front of the module and watch the points move. Distances are in metres. X points forward, Y to the left and Z upwards. If no points appear, check that the module is connected and that acquisition has started. Choose Stop acquisition (停止采集) when finished.

## Heart and breathing rate

Select Physiological signals (生理信号), choose the module and enter the address supplied by your [inference service provider](../manager/services.md). Start the demo, face the module and keep still.

When the service provides a waveform, Studio displays its samples on their device time axis. Rates can still be available when a waveform is missing. A dash means there is no current reading. Allow time for the first data and for warm-up. If the page reports low confidence, keep still for the next reading. If the waveform keeps moving but no readings arrive, check the remote inference connection.

## Stereo sound direction

Open the stereo microphone demo (双麦声源定位). Allow the browser to access the microphone and select the module's stereo USB input. Start and check that the page shows two channels. Make a short sound on the left, in front and on the right. The module's left is 0°, straight ahead is 90° and right is 180°. Choose Stop in the page to release the microphone.

## Develop with the source

Open the [RMC Studio source](https://github.com/emoraos/devkit-example-rmc-studio/tree/v0.5.6). To read an active radar session by device UID, use the [Python subscription example](https://github.com/emoraos/devkit-example-rmc-studio/blob/v0.5.6/examples/subscribe_radar.py) with the viewer connection file. [Manager installation and SDK](../start/install.md)

[Read breathing rate with Python](../guides/radar-vitals.md) · [Vital signs and waveforms](../reference/radar-vitals.md) · [MQTT topics](../reference/mqtt.md)

---

Handbook 1.0 · 2026-12-15 · JBY
