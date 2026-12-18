# Read breathing rate

Use viewer access to subscribe to `radar.vitals` for the current RMC Module capture. The example prints valid breathing rates in breaths per minute.

```mermaid
sequenceDiagram
%% RMC Module supplies radar data over USB1. Manager publishes inference results to MQTT subscribers.
    participant R as RMC Module
    participant M as Manager
    participant S as Inference
    participant A as Your app
    R->>M: USB1 radar data
    M->>S: Radar over WebSocket
    S-->>M: Vital signs
    M-->>A: MQTT readings
```

## Start a capture

1. In [Connections](../manager/services.md), connect to MQTT and enter the radar inference address supplied by your provider.
2. In [RMC Studio](../demos/rmc-studio.md), choose Physiological signals, select the module and start acquisition. Face its front towards your chest from about 0.5–1 m away.
3. [Install the SDK](../reference/python-sdk.md). Locate `viewer-access.json` and the [full RMC Module UID](discover.md). Run [radar_vitals.py](../../examples/radar_vitals.py) from the repository or extracted handbook root, substituting the path and `RMC_UID`.

```bash
python examples/radar_vitals.py "path/to/viewer-access.json" RMC_UID
```

## Check the result

The script listens for ten seconds. It accepts only the current device instance and capture session with `status` set to `valid`. Each metric has its own `valid` flag and `value`. An online device card confirms connectivity only.

If the script gets no valid rate, it prompts you to check acquisition and inference. Leave missing values blank or show a dash. Keep still during warm-up and run the script again. Stop acquisition in Manager when finished. [Result fields and missing data](../reference/radar-vitals.md)

---

Handbook 1.0 · 2026-12-16 · JBY
