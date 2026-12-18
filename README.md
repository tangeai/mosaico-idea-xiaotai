# Tange XiaoTai for ESP-Mosaico

* [中文版](./README_CN.md)

| Supported board | Chip target |
| --- | --- |
| ESP-Mosaico | `esp32s31` |

Tange XiaoTai (探鸽小钛) is an IDEA for [ESP-Mosaico](https://github.com/esp-mosaico) that turns the board into a desk companion that makes calls: talk between devices, open a room where several devices talk together, or chat with an AI on a Chinese touch screen.

This branch builds **XiaoTai 3.0.0-dev**, the ESP-Mosaico project of [tangeai/xiaotai](https://github.com/tangeai/xiaotai). The 0.5.5 release published in the IDEA Center is no longer maintained.

<img src="website/images/01-cover.jpg" width="480" alt="Tange XiaoTai on ESP-Mosaico">

## Run on ESP-Mosaico

Build the System Update package (see [Build and install](docs/build.md)), then install it on a board in Vibe Mode over USB from the ESP-Mosaico Vibe workspace:

```sh
python mosaico.py iris system-update --bundle <path>/build/xiaotai-mosaico.irisfw
```

The package writes the partition table and `main_app` only; the bootloader, Vibe Mode and its settings stay on the board.

The 3.0 basic build has no Wi-Fi setup of its own. It joins a network the board already saved: its own, the one Vibe Mode saved, or the one an earlier XiaoTai firmware saved, all read-only. Calls, intercom and AI chat also need a device bound to the XiaoTai service. The on-screen text is in Chinese.

To return to Vibe Mode, hold the **AI** key while powering on and release it when Vibe Mode appears. A normal power-on starts Tange XiaoTai again.

## Develop

- [Build and install](docs/build.md) · ESP-IDF v6.1.0, one command, and what the build checks.
- [Verification](docs/verification.md) · Build, package and device results of 3.0.0-dev.
- [Contributing](CONTRIBUTING.md) · Where changes go and what to include.
- [Changelog](CHANGELOG.md)

| Path | Contents |
| --- | --- |
| `submodule/xiaotai` | [XiaoTai 3.0](https://github.com/tangeai/xiaotai), pinned: project `firmware/esp-idf/esp32s31/mosaico-s31-xiaotai`, board `espressif/esp-mosaico-v3`, product `mosaico-s31-basic` |
| `submodule/tirtc-esp-component` | [TiRTC component](https://github.com/tangeai/tirtc-esp-component), pinned at the commit XiaoTai 3.0 names for the ESP-IDF 6.1 / ESP32-S31 TiRTC library |
| `tools/build.py` | Build entry; `CMakeLists.txt` runs the same build |
| `partitions.csv`, `sdkconfig.defaults` | Mosaico layout 5 and the settings the build must keep |
| `mosaico-ideas.json`, `website/`, `assets/` | IDEA Center package input: description, covers and Vibe Mode presentation |

## Troubleshooting

- If the board shows Vibe Mode after installation, XiaoTai did not confirm its start; see [the start-up checks](docs/build.md#check-the-start-up). On UART0, `AT+STATUS` shows how far the start got.
- The board's USB device disappears once XiaoTai 3.0 runs: the basic build has no USB console. Its log is on UART0; to write the board again, hold BOOT while powering on.
- If the build stops at the TiRTC library or the ESP-IDF version, check the [requirements](docs/build.md#requirements).

## License

[MIT](LICENSE). The submodules and the prebuilt TiRTC library keep their own licenses; see [NOTICE](NOTICE.md).
