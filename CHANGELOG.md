# Changelog

## 3.0.0-dev

- Builds XiaoTai 3.0 (`tangeai/xiaotai`, project `firmware/esp-idf/esp32s31/mosaico-s31-xiaotai`) instead of the 0.5.5 SDK, with the TiRTC library at the commit XiaoTai 3.0 names. 0.5.5 is no longer maintained.
- The 3.0 basic build joins a network the board already saved and has no Wi-Fi setup of its own; it has no USB console: the log and the read-only console (`AT`, `AT+HELP`, `AT+VERSION`, `AT+STATUS`, `AT+MEM`, `AT+HAL`) are on UART0 (GPIO58/59), and the board's USB device disappears once it runs.
- The System Update package is exported by XiaoTai 3.0's `irisfw_package.py` and still writes only the partition table and `main_app`.

## 0.5.5

- First release of this IDEA repository: builds Tange XiaoTai 0.5.5 for ESP-Mosaico from the pinned XiaoTai SDK and the public TiRTC component, and packages it for Vibe Mode and the IDEA Center.
- Firmware 0.5.5: see the [XiaoTai 0.5.5 release notes](https://github.com/tangeai/xiaotai-esp32/blob/main/CHANGELOG.md).
