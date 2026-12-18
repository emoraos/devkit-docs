# 读取呼吸率

用 viewer 权限订阅 RMC Module 当前采集会话的 `radar.vitals`。示例只打印有效呼吸率，单位为次/分。

```mermaid
sequenceDiagram
%% RMC Module 通过 USB1 发送雷达数据。Manager 与推理服务交换数据，应用经 MQTT 订阅读数。
    participant R as RMC Module
    participant M as Manager
    participant S as 推理服务
    participant A as 你的应用
    R->>M: USB1 雷达数据
    M->>S: WebSocket 雷达数据
    S-->>M: 生理指标
    M-->>A: MQTT 订阅结果
```

## 启动采集

1. 在 [服务连接](../manager/services.md) 确认 MQTT 已连接，填写部署方提供的生理推理地址。
2. 在 [RMC Studio](../demos/rmc-studio.md) 选择「生理信号」和目标模块，启动采集。模块正面朝向胸部，保持约 0.5–1 米距离。
3. [安装 SDK](../reference/python-sdk.md)，取得 `viewer-access.json` 和 [RMC Module 完整 UID](discover.md)。在仓库或解压目录运行 [radar_vitals.py](../../examples/radar_vitals.py)，替换路径和 `RMC_UID`。

```bash
python examples/radar_vitals.py "path/to/viewer-access.json" RMC_UID
```

## 判断读数

脚本等待十秒，只接收当前设备实例、当前采集会话且 `status` 为 `valid` 的结果。每个指标还要检查 `valid` 和 `value`。设备在线只说明已连接。

没有有效值时，程序提示检查采集和推理服务。显示层应留空或显示「—」。刚开始采集时保持身体平稳，等待预热后可再次运行。脚本退出后，如已用完，请在 Manager 中停止采集。[结果字段与缺测](../reference/radar-vitals.md)

---

手册 1.0 · 2026-12-16 · JBY
