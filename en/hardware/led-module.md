# LED Module

LED Module displays patterns and animations on an 8 × 8 RGB matrix. Connect it by USB or through a 2.4G Receiver. Both support 25 or 50 frames per second.

![LED Module with the power switch, function button, indicators, USB-C port and 2.4G Receiver](../../assets/led-module-annotated.png)

## Find a pixel

Face the LEDs and turn the module so the USB-C port and function button are on the left. The bottom-left pixel is (1,1). Count X to the right and Y upwards. For example, the second column from the left and the third row from the bottom meet at pixel 11, or (2,3).

![Pixel numbers with the connector on the left, X pointing right and Y pointing up](../../assets/led-coordinate-map.png)

## From coordinates to light

To light the second column and third row in dim amber, the SDK puts three brightness values into RGB triplet 11. The example sets the other 63 pixels to black, producing a 192-byte frame. Vary the values in consecutive frames to create animation. [Run the example](../guides/led-pixel.md)

```mermaid
flowchart LR
%% The RGB values of pixel 11 at (2,3) occupy bytes 30 to 32.
    P["Point (2,3)"] --> B["Bytes 30–32"]
    B --> V["RGB (24,8,0)"]
    V --> L["Pixel 11"]
    style P fill:#E2EFFA,stroke:#36B6FF,color:#1A1E29
    style B fill:#E2EFFA,stroke:#36B6FF,color:#1A1E29
    style V fill:#1F48D2,stroke:#1F48D2,color:#FFFFFF
    style L fill:#FFEA7B,stroke:#1A1E29,color:#1A1E29
```

## Power and lights

Slide the switch to turn on battery power. Allow about three seconds for the small status light to come on. Tap the function button to show the battery level on the matrix for about three seconds. Charge through the 5 V USB-C port. A full charge at 5 V, 2 A takes about two hours.

| Light | What it means |
| --- | --- |
| White status light on the edge | It pulses while disconnected and stays on once the module joins the network. |
| Red charging light | Steady red means charging. The light goes out when charging finishes. Repeated flashing indicates a charging fault. |
| A pulsing white ring on the matrix | The module has lost its wireless connection. Move it closer to its paired receiver and leave the animation open. In the V6 field test the ring appeared after about 10 seconds. Back near the receiver, the edge light came on first and the animation resumed after about 20 seconds. |

## Pair for wireless playback

Plug the 2.4G Receiver and LED Module into the same computer using USB. Open the receiver’s Connections page (连接与组网), choose Start USB pairing (开始 USB 配对), select the module by its full ID and confirm Dual USB join (双 USB 入网). Once the module is in the receiver’s member list, select Use wireless (使用无线) on the module. It can then run on battery power. [2.4G Receiver guide](receiver.md)

## Button pairing

> There are many identical devices at the event, so button pairing is temporarily disabled. Please pair over USB.

[USB pairing steps](receiver.md#pair-over-usb)

When button pairing is enabled, start pairing on the 2.4G Receiver first. Switch on the LED Module normally. Once it has started, hold the function button for about three seconds and release it when the white light on the edge flashes rapidly. Confirm the module in EmoraOS Dev Kit Manager. [Button pairing on the 2.4G Receiver](receiver.md#button-pairing)

## Add over USB

Connect the module with a USB data cable. In Devices, choose Discover devices (发现设备), match the full device ID and choose Add device (添加设备).

![Manager showing a receiver and a newly discovered USB LED Module](../../assets/field-device-cards.png)

## Switch between USB and wireless

To change modes, stop playback and keep the module connected by USB. Open its Connections page. Choose USB only (设为 USB 专用) or Use wireless, then Read status (读取状态). For USB playback, keep the data cable connected. For wireless playback, leave the receiver plugged in and check that the module is online in its member list. The module can run on battery power.

![The LED Module control-mode panel showing a direct USB connection](../../assets/usb-read-104.png)

![A saved wireless pairing with the module currently disconnected](../../assets/network-104.png)

Open [LED Studio](../demos/led-studio.md), start output, then draw on the canvas to display your pattern.

---

Handbook 1.0 · 2026-12-15 · JBY
