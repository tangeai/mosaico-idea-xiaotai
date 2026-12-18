#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build the XiaoTai IDEA for ESP-Mosaico in one command.

    python tools/build.py            # build, check, and write build/xiaotai-mosaico.irisfw
    python tools/build.py --check    # only check the inputs (submodules, TiRTC files, ESP-IDF)

The firmware is XiaoTai 3.0's ESP-Mosaico project
(submodule/xiaotai, firmware/esp-idf/esp32s31/mosaico-s31-xiaotai), built with
TiRTC. Its TiRTC files are the ESP-IDF 6.1 / ESP32-S31 files of the public
TiRTC component (submodule/tirtc-esp-component), at the commit XiaoTai's
net/rtc/sources.json names; this script copies them, unchanged, into
build/tirtc/ and has XiaoTai's own tool verify their SHA-256.

The ESP-IDF build lives in build/sdk/; its sdkconfig and dependencies.lock are
written to build/ (the lock starts as a copy of the project's and must stay
equal to it), so the submodule keeps its committed files.

After the build it checks that:
- every line of sdkconfig.defaults is in the effective configuration;
- the project's partition table equals partitions.csv (Mosaico layout 5);
- the image keeps the two ESP32-S31 start-up fixes (see docs/build.md);
- the System Update package writes the partition table and main_app only.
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
SDK = ROOT / "submodule" / "xiaotai"
COMPONENT = ROOT / "submodule" / "tirtc-esp-component"
PROJECT = SDK / "firmware" / "esp-idf" / "esp32s31" / "mosaico-s31-xiaotai"
TIRTC_ID = "esp32s31-idf6.1"
OUTPUT = ROOT / "build"
BUILD = OUTPUT / "sdk"
PACKAGE = "xiaotai-mosaico.irisfw"
# Symbols of the start-up fixes the image must keep (docs/build.md#start-up-fixes).
REQUIRED_SYMBOLS = ("boot_contract_power_bbpll", "xiaotai_port_cache_arbiter_link")


class BuildError(RuntimeError):
    pass


def sha256(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(command, **kwargs):
    print("+ " + " ".join(str(part) for part in command), flush=True)
    subprocess.run([str(part) for part in command], check=True, **kwargs)


def check_submodules():
    for path in (SDK, COMPONENT):
        if not (path / ".git").exists():
            raise BuildError(f"{path.relative_to(ROOT)} is empty: run `git submodule update --init`")
    status = subprocess.run(["git", "-C", str(ROOT), "submodule", "status"], capture_output=True, text=True,
                            check=True).stdout
    for line in status.splitlines():
        if line[:1] in "+-U":
            raise BuildError(f"submodule not at the pinned commit: {line.strip()} "
                             "(run `git submodule update --init`)")


def stage_tirtc():
    """Copy the TiRTC files XiaoTai names from the pinned component and verify them."""
    sources = json.loads((SDK / "net/rtc/sources.json").read_text(encoding="utf-8"))
    entry = next(item for item in sources["components"] if item["id"] == TIRTC_ID)
    pinned = subprocess.run(["git", "-C", str(COMPONENT), "rev-parse", "HEAD"], capture_output=True, text=True,
                            check=True).stdout.strip()
    if pinned != entry["commit"]:
        raise BuildError(f"submodule/tirtc-esp-component is at {pinned}; XiaoTai expects {entry['commit']}")
    target = OUTPUT / "tirtc" / TIRTC_ID
    for name, item in entry["files"].items():
        destination = target / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(COMPONENT / item["path"], destination)
    run([sys.executable, SDK / "tools/tirtc_sources.py", "verify", TIRTC_ID, target])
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


def rows(path):
    return [[cell.strip() for cell in line.split(",")]
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")]


def build(idf, tirtc):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    lock = OUTPUT / "dependencies.lock"
    if not lock.is_file():
        shutil.copyfile(PROJECT / "dependencies.lock", lock)
    idf_py = [sys.executable, idf / "tools/idf.py", "-C", PROJECT, "-B", BUILD,
              f"-DSDKCONFIG={(OUTPUT / 'sdkconfig').as_posix()}",
              f"-DDEPENDENCIES_LOCK={lock.as_posix()}",
              f"-DXIAOTAI_TIRTC_DIR={tirtc.as_posix()}"]
    if not (BUILD / "CMakeCache.txt").is_file():
        run(idf_py + ["--preview", "set-target", "esp32s31"])
    run(idf_py + ["build"])
    if lock.read_bytes().replace(b"\r\n", b"\n") != (PROJECT / "dependencies.lock").read_bytes().replace(b"\r\n", b"\n"):
        raise BuildError("the resolved dependencies differ from the project's dependencies.lock")
    run([sys.executable, SDK / "tools/firmware/irisfw_package.py", BUILD, "--project", PROJECT])


def check_build():
    wanted = read_config(ROOT / "sdkconfig.defaults")
    effective = read_config(OUTPUT / "sdkconfig")
    wrong = {key: (value, effective.get(key)) for key, value in wanted.items()
             if effective.get(key, "n") != value}
    if wrong:
        raise BuildError(f"sdkconfig.defaults not in effect: {wrong}")
    if rows(ROOT / "partitions.csv") != rows(PROJECT / "partitions.csv"):
        raise BuildError("partitions.csv differs from the project's Mosaico layout")

    description = json.loads((BUILD / "project_description.json").read_text(encoding="utf-8"))
    nm = Path(description["c_compiler"]).with_name("riscv32-esp-elf-nm" + (".exe" if os.name == "nt" else ""))
    elf = BUILD / description["app_elf"]
    symbols = subprocess.run([str(nm), str(elf)], capture_output=True, text=True, check=True).stdout
    names = {line.split()[-1] for line in symbols.splitlines() if line.strip()}
    missing = [name for name in REQUIRED_SYMBOLS if name not in names]
    if missing:
        raise BuildError(f"the image lacks the ESP32-S31 start-up fixes: {missing}")

    package = BUILD / "app.irisfw"
    with zipfile.ZipFile(package) as archive:
        manifest = json.loads(archive.read("manifest.json"))
    offsets = sorted(component["target_offset"] for component in manifest["components"])
    if offsets != [0x8000, 0x210000]:
        raise BuildError(f"{package.name} writes {[hex(offset) for offset in offsets]}, not 0x8000 and 0x210000")
    return package, manifest, elf, description


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="check the inputs, do not build")
    args = parser.parse_args(argv)
    try:
        check_submodules()
        tirtc = stage_tirtc()
        idf = check_idf()
        if args.check:
            print(f"ESP-IDF: {idf}")
            return 0
        build(idf, tirtc)
        package, manifest, elf, description = check_build()
        shutil.copyfile(package, OUTPUT / PACKAGE)
        image = BUILD / description["app_bin"]
        shutil.copyfile(image, OUTPUT / "xiaotai-mosaico-main_app.bin")
        record = {"release": manifest["release"], "irisfw": PACKAGE, "irisfw_sha256": sha256(package),
                  "image_bytes": image.stat().st_size, "elf_sha256": sha256(elf),
                  "xiaotai": subprocess.run(["git", "-C", str(SDK), "rev-parse", "HEAD"], capture_output=True,
                                            text=True, check=True).stdout.strip()}
        (OUTPUT / "build.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(record, indent=2))
        return 0
    except (BuildError, subprocess.CalledProcessError, StopIteration) as error:
        print(f"build failed: {error!r}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
