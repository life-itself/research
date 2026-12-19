#!/usr/bin/env python3
"""Check that roadmap.md matches Beads.

Convention:
- A bead (usually an epic) that belongs on the public roadmap gets the label `roadmap`.
- Its card in roadmap.md carries `data-bead="<id>"`. Card text stays hand-written.
- The card's column must match the bead's status:
    deferred    -> Ideas
    open        -> Ideas or Next
    in_progress -> In progress (blocked too)
    closed      -> Shipped

Cards without data-bead are fine (things not tracked in Beads).
A labelled bead whose parent is also labelled is skipped: children inherit labels.

Usage: python3 scripts/roadmap_check.py   (from the repo root; exits 1 if anything is off)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROADMAP = Path(__file__).resolve().parent.parent / "roadmap.md"
COLUMNS = {"kb-ideas": "Ideas", "kb-next": "Next", "kb-now": "In progress", "kb-done": "Shipped"}
ALLOWED = {
    "deferred": {"Ideas"},
    "open": {"Ideas", "Next"},
    "in_progress": {"In progress"},
    "blocked": {"In progress"},
    "closed": {"Shipped"},
}


def cards_by_bead(text):
    """Return {bead_id: column name} from roadmap.md."""
    found = {}
    # Split on column openings; each chunk runs to the next column.
    parts = re.split(r'<div class="kb-col (kb-[a-z]+)">', text)
    for cls, chunk in zip(parts[1::2], parts[2::2]):
        col = COLUMNS.get(cls, cls)
        for bead in re.findall(r'data-bead="([^"]+)"', chunk):
            if bead in found:
                print(f"DUPLICATE  {bead} has cards in {found[bead]} and {col}")
            found[bead] = col
    return found


def beads(*args):
    out = subprocess.run(["bd", "list", "--all", "--json", "--limit", "0", *args], capture_output=True, text=True, check=True).stdout
    return {b["id"]: b for b in json.loads(out or "[]")}


def main():
    cards = cards_by_bead(ROADMAP.read_text())
    labelled = beads("--label", "roadmap")
    # Children made with --parent inherit their parent's labels; only the parent needs a card.
    labelled = {k: v for k, v in labelled.items() if v.get("parent") not in labelled}
    problems = 0

    for bid, b in sorted(labelled.items()):
        col = cards.get(bid)
        if col is None:
            print(f"MISSING    {bid} [{b['status']}] {b['title']} — labelled roadmap, no card in roadmap.md")
            problems += 1
        elif col not in ALLOWED.get(b["status"], set()):
            want = " or ".join(sorted(ALLOWED.get(b["status"], {"?"})))
            print(f"COLUMN     {bid} [{b['status']}] {b['title']} — card is in {col}, should be {want}")
            problems += 1

    for bid, col in sorted(cards.items()):
        if bid not in labelled:
            print(f"UNLABELLED {bid} — card in {col}, but the bead lacks the roadmap label (or does not exist)")
            problems += 1

    if problems:
        print(f"\n{problems} problem(s). Fix the card's column, the bead's status, or the label.")
        sys.exit(1)
    print(f"Roadmap matches Beads: {len(labelled)} labelled bead(s), all with cards in the right column.")


if __name__ == "__main__":
    main()
