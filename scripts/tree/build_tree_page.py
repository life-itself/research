# Builds tree/index.md (the research map landing page, /tree). Run from anywhere: python3 scripts/tree/build_tree_page.py
# NEVER hand-edit tree/index.md: change this file (or tree/_src/research-map-top.md) and run it again.
#
# The hero tree is one level deep (root and six branches), drawn by tree-render with its own animation, and wrapped by
# tree-render's share kit (logo and share menu). Steps:
#   1. Render (tree-render main, https://github.com/reasoncommons/tree-render):
#        node <tree-render>/skills/tree-render/render/bin/render.js tree/_src/research-map-top.md --style dendrogram \
#          --font plex --animate --inline --no-font --hover-colour '#327e09' --out tree/img --name research-map-top
#   2. Run this script. It calls the share kit's snippet.mjs (set TREE_RENDER if tree-render is not at the path below).
# The page needs js/tree-share.js (loaded site-wide through "head" in config.json) and the .tr-* rules in custom.css,
# both copied from the share kit (skills/tree-render/share/). IBM Plex Sans is loaded by the @import in custom.css.
# The full tree (35 questions) is tree/img/research-map.svg and .png, from tree/_src/research-map.md; the home page uses
# its PNG, and its card tree/img/research-map-card.png is the image people share (steps in scripts/tree/map-card.html).
import os, subprocess

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
TREE_RENDER = os.environ.get('TREE_RENDER', os.path.expanduser('~/src/reasoncommons/tree-render'))
SITE = 'https://research.seedsofrenaissance.org'
PAGE = SITE + '/tree'
VERSION = 'Draft v0.2 · 2026-12-13'
SHARE_IMG = '/tree/img/research-map-card.png'
SHARE_TITLE = 'Seeds of Renaissance research map'
SHARE_TEXT = 'Is a civilisational rebirth needed, what would it be, and how could it come about? The Seeds of Renaissance research map.'

figure = subprocess.run(['node', TREE_RENDER + '/skills/tree-render/share/snippet.mjs',
    '--svg', ROOT + 'tree/img/research-map-top.svg', '--img', SHARE_IMG, '--url', PAGE,
    '--title', SHARE_TITLE, '--text', SHARE_TEXT, '--name', 'seeds-of-renaissance-research-map.png',
    '--logo', '/img/brand/seeds-of-renaissance-logo.png|Seeds of Renaissance|https://seedsofrenaissance.org/'],
    check=True, capture_output=True, text=True).stdout.strip()
figure = figure.replace('<rect width="100%" height="100%" fill="#ffffff"/>', '', 1)   # let the page's paper show
figure = figure.replace('role="img" aria-label="', 'role="img" aria-label="The research map: ', 1)
assert figure.count('class="tr-link"') == 6, 'expected six linked branches in the hero tree'

# Phones: the same drawing cropped to start at the root's dot, with the root question set as text above it, so the
# branch labels stay about 14px at 375px wide. No logo or share menu there.
import re
psvg = open(ROOT + 'tree/img/research-map-top.svg').read()
psvg = psvg.replace('<rect width="100%" height="100%" fill="#ffffff"/>', '', 1)
psvg = re.sub(r'<text style="--i:\d+"[^>]*text-anchor="end">.*?</text>', '', psvg)           # the root label
tx = float(re.search(r'<g transform="translate\(([\d.]+) ', psvg).group(1))
vbw, vbh = [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', psvg).groups()]
x0 = tx + 15.5 - 6                                                                           # just left of the dot
psvg = psvg.replace(f'viewBox="0 0 {vbw:g} {vbh:g}"', f'viewBox="{x0:.1f} 0 {vbw - x0:.1f} {vbh:g}"', 1)
psvg = psvg.replace('role="img" aria-label="', 'role="img" aria-label="The research map: ', 1)
psvg = psvg.replace(' class="tr-anim"', '', 1)   # phones: drawn still. The draw-in left the labels blank on some phones (report 2026-12-13)
assert psvg.count('class="tr-link"') == 6 and 'text-anchor="end"' not in psvg
phone = '<div class="rmap-phone"><p class="rmap-phone-q">Is a civilisational rebirth needed, what would it be, and how could it come about?</p>\n' + '\n'.join(l for l in psvg.split('\n') if l.strip()) + '\n</div>'

# The six branches, full wording (projects/2627-research-map/thesis-and-tree.md)
branches = [
    ('a', 'Why', 'Is this civilisation in a crisis that goes down to its foundations?'),
    ('b', 'What', 'What would the emerging paradigm, or paradigms, look like?'),
    ('c', 'Culture', 'How do cultures change?'),
    ('d', 'People', 'How do people change?'),
    ('e', 'Path', 'What is the path from here to the emerging paradigm, starting now?'),
    ('f', 'Share', 'How do we share these ideas so that they land?'),
]
brows = '\n'.join(f'<li><a href="/tree/{i}"><span class="rmap-id">{i.upper()}</span><span class="rmap-name">{n}</span><span class="rmap-full">{q}</span></a></li>' for i, n, q in branches)

# Bands are <div>, not <section>: the lessflowery theme hides an h1 that is the first child of a page's first <section>.
page = f'''---
title: The research map
description: "Is a civilisational rebirth needed, what would it be, and how could it come about? The Seeds of Renaissance research map: six branches, 35 questions, and where you can help."
image: {SHARE_IMG}
layout: plain
showToc: false
syntaxMode: md
# Generated by scripts/tree/build_tree_page.py. Do not edit this page by hand: change the script (or tree/_src/research-map-top.md) and run it again.
---

<div class="rmap">
<div class="rmap-band rmap-hero">
<div class="rmap-in rmap-split">
<div class="rmap-hero-text">
<p class="rmap-label">{VERSION}</p>
<h1 class="rmap-h1">The research map</h1>
<p class="rmap-lede">Six lines of inquiry into a civilisational rebirth. Pick one to see its questions, what we know so far, and where you can help.</p>
</div>
<div class="rmap-hero-map">
{figure}
</div>
{phone}
</div>
</div>
<div class="rmap-band rmap-branches">
<div class="rmap-in">
<h2 class="rmap-h2">The six branches</h2>
<ul class="rmap-list">
{brows}
</ul>
<p class="rmap-more"><a href="/tree/img/research-map.svg">The full tree: 35 questions</a> <a href="/projects/2627-research-map/thesis-and-tree">How this map was made</a></p>
</div>
</div>
</div>
'''
open(ROOT + 'tree/index.md', 'w').write(page)
print('wrote tree/index.md', len(page), 'bytes')
