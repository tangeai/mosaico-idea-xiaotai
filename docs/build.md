# Build and install

The firmware is the `xiaotai-mosaico` product of the [XiaoTai SDK](https://github.com/tangeai/xiaotai-esp32) for board `espressif/esp-mosaico`. This repository pins that SDK and the TiRTC library, checks what an ESP-Mosaico IDEA needs, and packages the result for Vibe Mode and the IDEA Center.

## Requirements

| Item | Version |
| --- | --- |
| ESP-IDF | `v6.1.0` (commit `fff9895c82d744c7237be8847347bdd1b07c6643`), a Git checkout of the official tag; the SDK checks the commit |
| Toolchain | `riscv32-esp-elf` `esp-15.2.0_20251204`, as installed by ESP-IDF v6.1.0; the TiRTC library was built with it |
| Python | 3.10 or newer, the ESP-IDF environment |
| Git | 2.28 or newer |

The Vibe workspace uses an ESP-IDF `master` revision for its own templates. This IDEA builds on the v6.1.0 release because the TiRTC library is built for it; [start-up fixes](#start-up-fixes) covers what that means on ESP-Mosaico.

## Build

```sh
git clone --recursive https://github.com/tangeai/mosaico-idea-xiaotai.git
cd mosaico-idea-xiaotai
# Activate ESP-IDF v6.1.0 (export.sh / export.ps1), then:
python tools/build.py
```

`cmake -B build -G Ninja && cmake --build build` runs the same build. `python tools/build.py --check` only checks the inputs.

The build:

1. Checks that both submodules are at their pinned commits.
2. Copies the ESP32-S31 / ESP-IDF 6.1 TiRTC library from `submodule/tirtc-esp-component` to the SDK, unchanged, and checks it and its headers against the SDK's build contract.
3. Runs the SDK build: `scripts/build.py espressif/esp-mosaico --idf 6.1` in `submodule/xiaotai-esp32`.
4. Checks that every line of `sdkconfig.defaults` is in effect, that the partition table equals `partitions.csv`, that the image keeps the two [start-up fixes](#start-up-fixes), and that the System Update package writes nothing below `main_app` except the partition table.

| Output in `build/` | Use |
| --- | --- |
| `xiaotai-mosaico.irisfw` | System Update package (`esp-iris-system-update/0.2`): partition table and `main_app` image; no bootloader |
| `xiaotai-mosaico-main_app.bin` | The application image alone, for `main_app` at `0x210000` |
| `build.json` | Release, package and ELF hashes |

The SDK's full build directory is `submodule/xiaotai-esp32/build/xiaotai-mosaico/sdk-firmware-idf6.1/`.

## Install a system update

| Way | Writes | When |
| --- | --- | --- |
| Vibe Mode **Download IDEA**, code `200373` | Partition table and `main_app` | Published releases |
| Vibe workspace: `python mosaico.py iris system-update --bundle <path>/build/xiaotai-mosaico.irisfw` | Partition table and `main_app` | A local build, board in Vibe Mode over USB |
| `esptool.py --chip esp32s31 --before no-reset --after watchdog-reset --no-stub write-flash 0x210000 build/xiaotai-mosaico-main_app.bin` | `main_app` only | Development, board in ROM Download Mode, when the board's partition table already gives `main_app` at least the image size |

Never write the build's bootloader, `ota_data_initial.bin` or `flash_args` as a whole to ESP-Mosaico: the first 2 MiB hold the board's own bootloader, Vibe Mode and its settings. Mosaico layout 5 keeps them at `0x0`–`0x200000` and gives the IDEA `main_app` (`ota_0`) at `0x210000`.

## Check the start-up

The board's bootloader keeps an installed IDEA on trial until the IDEA confirms it. XiaoTai confirms after it has run for 10 seconds (`xiaotai_part_launcher`); a start that never gets there goes back to Vibe Mode at the next reset. A good start shows:

- the display lights with the XiaoTai home screen;
- the USB serial port `303A:4001` appears (TinyUSB CDC), where `AT+MEM` and other [serial commands](https://github.com/tangeai/xiaotai-esp32/blob/main/docs/AT%E6%8C%87%E4%BB%A4.md) answer;
- after a reset the board starts XiaoTai again.

## Start-up fixes

Both live in the pinned SDK; `tools/build.py` stops when the image lacks either.

| Fix | Symbol | Why |
| --- | --- | --- |
| Power the BBPLL up at start | `launcher_power_bbpll` (`sdk/parts/xiaotai_part_launcher`) | The ESP-Mosaico bootloader is built with a newer ESP-IDF that leaves the BBPLL off for the application to enable. ESP-IDF 6.1 never enables it on the ESP32-S31, so the first peripheral clocked from it (a UART at 80 MHz) stops the chip. The fix writes the registers ESP-IDF 6.2's `clk_ll_bbpll_enable()` writes; on a BBPLL already running it changes nothing. |
| L1 data cache arbiter in round-robin mode | `xiaotai_port_cache_arbiter_link` (`sdk/xiaotai_port`) | ESP-IDF 6.1 sets the shared L1 data cache to arbitrary arbitration. On the ESP32-S31 a core spinning on a PSRAM word can starve the other core's misses until a DBUS timeout. See esp-idf issue 19369. |

## Package for the IDEA Center

With the ESP-Mosaico Vibe workspace and its pinned Utils, in the Python environment of `mosaico-tools/requirements-ideas.txt`:

```sh
python mosaico.py project package --project <path>/mosaico-idea-xiaotai --output xiaotai-mosaico-ideas.zip
python mosaico.py project validate xiaotai-mosaico-ideas.zip
```

The Vibe Mode name, description and icon are prebuilt in `assets/device/`, so packaging needs no font. After changing `tools/presentation.json` or the icon, regenerate them with `tools/generate_presentation.py`.
