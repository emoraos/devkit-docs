# 2.4G Receiver

Plug the receiver into your computer to control a paired LED Module wirelessly.

![LED Module and 2.4G Receiver, with the receiver on the left](../../assets/led-module-annotated.png)

## Connect the receiver

In EmoraOS Dev Kit Manager, open Devices (设备), choose Discover devices (发现设备), match the full receiver ID and add it. When its card shows Online, open Connections (连接与组网).

![The receiver shown online over USB](../../assets/field-device-cards.png)

## Set up wireless playback

### Pair over USB

1. Plug the receiver and the powered LED Module into the same computer using USB data connections. Add both in Devices.
2. On the receiver’s Connections page, choose Start USB pairing (开始 USB 配对). Select the LED Module by its full ID, choose Dual USB join (双 USB 入网) and confirm.
3. Find the module under Saved members (HOST 已存成员). In the module details, check that it lists the same receiver. If the module is set to USB only, choose Use wireless (使用无线) while its USB cable is connected. Once the member is online and wireless control is active, the module can run on battery power. Leave the receiver plugged in.

![The saved member list and USB pairing controls](../../assets/usb-pairing-members.png)

*The Ubuntu .104 interface shows device status read from the .82 service. The saved module is offline. Select a module connected by USB to enable the join action.*

### Button pairing

> There are many identical devices at the event, so button pairing is temporarily disabled. Please pair over USB.

[USB pairing steps](#pair-over-usb)

When button pairing is enabled, plug the 2.4G Receiver into the computer. The LED Module can run on battery power.

1. In EmoraOS Dev Kit Manager, open the receiver under Devices. On the Connections tab, choose **Start button pairing**.
2. Switch on the LED Module normally. Once it has started, hold the function button for about three seconds and release it when the white light on the edge flashes rapidly.
3. Match the module’s full device ID in the candidate list and choose **Confirm pairing**. Look for that same ID under **Stored HOST members** to confirm the pairing was saved.

### Change receivers

Stop output in LED Studio. Connect the module and the **new receiver** to the same computer by USB. On the new receiver’s Connections page, read its status, start USB pairing and select the module by its full ID. If Change receiver (更换接收机) is offered, check the old and new receiver IDs before confirming. Check that the new receiver lists the module and that the module shows the new receiver. If Manager reports that the module belongs to another host and offers no change option, keep the existing pairing and give the event staff the device IDs and message.

### Add a saved member to this computer

Match the module’s full ID in the receiver’s saved member list. If it already has a device card on this computer, switch it on and wait for it to come online. If it has no card yet, select 添加到本机 in the saved member’s row. The module can be offline when added. Switch it on and wait for it to reconnect to its original receiver before sending frames.

## Check a pending pairing

Connect the original receiver and module to the same computer by USB. In the module’s Connections page, choose Query original transaction (查询原事务) to read the result. If the module saved the pairing and the receiver still needs to finish, stop playback and choose Complete setup (完成配网). When both ends have saved it, choose Check pairing result (核对配网结果). Check each device’s ID in the other device’s record.

## Check coverage at your venue

One receiver has seven pairing slots and plays a full frame stream on one module at a time. Stop output before switching targets. Start a moving pattern at 25 Hz with the module near the receiver. Carry it along your presentation route, watch the animation and note where it slows or stops. Walk back and note when the animation resumes. Repeat at 50 Hz to compare. For wireless configuration and playback, see [LED Module](led-module.md) and [LED Studio](../demos/led-studio.md).

---

Handbook 1.0 · 2026-12-15 · JBY
