探鸽小钛是一个开源的 ESP32 固件，把 ESP-Mosaico 变成会打电话的桌面小伙伴：一键打到手机微信，手机也能打回来；家里几台设备之间直接对讲，或者建个房间一起说话；也能轻触屏幕，和屏幕里的原创人物“小钛”聊 AI。

## 能做什么

### 微信通话

- **设备打到手机微信**：点首页右下的绿色电话，手机上的微信就会响铃，接起来就能说话。有几位微信联系人时，在「菜单 → 微信联系人」里选。
- **手机打给设备**：在微信的“探鸽小钛”小程序里找到这台设备，点「语音通话」，设备响铃，点「接听」。

第一次用：在“探鸽小钛”小程序里给设备起个名字，再点「授权微信通话」并允许提醒。

### 设备对讲

绑定在同一个账号下的探鸽小钛设备，会出现在彼此的通讯录里。点「菜单 → 通讯录」，选一台在线的设备，点「语音呼叫」，对方接听后就能说话。没接到的电话在「菜单 → 最近通话」里，可以回拨。

### 多人对讲

点「菜单 → 多人对讲」：

1. 一台设备点「创建房间」，屏幕上出现六位房间号。
2. 其他设备点「加入房间」，输入这个房间号。
3. 按住「按住讲话」说话，松开就停，房间里的其他设备都能听到。

### AI 对话

轻触屏幕中间的小钛，开口说话，AI 的回答在屏幕上有字幕。对话使用探鸽小钛的云端服务，不需要自己准备大模型的密钥。

## 开始用

1. 在 Vibe Mode 里下载安装，板子重启后进入探鸽小钛。
2. 屏幕显示“连接 Wi-Fi”时，用手机连上设备发出的 `XiaoTai-XXXX` 热点，打开 `http://192.168.6.1`，选家里的 2.4 GHz Wi-Fi 并填写密码。
3. 屏幕出现六位验证码后，在微信里的“探鸽小钛”小程序或[探鸽小钛控制台](https://xiaotai.chat/devices)输入它，绑定设备。

通话、对讲和 AI 对话都需要联网并绑定设备。

## 回到 Vibe Mode

按住 AI 键再上电，等 Vibe Mode 出来后松开。这是板子自带的功能，探鸽小钛不会改动它；下次正常上电仍然进入探鸽小钛。

## 源码

探鸽小钛完全开源：[tangeai/mosaico-idea-xiaotai](https://github.com/tangeai/mosaico-idea-xiaotai) 是这个 IDEA 的工程，固件来自 [tangeai/xiaotai-esp32](https://github.com/tangeai/xiaotai-esp32)。

---

## English

Tange XiaoTai (探鸽小钛) is open-source ESP32 firmware that turns ESP-Mosaico into a desk companion that makes calls: call a phone's WeChat with one tap and take calls back from it, talk between the devices in your home, or open a room so several devices can talk together. You can also tap XiaoTai, the original character on the screen, and chat with an AI.

### What it does

**WeChat calls**

- **Device to phone**: tap the green phone button at the bottom right of the home screen and WeChat rings on the phone. With several WeChat contacts, pick one under Menu → 微信联系人 (WeChat contacts).
- **Phone to device**: in the Tange XiaoTai (探鸽小钛) WeChat mini program, find the device and tap 语音通话 (voice call); the device rings and you tap 接听 (answer).

First time: in the Tange XiaoTai mini program, give the device a name, then tap 授权微信通话 (authorize WeChat calls) and allow the reminders.

**Device intercom**

Tange XiaoTai devices bound to the same account appear in each other's contacts. Open Menu → 通讯录 (contacts), pick an online device and tap 语音呼叫 (voice call). Missed calls are listed under Menu → 最近通话 (recent calls), where you can call back.

**Group intercom**

Open Menu → 多人对讲 (group intercom):

1. On one device, tap 创建房间 (create room); a six-digit room number appears.
2. On the other devices, tap 加入房间 (join room) and enter that number.
3. Hold 按住讲话 (hold to talk) while speaking and release to stop; everyone in the room hears you.

**AI chat**

Tap XiaoTai in the middle of the screen and start talking; the AI's replies come with on-screen captions. It uses the Tange XiaoTai cloud service, so you do not need your own AI model key.

### Getting started

1. Download and install it in Vibe Mode; the board restarts into Tange XiaoTai.
2. When the screen shows "连接 Wi-Fi" (Connect Wi-Fi), join the device's `XiaoTai-XXXX` hotspot from your phone, open `http://192.168.6.1`, and pick your 2.4 GHz Wi-Fi network and password.
3. When a six-digit code appears, enter it in the Tange XiaoTai (探鸽小钛) WeChat mini program or the [Tange XiaoTai console](https://xiaotai.chat/devices) to bind the device.

Calls, intercom and AI chat all need a network connection and a bound device. The on-screen text is in Chinese.

### Back to Vibe Mode

Hold the AI key while powering on, and release it when Vibe Mode appears. This is the board's own feature and Tange XiaoTai does not change it; a normal power-on still starts Tange XiaoTai.

### Source code

Tange XiaoTai is open source: [tangeai/mosaico-idea-xiaotai](https://github.com/tangeai/mosaico-idea-xiaotai) is this IDEA's project, and the firmware comes from [tangeai/xiaotai-esp32](https://github.com/tangeai/xiaotai-esp32).
