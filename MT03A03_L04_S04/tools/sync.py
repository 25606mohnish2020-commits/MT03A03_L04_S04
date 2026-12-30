#!/usr/bin/env python3
"""Run after changing card.json, app.js, style.css, index.html or any file in assets/ (for example, after dropping in recorded voices):
     python3 tools/sync.py
   The page does not load app.js and style.css themselves but app.min.js and style.min.css, which this makes from them: a change shows only after it has run.
   It
   - puts card.json into index.html and MT03A03_L04_S04.html,
   - refreshes the file table in app.js (a file missing from it is never loaded) and each file's fingerprint. A browser keeps a file for as long as its fingerprint stays
     the same (vercel.json), so a replaced picture or voice line reaches everybody at once, and an unchanged one is never downloaded twice,
   - gives style.min.css and the pages the files' addresses with their fingerprints (name.webp?v=1a2b3c4d),
   - makes app.min.js and style.min.css: the same code without its comments and indents.
     python3 tools/sync.py --m4a
   makes the .m4a beside each .ogg first (Mac only: afconvert). Safari before 18.4 (older iPads) plays no .ogg. Run it so after replacing or adding an .ogg sound."""
import hashlib, json, os, re, subprocess, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ("index.html", "MT03A03_L04_S04.html")
rd = lambda f: open(os.path.join(R, f), encoding="utf-8").read()
def wr(f, s):
    p = os.path.join(R, f)
    if not os.path.exists(p) or rd(f) != s: open(p, "w", encoding="utf-8").write(s)

# ---------- the same code, smaller: comments and indents out, every line break kept (so that nothing can change its meaning) ----------
WORD = re.compile(r"[\w$\u0080-\uffff]")
BEFORE_RE = {"return", "typeof", "case", "in", "of", "delete", "void", "throw", "new", "else", "do", "instanceof", "yield", "await"}   # after these a "/" begins a regular expression
def strip_js(s):
    out, i, n, last, word, stack = [], 0, len(s), "", "", []      # last: the last character of code; word: the word it ends, if any; stack: the brackets of `...${ }...`
    def put(t):
        nonlocal last, word
        out.append(t)
        for c in t:
            if c.isspace(): continue
            word = (word + c if last and WORD.match(last) and out_joined[0] else c) if WORD.match(c) else ""
            last = c
    out_joined = [False]                                            # whether the character before stood right beside this one
    def template(j):                                                # from after a ` or a }: to the next ${ or the closing `
        while s[j] != "`":
            if s[j] == "\\": j += 2
            elif s.startswith("${", j): return j + 2, True
            else: j += 1
        return j + 1, False
    while i < n:
        c = s[i]
        if c == "/" and s.startswith("//", i):
            j = s.find("\n", i); i = n if j < 0 else j; out_joined[0] = False; continue
        if c == "/" and s.startswith("/*", i):
            j = s.index("*/", i) + 2; out.append("\n" if "\n" in s[i:j] else " "); i = j; out_joined[0] = False; continue
        if c in "\"'":
            j = i + 1
            while s[j] != c: j += 2 if s[j] == "\\" else 1
            out.append(s[i:j + 1]); last, word = c, ""; i = j + 1; out_joined[0] = False; continue
        if c == "`":
            j, more = template(i + 1); out.append(s[i:j]); last, word = ("{", "") if more else ("`", ""); i = j
            if more: stack.append(0)
            out_joined[0] = False; continue
        if stack and c == "{": stack[-1] += 1
        if stack and c == "}":
            if stack[-1] == 0:
                j, more = template(i + 1); out.append(s[i:j]); last, word = ("{", "") if more else ("`", ""); i = j
                if not more: stack.pop()
                out_joined[0] = False; continue
            stack[-1] -= 1
        if c == "/" and (last == "" or last in "(,=:[!&|?{};+-*%~^<>" or word in BEFORE_RE):
            j, cls = i + 1, False
            while cls or s[j] != "/":
                if s[j] == "\\": j += 1
                elif s[j] == "[": cls = True
                elif s[j] == "]": cls = False
                elif s[j] == "\n": raise SystemExit("app.js: a regular expression that does not end: " + s[i:i + 60])
                j += 1
            out.append(s[i:j + 1]); last, word = "/", ""; i = j + 1; out_joined[0] = False; continue
        if WORD.match(c):
            j = i + 1
            while j < n and WORD.match(s[j]): j += 1
            out.append(s[i:j]); last, word = s[j - 1], s[i:j]; i = j; continue
        out.append(c)
        if not c.isspace(): last, word = c, ""
        i += 1
    return "".join(out)
def tidy(s, js):
    """indents, spaces at a line's end and empty lines out; not inside a `...` that goes over several lines"""
    if not js: return re.sub(r"\n\s*", "\n", re.sub(r"[ \t]+\n", "\n", s)).strip() + "\n"
    out, inside = [], False
    for l in s.split("\n"):
        t = l if inside else l.lstrip()
        q = re.sub(r"\\.", "", re.sub(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'', "", l)) if "`" in l else ""
        after = inside != (q.count("`") % 2 == 1) if q else inside
        if not after: t = t.rstrip()
        if t or inside: out.append(t)
        inside = after
    return "\n".join(out) + "\n"
def strip_css(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if s.startswith("/*", i): i = s.index("*/", i) + 2; continue
        if c in "\"'":
            j = i + 1
            while s[j] != c: j += 2 if s[j] == "\\" else 1
            out.append(s[i:j + 1]); i = j + 1; continue
        if s.startswith("url(", i) and s[i + 4] not in "\"'": j = s.index(")", i) + 1; out.append(s[i:j]); i = j; continue
        out.append(c); i += 1
    return "".join(out)

def parses(js):
    """Mac only: does it parse? (elsewhere: taken as read)"""
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
        f.write(js); f.flush()
        try: r = subprocess.run(["osascript", "-l", "JavaScript", "-e", "function run(a){ try{ new Function($.NSString.stringWithContentsOfFileEncodingError(a[0], $.NSUTF8StringEncoding, null).js); return 'ok'; }catch(e){ return String(e); } }", f.name], capture_output=True, text=True, timeout=60)
        except Exception: return True
        if r.returncode == 0 and r.stdout.strip() != "ok": print("   ", r.stdout.strip())
        return r.returncode != 0 or r.stdout.strip() == "ok"

def main():
    card = json.loads(rd("card.json"))
    gone = [f for f in card["assets"]["audio"].values() if not os.path.exists(os.path.join(R, f))]
    if gone: raise SystemExit("Missing audio files, nothing changed:\n  " + "\n  ".join(gone))
    if "--m4a" in sys.argv:
        d = os.path.join(R, "assets/sfx")
        for f in sorted(os.listdir(d)):
            if not f.endswith(".ogg"): continue
            src, new = os.path.join(d, f), os.path.join(d, f[:-3] + "m4a")
            if subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "96000" if os.path.getsize(src) > 1e6 else "128000", "-q", "127", src, new], capture_output=True).returncode:
                print("no .m4a made of", f, "- afconvert cannot read it")
                if os.path.exists(new): os.remove(new)
    # the files: how large, and their fingerprints
    sizes, mark = {}, {}
    for d, _, fs in os.walk(os.path.join(R, "assets")):
        for x in fs:
            if x.startswith("."): continue
            p = os.path.join(d, x); k = os.path.relpath(p, R).replace(os.sep, "/"); b = open(p, "rb").read(); sizes[k] = len(b); mark[k] = hashlib.sha1(b).hexdigest()[:8]
    keys = sorted(sizes); table = "const ASSET_SIZES = " + json.dumps({k: sizes[k] for k in keys}, indent=1, ensure_ascii=False) + ';\nconst ASSET_VER = "' + "".join(mark[k] for k in keys) + '";'
    a, n = re.subn(r'const ASSET_SIZES = \{.*?\};\nconst ASSET_VER = "\w*";(?=\s*/\* @asset-sizes:end)', lambda m: table, rd("app.js"), flags=re.S)
    assert n == 1, "app.js: file table not found"
    wr("app.js", a)
    at = lambda f: f + "?v=" + mark[f] if f in mark else f
    note = "/* made from %s by tools/sync.py - change that file, then run it */\n"
    js = note % "app.js" + tidy(strip_js(a), True)
    css = note % "style.css" + tidy(re.sub(r"url\(([\"']?)(assets/[^\"')?#]+)\1\)", lambda m: "url(" + m[1] + at(m[2]) + m[1] + ")", strip_css(rd("style.css"))), False)
    if not parses(js): print("app.min.js would not run - it gets app.js as it stands (is app.js itself in order?)"); js = a
    wr("app.min.js", js); wr("style.min.css", css)
    # the pages: the card, and every file under its address
    code = {f: hashlib.sha1(rd(f).encode()).hexdigest()[:8] for f in ("app.min.js", "style.min.css", "swifty-sprites.js", "swiftpal-bridge.js")}
    data = json.dumps(card, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    for f in PAGES:
        h = rd(PAGES[0]); m = re.search(r'(<script type="application/json" id="cardData">)(.*?)(</script>)', h, flags=re.S)
        assert m, f + ": card block not found"
        v = lambda t: re.sub(r'(?<![\w-])((?:src|href)="|\[")(assets/[^"?]+)(?:\?v=\w*)?"', lambda k: k[1] + at(k[2]) + '"', re.sub(r'((?:src|href)=")(' + "|".join(map(re.escape, code)) + r')(?:\?v=[\w-]*)?"', lambda k: k[1] + k[2] + "?v=" + code[k[2]] + '"', t))
        wr(f, v(h[:m.start()]) + m[1] + data + m[3] + v(h[m.end():]))
    print(len(card["slides"]), "slides,", len(card["assets"]["audio"]), "audio ids,", len(sizes), "files; app.min.js %d KB (app.js %d), style.min.css %d KB (style.css %d); version" % (len(js.encode()) // 1024, len(a.encode()) // 1024, len(css.encode()) // 1024, len(rd("style.css").encode()) // 1024), code["app.min.js"])
if __name__ == "__main__": main()
