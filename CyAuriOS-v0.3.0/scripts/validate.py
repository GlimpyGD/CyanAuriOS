#!/usr/bin/env python3

import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors = []

required = [
    "README.md",
    "VERSION",
    "platform/README.md",
    "platform/manifest/README.md",
    "platform/patches/README.md",
    "configs/platform.json",
    "docs/BUILD_ENVIRONMENT.md",
    "docs/ROADMAP.md",
]

for item in required:
    if not (root / item).is_file():
        errors.append(f"Missing file: {item}")

version = (root / "VERSION").read_text().strip() if (root / "VERSION").exists() else ""

if version != "0.3.0":
    errors.append(f"Unexpected version: {version}")

config_path = root / "configs/platform.json"

if config_path.exists():
    try:
        config = json.loads(config_path.read_text())
        if config.get("version") != version:
            errors.append("Configuration version mismatch.")
        if config.get("platform", {}).get("api_level") != 33:
            errors.append("Expected Android 13 API level 33.")
    except (ValueError, OSError) as exc:
        errors.append(f"Invalid platform configuration: {exc}")

if errors:
    print("CyAuriOS validation FAILED")
    for error in errors:
        print("[ERROR]", error)
    sys.exit(1)

print("CyAuriOS v0.3.0 validation PASSED")
print("Android 13 platform metadata: valid")
print("Project structure: valid")
