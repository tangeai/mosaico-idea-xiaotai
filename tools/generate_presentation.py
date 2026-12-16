#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regenerate the prebuilt Vibe Mode presentation in assets/device/.

Vibe Mode shows an IDEA by its name, description and icon, drawn from a
display.json and font bitmaps. This repository keeps those files prebuilt, so
packaging the IDEA needs no font or text-shaping library. After changing
tools/presentation.json or the icon, regenerate them with the official
generator of ESP-Mosaico Utils:

    python tools/generate_presentation.py --utils <esp-mosaico-utils> --font <font file>

Run it with the Python environment of mosaico-tools/requirements-ideas.txt
(FreeType and libraqm). The shipped files were drawn with Noto Sans CJK
Regular (SIL Open Font License 1.1), see NOTICE.md.
"""
import argparse
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "tools" / "presentation.json"
OUTPUT = ROOT / "assets" / "device"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--utils", type=Path, required=True, help="ESP-Mosaico Utils checkout")
    parser.add_argument("--font", type=Path, required=True, help="font with the Chinese and Latin glyphs")
    args = parser.parse_args(argv)
    sys.path.insert(0, str(args.utils.resolve()))
    from shared.ideas import generate_resources

    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    for locale, text in config.items():
        resources = generate_resources(name=text["name"], description=text["description"], locale=locale,
                                       font=args.font.resolve(), icon=ROOT / text["icon"])
        target = OUTPUT / locale
        shutil.rmtree(target, ignore_errors=True)
        target.mkdir(parents=True)
        for name, data in sorted(resources.items()):
            (target / name).write_bytes(data)
        print(f"{locale}: {', '.join(sorted(resources))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
