# MQTT 主题与请求

从连接文件取得 `gateway_id`。下表的 `R` 代表 `finnox/v1/{gateway_id}`，`D` 代表设备目录返回的完整 `device_id`。第一次订阅可从 `R/sys/health` 开始，读到当前服务实例后，再查目标设备。

| 主题 | 内容 | QoS / 保留 |
| --- | --- | --- |
| `R/sys/health` | 网关服务状态和实例 | 1 / 是 |
| `R/sys/inventory` | 目录摘要，完整记录通过分页查询 | 1 / 是 |
| `R/sys/devices/D/description` | 完整身份、设备能力和可用操作 | 1 / 是 |
| `R/sys/devices/D/health` | 当前设备状态和实例 | 1 / 是 |
| `R/sys/requests/{scope}/{operation}` | 向服务提交请求 | 1 / 否 |
| `R/sys/responses/{scope}/{request_id}` | 通过原请求号匹配响应 | 1 / 否 |
| `R/dev/D/radar/radar.vitals/stream/{ws_id}/json` | 对应推理会话的指标 | 0 / 否 |
| `R/dev/D/led/led.frame/input/operator/json` | LED Studio 发布的 8 × 8 RGB 全画面 | 0 / 否 |

通过 `inventory.snapshot` 获取快照，使用 `inventory.page` 分页读取设备目录，如果快照声明支持 `inventory.release`，读完后调用它释放快照。`scope` 使用连接文件对应的 `viewer` 或 `operator`。设备重连后重新获取 `instance_id`，雷达重新开始采集后使用新的采集 ID。读取保留消息时，按原观察时间、有效标记和 `fixture` 判断是否为当前实机数据。

## 请求与回执

操作请求携带当前服务实例、请求号和截止时间。设备操作还需携带目标设备及其实例。保留 EmoraOS Dev Kit Manager Python SDK 返回的原始请求号。先订阅响应主题，再发布请求，按相同的 `request_id` 匹配响应。超时时用 `requests.get` 查原请求的结果。

## 核心消息的 JSON 字段

下列数据使用示例标识与时刻。实际发送时从当前网关取得实例与租约，使用当前发送时间计算截止时间。

| 核心字段 | JSON 类型 | 解码与校验 |
| --- | --- | --- |
| `service_instance`、`device_id`、`instance_id` | string | 分别代表当前服务、完整设备和当前连接实例。设备级操作必须对应同一目标。 |
| `lease_id`、`stream_id` | string | 发送 LED 帧时取本次控制授权和流。接收雷达数据时按采集或推理流匹配。 |
| LED 帧的 `sequence`、`created_at_unix_ms`、`expires_at_unix_ms` | 十进制字符串 | 序号在本流内递增。时间为毫秒。随包生产者使用 200 ms 的 `ttl_ms`（整数）。 |
| `rgb_b64` | string | LED 全画面以 Base64 编码。解码后为 192 字节 RGB。 |
| `metrics.*.valid`、`value`、`unit` | boolean、number 或 null、string | 按每一项的有效性读取数值和单位，缺测时保留空值。 |
| `request_id`、`operation`、`arguments` | string、string、object | 原请求号用于匹配响应。操作参数依操作类型填写。 |

## 设备请求与响应

示例获取设备目录快照。发布到 `R/sys/requests/viewer/inventory.snapshot`，订阅 `R/sys/responses/viewer/example-1`。请求时换用当前 `service_instance` 和未来的截止时间。设备级操作还需要 `device_id` 和 `instance_id`。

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

对应的非空响应示例：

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

## 高级主题：查询与完成已有配网

查询原记录时，使用 `network.transactions.get`，传入原 `transaction_id`。查询只读，即使旧配对窗口已过期，也不会触发补写。

如果模块已保存配对、原 2.4G 接收机仍在等待提交，应用可在用户明确选择「完成配网」后执行以下操作：

1. 将原 2.4G 接收机和原模块分别通过 USB 接到同一台电脑。在目标模块的当前状态中读取 `network.pairing_finish`，核对设备完整标识和当前实例，确认操作目录中可用 `network.join.finish`。
2. 用 operator 权限向**目标模块实例**发送 `network.join.finish`。从这条原记录取 `source_transaction_id`、`target_host_id`、`target_network_id`、`slot` 和 `binding_generation`，从 2.4G 接收机当前状态取 `target_host_instance_id`，同时传入 `confirm: true`。
3. 保存返回的新 `transaction_id`。若返回 `ACCEPTED`，用 `network.transactions.get` 查询这个新事务。两端持久记录确认是同一 2.4G 接收机、网络、槽位和绑定代后，结果为 `APPLIED`。回执里的 `finish.source_transaction_id` 可用于核对它对应哪笔原配网。

如果两端此前都已提交，界面显示「核对配网结果」，同一操作只核验现有记录。重新打开应用后，先查询上次收尾事务的结果。

> 延伸阅读：[核对配对结果](../hardware/receiver.md#配对结果待核对)

[生理指标与波形](radar-vitals.md) · [Python SDK](python-sdk.md) · [LED 帧格式](led-frame.md)

---

手册 1.0 · 2026-12-15 · JBY
