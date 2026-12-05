#!/usr/bin/env python3
"""Recreate the exact three JPEGs from the verified Wednesday PDF. No EPUB build."""
import hashlib
import json
from pathlib import Path

stage = Path(__file__).resolve().parent
book = stage.parents[1]
spec = json.loads((stage / "assets.json").read_text(encoding="utf-8"))
assert spec["book_slug"] == book.name == "wednesday-tehlor-kay-mejia"
pdf = spec["pdf"]
raw = (book / pdf["path"]).read_bytes()
def digest(data):
    return hashlib.sha256(data).hexdigest()
def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
if (len(raw), digest(raw), git_blob(raw)) != (pdf["size_bytes"], pdf["sha256"], pdf["git_blob"]):
    raise SystemExit("PDF identity mismatch; no assets written")
payloads = {}
for asset in spec["assets"]:
    name = asset["name"]
    if name not in {"cover.jpg", "title-page.jpg", "scene-divider.jpg"} or name in payloads:
        raise SystemExit("Unexpected or duplicate asset name")
    data = raw[asset["offset"]:asset["offset"] + asset["size_bytes"]]
    if (len(data), digest(data), git_blob(data)) != (asset["size_bytes"], asset["sha256"], asset["git_blob"]):
        raise SystemExit("Asset identity mismatch: " + name)
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise SystemExit("Invalid JPEG boundaries: " + name)
    payloads[name] = data
if set(payloads) != {"cover.jpg", "title-page.jpg", "scene-divider.jpg"}:
    raise SystemExit("Incomplete asset set")
images = stage / "images"
if images.is_symlink():
    raise SystemExit("Refusing symlink staging directory")
for name, data in payloads.items():
    target = images / name
    if target.is_symlink() or (target.exists() and target.read_bytes() != data):
        raise SystemExit("Refusing to overwrite different bytes: " + str(target))
images.mkdir(exist_ok=True)
for name, data in payloads.items():
    target = images / name
    if not target.exists():
        with target.open("xb") as stream:
            stream.write(data)
    if target.read_bytes() != data:
        raise SystemExit("Readback mismatch: " + name)
    print(name, len(data), digest(data), git_blob(data))
print("3/3 exact source JPEGs prepared. No EPUB or lifecycle state changed.")
