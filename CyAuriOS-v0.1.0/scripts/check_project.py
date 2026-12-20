#!/usr/bin/env python3
from pathlib import Path
import json, sys

root = Path(__file__).resolve().parents[1]
required = ["README.md", "VERSION", "docs/ROADMAP.md", "branding/palette.json"]
missing = [p for p in required if not (root / p).is_file()]
try:
    palette = json.loads((root / "branding/palette.json").read_text())
    assert palette["name"] and palette["colors"]["primary"]
except Exception as exc:
    print(f"Palette check failed: {exc}")
    sys.exit(1)
if missing:
    print("Missing required files:", ", ".join(missing))
    sys.exit(1)
print("CyAuriOS starter structure: OK")
