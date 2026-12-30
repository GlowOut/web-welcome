#!/usr/bin/env python3
"""Rebuild the small icon fonts from the Font Awesome icons the site uses.

Run this after using a new fa- icon in index.html or script.js, otherwise the
new icon shows as an empty box:

    python3 -m venv /tmp/icons && /tmp/icons/bin/pip install fonttools brotli
    /tmp/icons/bin/python tools/build_icons.py

It writes fonts/icons-*.woff2 and the block between the ICONS markers in
styles.css. Font Awesome Free 6.5.2: icons CC BY 4.0, fonts SIL OFL 1.1.
"""
import io
import re
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
CDN = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/"
# class prefix -> (source file, output name, CSS family, weight)
STYLES = {
    "fas": ("fa-solid-900", "icons-solid", "GlowOut Icons Solid", 900),
    "fab": ("fa-brands-400", "icons-brands", "GlowOut Icons Brands", 400),
}


def fetch(path):
    request = urllib.request.Request(CDN + path, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(request, timeout=30).read()


source = (ROOT / "index.html").read_text("utf-8") + (ROOT / "script.js").read_text("utf-8")
used = sorted(set(re.findall(r"\bfa-[a-z0-9-]+", source)))

codes = {}
for selectors, code in re.findall(r"([^{}]+)\{\s*content:\s*\"\\([0-9a-f]+)\"", fetch("css/all.css").decode()):
    for name in re.findall(r"\.(fa-[a-z0-9-]+)::?before", selectors):
        codes[name] = int(code, 16)

missing = [name for name in used if name not in codes]
if missing:
    raise SystemExit(f"Not Font Awesome Free 6.5.2 icons: {', '.join(missing)}")

faces, found = [], set()
for prefix, (file, output, family, weight) in STYLES.items():
    font = TTFont(io.BytesIO(fetch(f"webfonts/{file}.woff2")))
    icons = [name for name in used if codes[name] in font.getBestCmap()]
    found.update(icons)
    options = subset.Options()
    options.flavor = "woff2"
    options.name_IDs = ["*"]
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=[codes[name] for name in icons])
    subsetter.subset(font)
    # The OFL reserves the original name for unmodified copies.
    for record in font["name"].names:
        if record.nameID in (1, 3, 4, 6, 16):
            record.string = family.replace(" ", "") if record.nameID == 6 else family
    font.flavor = "woff2"
    font.save(ROOT / "fonts" / f"{output}.woff2")
    faces.append(
        f'@font-face {{\n  font-family: "{family}";\n  font-weight: {weight};\n'
        f'  font-display: block;\n  src: url("fonts/{output}.woff2") format("woff2");\n}}\n\n'
        f'.{prefix} {{\n  font-family: "{family}";\n  font-weight: {weight};\n}}\n'
    )

base = """.fas,
.fab {
  -moz-osx-font-smoothing: grayscale;
  -webkit-font-smoothing: antialiased;
  display: inline-block;
  font-style: normal;
  font-variant: normal;
  line-height: 1;
  text-rendering: auto;
}
"""
rules = "\n".join(f'.{name}::before {{ content: "\\{codes[name]:x}"; }}' for name in used)
start, end = "/* ICONS:START (tools/build_icons.py) */", "/* ICONS:END */"
css = (ROOT / "styles.css").read_text("utf-8")
head, rest = css.split(start)
tail = rest.split(end)[1]
block = "\n".join([start, base, "\n".join(faces), rules, end])
(ROOT / "styles.css").write_text(head + block + tail, "utf-8")
print(f"{len(used)} icons: {', '.join(used)}")
