#!/usr/bin/env python3
"""Pack a new RaceDash manifest and optionally generate its update feed."""
import argparse, hashlib, json, re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("manifest", type=Path)
p.add_argument("output", type=Path)
p.add_argument("--feed", type=Path, help="Write matching release.json next to the package")
a = p.parse_args()
data = json.loads(a.manifest.read_text(encoding="utf-8-sig"))
if not isinstance(data, dict) or data.get("Api") not in (1, 2):
    p.error("Expected a RaceDash API 1 or 2 manifest")
def valid(pattern, value):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None
if not valid(r"[A-Za-z0-9_-]{1,64}", data.get("Id")):
    p.error("A valid stable Id is required")
for key in ("Name", "Author"):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > 80 or any(ord(c) < 32 or ord(c) == 127 for c in value):
        p.error(key + " is required (1–80 characters)")
if data.get("UpdateSchema") != 1 or not valid(r"[0-9]{1,5}(?:\.[0-9]{1,5}){1,3}", data.get("Version")):
    p.error("UpdateSchema: 1 and a numeric Version are required")
repo = data.get("Repository")
if not isinstance(repo, str):
    p.error("Public GitHub Repository is required")
repo = re.sub(r"^https://github\.com/", "", repo.strip(), flags=re.I)
if repo.endswith("/"):
    repo = repo[:-1]
if not valid(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100}", repo) or repo.endswith(("/.", "/..")):
    p.error("Repository must be a public GitHub owner/repo or HTTPS GitHub repository URL")
branch = data.get("UpdateBranch") or "main"
if not valid(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,99}", branch) or ".." in branch or branch.endswith(".lock"):
    p.error("Invalid UpdateBranch")
if not valid(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}\.rdplugin", a.output.name) or ".." in a.output.name:
    p.error("Use a simple .rdplugin filename")
if a.feed and (a.feed.name != "release.json" or a.feed.resolve().parent != a.output.resolve().parent):
    p.error("release.json must be next to the package")
if a.output.exists() or (a.feed and a.feed.exists()):
    p.error("Output already exists; choose a new version or remove the old output first")
raw = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if len(raw) > 65536:
    p.error("Manifest exceeds 65,536 bytes")
with ZipFile(a.output, "x", ZIP_DEFLATED) as z:
    z.writestr("manifest.json", raw)
if a.feed:
    feed = dict(Schema=1, Id=data["Id"], Version=data["Version"], Package=a.output.name, Sha256=hashlib.sha256(a.output.read_bytes()).hexdigest())
    a.feed.write_text(json.dumps(feed, indent=2) + "\n", encoding="utf-8")
    print(a.feed)
print(a.output)
