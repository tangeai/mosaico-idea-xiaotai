探鸽小钛是一个开源的 ESP32 固件，把 ESP-Mosaico 变成会打电话的桌面小伙伴。这一版是小钛 3.0 的开发版（3.0.0-dev），来自重写后的 [tangeai/xiaotai](https://github.com/tangeai/xiaotai)；IDEA 中心早先发布的 0.5.5 不再维护。这一版还没有在实板上取得运行结果，以[验证记录](https://github.com/tangeai/mosaico-idea-xiaotai/blob/main/docs/verification.md)为准。

## 这一版有什么

- **开机自检**：点亮 480×480 方屏、读触摸、试麦克风和喇叭、连 Wi-Fi，结果显示在屏上，也打到板上 UART0 串口（模块右侧排针）。
- **触屏界面**：设备在线后，屏幕切成中文触屏界面，底部三页「AI 对话 / 联系人 / 对讲」。
- **AI 对话、设备互呼、多人对讲**：设备在线并已绑定小钛服务后可用；联系人页只列设备，不含微信联系人。
- **只读串口控制台**（UART0）：`AT+VERSION`、`AT+STATUS`、`AT+MEM`、`AT+HAL` 查看版本、启动进度、内存和板卡状态。

## 开始用

1. 安装后板子重启进入小钛。
2. 3.0 基础版没有 USB 控制台，跑起来后电脑上看不到板子的 USB 设备；要重新烧写，按住 BOOT 再上电。
3. 3.0 基础版自己不带配网，用板子上已经存好的 Wi-Fi：本固件存的、Vibe Mode 存的、或早期小钛固件存的，都只读。
4. 通话、对讲和 AI 对话还需要设备已经绑定小钛服务。

屏幕文字是中文。

## 回到 Vibe Mode

按住 AI 键再上电，等 Vibe Mode 出来后松开。这是板子自带的功能，小钛不会改动它；下次正常上电仍然进入小钛。

## 源码

探鸽小钛完全开源：[tangeai/mosaico-idea-xiaotai](https://github.com/tangeai/mosaico-idea-xiaotai) 是这个 IDEA 的工程，固件来自 [tangeai/xiaotai](https://github.com/tangeai/xiaotai)。

---

## English

Tange XiaoTai (探鸽小钛) is open-source ESP32 firmware that turns ESP-Mosaico into a desk companion that makes calls. This is a development build of XiaoTai 3.0 (3.0.0-dev), from the rewritten [tangeai/xiaotai](https://github.com/tangeai/xiaotai); the 0.5.5 release published earlier in the IDEA Center is no longer maintained. This build has no run results from a board yet; see the [verification record](https://github.com/tangeai/mosaico-idea-xiaotai/blob/main/docs/verification.md).

### What this build has

- **Start-up checks**: lights the 480×480 screen, reads the touch panel, tries the microphone and speaker and joins Wi-Fi, showing the results on screen and on the board's UART0 serial port (right module header).
- **Touch screen**: once the device is online, the screen switches to a Chinese touch interface with three tabs: AI chat, contacts and intercom.
- **AI chat, device calls and group intercom**: available once the device is online and bound to the XiaoTai service; the contacts tab lists devices only, no WeChat contacts.
- **Read-only serial console** (UART0): `AT+VERSION`, `AT+STATUS`, `AT+MEM` and `AT+HAL` show the version, start-up progress, memory and board state.

### Getting started

1. After installation the board restarts into XiaoTai.
2. The 3.0 basic build has no USB console; once it runs, the board's USB device disappears from the computer. To write the board again, hold BOOT while powering on.
3. The 3.0 basic build has no Wi-Fi setup of its own. It joins a network the board already saved: its own, the one Vibe Mode saved, or the one an earlier XiaoTai firmware saved, all read-only.
4. Calls, intercom and AI chat also need the device to be bound to the XiaoTai service.

The on-screen text is in Chinese.

### Back to Vibe Mode

Hold the AI key while powering on, and release it when Vibe Mode appears. This is the board's own feature and XiaoTai does not change it; a normal power-on still starts XiaoTai.

### Source code

Tange XiaoTai is open source: [tangeai/mosaico-idea-xiaotai](https://github.com/tangeai/mosaico-idea-xiaotai) is this IDEA's project, and the firmware comes from [tangeai/xiaotai](https://github.com/tangeai/xiaotai).
