"""Draw the home page's question tree as a static SVG with a pen-like, slightly uneven line.

Run: python3 scripts/tree_svg.py [rows] [row_height] > out.svg
The home page pastes the output inline (Flowershow runs no scripts in Markdown). Placeholder until the
research map (project 2627) has its own drawing.
"""
import random
import sys

rows = int(sys.argv[1]) if len(sys.argv) > 1 else 6
rh = int(sys.argv[2]) if len(sys.argv) > 2 else 92
W, H = 150, rows * rh
rnd = random.Random(11)


def curve(x1, y1, x2, y2, n):
    pts = []
    for i in range(n + 1):
        t = i / n
        e = t * t * (3 - 2 * t)
        pts.append((x1 + (x2 - x1) * t + rnd.uniform(-1.5, 1.5), y1 + (y2 - y1) * e + rnd.uniform(-1.2, 1.2)))
    return pts


def stroke(pts, w):
    out = []
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        t = 1 - i / (len(pts) - 1)
        cx, cy = (x1 + x2) / 2 + rnd.uniform(-2.5, 2.5), (y1 + y2) / 2 + rnd.uniform(-2.5, 2.5)
        out.append(f'<path d="M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" stroke-width="{w * t + 0.5:.2f}"/>')
    return out


fork = (46, H / 2)
paths = stroke(curve(14, 0, fork[0], fork[1], 6), 3.0)
for i in range(rows):
    y = rh * i + rh / 2
    pts = curve(fork[0], fork[1], W - 4, y, 7)
    paths += stroke(pts, 2.2)
    if i % 2 == 0:
        mx, my = pts[4]
        paths += stroke(curve(mx, my, mx + 26, my + (10 if y > fork[1] else -10), 3), 0.9)
print(f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" fill="none" stroke="#1b1916" stroke-linecap="round">' + "".join(paths) + "</svg>")
