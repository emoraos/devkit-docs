# Light a pixel

Light the second column and third row on LED Module for about two seconds. Live output requires operator access. For a preview, install just the [Python SDK](../reference/python-sdk.md).

## Check the coordinates

Put the USB-C port and function button on the left. The bottom-left pixel is `(1,1)`. X increases to the right, Y upwards, both from 1 to 8. `pixel_frame(2, 3, (24, 8, 0))` makes a dim amber frame with only pixel 11 lit. [Coordinate diagram](../hardware/led-module.md)

Run [led_pixel.py](../../examples/led_pixel.py) from the repository or extracted handbook root:

```bash
python examples/led_pixel.py --preview
```

Expect `(2, 3) -> pixel 11, bytes 30..32, RGB (24, 8, 0), frame 192 bytes`. The preview builds the frame locally.

## Send the frame

1. In [LED Studio](../demos/led-studio.md), configure full-frame output at 25 or 50 Hz. Turn off output to release control.
2. Get the operator file `app-access.json` and the [full LED Module UID](discover.md). Replace the file path and `LED_UID` below.
3. Run the command and watch pixel 11.

```bash
python examples/led_pixel.py --access "path/to/app-access.json" --uid LED_UID --point 2 3
```

The script sends frames for two seconds and releases control on exit. `Queued` means the frames entered the queue. If the pixel stays dark, check the active control path in Connections and whether another page still controls the module. [RGB frame format](../reference/led-frame.md)

---

Handbook 1.0 · 2026-12-15 · JBY
