# LED Studio

Use LED Studio to draw a pattern and show it on an LED Module. Both USB and wireless support 25 or 50 frames per second. If wireless playback stutters, try 25.

## Play a pattern

1. In EmoraOS Dev Kit Manager, add and enable the LED Module and connect to your MQTT Broker. [Manager guide](../manager/gui.md)
2. Open the module's Connections page and check its current control mode. For USB, look for Local USB (本机 USB). For wireless, check that the module is online in the paired receiver's member list. [LED Module guide](../hardware/led-module.md)
3. Open LED Studio from Examples (示例程序). Choose the module and frame rate, then select Configure and launch (一键配置并启动).

![Selecting an LED Module for wireless playback at 25 frames per second](../../assets/wireless-frame25-launch.png)

Choose Start output (开始输出), then draw on the canvas. The pattern follows your brush on the module. In the handbook diagram, the connector is on the left. If your canvas shows the connector along the bottom, turn the diagram a quarter turn counterclockwise to match it. Choose Turn off (关灯) to end playback.

![LED Studio sending a pattern to the same module over wireless](../../assets/wireless-frame25-output.png)

## Resume an interrupted animation

Leave the module powered on and keep the original playback page open.

- **Wireless.** Bring the module back near its paired receiver. Out of range, the matrix goes dark and may show a pulsing white ring after about 10 seconds. Back near the receiver, the small status light came on first. The original animation resumed on its own after about 20 seconds.
- **USB.** Plug the same module back into the same USB port. Allow about three seconds for the animation to resume. The brief battery ring only shows that power has changed.

If the picture stays still, check which page has control. Choosing Turn off while waiting cancels playback.

## Develop with the source

Open the [LED Studio source](https://github.com/emoraos/devkit-example-led-studio/tree/v0.3.69). The source example uses SDK 0.4.3. To send frames from your own program, get the SDK from the [Manager installer](../start/install.md) and follow the [Python frame example](https://github.com/emoraos/devkit-example-led-studio/blob/v0.3.69/examples/sdk_frame.py).

---

Handbook 1.0 · 2026-12-15 · JBY
