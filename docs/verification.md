# Verification

Results of 3.0.0-dev. Build, package and device results are listed separately; a check not listed here was not run for this build.

## Open

- **No run results from the board yet.** The 3.0 basic build has no USB console (see [Check the start-up](build.md#check-the-start-up)): after the reset the board's USB device left the computer and did not come back within 120 s, as XiaoTai's own board notes expect. The start-up log, `AT+VERSION`, `AT+HAL`, `AT+MEM`, `AT+STATUS`, `AT+UI SHOT`, the BBPLL fix at run time, the screen, touch, audio, Wi-Fi and a stable run all need UART0 (GPIO58/59) on a USB-to-serial adapter, or a USB console in the basic build; none was available for this run.
- The board did not appear on the host's local network after the reset (no ARP entry for it after a sweep of the host's subnet). This shows neither that it runs nor that it does not: it may not have a saved network it can join from there.
- To write the board again: hold BOOT while powering on. The button-free download restart over USB went away with the USB console.
- The IDEA Center covers in `website/images/` still show the 0.5.5 screens and WeChat calls, which 3.0 does not have. Redo them before publishing 3.0.

## Build

| Item | Result |
| --- | --- |
| Sources | `submodule/xiaotai` at `7e5479d7` (XiaoTai 3.0, project `firmware/esp-idf/esp32s31/mosaico-s31-xiaotai`), `submodule/tirtc-esp-component` at `b17179ae` (the commit XiaoTai's `net/rtc/sources.json` names for `esp32s31-idf6.1`) |
| ESP-IDF | v6.1.0 (`fff9895c`), Windows host, clean clone of this repository |
| TiRTC | `tools/tirtc_sources.py verify esp32s31-idf6.1`: matches the official SHA-256 |
| `python tools/build.py` | Passed: `sdkconfig.defaults` in effect; partition table equals `partitions.csv`; `boot_contract_power_bbpll` and `xiaotai_port_cache_arbiter_link` in the image; package writes only `0x8000` and `0x210000`; `dependencies.lock` unchanged |
| Warnings | 0 compiler warnings. ESP-IDF v6.1.0's own CMake component check prints 5 warnings about `esp_wifi` and `wpa_supplicant` sharing private include directories, and the partition check notes the image does not fit `vibe_mode` (`0x1c0000`), the board's own partition, which this IDEA never writes |
| Application image | 2 221 952 bytes, in `main_app` (`0xdf0000`) |
| `xiaotai-mosaico.irisfw` | release `3.0.0-dev`, SHA-256 `87457e37aa767b305b7191cf89d13c77ad13e7c59c6562ee4057dc22ca4394c3` |
| ELF | SHA-256 `666af243e07d214e85c3983c6db813199969adabe8674b32e028e3ee29e37c59` |
| Private data | Scan of the repository, the IDEA package and the image for local paths, serial ports, device identifiers, private addresses and credentials: 0 hits |

## IDEA package

ESP-Mosaico Utils `6dd96954` (the revision ESP-Mosaico Vibe pins):

| Command | Result |
| --- | --- |
| `mosaico.py project package --project . --output xiaotai-mosaico-ideas.zip` | 18 files, version `3.0.0-dev` |
| `mosaico.py project validate xiaotai-mosaico-ideas.zip` | `valid`, SHA-256 `bab9861b0c66ab1a173b57910428c503835ea42d6d4558a2c49fa5ed4072adee` |

Not uploaded to the IDEA Center.

## Device

ESP-Mosaico with the board's own bootloader and Vibe Mode, partition table already Mosaico layout 5, running the earlier XiaoTai 0.5.5. Its USB serial port restarted the board into ROM Download Mode; one esptool session (`--before no-reset`, ROM loader, no stub) wrote `main_app` and nothing else.

| Check | Result |
| --- | --- |
| Partition table before writing | Layout 5 (`main_app` `0xdf0000`), the same bytes as after the 0.5.5 installation |
| Write | `0x210000` only, 2 221 952 bytes in 60.7 s, "Hash of data verified"; MD5 of `main_app` over the image length equals the image |
| Regions kept | MD5 of bootloader `0x0`–`0x8000`, partition table, `otadata`, `phy_init`, `sysmeta`, `vibe_mode`, `coredump` and `nvs` identical before and after |
| Reset | Watchdog reset sent |
| Start | Not observed: no USB device for 120 s (expected without a USB console); UART0 not connected |

9 of 9 flash checks passed; 0 of the start-up checks could be run.

`otadata` already marked `main_app` valid, so the bootloader starts this image without a trial and the 10-second confirmation has nothing to change. Installing through Vibe Mode (`iris system-update`) exercises the trial path.
