"""Read valid breathing rates from the active RMC capture for ten seconds."""

import argparse
import time

from emoraos_manager import Client


def breathing_rate(result, instance, capture):
    if (result.get("instance_id") != instance
            or result.get("capture_session") != capture
            or result.get("status") != "valid"):
        return None
    metric = (result.get("metrics") or {}).get("respiratory_rate") or {}
    if metric.get("valid") is True and metric.get("value") is not None:
        return metric["value"], metric.get("unit", "breaths/min")
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("access", help="Path to viewer-access.json")
    parser.add_argument("uid", help="Full RMC Module UID")
    args = parser.parse_args()
    with Client(args.access) as client:
        device = client.device(args.uid).refresh()
        capture = (device.raw.get("session") or {}).get("session_id")
        if not device.enabled or not capture:
            raise SystemExit("Start Physiological signals in RMC Studio first.")
        with client.subscribe_stream(device.id, "radar.vitals") as stream:
            if not stream.wait_ready(5):
                raise SystemExit("Check the MQTT connection and viewer permissions.")
            deadline = time.monotonic() + 10
            received = False
            while time.monotonic() < deadline:
                event = stream.next(timeout=0.2)
                if event is None:
                    continue
                rate = breathing_rate(event.raw, device.instance_id, capture)
                if rate is not None:
                    print(*rate, flush=True)
                    received = True
            if not received:
                print("No valid breathing rate in 10 seconds. Check capture and inference.")


if __name__ == "__main__":
    main()
