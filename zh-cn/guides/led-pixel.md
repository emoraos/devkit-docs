# 点亮一颗灯

用 Python 点亮 LED Module 的第 2 列、第 3 行，持续约两秒。实物输出需要 operator 权限，离线预览只需安装 [Python SDK](../reference/python-sdk.md)。

## 先检查坐标

把 USB-C 和功能键所在边放在左侧，左下角为 `(1,1)`。X 向右、Y 向上，各从 1 数到 8。`pixel_frame(2, 3, (24, 8, 0))` 生成一帧只有第 11 颗灯亮的琥珀色画面。[灯面坐标图](../hardware/led-module.md)

在仓库或离线包根目录运行 [led_pixel.py](../../examples/led_pixel.py)：

```bash
python examples/led_pixel.py --preview
```

预期输出为 `(2, 3) -> pixel 11, bytes 30..32, RGB (24, 8, 0), frame 192 bytes`。预览在本地计算数据，设备保持原状态。

## 发送到 LED Module

1. 在 [LED Studio](../demos/led-studio.md) 配置目标设备的全画面输出，选 25 或 50 Hz。点「关灯」，让示例程序释放控制权。
2. 准备 operator 文件 `app-access.json` 和 [LED Module 的完整 UID](discover.md)。将下方的路径和 `LED_UID` 换成实际值。
3. 执行命令，观察第 11 颗灯。

```bash
python examples/led_pixel.py --access "path/to/app-access.json" --uid LED_UID --point 2 3
```

程序按当前帧率发两秒画面，退出控制上下文时释放控制权。`Queued` 表示画面已入队。若实物没有亮，请在「连接与组网」核对当前控制方式，并检查其他页面是否仍在输出。[RGB 帧格式](../reference/led-frame.md)

---

手册 1.0 · 2026-12-15 · JBY
