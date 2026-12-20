#!/usr/bin/env python3
"""CyAuriOS project validation tool."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DIRS = [
    "core",
    "framework/config",
    "framework/overlays",
    "framework/resources",
    "system/config",
    "system/permissions",
    "system/properties",
    "device/template",
    "vendor/template",
    "apps",
    "build",
    "scripts",
    "docs",
    "branding",
]

REQUIRED_FILES = [
    "README.md",
    "VERSION",
    "CHANGELOG.md",
    "system/config/system_config.json",
    "framework/config/framework.json",
    "system/properties/cyaurios.properties",
]

errors = []
warnings = []


def check_directories():
    for item in REQUIRED_DIRS:
        if not (ROOT / item).is_dir():
            errors.append(f"Missing directory: {item}")


def check_files():
    for item in REQUIRED_FILES:
        if not (ROOT / item).is_file():
            errors.append(f"Missing file: {item}")


def check_json(path):
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {error}")
        return None


def validate_configuration():
    config = check_json(ROOT / "system/config/system_config.json")
    framework = check_json(ROOT / "framework/config/framework.json")

    if config is not None:
        if config.get("name") != "CyanAuriOS":
            errors.append("Incorrect operating system name.")

        if config.get("version") != "0.2.0":
            errors.append("System version does not match 0.2.0.")

        interface = config.get("interface", {})
        for color in ("primary_color", "secondary_color", "background"):
            value = interface.get(color, "")
            if not isinstance(value, str) or not value.startswith("#"):
                errors.append(f"Invalid interface color: {color}")

        development = config.get("development", {})
        if development.get("experimental") is not True:
            warnings.append("Development mode is not marked experimental.")

    if framework is not None:
        if framework.get("version") != "0.2.0":
            errors.append("Framework version mismatch.")


def validate_version():
    version_file = ROOT / "VERSION"
    if version_file.exists():
        version = version_file.read_text(encoding="utf-8").strip()
        if version != "0.2.0":
            errors.append(f"Unexpected version: {version}")


def main():
    print("=" * 42)
    print("       CyanAuriOS Project Validator")
    print("              Version 0.2.0")
    print("=" * 42)

    check_directories()
    check_files()
    validate_configuration()
    validate_version()

    for warning in warnings:
        print(f"[WARNING] {warning}")

    for error in errors:
        print(f"[ERROR] {error}")

    if errors:
        print(f"\nFAILED: {len(errors)} error(s).")
        return 1

    print("\n[SUCCESS] Project structure is valid.")
    print("[SUCCESS] Configuration files are valid.")
    print("[SUCCESS] Version checks passed.")
    print("\nCyAuriOS development foundation: READY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
