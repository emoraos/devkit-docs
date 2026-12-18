# Connections

An MQTT broker carries messages between Manager and your apps. The physiological signals demo in RMC Studio also needs a remote inference service.

## Connect to MQTT

1. For a local broker, [install Mosquitto](../start/install.md) and choose the local broker option. For a shared service, enter its address, port and authentication settings. Enable app commands as authorized.
2. Test and apply the settings. To connect immediately, use the saved broker.
3. Check the MQTT connected indicator in the top-right corner.

![Connected MQTT indicator](../../assets/mqtt-connected-badge.png)

## Choose an access file

For a local broker, expand the application access files section in Connections. Locate `app-access.json` and the adjacent `viewer-access.json`. For a shared broker, ask the gateway administrator for the files.

| Task | Scope | File |
| --- | --- | --- |
| List devices and read heart or breathing rates | viewer | `viewer-access.json` |
| Acquire control and send LED frames | operator | `app-access.json` |

The files contain credentials. Supply only the local path to a script. [Look up a UID](../guides/discover.md)

## Connect to remote inference

In Remote inference, enter the WebSocket address provided for your deployment. Substitute the host and port in these examples. Both `ws://` and `wss://` work.

At the 2026 partner events, copy the [on-site inference address](../events/hackathon.md#on-site-inference).

| Example address | Behavior |
| --- | --- |
| `ws://radar.example.org:18765` | Try V4 first. Try V3 if the service explicitly rejects that path before configuration. |
| `ws://radar.example.org:18765/emoraos/v3/radar` | Use V3 for an existing rate service. |
| `ws://radar.example.org:18765/emoraos/v4/radar` | Use V4 to negotiate waveform support. |

Test the service. Once Manager receives the configuration requirements, apply the settings. Start physiological acquisition in [RMC Studio](../demos/rmc-studio.md) to receive actual readings.

![MQTT settings on the left, remote inference on the right](../../assets/services-overview.png)

*The earlier UI shown here labels the address V3. Manager .144 also supports V4 and automatic negotiation.* [Negotiation and missing data](../reference/radar-vitals.md)

---

Handbook 1.0 · 2026-12-15 · JBY
