# Build and install

The firmware is the ESP-Mosaico project of [XiaoTai 3.0](https://github.com/tangeai/xiaotai), `firmware/esp-idf/esp32s31/mosaico-s31-xiaotai` (board `espressif/esp-mosaico-v3`, product `mosaico-s31-basic`, version `3.0.0-dev`), built with TiRTC. This repository pins XiaoTai and the TiRTC library, checks what an ESP-Mosaico IDEA needs, and packages the result for Vibe Mode and the IDEA Center.

## Requirements

| Item | Version |
| --- | --- |
| ESP-IDF | `v6.1.0` (commit `fff9895c82d744c7237be8847347bdd1b07c6643`), a checkout of the official tag; only 6.1 knows the `esp32s31` preview target |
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
2. Copies the ESP32-S31 / ESP-IDF 6.1 TiRTC files from `submodule/tirtc-esp-component` to `build/tirtc/`, unchanged, after checking that the component is at the commit XiaoTai's `net/rtc/sources.json` names (`esp32s31-idf6.1`), and has XiaoTai's `tools/tirtc_sources.py verify` check their SHA-256.
3. Builds the XiaoTai project with `idf.py --preview set-target esp32s31` and `idf.py build`, passing `-DXIAOTAI_TIRTC_DIR` so the project adds `sdkconfig.tirtc` (1000 Hz tick, picolibc). The build directory is `build/sdk/`; `sdkconfig` and `dependencies.lock` go to `build/`, and the lock must stay equal to the project's.
4. Exports the System Update package with XiaoTai's `tools/firmware/irisfw_package.py`.
5. Checks that every line of `sdkconfig.defaults` is in effect, that the partition table equals `partitions.csv`, that the image keeps the two [start-up fixes](#start-up-fixes), and that the package writes only the partition table (`0x8000`) and `main_app` (`0x210000`).

| Output in `build/` | Use |
| --- | --- |
| `xiaotai-mosaico.irisfw` | System Update package (`esp-iris-system-update/0.2`): partition table and `main_app` image; no bootloader |
| `xiaotai-mosaico-main_app.bin` | The application image alone, for `main_app` at `0x210000` |
| `build.json` | Release, package and ELF hashes |

The full ESP-IDF build directory is `build/sdk/`.

## Install a system update

| Way | Writes | When |
| --- | --- | --- |
| Vibe workspace: `python mosaico.py iris system-update --bundle <path>/build/xiaotai-mosaico.irisfw` | Partition table and `main_app` | A local build, board in Vibe Mode over USB |
| `esptool.py --chip esp32s31 --before no-reset --after watchdog-reset --no-stub write-flash 0x210000 build/xiaotai-mosaico-main_app.bin` | `main_app` only | Development, board in ROM Download Mode, when the board's partition table is already layout 5 (`main_app` `0xdf0000`); keeps `nvs` |

XiaoTai's `tools/firmware/app_only_flash.py build/sdk --project <project>` checks the build and prints the `main_app`-only command. Never use `idf.py flash`, and never write the build's bootloader, `ota_data_initial.bin` or `flash_args` as a whole to ESP-Mosaico: the first 2 MiB hold the board's own bootloader, Vibe Mode and its settings. Mosaico layout 5 keeps them at `0x0`–`0x200000` and gives the IDEA `main_app` (`ota_0`) at `0x210000`.

## Check the start-up

When the board's bootloader starts an IDEA that is still pending confirmation, XiaoTai confirms it after it has run for 10 seconds (the start-up contract in `main/boot_contract.c`, which prints `boot contract: ...`); a start that never gets there goes back to Vibe Mode at the next reset. A good start shows:

- the display lights with the XiaoTai status screen;
- UART0 (GPIO58/59 on the right module header, 115200 baud, through a USB-to-serial adapter) prints the start-up log and `field console`; the read-only commands `AT`, `AT+HELP`, `AT+VERSION`, `AT+STATUS`, `AT+MEM` and `AT+HAL` answer there (see [the ESP-IDF application](https://github.com/tangeai/xiaotai/blob/main/firmware/esp-idf/common/xiaotai_esp_app/README.md));
- after a reset the board starts XiaoTai again.

The 3.0 basic build has **no USB console**: once it runs, the board's USB device disappears from the computer, and the console and the button-free download restart that the earlier firmware offered over USB are gone. To write the board again, hold **BOOT** while powering on (ROM Download Mode), or hold **AI** while powering on to return to Vibe Mode and install from there.

## Start-up fixes

Both live in the pinned XiaoTai; `tools/build.py` stops when the image lacks either.

| Fix | Symbol | Why |
| --- | --- | --- |
| Power the BBPLL up at start | `boot_contract_power_bbpll` (`main/boot_contract.c` of the project) | The ESP-Mosaico bootloader is built with a newer ESP-IDF that leaves the BBPLL off for the application to enable. ESP-IDF 6.1 never enables it on the ESP32-S31, so the first peripheral clocked from it (a UART at 80 MHz) stops the chip. The fix writes the registers ESP-IDF 6.2's `clk_ll_bbpll_enable()` writes; on a BBPLL already running it changes nothing. |
| L1 data cache arbiter in round-robin mode | `xiaotai_port_cache_arbiter_link` (`port/esp-idf/cache_arbiter.c`) | ESP-IDF 6.1 sets the shared L1 data cache to arbitrary arbitration. On the ESP32-S31 a core spinning on a PSRAM word can starve the other core's misses until a DBUS timeout. See esp-idf issue 19369. |

## Package for the IDEA Center

With the ESP-Mosaico Vibe workspace and its pinned Utils, in the Python environment of `mosaico-tools/requirements-ideas.txt`:

```sh
python mosaico.py project package --project <path>/mosaico-idea-xiaotai --output xiaotai-mosaico-ideas.zip
python mosaico.py project validate xiaotai-mosaico-ideas.zip
```

The Vibe Mode name, description and icon are prebuilt in `assets/device/`, so packaging needs no font. After changing `tools/presentation.json` or the icon, regenerate them with `tools/generate_presentation.py`.
