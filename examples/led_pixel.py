"""Display one dim amber pixel for two seconds, or preview its RGB frame offline."""

import argparse
import time

from emoraos_manager import Client, pixel_frame


def show_pixel(access, uid, frame):
    with Client(access) as client:
        led = client.led(uid)
        with led.control(mode="frame") as control:
            frames = 2 * control.fps
            for _ in range(frames):
                receipt = control.frame(frame)
                if not receipt.queued:
                    raise RuntimeError(f"Frame not queued: {receipt.reason}")
                time.sleep(1 / control.fps)
    print(f"Queued {frames} frames. Check the LED Module for light output.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Build the frame without connecting")
    parser.add_argument("--access", help="Path to operator app-access.json")
    parser.add_argument("--uid", help="Full LED Module UID")
    parser.add_argument("--point", nargs=2, type=int, choices=range(1, 9),
                        default=(2, 3), metavar=("X", "Y"))
    args = parser.parse_args()
    x, y = args.point
    frame = pixel_frame(x, y, (24, 8, 0))
    if args.preview:
        offset = next(i for i in range(0, len(frame), 3) if any(frame[i:i + 3]))
        print(f"({x}, {y}) -> pixel {offset // 3 + 1}, bytes {offset}..{offset + 2}, "
              f"RGB {tuple(frame[offset:offset + 3])}, frame {len(frame)} bytes")
        return
    if not args.access or not args.uid:
        parser.error("Supply --access and --uid, or use --preview")
    show_pixel(args.access, args.uid, frame)


if __name__ == "__main__":
    main()
