#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build the XiaoTai IDEA for ESP-Mosaico in one command.

    python tools/build.py            # build, check, and write build/xiaotai-mosaico.irisfw
    python tools/build.py --check    # only check the inputs (submodules, TiRTC library, ESP-IDF)

The firmware comes from the pinned XiaoTai SDK (submodule/xiaotai-esp32,
product xiaotai-mosaico on board espressif/esp-mosaico). Its TiRTC library is
the ESP-IDF 6.1 / ESP32-S31 library shipped in the public TiRTC component
(submodule/tirtc-esp-component); this script copies it, unchanged, to where
the SDK build looks for it and checks it against the SDK's build contract.

After the build it checks that:
- every line of sdkconfig.defaults is in the effective configuration;
- the build's partition table equals partitions.csv (Mosaico layout 5);
- the image keeps the two ESP32-S31 start-up fixes (see docs/build.md);
- the System Update package names main_app and carries no bootloader.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SDK = ROOT / "submodule" / "xiaotai-esp32"
TIRTC = ROOT / "submodule" / "tirtc-esp-component" / "tirtc"
PRODUCT = "xiaotai-mosaico"
BOARD = "espressif/esp-mosaico"
LINE = "6.1"
TARGET = "esp32s31"
OUTPUT = ROOT / "build"
# Symbols of the start-up fixes the image must keep (docs/build.md#start-up-fixes).
REQUIRED_SYMBOLS = ("launcher_power_bbpll", "xiaotai_port_cache_arbiter_link")


class BuildError(RuntimeError):
    pass


def sha256(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_submodules():
    for path in (SDK, TIRTC.parent):
        if not (path / ".git").exists():
            raise BuildError(f"{path.relative_to(ROOT)} is empty: run `git submodule update --init`")
    status = subprocess.run(["git", "-C", str(ROOT), "submodule", "status"], capture_output=True, text=True,
                            check=True).stdout
    for line in status.splitlines():
        if line[:1] in "+-U":
            raise BuildError(f"submodule not at the pinned commit: {line.strip()} "
                             "(run `git submodule update --init`)")


def stage_tirtc():
    """Copy the public TiRTC library into the SDK's package folder and check it."""
    catalogue = json.loads((SDK / "components/tirtc_sdk/packages.json").read_text(encoding="utf-8"))
    entry = catalogue["lines"][LINE]["packages"][f"generic-{TARGET}"]
    contract = json.loads((SDK / "components/tirtc_sdk" / entry["contract"]).read_text(encoding="utf-8"))
    public = json.loads((TIRTC / f"contracts/{LINE}/{TARGET}.json").read_text(encoding="utf-8"))
    if public != contract:
        raise BuildError("the TiRTC component and the XiaoTai SDK disagree on the ESP32-S31 build contract")
    source = TIRTC / "lib" / LINE / TARGET
    library = source / "libTiRTC.a"
    if sha256(library) != contract["sha256"]:
        raise BuildError(f"{library.relative_to(ROOT)} differs from the build contract")
    target = SDK / "components/tirtc_sdk/packages" / entry["path"].rsplit("/", 1)[-1]
    files = {Path("lib/libTiRTC.a"): library}
    for name in ("build-contract.env", "build-info.env"):
        files[Path("manifest") / name] = source / name
    for header in sorted((TIRTC / "include/tirtc").glob("*.h")):
        files[Path("include/tirtc") / header.name] = header
    for relative, origin in files.items():
        destination = target / relative
        if destination.is_file() and sha256(destination) == sha256(origin):
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origin, destination)
    for name, digest in contract.get("headers", {}).items():
        header = target / "include/tirtc" / name
        if not header.is_file() or sha256(header) != digest:
            raise BuildError(f"TiRTC header {name} differs from the build contract")
    return target


def check_idf():
    idf = os.environ.get("IDF_PATH")
    if not idf or not (Path(idf) / "tools/idf.py").is_file():
        raise BuildError("activate ESP-IDF 6.1.0 first (IDF_PATH is not set)")
    return Path(idf)


def read_config(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("CONFIG_") and "=" in line:
            key, value = line.split("=", 1)
            values[key] = value
        elif line.startswith("# CONFIG_") and line.endswith(" is not set"):
            values[line[2:-len(" is not set")]] = "n"
    return values


def check_build(out):
    wanted = read_config(ROOT / "sdkconfig.defaults")
    effective = read_config(out / "sdkconfig")
    wrong = {key: (value, effective.get(key)) for key, value in wanted.items()
             if effective.get(key, "n") != value}
    if wrong:
        raise BuildError(f"sdkconfig.defaults not in effect: {wrong}")

    def rows(path):
        return [[cell.strip() for cell in line.split(",")]
                for line in path.read_text(encoding="utf-8").splitlines()
                if line.strip() and not line.lstrip().startswith("#")]
    if rows(ROOT / "partitions.csv") != rows(SDK / "boards" / BOARD / "partitions.csv"):
        raise BuildError("partitions.csv differs from the board package's Mosaico layout")

    description = json.loads((out / "project_description.json").read_text(encoding="utf-8"))
    nm = Path(description["c_compiler"]).with_name("riscv32-esp-elf-nm" + (".exe" if os.name == "nt" else ""))
    elf = out / description["app_elf"]
    symbols = subprocess.run([str(nm), str(elf)], capture_output=True, text=True, check=True).stdout
    names = {line.split()[-1] for line in symbols.splitlines() if line.strip()}
    missing = [name for name in REQUIRED_SYMBOLS if name not in names]
    if missing:
        raise BuildError(f"the image lacks the ESP32-S31 start-up fixes: {missing}")

    package = out / f"{PRODUCT}.irisfw"
    with zipfile.ZipFile(package) as archive:
        manifest = json.loads(archive.read("manifest.json"))
    offsets = sorted(component["target_offset"] for component in manifest["components"])
    if offsets[0] != 0x8000 or any(offset < 0x210000 for offset in offsets[1:]):
        raise BuildError(f"{package.name} writes below main_app: {[hex(offset) for offset in offsets]}")
    return package, manifest, elf


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="check the inputs, do not build")
    args = parser.parse_args(argv)
    try:
        check_submodules()
        package_dir = stage_tirtc()
        print(f"TiRTC library ready: {package_dir.relative_to(ROOT).as_posix()}")
        idf = check_idf()
        if args.check:
            print(f"ESP-IDF: {idf}")
            return 0
        subprocess.run([sys.executable, str(SDK / "scripts/build.py"), BOARD, "--idf", LINE], cwd=SDK, check=True)
        out = SDK / "build" / PRODUCT / f"sdk-firmware-idf{LINE}"
        package, manifest, elf = check_build(out)
        OUTPUT.mkdir(exist_ok=True)
        shutil.copyfile(package, OUTPUT / package.name)
        shutil.copyfile(out / f"{PRODUCT.replace('-', '_')}.bin", OUTPUT / f"{PRODUCT}-main_app.bin")
        record = {"release": manifest["release"], "irisfw": package.name, "irisfw_sha256": sha256(package),
                  "elf_sha256": sha256(elf), "sdk_build": out.relative_to(ROOT).as_posix()}
        (OUTPUT / "build.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(record, indent=2))
        return 0
    except (BuildError, subprocess.CalledProcessError) as error:
        print(f"build failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
