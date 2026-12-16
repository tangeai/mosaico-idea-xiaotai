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

Pending for this build.
