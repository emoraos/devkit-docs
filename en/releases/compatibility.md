# Release notes

Choose your OS package in the [EmoraOS Dev Kit Manager releases](https://github.com/emoraos/dev-kit-manager-release/releases). Check About for your Manager version. If you updated a demo independently, check the version in its details too.

## Bundled versions

| Manager | Python SDK | MQTT topics | RMC Studio | LED Studio |
| --- | --- | --- | --- | --- |
| 0.7.27-studio.144 | 0.4.3 | v1 | [0.5.6](https://github.com/emoraos/devkit-example-rmc-studio/releases/tag/v0.5.6) | [0.3.69](https://github.com/emoraos/devkit-example-led-studio/releases/tag/v0.3.69) |

Bundled firmware includes RMC Module Mark2 V31, LED Module Mark2 V6 and 2.4G Receiver V2. [RMC Studio 0.5.8](https://github.com/emoraos/devkit-example-rmc-studio/releases/tag/v0.5.8) is distributed separately. Choose the source tag matching the example installed on your machine.

## Summary

| Version | Added | Removed | Fixed | Protocol changes |
| --- | --- | --- | --- | --- |
| .144 | Independent demo updates and batch device removal. | — | Fixed a false `DEMO_MANIFEST` on first install. Startup errors identify their source. | Existing WebSocket V3/V4 negotiation, MQTT rate subscriptions and demo package formats carry over. |

## Key changes

**Independent updates.** Open the details for an example added by repository URL and select Check for repository updates. Exit and reopen the demo to activate the update. Choose Restore previous version to roll back. [Add your own demo](../guides/new-demo.md)

**Radar inference.** Existing V3 URLs and rate subscriptions still work. For plots, use a V4 service with waveform support and read each channel’s actual samples. [Service addresses](../manager/services.md) · [Result fields](../reference/radar-vitals.md)

**Known issue.** The demo process may keep running after its browser tab closes. Use the demo’s exit button. If needed, exit Manager from the system tray and reopen it.

---

Handbook 1.0 · 2026-12-15 · JBY
