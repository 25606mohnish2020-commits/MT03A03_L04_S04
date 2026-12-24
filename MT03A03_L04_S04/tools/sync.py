#!/usr/bin/env python3
"""Run after changing card.json or any file in assets/ (for example, after dropping in recorded voices):
     python3 tools/sync.py
   It puts card.json back into index.html and MT03A03_L04_S04.html, refreshes the file table in app.js
   (a file missing from that table is never loaded), and gives app.js / style.css a new ?v= so browsers fetch them again."""
import json, os, re, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda f: open(os.path.join(R, f), encoding="utf-8").read()
def wr(f, s): open(os.path.join(R, f), "w", encoding="utf-8").write(s)
card = json.loads(rd("card.json"))
gone = [f for f in card["assets"]["audio"].values() if not os.path.exists(os.path.join(R, f))]
if gone: raise SystemExit("Missing audio files, nothing changed:\n  " + "\n  ".join(gone))
data = json.dumps(card, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
ver = "l4s04-" + time.strftime("%Y%m%d%H%M")
for f in ("index.html", "MT03A03_L04_S04.html"):
    h, n = re.subn(r'(<script type="application/json" id="cardData">).*?(</script>)', lambda m: m.group(1) + data + m.group(2), rd(f), flags=re.S)
    assert n == 1, f + ": card block not found"
    wr(f, re.sub(r"\?v=l4s04-\w+", "?v=" + ver, h))
sizes = {}
for d, _, fs in os.walk(os.path.join(R, "assets")):
    for x in fs:
        if not x.startswith("."): p = os.path.join(d, x); sizes[os.path.relpath(p, R).replace(os.sep, "/")] = os.path.getsize(p)
a, n = re.subn(r"const ASSET_SIZES = \{.*?\};(?=\s*/\* @asset-sizes:end)", lambda m: "const ASSET_SIZES = " + json.dumps(dict(sorted(sizes.items())), indent=1, ensure_ascii=False) + ";", rd("app.js"), flags=re.S)
assert n == 1, "app.js: file table not found"
wr("app.js", a)
print(len(card["slides"]), "slides,", len(card["assets"]["audio"]), "audio ids,", len(sizes), "files, version", ver)
