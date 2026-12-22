#!/usr/bin/env python3
"""Draw the p(doom) map from its text.

Source: projects/2625-ai-sensemaking-group/pdoom/claims.md
Writes: pdoom/map-<version>.svg, replacing the last one, and its name in pdoom/index.md.
The version is in the file name because Flowershow lets browsers keep a file for hours and escapes "?v=".

Usage: python3 scripts/pdoom_map.py   (from anywhere; standard library only)

Layout and style come from the argument map on wayintoai.com. Columns A to E lead to loss of control;
column F comes in from the side, straight to doom. Black, with only doom in red.
"""
import base64
import hashlib
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "projects/2625-ai-sensemaking-group/pdoom"
WORDMARK = ROOT / "assets/img/brand/research-wordmark.png"
CHARS = 24  # longest line that fits a box
FIRST = 23  # first line is a little shorter: it shares its row with the claim number (premises lose one more: P10 is wider than C1)


def parse(text):
    top = dict(re.findall(r"^- \*\*(Doom|Loss of control):\*\* (.+)$", text, re.M))
    cols = []
    body = text.split("## The claims", 1)[1].split("\n## ", 1)[0]
    for chunk in body.split("\n### ")[1:]:
        name = chunk.split("\n", 1)[0].strip()
        c = re.search(r"^\*\*(C\d+)\. (.+?)\*\*", chunk, re.M)
        ps = re.findall(r"^- \*\*(P\d+)\. (.+?)\*\*", chunk, re.M)
        ob = re.findall(r"^- \*Sceptics: (.+?)\* \((.+?)\)", chunk, re.M)
        if not c or not ps:
            raise SystemExit(f"Column '{name}' needs a C claim and at least one P claim")
        cols.append((name, c.groups(), ps, ob))
    if len(top) != 2 or len(cols) < 2:
        raise SystemExit("claims.md: conclusions or columns not found")
    return top, cols


def wrap(s, first=FIRST, rest=CHARS):
    """Fewest lines that fit, as even as possible."""
    words = s.split()

    def go(ws, limit):
        if not ws:
            return []
        best = None
        for i in range(1, len(ws) + 1):
            line = " ".join(ws[:i])
            if len(line) > limit:
                break
            tail = go(ws[i:], rest)
            if tail is None:
                continue
            cand = [line] + tail
            key = (len(cand), max(map(len, cand)))
            if best is None or key < best[0]:
                best = (key, cand)
        return best and best[1]

    lines = go(words, first)
    if not lines:
        raise SystemExit(f"A word is too long for its box: {s}")
    return lines


def draw(top, cols):
    M, BW, G, GAP = 24, 212, 16, 40  # GAP: extra space before the last column
    LH, PAD = 16.5, 19
    n = len(cols)
    X = [M + i * (BW + G) + (GAP - G if i == n - 1 else 0) for i in range(n)]
    W = X[-1] + BW + M
    out = []

    def T(cls, x, y, s, **k):
        attrs = "".join(f' {a.replace("_", "-")}="{b}"' for a, b in k.items())
        out.append(f'<text class="{cls}" x="{x:g}" y="{y:g}"{attrs}>{escape(s)}</text>')

    def R(cls, x, y, w, h):
        out.append(f'<rect class="{cls}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/>')

    def A(d):
        out.append(f'<path class="ar" d="{d}" marker-end="url(#h)"/>')

    height = lambda k: k * LH + PAD
    loss_x, loss_w = X[1], X[n - 3] + BW - X[1]
    loss_mid = loss_x + loss_w / 2
    last_mid = X[-1] + BW / 2
    # Doom is as wide as its words, centred over loss of control. The last column's arrow comes in from the side.
    doom = "Doom: " + top["Doom"][0].lower() + top["Doom"][1:]
    dw = len(doom) * 9.05 + 44
    R("bf", loss_mid - dw / 2, 24, dw, 40)
    T("tf", loss_mid, 49, doom, text_anchor="middle", font_weight=600, font_size=15)
    LY = 108
    R("bl", loss_x, LY, loss_w, 36)
    T("tl", loss_mid, LY + 22.5, top["Loss of control"], text_anchor="middle", font_weight=600)
    A(f"M{loss_mid:g},{LY - 2} L{loss_mid:g},68")

    HY = LY + 36 + 66
    CY = HY + 12
    A(f"M{last_mid:g},{HY - 16} L{loss_mid + dw / 2 + 4:g},46")
    ch = height(max(len(wrap(c[1])) for _, c, _, _ in cols))
    rows = max(len(ps) for _, _, ps, _ in cols)
    ph = [height(max(len(wrap(ps[r][1], FIRST - 1)) for _, _, ps, _ in cols if r < len(ps))) for r in range(rows)]
    PY = [CY + ch + 18]
    for h in ph:
        PY.append(PY[-1] + h + 12)
    SY = PY[-1] + 26
    OY = SY + 12
    bottom = OY
    for i, (name, c, ps, ob) in enumerate(cols):
        x = X[i]
        mid = x + BW / 2
        if i < n - 1:
            share = loss_w / (n - 1)
            A(f"M{mid:g},{HY - 16} L{loss_x + share * (i + .5):g},{LY + 40}")
        T("hd", mid, HY, name.upper(), text_anchor="middle")
        R("bc", x, CY, BW, ch)
        T("taga", x + BW - 6, CY + 12, c[0], text_anchor="end")
        for j, line in enumerate(wrap(c[1])):
            T("ta", x + 10, CY + 22.5 + LH * j, line, font_weight=600)
        for r, (num, claim) in enumerate(ps):
            R("bp", x, PY[r], BW, ph[r])
            T("tag", x + BW - 6, PY[r] + 12, num, text_anchor="end")
            for j, line in enumerate(wrap(claim, FIRST - 1)):
                T("t1", x + 10, PY[r] + 22.5 + LH * j, line)
        y = OY
        for label, against in ob:
            against = against.replace(" ", "")
            lines = wrap(label, first=20)
            h = height(len(lines))
            R("be", x, y, BW, h)
            for j, line in enumerate(lines):
                T("tm", x + 10, y + 22.5 + LH * j, line)
            T("tag", x + BW - 6, y + 22, against, text_anchor="end")
            y += h + 8
        bottom = max(bottom, y)
    T("hd", M, SY, "WHERE SCEPTICS PUSH BACK, AND ON WHICH CLAIMS")
    mark = base64.b64encode(WORDMARK.read_bytes()).decode()
    fy = bottom + 14
    out.append(f'<image x="{M}" y="{fy:g}" width="195" height="18" href="data:image/png;base64,{mark}"/>')
    T("tm", W - M, fy + 14, "A hypothesis tree to test, not necessarily our view", text_anchor="end")
    H = int(fy + 18 + 20)

    desc = f"Doom: {top['Doom']}. It needs two things: that {top['Loss of control'][0].lower() + top['Loss of control'][1:]}, and that {cols[-1][1][1][0].lower() + cols[-1][1][1][1:]}. "
    desc += " ".join(f"{name}: {c[0]} {c[1]}, because " + "; ".join(f"{a} {b}" for a, b in ps) + "." for name, c, ps, _ in cols)
    desc += " Where sceptics push back: " + "; ".join(f"{a} ({b})" for *_, ob in cols for a, b in ob) + "."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H}" width="{W:g}" height="{H}" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" role="img" aria-labelledby="t d">
<title id="t">The case for doom from AI, as a map of claims</title>
<desc id="d">{escape(desc)}</desc>
<style>
  .bg{{fill:#fbfaf6}}
  .t1{{fill:#0b0b0b}}.tm{{fill:#52514e}}.hd{{fill:#52514e;font-size:11px;letter-spacing:.08em}}
  .ta{{fill:#0b0b0b}}.tf{{fill:#fbfaf6}}.tl{{fill:#0b0b0b}}.tag{{fill:#66645f;font-size:10px}}.taga{{fill:#52514e;font-size:10px}}
  .bp{{fill:#fff;stroke:#c9c5bb;stroke-width:1}}
  .bc{{fill:#fff;stroke:#0b0b0b;stroke-width:1.5}}
  .bf{{fill:#b51914;stroke:#b51914}}
  .bl{{fill:#fff;stroke:#0b0b0b;stroke-width:1.5}}
  .be{{fill:none;stroke:#c9c5bb;stroke-width:1;stroke-dasharray:4 3}}
  .ar{{stroke:#52514e;stroke-width:1.2;fill:none}}
  #h path{{fill:#52514e}}
</style>
<defs><marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
<rect class="bg" width="{W:g}" height="{H}"/>
""" + "\n".join(out) + "\n</svg>\n"


def main():
    svg = draw(*parse((DIR / "claims.md").read_text(encoding="utf8")))
    v = hashlib.sha1(svg.encode()).hexdigest()[:8]
    for old in DIR.glob("map-*.svg"):
        old.unlink()
    (DIR / f"map-{v}.svg").write_text(svg, encoding="utf8")
    page = DIR / "index.md"
    if page.exists():
        s = page.read_text(encoding="utf8")
        page.write_text(re.sub(r"map-\w+\.svg", f"map-{v}.svg", s), encoding="utf8")
    print(re.search(r'viewBox="0 0 (\S+ \d+)"', svg).group(1), v)


if __name__ == "__main__":
    main()
