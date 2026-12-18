# 列出设备与 UID

用 viewer 连接文件读取当前网关的设备目录。用完整 UID 选择要读取的 RMC Module 或要控制的 LED Module。

## 运行示例

1. 在 EmoraOS Dev Kit Manager 中添加模块，确认 [MQTT 已连接](../manager/services.md)。
2. [安装 SDK](../reference/python-sdk.md)，准备 `viewer-access.json`。在仓库或离线包根目录运行 [list_devices.py](../../examples/list_devices.py)，将示例路径换成本机路径。

```bash
python examples/list_devices.py "path/to/viewer-access.json"
```

每行输出一个完整 UID 和对应角色。对照「设备」里的完整标识，复制目标模块的 UID。如果列表为空，先确认连接文件与当前网关匹配，再检查设备是否已添加。

[读取呼吸率](radar-vitals.md) · [点亮一颗灯](led-pixel.md)

---

手册 1.0 · 2026-12-16 · JBY
