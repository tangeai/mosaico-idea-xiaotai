# 探鸽小钛 for ESP-Mosaico

* [English](./README.md)

| 支持的开发板 | 芯片 |
| --- | --- |
| ESP-Mosaico | `esp32s31` |

探鸽小钛是 [ESP-Mosaico](https://github.com/esp-mosaico) 的一个 IDEA，把板子变成会打电话的桌面小伙伴：设备之间对讲，建个房间让几台设备一起说话，也能在中文触屏上和 AI 聊天。

这一分支编的是**小钛 3.0.0-dev**，即 [tangeai/xiaotai](https://github.com/tangeai/xiaotai) 里的 ESP-Mosaico 工程。IDEA 中心已发布的 0.5.5 不再维护。

<img src="website/images/01-cover.jpg" width="480" alt="ESP-Mosaico 上的探鸽小钛">

## 在 ESP-Mosaico 上运行

先编出 System Update 安装包（见[编译和安装](docs/build.md)），板子进 Vibe Mode 并接上 USB，在 ESP-Mosaico Vibe 工作区里安装：

```sh
python mosaico.py iris system-update --bundle <路径>/build/xiaotai-mosaico.irisfw
```

安装包只写分区表和 `main_app`；引导程序、Vibe Mode 和它的设置都留在板子上。

3.0 基础版自己不带配网，用板子上已经存好的网络：本固件存的、Vibe Mode 存的、或早期小钛固件存的，都只读。通话、对讲和 AI 对话还要设备已绑定小钛服务。屏幕文字是中文。

回到 Vibe Mode：按住 **AI** 键再上电，等 Vibe Mode 出来后松开。之后正常上电仍进入探鸽小钛。

## 开发

- [编译和安装](docs/build.md) · ESP-IDF v6.1.0、一条命令，以及构建会核对什么。
- [验证记录](docs/verification.md) · 3.0.0-dev 的构建、打包和实板结果。
- [参与贡献](CONTRIBUTING.md) · 改动放在哪、要附什么。
- [更新记录](CHANGELOG.md)

| 路径 | 内容 |
| --- | --- |
| `submodule/xiaotai` | 固定版本的[小钛 3.0](https://github.com/tangeai/xiaotai)：工程 `firmware/esp-idf/esp32s31/mosaico-s31-xiaotai`、板 `espressif/esp-mosaico-v3`、产品 `mosaico-s31-basic` |
| `submodule/tirtc-esp-component` | [TiRTC 组件](https://github.com/tangeai/tirtc-esp-component)，固定在小钛 3.0 为 ESP-IDF 6.1 / ESP32-S31 TiRTC 库指定的提交 |
| `tools/build.py` | 构建入口；`CMakeLists.txt` 跑的是同一套构建 |
| `partitions.csv`、`sdkconfig.defaults` | Mosaico 第 5 版布局，以及构建必须保持的配置 |
| `mosaico-ideas.json`、`website/`、`assets/` | IDEA 中心的打包输入：介绍、封面和 Vibe Mode 里的显示 |

## 常见问题

- 装完后板子回到了 Vibe Mode：小钛没有确认这次启动，见[启动检查](docs/build.md#check-the-start-up)；在 UART0 上发 `AT+STATUS` 能看到启动走到哪一步。
- 小钛 3.0 跑起来后电脑上看不到这块板的 USB 设备：基础版没有 USB 控制台，日志在 UART0；要重新烧写，按住 BOOT 再上电。
- 构建停在 TiRTC 库或 ESP-IDF 版本：对照[环境要求](docs/build.md#requirements)。

## 许可

[MIT](LICENSE)。子模块和 TiRTC 预编译库保留各自的许可，见 [NOTICE](NOTICE.md)。
