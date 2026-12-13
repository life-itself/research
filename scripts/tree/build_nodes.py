#!/usr/bin/env python3
"""Build the node pages of the Seeds of Renaissance research map.

Generated from the branch drafts in projects/2627-research-map/tree/ (a-why.md ...
e-share.md) and the claim table in projects/2627-research-map/thesis-and-tree.md.
THE BRANCH FILES ARE THE SOURCE FOR NOW: edit them, not the generated pages.

Writes (relative to the repo root):
  tree/<id>.md      one page per level-two question (a1 ... e6), 29 pages
  tree/<letter>.md  one page per branch (a ... e), 5 pages

Branch C is one level deeper than the others (see DEEP): its level-two questions
(C1 ... C4, one per quadrant) hold level-three questions (C1.1 ...) that can have
level-four questions of their own (C1.1.1 ...). On the C pages each sub-question is
listed with its own sub-questions nested beneath it. A level-three question that
has level-four questions also has its own "### C1.1: ..." block in the draft.

Does not touch tree/index.md or anything else in tree/ (built elsewhere).
Standard library only. Re-runnable. If a branch file does not parse into the
expected ids, it exits non-zero with a message and writes nothing.

Usage: python3 scripts/tree/build_nodes.py
"""
import os
import posixpath
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC_DIR = "projects/2627-research-map/tree"  # repo-relative; used to resolve links
THESIS = "projects/2627-research-map/thesis-and-tree.md"
OUT_DIR = os.path.join(ROOT, "tree")
GITHUB_BLOB = "https://github.com/life-itself/research/blob/main/"
CREATED = "2026-12-13"

BRANCHES = [
    # letter, name, source file, level-two count, expected level-three count
    ("A", "Why", "a-why.md", 5, 29),
    ("B", "What", "b-what.md", 7, 39),
    ("C", "How", "c-how.md", 4, 18),
    ("D", "Path", "d-path.md", 7, 42),
    ("E", "Share", "e-share.md", 6, 34),
]
DEEP = {"C": 59}  # branches with a fourth level: letter -> expected level-four count
STARRED = {"C1.4", "C4.1", "C4.2"}
STATUSES = ["untouched", "argued", "evidence gathered", "settled for now"]
VERSION = "Draft v0.4 · 2026-12-13"
MARK = r"(?:\(\+\)|★|↳(?: [a-z][a-z ]*)?)"
TRAIL_MARKS = re.compile(r"(?:^|\s)(" + MARK + r"(?:\s+" + MARK + r")*)\s*$")
BOX = "│├└─"

warnings = []


class ParseError(Exception):
    pass


def fail(msg):
    raise ParseError(msg)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


# ---------------------------------------------------------------- links

internal_links = []  # (page, target) recorded for information


def fix_links(text):
    """Rewrite relative Markdown links from the draft location to site links."""

    def repl(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+://", target) or target.startswith(("#", "mailto:", "/")):
            return m.group(0)
        path, _, frag = target.partition("#")
        full = posixpath.normpath(posixpath.join(SRC_DIR, path))
        if full.startswith(".."):
            fail("link leaves the repository: %s" % target)
        # the branch drafts themselves become branch pages
        m2 = re.match(r"^" + re.escape(SRC_DIR) + r"/([a-e])-[a-z]+\.md$", full)
        if m2:
            return "[%s](/tree/%s)" % (label, m2.group(1))
        if full.startswith("raw/"):
            return "[%s](%s%s)" % (label, GITHUB_BLOB, full)
        site = "/" + re.sub(r"\.md$", "", full)
        if frag:
            site += "#" + frag
        return "[%s](%s)" % (label, site)

    return re.sub(r"\[([^\]]*)\]\(([^)\s]+)\)", repl, text)


# ------------------------------------------------------------ the tree

def parse_tree(letter, lines, expected_l2):
    """Parse the ASCII tree. Returns (branch_question, l2 list)."""
    # find the fenced block that starts with the branch letter
    block, in_fence = None, False
    for ln in lines:
        if ln.startswith("```"):
            if in_fence:
                break
            in_fence = True
            block = []
            continue
        if in_fence:
            block.append(ln.rstrip("\n"))
    if not block:
        fail("%s: no fenced tree block found" % letter)

    # branch question: root line(s) before the first connector line
    root = []
    i = 0
    while i < len(block) and not re.match(r"^\s*[│├└]", block[i]):
        root.append(block[i].strip())
        i += 1
    m = re.match(r"^%s\s{2}(?:[A-Z]+\s{2,})?(.*)$" % letter, block[0])
    if not m:
        fail("%s: cannot read the branch question from the tree root %r" % (letter, block[0]))
    bq = " ".join([m.group(1).strip()] + [x.strip() for x in block[1:i]]).strip()
    bq = re.sub(r"\s+", " ", bq)

    items = []  # dicts: id, level, parts (list of text), marks
    cur = None
    for ln in block[i:]:
        s = ln.rstrip()
        stripped = s.lstrip(" " + BOX)
        if not stripped:
            continue
        m4 = re.match(r"^([A-E]\d+\.\d+\.\d+) (.*)$", stripped)
        m3 = re.match(r"^([A-E]\d+\.\d+) (.*)$", stripped)
        m2 = re.match(r"^([A-E]\d+) (.*)$", stripped)
        if m4:
            if letter not in DEEP:
                fail("%s: level-four id %s in a branch that has three levels" % (letter, m4.group(1)))
            cur = {"id": m4.group(1), "level": 4, "parts": [], "marks": []}
            items.append(cur)
            seg = m4.group(2)
        elif m3:
            cur = {"id": m3.group(1), "level": 3, "parts": [], "marks": []}
            items.append(cur)
            seg = m3.group(2)
        elif m2:
            cur = {"id": m2.group(1), "level": 2, "parts": [], "marks": []}
            items.append(cur)
            seg = m2.group(2)
        else:
            if cur is None:
                fail("%s: stray tree line %r" % (letter, s))
            seg = stripped
        mm = TRAIL_MARKS.search(seg)
        if mm:
            cur["marks"].append(mm.group(1).strip())
            seg = seg[: mm.start()]
        seg = seg.strip()
        if seg:
            cur["parts"].append(seg)

    l2 = []
    for it in items:
        text = re.sub(r"\s+", " ", " ".join(it["parts"])).strip()
        if not text:
            fail("%s: empty question text for %s" % (letter, it["id"]))
        it["text"] = text
        it["children"] = []
        if it["level"] == 2:
            l2.append(it)
        else:
            if not l2:
                fail("%s: %s before any level-two" % (letter, it["id"]))
            parent = l2[-1]
            if it["level"] == 4:
                if not parent["children"]:
                    fail("%s: level-four %s before any level-three" % (letter, it["id"]))
                parent = parent["children"][-1]
            if not it["id"].startswith(parent["id"] + "."):
                fail("%s: %s sits under %s" % (letter, it["id"], parent["id"]))
            parent["children"].append(it)

    ids = [x["id"] for x in l2]
    want = ["%s%d" % (letter, n) for n in range(1, expected_l2 + 1)]
    if ids != want:
        fail("%s: level-two ids %s, expected %s" % (letter, ids, want))
    def check_kids(x, required):
        kids = [c["id"] for c in x["children"]]
        want_k = ["%s.%d" % (x["id"], n) for n in range(1, len(kids) + 1)]
        if (required and not kids) or kids != want_k:
            fail("%s: sub-question ids %s are not 1..n" % (x["id"], kids))
        for c in x["children"]:
            if not c["text"].endswith("?"):
                warnings.append("%s does not end with a question mark: %r" % (c["id"], c["text"]))
            check_kids(c, False)  # level four is optional, and only parsed in DEEP branches

    for x in l2:
        check_kids(x, True)
    return bq, l2


# ---------------------------------------------------------- node blocks

def split_top(text, sep="; "):
    """Split on sep outside brackets and parentheses."""
    out, depth, buf, i = [], 0, "", 0
    while i < len(text):
        ch = text[i]
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        if depth == 0 and text.startswith(sep, i):
            out.append(buf)
            buf = ""
            i += len(sep)
            continue
        buf += ch
        i += 1
    out.append(buf)
    return [x.strip() for x in out if x.strip()]


def inline_known(text):
    text = text.strip()
    if text.endswith("."):
        text = text[:-1]
    items = split_top(text)
    return [x[0].upper() + x[1:] + ("." if not x.endswith(".") else "") for x in items]


def inline_first(text):
    text = text.strip()
    parts = re.split(r"(?<=\))\.\s+|\.\s+(?=For )", text)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        m = re.match(r"^([A-E]\d+\.\d+) \((.*)\)\.?$", p, re.S)
        if m:
            out.append("%s: %s." % (m.group(1), m.group(2).rstrip(".")))
        else:
            out.append(p if p.endswith(".") else p + ".")
    return out


def bold_id(item):
    return re.sub(r"^([A-E]\d+(?:\.\d+)+):", r"**\1:**", item)


def parse_blocks(letter, lines):
    """Return (intro_lines, nodes dict, notes dict, titles dict) from the branch file."""
    text_lines = [l.rstrip("\n") for l in lines]
    # drop frontmatter
    if text_lines and text_lines[0] == "---":
        j = text_lines.index("---", 1)
        text_lines = text_lines[j + 1:]
    # intro: between H1 and the tree fence, and between the fence and the first node
    intro, i, n = [], 0, len(text_lines)
    seen_h1 = False
    in_fence = False
    nodes, notes, titles = {}, {}, {}
    id_re = r"^(%s\d+%s)(?![.\d])[:\s]*(.*)$" % (letter, r"(?:\.\d+)?" if letter in DEEP else "")
    section = None  # ("node", id) / ("note", title)
    buf = []

    def flush():
        if section is None:
            return
        if section[0] == "node":
            nodes[section[1]] = list(buf)
        elif section[0] == "note":
            notes[section[1]] = list(buf)

    for ln in text_lines:
        if ln.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if ln.startswith("# "):
            seen_h1 = True
            continue
        hm = re.match(r"^#{2,3} (.*)$", ln)
        if hm:
            flush()
            buf = []
            title = hm.group(1).strip()
            nm = re.match(id_re, title)
            if nm:
                section = ("node", nm.group(1))
                titles[nm.group(1)] = re.sub(r"\s*★\s*$", "", nm.group(2)).strip()
            elif title.lower().startswith("long-list questions"):
                section = ("note", "Long-list questions with no home")
            elif title.lower().startswith("suggested changes"):
                section = ("note", "Suggested changes to level two")
            elif title.lower() in ("the tree", "level-two nodes"):
                section = None
            else:
                fail("%s: unexpected heading %r" % (letter, title))
            continue
        if section is None and seen_h1:
            intro.append(ln)
        elif section is not None:
            buf.append(ln)
    flush()
    return intro, nodes, notes, titles


def parse_node(nid, lines, status_only_ok=False):
    """Parse the status / known / first-questions fields of one node block.

    status_only_ok: a level-two question in a DEEP branch may give only its status,
    since what is known and the first questions sit with its sub-questions."""
    fields = {"Status": [], "What is known": [], "Good first questions": []}
    cur = None
    for ln in lines:
        if not ln.strip():
            continue
        m = re.match(r"^- \*\*(Status|What is known|Good first questions):\*\*\s*(.*)$", ln)
        if m:
            cur = m.group(1)
            if m.group(2):
                fields[cur].append(("inline", m.group(2)))
            continue
        m = re.match(r"^\s{2,}- (.*)$", ln)
        if m and cur:
            fields[cur].append(("bullet", m.group(1)))
            continue
        fail("%s: cannot parse line %r" % (nid, ln))
    for k, v in fields.items():
        if not v and not (status_only_ok and k != "Status"):
            fail("%s: no %s found" % (nid, k))
    st = " ".join(t for _, t in fields["Status"]).strip()
    status = next((s for s in STATUSES if st.lower().startswith(s)), None)
    if status is None:
        fail("%s: status %r does not start with one of %s" % (nid, st[:40], STATUSES))

    def collect(name, inline_fn):
        out = []
        for kind, t in fields[name]:
            out.extend(inline_fn(t) if kind == "inline" else [t])
        return out

    known = collect("What is known", inline_known)
    first = collect("Good first questions", inline_first)
    return {"status_text": st, "status": status, "known": known, "first": first}


# --------------------------------------------------------------- thesis

def parse_tests(expected):
    """claim -> list of question ids, from the 'which questions test which claim' table.

    expected holds the level-two ids and, for DEEP branches, the level-three ids."""
    text = read(THESIS)
    m = re.search(r"Which questions test which claim:\s*\n(.*?)\n\n", text, re.S)
    if not m:
        fail("thesis: claim table not found")
    per_q = {}
    rows = 0
    for ln in m.group(1).splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        cm = re.match(r"^(T\d)\b", cells[0]) if cells else None
        if not cm:
            continue
        rows += 1
        claim = cm.group(1)
        for tok in [t.strip() for t in cells[1].split(",")]:
            rng = re.match(r"^([A-E])(\d+) to \1(\d+)$", tok)
            one = re.match(r"^([A-E])(\d+)(\.\d+)?$", tok)
            whole = re.match(r"^([A-E])$", tok)
            ids = []
            if rng:
                ids = ["%s%d" % (rng.group(1), n) for n in range(int(rng.group(2)), int(rng.group(3)) + 1)]
            elif one:
                ids = [tok]
            elif whole:
                ids = [i for i in expected if i.startswith(tok) and "." not in i]
            else:
                fail("thesis: cannot read claim cell %r" % tok)
            for i in ids:
                if i not in expected:
                    fail("thesis: claim %s names unknown question %s" % (claim, i))
                per_q.setdefault(i, []).append(claim)
    if rows != 8:
        fail("thesis: expected 8 claim rows, found %d" % rows)
    return per_q


def thesis_l2_wording():
    """Wording in the thesis tree (level two, and level three where drawn), for a consistency warning."""
    text = read(THESIS)
    m = re.search(r"## 2\. The full tree.*?```\n(.*?)```", text, re.S)
    out = {}
    if not m:
        return out
    cur = None
    for ln in m.group(1).splitlines():
        s = ln.lstrip(" " + BOX)
        mm = re.match(r"^([A-E]\d+(?:\.\d+)?) (.*)$", s)
        if mm:
            cur = mm.group(1)
            out[cur] = mm.group(2)
        elif cur and s and not re.match(r"^[A-E]\s", s) and not s.startswith(("(", "↳", "Beside")):
            out[cur] += " " + s
        else:
            cur = None
    return {k: re.sub(r"\s+", " ", re.sub(r"\s*★", "", v)).strip() for k, v in out.items()}


# ---------------------------------------------------------------- pages

def yq(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def md_escape_title(s):
    return s


def gen_comment(fname):
    return ("<!-- generated by scripts/tree/build_nodes.py from projects/2627-research-map/tree/%s; edit there -->"
            % fname)


CLAIMS_LINK = "(see [the claims](/projects/2627-research-map/thesis-and-tree#3-our-current-answers-as-claims))"
LEGEND = "(+) marks a new question nobody had asked before; ↳ marks a question that needs its own tree."


def sub_line(c, indent=""):
    tail = " ".join(c["marks"])
    return "%s- **%s** %s%s" % (indent, c["id"], c["text"], (" " + tail) if tail else "")


def deep_sections(n, nodes, titles, tests):
    """For a level-two question in a DEEP branch: the sub-question list with the next
    level nested beneath, then what is known and how to help, by sub-question."""
    lines = ["## Sub-questions", ""]
    for c in n["children"]:
        lines.append(sub_line(c))
        lines += [sub_line(g, "  ") for g in c["children"]]
    own = nodes[n["id"]]
    lines += ["", LEGEND + " ★ marks the questions most else hangs on.", "", "## What is known", ""]
    if own["known"]:
        lines += ["- " + fix_links(k) for k in own["known"]] + [""]
    first = list(own["first"])
    for c in n["children"]:
        if c["id"] not in nodes:
            continue
        sub = nodes[c["id"]]
        star = " ★" if c["id"] in STARRED else ""
        lines += ["### %s %s%s" % (c["id"], titles.get(c["id"]) or c["text"], star), "",
                  "**Status:** " + fix_links(sub["status_text"]), ""]
        if c["id"] in STARRED:
            lines += ["★ One of the three questions most else hangs on.", ""]
        t = sorted(set(tests.get(c["id"], [])))
        if t:
            lines += ["**Tests claims:** " + ", ".join(t) + ".", ""]
        lines += ["- " + fix_links(k) for k in sub["known"]] + [""]
        first += sub["first"]
    lines += ["## How to help", ""]
    lines += ["- " + fix_links(bold_id(f)) for f in first]
    return lines


def node_page(b, n, idx, l2_all, node, tests, nodes=None, titles=None, all_tests=None):
    letter, bname, fname = b["letter"], b["name"], b["file"]
    nid = n["id"]
    q = n["text"]
    deep = letter in DEEP
    lines = ["---", "title: " + yq(q), "id: " + nid, "parent: " + letter, "branch: " + bname,
             "status: " + node["status"]]
    if tests:
        lines.append("tests: [%s]" % ", ".join(tests))
    if nid in STARRED:
        lines.append("starred: true")
    lines += ["description: " + yq("Research map question %s, branch %s." % (nid, bname)),
              "created: " + CREATED, "syntaxMode: md", "---", "", gen_comment(fname), "",
              "[Research map](/tree) › [%s %s](/tree/%s) › %s" % (letter, bname, letter.lower(), nid), "",
              ]
    lines += ["**Status:** " + fix_links(node["status_text"]), ""]
    if nid in STARRED:
        lines += ["★ One of the three questions most else hangs on.", ""]
    if "↳" in " ".join(n["marks"]):
        lines += ["↳ This question needs its own sub-tree.", ""]
    if tests:
        lines += ["**Tests claims:** " + ", ".join(tests) + " " + CLAIMS_LINK + ".", ""]
    if deep:
        lines += deep_sections(n, nodes, titles, all_tests)
    else:
        lines += ["## Sub-questions", ""]
        lines += [sub_line(c) for c in n["children"]]
        lines += ["", LEGEND, "", "## What is known", ""]
        lines += ["- " + fix_links(k) for k in node["known"]]
        lines += ["", "## How to help", ""]
        lines += ["- " + fix_links(bold_id(f)) for f in node["first"]]
    lines += ["", "To take one on, say so on the [forum](https://forum.seedsofrenaissance.org/) or tell a steward.", "",
              "---", ""]
    nav = []
    if idx > 0:
        p = l2_all[idx - 1]["id"]
        nav.append("[← %s](/tree/%s)" % (p, p.lower()))
    nav.append("[Up: %s %s](/tree/%s)" % (letter, bname, letter.lower()))
    if idx < len(l2_all) - 1:
        nx = l2_all[idx + 1]["id"]
        nav.append("[%s →](/tree/%s)" % (nx, nx.lower()))
    lines.append(" · ".join(nav))
    lines += ["", "*" + VERSION + "*"]
    return "\n".join(lines) + "\n"


def branch_page(b, bi, branches, bq, l2, nodes, intro, notes):
    letter, bname, fname = b["letter"], b["name"], b["file"]
    counts = {}
    for n in l2:
        counts[nodes[n["id"]]["status"]] = counts.get(nodes[n["id"]]["status"], 0) + 1
    count_line = ", ".join("%d %s" % (counts[s], s) for s in STATUSES if s in counts)
    lines = ["---", "title: " + yq(bq), "id: " + letter,
             "description: " + yq("Research map branch %s, %s: %s" % (letter, bname, bq)),
             "created: " + CREATED, "syntaxMode: md", "---", "", gen_comment(fname), "",
             "[Research map](/tree) › %s %s" % (letter, bname), "",
             "| ID | Question | Status | Sub-questions |", "|---|---|---|---|"]
    for n in l2:
        deeper = sum(len(c["children"]) for c in n["children"])
        subs = "%d" % len(n["children"]) + (", with %d beneath" % deeper if deeper else "")
        lines.append("| [%s](/tree/%s) | %s | %s | %s |" % (n["id"], n["id"].lower(), n["text"],
                                                          nodes[n["id"]]["status"], subs))
    lines += ["", "%d questions: %s." % (len(l2), count_line), ""]
    if letter in DEEP:
        lines += ["## One level down", ""]
        for n in l2:
            lines.append("- **[%s](/tree/%s)** %s" % (n["id"], n["id"].lower(), n["text"]))
            lines += [sub_line(c, "  ") for c in n["children"]]
        lines += ["", LEGEND + " ★ marks the questions most else hangs on.", ""]
    intro_text = "\n".join(intro).strip()
    if intro_text:
        intro_text = re.sub(r" \(Beads `[^`]+`\)", "", intro_text)
        lines += ["## About this branch", "", fix_links(intro_text), ""]
    lines += ["## Notes from drafting", ""]
    for title in ("Long-list questions with no home", "Suggested changes to level two"):
        body = "\n".join(notes[title]).strip()
        lines += ["### " + title, "", fix_links(body), ""]
    lines += ["---", ""]
    nav = []
    if bi > 0:
        p = branches[bi - 1]
        nav.append("[← %s %s](/tree/%s)" % (p["letter"], p["name"], p["letter"].lower()))
    nav.append("[Research map](/tree)")
    if bi < len(branches) - 1:
        nx = branches[bi + 1]
        nav.append("[%s %s →](/tree/%s)" % (nx["letter"], nx["name"], nx["letter"].lower()))
    lines.append(" · ".join(nav))
    lines += ["", "*" + VERSION + "*"]
    return "\n".join(lines) + "\n"


# ----------------------------------------------------------------- main

def build():
    branches = [dict(letter=l, name=nm, file=f, n2=n2, n3=n3) for l, nm, f, n2, n3 in BRANCHES]
    all_ids, deep_ids = [], []
    parsed = []
    for b in branches:
        rel = "%s/%s" % (SRC_DIR, b["file"])
        try:
            lines = read(rel).splitlines()
        except OSError as e:
            fail("cannot read %s: %s" % (rel, e))
        bq, l2 = parse_tree(b["letter"], lines, b["n2"])
        intro, blocks, notes, titles = parse_blocks(b["letter"], lines)
        deep = b["letter"] in DEEP
        for title in ("Long-list questions with no home", "Suggested changes to level two"):
            if title not in notes or not "".join(notes[title]).strip():
                fail("%s: section %r missing" % (b["letter"], title))
        want = [n["id"] for n in l2]
        # in a DEEP branch a level-three question with sub-questions has its own block
        want3 = [c["id"] for n in l2 for c in n["children"] if c["children"]]
        if sorted(blocks) != sorted(want + want3):
            fail("%s: node blocks %s do not match tree ids %s" % (b["letter"], sorted(blocks), want + want3))
        nodes = {nid: parse_node(nid, blocks[nid], status_only_ok=deep) for nid in want}
        nodes.update({nid: parse_node(nid, blocks[nid]) for nid in want3})
        n3 = sum(len(n["children"]) for n in l2)
        if n3 != b["n3"]:
            warnings.append("%s: parsed %d level-three questions, expected %d" % (b["letter"], n3, b["n3"]))
        n4 = sum(len(c["children"]) for n in l2 for c in n["children"])
        if n4 != DEEP.get(b["letter"], 0):
            warnings.append("%s: parsed %d level-four questions, expected %d" % (b["letter"], n4, DEEP.get(b["letter"], 0)))
        for n in l2 + [c for n in l2 for c in n["children"]]:
            starred_in_tree = any("★" in m for m in n["marks"])
            if starred_in_tree != (n["id"] in STARRED):
                warnings.append("%s: star in tree is %s but expected %s" % (n["id"], starred_in_tree, n["id"] in STARRED))
        all_ids += want
        deep_ids += [c["id"] for n in l2 for c in n["children"]] if deep else []
        parsed.append((b, bq, l2, intro, nodes, notes, titles))

    expected = ["%s%d" % (b["letter"], k) for b in branches for k in range(1, b["n2"] + 1)]
    if all_ids != expected or len(all_ids) != sum(b["n2"] for b in branches):
        fail("level-two ids %s do not match the expected %d" % (all_ids, len(expected)))
    tests = parse_tests(set(expected) | set(deep_ids))
    tw = thesis_l2_wording()
    for b, _, l2, _, _, _, _ in parsed:
        for n in l2 + ([c for n in l2 for c in n["children"]] if b["letter"] in DEEP else []):
            t = tw.get(n["id"])
            if t is None:
                fail("%s: not found in the tree of thesis-and-tree.md" % n["id"])
            if t != n["text"]:
                # the thesis is the authority for the wording it draws
                warnings.append("%s: draft wording differs from thesis-and-tree.md; using the thesis wording.\n"
                                "    draft:  %s\n    thesis: %s" % (n["id"], n["text"], t))
                n["text"] = t

    pages = {}
    for bi, (b, bq, l2, intro, nodes, notes, titles) in enumerate(parsed):
        pages["%s.md" % b["letter"].lower()] = branch_page(b, bi, branches, bq, l2, nodes, intro, notes)
        for idx, n in enumerate(l2):
            # a question's claims: its own, plus (DEEP branches) those of its sub-questions
            own = list(tests.get(n["id"], []))
            if b["letter"] in DEEP:
                for c in n["children"]:
                    own += tests.get(c["id"], [])
            pages["%s.md" % n["id"].lower()] = node_page(
                b, n, idx, l2, nodes[n["id"]], sorted(set(own)), nodes, titles, tests)
    return pages, parsed


def main():
    try:
        pages, parsed = build()
    except ParseError as e:
        sys.stderr.write("build_nodes.py: PARSE FAILURE, nothing written.\n  %s\n" % e)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, content in sorted(pages.items()):
        with open(os.path.join(OUT_DIR, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    print("wrote %d pages to tree/" % len(pages))
    totals = []
    n4_total = 0
    for b, bq, l2, intro, nodes, notes, titles in parsed:
        n3 = sum(len(n["children"]) for n in l2)
        n4 = sum(len(c["children"]) for n in l2 for c in n["children"])
        totals.append(n3)
        n4_total += n4
        print("  %s: %d level-two, %d level-three%s" % (b["letter"], len(l2), n3,
                                                      ", %d level-four" % n4 if n4 else ""))
    print("level-three total: %d (%s); level-four total: %d" % (sum(totals), ", ".join(map(str, totals)), n4_total))
    st = {}
    for _, _, l2, _, nodes, _, _ in parsed:
        for n in l2:  # level-two questions only
            v = nodes[n["id"]]
            st[v["status"]] = st.get(v["status"], 0) + 1
    print("statuses: " + ", ".join("%d %s" % (v, k) for k, v in st.items()))
    for w in warnings:
        print("WARNING: " + w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
