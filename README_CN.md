# 探鸽小钛 for ESP-Mosaico

* [English](./README.md)

| 支持的开发板 | 芯片 |
| --- | --- |
| ESP-Mosaico | `esp32s31` |

探鸽小钛是 [ESP-Mosaico](https://github.com/esp-mosaico) 的一个 IDEA，把板子变成会打电话的桌面小伙伴：打到手机微信、手机也能打回来，设备之间对讲，建个房间让几台设备一起说话，也能轻触屏幕里的原创人物“小钛”，和 AI 聊天。

<img src="website/images/01-cover.jpg" width="480" alt="ESP-Mosaico 上的探鸽小钛"> <img src="website/images/05-screens.jpg" width="480" alt="首页、菜单、通讯录、通话、多人对讲和 AI 对话界面">

## 在 ESP-Mosaico 上运行

在 Vibe Mode 里选 **下载 IDEA**，输入 **200373**。板子重启后进入探鸽小钛，Vibe Mode 仍留在板子上。

1. 屏幕显示“连接 Wi-Fi”时，用手机连上 `XiaoTai-XXXX` 热点，打开 `http://192.168.6.1`，选家里的 2.4 GHz Wi-Fi。
2. 屏幕出现六位验证码后，在微信“探鸽小钛”小程序或[探鸽小钛控制台](https://xiaotai.chat/devices)输入它，绑定设备。

通话、对讲和 AI 对话都要联网并绑定设备。屏幕文字是中文。各项功能的用法见[设备说明](website/readme.md)。

回到 Vibe Mode：按住 **AI** 键再上电，等 Vibe Mode 出来后松开。之后正常上电仍进入探鸽小钛。

## 开发

- [编译和安装](docs/build.md) · ESP-IDF v6.1.0、一条命令，以及构建会核对什么。
- [验证记录](docs/verification.md) · 这一版的构建、打包和实板结果。
- [参与贡献](CONTRIBUTING.md) · 改动放在哪、要附什么。
- [更新记录](CHANGELOG.md)

| 路径 | 内容 |
| --- | --- |
| `submodule/xiaotai-esp32` | 固定版本的[小钛 SDK](https://github.com/tangeai/xiaotai-esp32)：板 `espressif/esp-mosaico`、产品 `xiaotai-mosaico` |
| `submodule/tirtc-esp-component` | 固定版本的 [TiRTC 组件](https://github.com/tangeai/tirtc-esp-component)：ESP-IDF 6.1 / ESP32-S31 的 TiRTC 库 |
| `tools/build.py` | 构建入口；`CMakeLists.txt` 跑的是同一套构建 |
| `partitions.csv`、`sdkconfig.defaults` | Mosaico 第 5 版布局，以及构建必须保持的配置 |
| `mosaico-ideas.json`、`website/`、`assets/` | IDEA 中心的打包输入：介绍、封面和 Vibe Mode 里的显示 |

## 常见问题

- 装完后板子回到了 Vibe Mode：探鸽小钛没有确认这次启动，见[启动检查](docs/build.md#check-the-start-up)。
- 构建停在 TiRTC 库或 ESP-IDF 版本：对照[环境要求](docs/build.md#requirements)。

## 许可

[MIT](LICENSE)。子模块和 TiRTC 预编译库保留各自的许可，见 [NOTICE](NOTICE.md)。
