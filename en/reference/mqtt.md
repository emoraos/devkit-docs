# MQTT topics and requests

`R` stands for `finnox/v1/{gateway_id}`. Get the gateway ID from the connection file. `D` is the complete device ID returned by the directory.

| Topic | Purpose | QoS / retained |
| --- | --- | --- |
| `R/sys/health` | Gateway and current service instance | 1 / yes |
| `R/sys/inventory` | Inventory summary | 1 / yes |
| `R/sys/devices/D/description` | Identity, capabilities and operations | 1 / yes |
| `R/sys/devices/D/health` | Device status and current instance | 1 / yes |
| `R/sys/requests/{scope}/{operation}` | Submit a request | 1 / no |
| `R/sys/responses/{scope}/{request_id}` | Read the matching response | 1 / no |
| `R/dev/D/radar/radar.vitals/stream/{ws_id}/json` | Results from the selected inference stream | 0 / no |
| `R/dev/D/led/led.frame/input/operator/json` | 8 × 8 RGB frame | 0 / no |

Subscribe to the response topic before sending a request. Read the current service instance from `R/sys/health`. Use `inventory.snapshot` and `inventory.page` to list devices. When the snapshot advertises `inventory.release`, release it after reading. For device operations, include the device ID and its current instance. After a timeout, query the original request ID with `requests.get`.

## Inventory request and response

Subscribe to `R/sys/responses/viewer/example-1`, then publish the request to `R/sys/requests/viewer/inventory.snapshot`. Replace the example instance and deadline with current values.

```json
{
  "schema": "finnox.device.request/1",
  "request_id": "example-1",
  "client_scope": "viewer",
  "operation": "inventory.snapshot",
  "service_instance": "svc-demo",
  "expires_at_unix_ms": "1800000030000",
  "arguments": {}
}
```

```json
{
  "schema": "finnox.device.response/1",
  "request_id": "example-1",
  "status": "COMPLETED",
  "result": {
    "snapshot_id": "snapshot-demo",
    "count": 1,
    "page_count": 1,
    "page_size": 1,
    "service_instance": "svc-demo",
    "expires_at_unix_ms": "1800000030000",
    "release_operation": "inventory.release"
  }
}
```

## Complete a pending pairing

Use `network.transactions.get` with the original transaction ID to read its outcome. If the module has saved the pairing but the receiver still needs to finish, reconnect both by USB to the same computer. When the user chooses Complete setup (完成配网), read `network.pairing_finish` and check that the target module offers `network.join.finish`.

Send that operation to the current module instance with operator access. Use the original transaction’s `source_transaction_id`, `target_host_id`, `target_network_id`, `slot` and `binding_generation`. Supply the receiver’s current `target_host_instance_id` and `confirm: true`. Save the new transaction ID. If the response is `ACCEPTED`, query the new ID until you receive the final outcome. `APPLIED` confirms the pairing records match at both ends. [2.4G Receiver guide](../hardware/receiver.md)

[Vital signs](radar-vitals.md) · [Python SDK](python-sdk.md) · [LED frame format](led-frame.md)

---

Handbook 1.0 · 2026-12-15 · JBY
