# Tange XiaoTai for ESP-Mosaico

* [中文版](./README_CN.md)

| Supported board | Chip target |
| --- | --- |
| ESP-Mosaico | `esp32s31` |

Tange XiaoTai (探鸽小钛) is an IDEA for [ESP-Mosaico](https://github.com/esp-mosaico) that turns the board into a desk companion that makes calls: call a phone's WeChat and take calls back from it, talk between devices, open a room where several devices talk together, or tap XiaoTai, the original character on the screen, to chat with an AI.

<img src="website/images/01-cover.jpg" width="480" alt="Tange XiaoTai on ESP-Mosaico"> <img src="website/images/05-screens.jpg" width="480" alt="Home, menu, contacts, calls, group intercom and AI chat screens">

## Run on ESP-Mosaico

In Vibe Mode, select **Download IDEA** and enter **200373**. The board restarts into Tange XiaoTai; Vibe Mode stays on the board.

1. When the screen shows 连接 Wi-Fi (Connect Wi-Fi), join the `XiaoTai-XXXX` hotspot from a phone, open `http://192.168.6.1` and choose your 2.4 GHz Wi-Fi.
2. When a six-digit code appears, enter it in the 探鸽小钛 (Tange XiaoTai) WeChat mini program or the [XiaoTai console](https://xiaotai.chat/devices) to bind the device.

Calls, intercom and AI chat need a network connection and a bound device. The on-screen text is in Chinese. Usage of each feature is in the [device guide](website/readme.md).

To return to Vibe Mode, hold the **AI** key while powering on and release it when Vibe Mode appears. A normal power-on starts Tange XiaoTai again.

## Develop

- [Build and install](docs/build.md) · ESP-IDF v6.1.0, one command, and what the build checks.
- [Verification](docs/verification.md) · Build, package and device results of this release.
- [Contributing](CONTRIBUTING.md) · Where changes go and what to include.
- [Changelog](CHANGELOG.md)

| Path | Contents |
| --- | --- |
| `submodule/xiaotai-esp32` | [XiaoTai SDK](https://github.com/tangeai/xiaotai-esp32), pinned: board `espressif/esp-mosaico`, product `xiaotai-mosaico` |
| `submodule/tirtc-esp-component` | [TiRTC component](https://github.com/tangeai/tirtc-esp-component), pinned: the ESP-IDF 6.1 / ESP32-S31 TiRTC library |
| `tools/build.py` | Build entry; `CMakeLists.txt` runs the same build |
| `partitions.csv`, `sdkconfig.defaults` | Mosaico layout 5 and the settings the build must keep |
| `mosaico-ideas.json`, `website/`, `assets/` | IDEA Center package input: description, covers and Vibe Mode presentation |

## Troubleshooting

- If the board shows Vibe Mode after installation, Tange XiaoTai did not confirm its start; see [the start-up checks](docs/build.md#check-the-start-up).
- If the build stops at the TiRTC library or the ESP-IDF version, check the [requirements](docs/build.md#requirements).

## License

[MIT](LICENSE). The submodules and the prebuilt TiRTC library keep their own licenses; see [NOTICE](NOTICE.md).
