#!/usr/bin/env python3
"""Pack one authored JSON manifest. RaceDeck performs authoritative API validation."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("manifest", type=Path)
p.add_argument("output", type=Path)
a = p.parse_args()
data = json.loads(a.manifest.read_text(encoding="utf-8-sig"))
if not isinstance(data, dict) or data.get("Api") not in (1, 2):
    p.error("Expected a RaceDeck API 1 or 2 manifest")
if a.output.suffix.lower() != ".rdplugin":
    p.error("Output must have the .rdplugin extension")
raw = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if len(raw) > 65536:
    p.error("Manifest exceeds 65,536 bytes")
with ZipFile(a.output, "x", ZIP_DEFLATED) as z:
    z.writestr("manifest.json", raw)
print(a.output)
