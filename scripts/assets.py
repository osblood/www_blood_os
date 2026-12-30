#!/usr/bin/env python3
"""Packs server/assets and server/posts into server/pack.bin, which the program holds, and writes the list of
what is in it. A file is served at an address with its hash in it, so a browser may keep it for ever."""
import hashlib, pathlib

here = pathlib.Path(__file__).resolve().parent.parent / "server"
rows, pack = [], b""

def tag_of(data): return hashlib.sha256(data).hexdigest()[:12]

def data_of(f):
    """The style sheet names the fonts by the address that they get here."""
    data = f.read_bytes()
    if f.name == "site.css":
        for word, font in ((b'"GEIST"', "geist"), (b'"GEISTMONO"', "geist-mono")):
            data = data.replace(word, f'"{font}.{tag_of((f.parent / (font + ".woff2")).read_bytes())}.woff2"'.encode())
    return data

for folder in ("assets", "posts"):
    for f in sorted((here / folder).iterdir()):
        if f.name.startswith("."): continue
        data = data_of(f)
        tag = tag_of(data)
        url = f"/assets/{f.stem}.{tag}{f.suffix}" if folder == "assets" else ""
        rows.append(f'        File {{ name: "{folder}/{f.name}", url: "{url}", at: {len(pack)}, size: {len(data)} }},')
        pack += data
text = "/// Made by scripts/assets.py. Do not edit.\nnamespace www\n\npub fn files_in() -> Vec<File> {\n    [\n" + "\n".join(rows) + "\n    ]\n}\n"

def write(path, new):
    if not path.exists() or path.read_bytes() != new: path.write_bytes(new)

write(here / "pack.bin", pack)
write(here / "pack_files.blood", text.encode())
# The compiler looks at pack.c, not at what it includes: the hash there makes it look again.
stamp = f"/* pack.bin: {hashlib.sha256(pack).hexdigest()} */\n"
c = (here / "pack.c").read_text().split("\n", 1)[1]
write(here / "pack.c", (stamp + c).encode())
