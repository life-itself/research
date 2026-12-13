# Builds tree/index.md (the research map landing page, /tree) from the rendered tree and the lists below.
# Run from anywhere: python3 scripts/tree/build_tree_page.py
# NEVER hand-edit tree/index.md: change this file (or tree/_src/research-map.md) and run it again.
#
# Ported from the web3 site's homepage hero (life-itself/web3: scripts/home/build_home.py and sharemenu.py).
# Inputs:
#   tree/_src/research-map.md   the tree, in tree-render format (short wording, one link per node)
#   tree/img/research-map.svg   drawn from it with tree-render (needs its link-support branch for the links):
#       node bin/render.js <repo>/tree/_src/research-map.md --style dendrogram --font plex --name research-map --out <repo>/tree/img
#   tree/img/research-map-card.png   the image people copy, download and share: steps in scripts/tree/map-card.html
# Styles are the .rmap-* rules in custom.css; copy, download and the phone share sheet come from js/rmap-share.js,
# loaded site-wide through "head" in config.json (script tags do not run in .md pages).
import os, re
from urllib.parse import quote

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
SITE = 'https://research.seedsofrenaissance.org'   # the public address (research.lifeitself.org redirects to it)
PAGE = SITE + '/tree'
SHARE_IMG = '/tree/img/research-map-card.png'
SHARE_TITLE = 'Seeds of Renaissance research map'
SHARE_TEXT = 'Seeds of Renaissance research map: what we need to find out for a civilisational rebirth, and where you can help.'
LOGO = '/img/brand/seeds-of-renaissance-logo.png'   # 640 x 112
LOGO_W, LOGO_H_PX = 640, 112

# ---------- the tree, inlined ----------
svg = open(ROOT + 'tree/img/research-map.svg').read()
svg = re.sub(r'<\?xml[^>]*>\s*', '', svg)
svg = re.sub(r'@font-face\{[^}]*\}', '', svg)                              # custom.css loads IBM Plex Sans
svg = re.sub(r'<rect width="100%" height="100%" fill="#ffffff"/>', '', svg, count=1)   # let the page's paper show
svg = re.sub(r'<title>[^<]*</title>', '', svg)                              # the tooltips are bare paths
VBW, VBH = [float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups()]
svg = re.sub(r'\swidth="\d+(\.\d+)?" height="\d+(\.\d+)?"', ' ', svg, count=1)
svg = re.sub(r'role="img" aria-label="[^"]*"', 'role="img" aria-label="The research map drawn as a tree: the root question on the left, six branches (why, what, culture, people, path, share) and 35 questions; each one links to its page"', svg, count=1)
_n = [0]
def _idx(m):
    _n[0] += 1
    return f'<a class="tr-link" style="--i:{_n[0]}"'
svg = re.sub(r'<a class="tr-link"', _idx, svg)
svg = '\n'.join(l for l in svg.splitlines() if l.strip())
assert _n[0] == 41, f'expected 41 linked nodes (6 branches, 35 questions), found {_n[0]}'

# Where the logo sits, in map units: its left edge on the root label's left edge, its foot on the baseline of the
# tree's last line. The baseline is read from the SVG; the root label's left edge (40.0) was measured in Chrome
# (getBBox of the root's text), so measure it again if the root wording or the renderer's padding changes.
TY = float(re.search(r'<g transform="translate\([\d.]+ ([\d.]+)\)"', svg).group(1))
BASELINE = TY + max(float(y) for y in re.findall(r'<text x="[-\d.]+" y="([\d.]+)"', svg))
ROOT_LEFT = 40.0
LOGO_H = 44   # logo height in map units
_avail = VBW - ROOT_LEFT
G = dict(left=round(ROOT_LEFT / VBW * 100, 3), bottom=round((VBH - BASELINE) / VBH * 100, 3),
         wlogo=round(LOGO_H * LOGO_W / LOGO_H_PX / _avail * 100, 3))

# ---------- the same tree as text, for phones ----------
src = open(ROOT + 'tree/_src/research-map.md').read()
items = re.findall(r'^( *)- (.*)$', src, re.M)
def md(s):
    s = re.sub(r'\*\*\[(.*?)\]\((.*?)\)\*\*', r'<a href="\2"><b>\1</b></a>', s)
    s = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', s)
    return s
rows = []
lvl = [len(i[0]) // 2 for i in items]
for k, (ind, text) in enumerate(items):
    d = lvl[k]
    if d == 0:
        rows.append(f'<div class="rmap-q">{md(text)}</div>'); continue
    last = True
    for j in range(k + 1, len(items)):
        if lvl[j] < d: break
        if lvl[j] == d: last = False; break
    branch = '└─ ' if last else '├─ '
    prefix = ''
    if d == 2:
        p = max(j for j in range(k) if lvl[j] == 1)
        plast = all(lvl[j] != 1 for j in range(p + 1, len(items)))
        prefix = '   ' if plast else '│  '
    cls = ' class="rmap-b"' if d == 1 else ''
    rows.append(f'<div{cls}>{prefix}{branch}{md(text)}</div>')
texttree = '\n'.join(rows)

# ---------- the share menu ----------
# Copied from the web3 site, which copied Substack's (measured 2026-12-06): Lucide line icons (ISC) at 16px, stroke 2,
# each in a 24px box; brand marks (Simple Icons, CC0) at 16px; the trigger is Lucide 'share' at 14px.
PATHS = {'linkedin': 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z', 'bluesky': 'M5.202 2.857C7.954 4.922 10.913 9.11 12 11.358c1.087-2.247 4.046-6.436 6.798-8.501C20.783 1.366 24 .213 24 3.883c0 .732-.42 6.156-.667 7.037-.856 3.061-3.978 3.842-6.755 3.37 4.854.826 6.089 3.562 3.422 6.299-5.065 5.196-7.28-1.304-7.847-2.97-.104-.305-.152-.448-.153-.327 0-.121-.05.022-.153.327-.568 1.666-2.782 8.166-7.847 2.97-2.667-2.737-1.432-5.473 3.422-6.3-2.777.473-5.899-.308-6.755-3.369C.42 10.04 0 4.615 0 3.883c0-3.67 3.217-2.517 5.202-1.026', 'x': 'M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z', 'facebook': 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z', 'whatsapp': 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z'}

def stroke(d, w=16):
    return f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
def fill(d):
    return f'<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor"><path d="{d}"/></svg>'
def ico(s):
    return f'<i class="rmap-ico">{s}</i>'

ICON_SHARE = '<path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><polyline points="16 6 12 2 8 6"/><line x1="12" x2="12" y1="2" y2="15"/>'
ICON_LINK = '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>'
ICON_IMAGE = '<rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>'
ICON_DOWN = '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>'
ICON_MAIL = '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'

def sharemenu_html(url, img, name, title, text):
    u = quote(url, safe='')
    links = [
        ('LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' + u, fill(PATHS['linkedin'])),
        ('Bluesky', 'https://bsky.app/intent/compose?text=' + quote(text + ' ' + url), fill(PATHS['bluesky'])),
        ('X', 'https://twitter.com/intent/tweet?text=' + quote(text) + '&amp;url=' + u, fill(PATHS['x'])),
        ('Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + u, fill(PATHS['facebook'])),
        ('WhatsApp', 'https://wa.me/?text=' + quote(text + ' ' + url), fill(PATHS['whatsapp'])),
    ]
    rows = [
        f'<button type="button" class="rmap-js-native" data-act="native">{ico(stroke(ICON_SHARE))}<span>Share…</span></button>',
        f'<button type="button" class="rmap-js-only" data-act="copy-link">{ico(stroke(ICON_LINK))}<span>Copy link</span></button>',
        f'<button type="button" class="rmap-js-only" data-act="copy-image">{ico(stroke(ICON_IMAGE))}<span>Copy image</span></button>',
        f'<button type="button" class="rmap-js-only" data-act="download">{ico(stroke(ICON_DOWN))}<span>Download image</span></button>',
        '<hr class="rmap-js-only" />',
    ]
    rows += [f'<a href="{h}" target="_blank" rel="noopener">{ico(ic)}<span>Share to {n}</span></a>' for n, h, ic in links]
    rows.append(f'<a href="mailto:?subject={quote(title)}&amp;body={quote(text + chr(10) + chr(10) + url)}">{ico(stroke(ICON_MAIL))}<span>Email</span></a>')
    body = '\n'.join(rows)
    return (f'<details class="rmap-share" data-url="{url}" data-img="{img}" data-name="{name}" data-title="{title}" data-text="{text}">\n'
            f'<summary aria-label="Share this map" title="Share this map">{stroke(ICON_SHARE, 14)}</summary>\n'
            f'<div class="rmap-share-menu">\n{body}\n</div>\n</details>')

sharemenu = sharemenu_html(PAGE, SHARE_IMG, 'seeds-of-renaissance-research-map.png', SHARE_TITLE, SHARE_TEXT)

# The bands are <div>, not <section>: the lessflowery theme hides an h1 that is the first child inside a page's first
# <section> (it expects the page header to show the title), which would hide ours.

# ---------- the six branches, full wording (projects/2627-research-map/thesis-and-tree.md) ----------
branches = [
    ('a', 'Why', 'Is this civilisation in a crisis that goes down to its foundations?'),
    ('b', 'What', 'What would the emerging paradigm, or paradigms, look like?'),
    ('c', 'Culture', 'How do cultures change?'),
    ('d', 'People', 'How do people change?'),
    ('e', 'Path', 'What is the path from here to the emerging paradigm, starting now?'),
    ('f', 'Share', 'How do we share these ideas so that they land?'),
]
brows = '\n'.join(f'<li><a href="/tree/{i}"><span class="rmap-id">{i.upper()}</span><span class="rmap-name">{n}</span><span class="rmap-full">{q}</span></a></li>' for i, n, q in branches)

page = f'''---
title: The research map
description: "What we need to find out for a civilisational rebirth, and where you can help: the Seeds of Renaissance research map, six branches and 35 questions."
image: {SHARE_IMG}
layout: plain
showToc: false
syntaxMode: md
# Generated by scripts/tree/build_tree_page.py. Do not edit this page by hand: change the script (or tree/_src/research-map.md) and run it again.
---

<div class="rmap">
<div class="rmap-band rmap-hero">
<div class="rmap-in rmap-split">
<div class="rmap-hero-text">
<h1 class="rmap-h1">The research map</h1>
<p class="rmap-lede">What we need to find out for a civilisational rebirth, and where you can help.</p>
<p class="rmap-label rmap-draft">A first draft, made with AI on 13 December 2026 and not yet reviewed.</p>
<p class="rmap-label rmap-hint">Click any question.</p>
</div>
<div class="rmap-hero-map">
<div class="rmap-text">
{texttree}
</div>
<div class="rmap-map" style="--rmap-ar:{VBW:g}/{VBH:g}">
{svg}
<div class="rmap-foot" style="left:{G['left']}%;bottom:{G['bottom']}%">
<a class="rmap-logo" href="https://seedsofrenaissance.org/" style="width:{G['wlogo']}%"><img src="{LOGO}" alt="Seeds of Renaissance" width="{LOGO_W}" height="{LOGO_H_PX}" /></a>
{sharemenu}
</div>
</div>
</div>
</div>
</div>
<div class="rmap-band rmap-branches">
<div class="rmap-in">
<h2 class="rmap-h2">The six branches</h2>
<ul class="rmap-list">
{brows}
</ul>
<p class="rmap-more"><a href="/projects/2627-research-map/thesis-and-tree">How this map was made</a></p>
</div>
</div>
</div>
'''
open(ROOT + 'tree/index.md', 'w').write(page)
print('wrote tree/index.md', len(page), 'bytes;', _n[0], 'links; map', f'{VBW:g}x{VBH:g}', 'baseline', round(BASELINE, 2), G)
