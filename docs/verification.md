# Verification

Results of release 0.5.5. Build, package and device results are listed separately; a check not listed here was not run for this release.

## Build

| Item | Result |
| --- | --- |
| Sources | `submodule/xiaotai-esp32` at `781dcd4a` (tag `v0.5.5`), `submodule/tirtc-esp-component` at `b17179ae` |
| ESP-IDF | v6.1.0 (`fff9895c`), Windows host, clean clone of this repository |
| `python tools/build.py` | Passed: 0 errors; TiRTC library and headers match the build contract; `sdkconfig.defaults` in effect; partition table equals `partitions.csv`; `launcher_power_bbpll` and `xiaotai_port_cache_arbiter_link` in the image; package writes only `0x8000` and `0x210000` |
| Application image | 9 660 023 bytes, in `main_app` (`0xdf0000`) |
| `xiaotai-mosaico.irisfw` | release `0.5.5`, SHA-256 `1e26d32d00615fb5408fd35038bdf34c22999b37271e50fc06b332cbb2b21f4c` |
| ELF | SHA-256 `3e78d014070d10d7099a78056aaa047d6cbcd5e091f1194a0e6a8e9b14297200` |

## IDEA package

ESP-Mosaico Utils `6dd96954` (the revision ESP-Mosaico Vibe pins):

| Command | Result |
| --- | --- |
| `mosaico.py project package --project . --output xiaotai-mosaico-ideas.zip` | 18 files, version `0.5.5` |
| `mosaico.py project validate xiaotai-mosaico-ideas.zip` | `valid`, SHA-256 `8d054053643d35f178ebcac3f762aac44475f27b3ae2956375c6792d0e75a30a` |

## Device

ESP-Mosaico, core board V1.2, with the board's own bootloader and Vibe Mode. The board was in ROM Download Mode; one esptool session (`--before no-reset`, ROM loader, no stub) wrote the two regions Download IDEA writes and nothing else.

| Check | Result |
| --- | --- |
| Partition table before writing | Entries below `main_app` byte-identical to this build's table; only `main_app` (`0x770000` → `0xdf0000`) and a following data partition differed |
| Writes | `0x8000` (4 KiB partition table sector) and `0x210000` (application); both "Hash of data verified" |
| Regions kept | MD5 of bootloader `0x0`–`0x8000`, `otadata`, `phy_init`, `sysmeta`, `vibe_mode`, `coredump` and `nvs` identical before and after |
| Start after watchdog reset | USB serial `303A:4001` present 2.6 s after the reset |
| `AT+VERSION` | `version=0.5.5 platform=ESP-IDF_v6.1.0 chip=esp32s31`, `elf_sha256` equal to the build |
| `AT+UI` | `ready=1 awake=1 shown=1`, view `setup` (the board had no reachable Wi-Fi) |
| `AT+STATE` after 108 s | `started=1 app=companion`, uptime continuous, no reset |
| `AT+MEM` | internal 185 995 B free (minimum 180 327 B), PSRAM 24.3 MB free, `failures=0` |

8 of 8 flash checks and 5 of 5 start-up checks passed.

Not covered by this run:

- The trial start: `otadata` already marked `main_app` valid, so the bootloader did not start this image on trial, and the 10-second confirmation had nothing to change. Installing through Vibe Mode (Download IDEA or `iris system-update`) exercises that path.
- The physical display and touch were not inspected; `AT+UI` reports the UI layer only.
- Wi-Fi, binding, calls, intercom and AI chat were not run for this build.
