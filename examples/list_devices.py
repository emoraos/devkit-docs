"""Print full hardware UIDs and roles using the Manager viewer connection file."""

import argparse

from emoraos_manager import Client


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("access", help="Path to viewer-access.json")
    args = parser.parse_args()
    with Client(args.access) as client:
        devices = list(client.devices())
        for device in devices:
            print(device.uid, device.roles)
        if not devices:
            print("No devices. Add a module in EmoraOS Dev Kit Manager.")


if __name__ == "__main__":
    main()
