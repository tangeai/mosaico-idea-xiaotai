# Contributing

Open a GitHub pull request for one focused change, and say what changed, why, and how you verified it. Use English commit messages.

- **Firmware behavior** (calls, intercom, AI chat, the screen, the board package) lives in [tangeai/xiaotai-esp32](https://github.com/tangeai/xiaotai-esp32). Change it there, then move `submodule/xiaotai-esp32` here to the new commit.
- **TiRTC library**: [tangeai/tirtc-esp-component](https://github.com/tangeai/tirtc-esp-component), then move `submodule/tirtc-esp-component`.
- **This repository**: the build entry, the IDEA package input (`mosaico-ideas.json`, `website/`, `assets/`), `partitions.csv` and `sdkconfig.defaults`. Keep `README.md` and `README_CN.md` aligned section by section.

## Evidence to include

| Change | Include |
| --- | --- |
| Documentation or website text | The rendered page checked, links followed |
| Submodule update or build entry | `python tools/build.py` output: release, `.irisfw` SHA-256, the checks passed |
| IDEA package input | `mosaico.py project package` and `project validate` results |
| Anything that runs on the board | The [start-up checks](docs/build.md#check-the-start-up) on ESP-Mosaico, with the core board version; build and device results reported separately |

Keep credentials, device identifiers, serial port names and logs that contain them out of the change.
