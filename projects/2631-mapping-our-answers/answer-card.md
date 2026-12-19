---
title: "The answer card: design"
description: "Design for stating our current answer to each question in the research map: the card's fields, the rating scale, where it lives in the source files, and one worked example (C4.1)."
created: 2026-12-19
---

# The answer card: design

Draft for Rufus, 2026-12-19. Part of [Mapping our answers](../2631-mapping-our-answers.md). Nothing here is built yet.

## 1. The card

Each question block already has a **Status** (a level plus a sentence saying why) and a **What is known** list. The card adds one field, **Answer**, with three lines under it.

| Line | What goes in it | Limit |
|---|---|---|
| **Answer** | Our current conjecture. It answers the question as asked, and a critic could disagree with it. If we have none: "none yet", and what is missing. | 2 sentences |
| Strongest objection | The best case against, in the critic's voice, with a link if someone has made it. | 1 sentence |
| Would move it | What finding would raise the level, and what would make us drop or change the answer. Point at sub-questions by id. | 1 to 2 sentences |
| Checked | Who last checked the card against the sources, and when. "Not yet" for an AI draft. | name, date |

Two things say how we stand, and they are kept apart:

- **How sure we are** lives in the wording of the Answer: "mostly", "probably", "we suspect".
- **How tested it is** is the level, which is the Status word. There is no separate confidence field.

Changes from the brief's list: "sources" is not a card line (mark one to three items in "What is known" with "(basis)" instead); "what would raise confidence" becomes "would move it", asked both ways; "Checked" is new.

Cards go on 36 blocks: the level-two questions in A, B, D and E, the level-three questions in C that have a block, and C3. C1, C2 and C4 get no card and no Status word; they show the spread of their children ("3 argued, 1 no answer yet").

A volunteer should manage a card in an hour. That assumes the claims in our papers are already tagged to the question, which is the next pilot step.

## 2. The scale

The level rates **how far the answer has been tested**, not how likely it is to be true. Rate at the highest level whose test is met, with all the tests below it met too.

| Level | Test (yes or no) |
|---|---|
| **no answer yet** | We cannot write an answer that any member would put their name to. |
| **hunch** | A named member says this is their view. The source is a call, a chat or a forum comment, not a reasoned piece. |
| **argued** | There is a published paper, essay or post by a member that gives reasons for it. |
| **evidence gathered** | There is also a write-up of evidence that could have come out against the answer (cases that include failures, data, outside studies), and a written reply to the strongest objection. |
| **settled for now** | All of that, and someone outside the group who knows the field has reviewed it, and we know of no objection left unanswered. Dated. Any new objection reopens it. |

Two rules help two raters agree:

- Every test is "can you link to it?", so a dispute is settled by producing the link.
- If the evidence cuts against the answer, rewrite the answer to what the evidence supports. Do not keep the answer and lower the level.

Does a scale read as too certain? This one should not: it describes work done, in words, and most cards will say "hunch" or "argued", where the papers state these views without any rating.

Display: head the box "Our working answer", dated; no traffic-light colours.

Borrowed from the IPCC (confidence in words, kept apart from likelihood in numbers) and GRADE (fixed tests for moving a rating up or down).

## 3. Where the card lives

In the branch drafts (`projects/2627-research-map/tree/*.md`), one new field in each question block, straight after Status:

```markdown
### C4.1: Do views and values drive the rest, or follow? ★

- **Status:** argued. Why this level, in a sentence or two.
- **Answer:** The conjecture, in one or two sentences.
  - Strongest objection: one sentence. ([who makes it](url))
  - Would move it: up if ...; down if ... (C4.1.1, C4.1.6).
  - Checked: not yet (AI draft, 2026-12-19).
- **What is known:**
  - [Paper](url): what it says. (basis)
  - (the rest as now)
- **Good first questions:**
  - (as now)
```

With no answer: `- **Answer:** none yet. What is missing, in a sentence.`

Generator (`scripts/tree/build_nodes.py`), not done here: add `"Answer": []` to the fields dict and the field pattern in `parse_node`, and exempt it from the required check (today an unknown field stops the build). Split each sub-bullet on the first ": " after a known label, since links contain colons. Renaming "untouched" and adding "hunch" changes `STATUSES` and every source file together.

## 4. Worked example: C4.1

```markdown
- **Status:** argued. The metacrisis paper argues it and illustrates it with three case studies (climate, AI, populism). It has not been tested against rival accounts, and no cases have been coded for what moved first.
- **Answer:** Mostly drive. Shared worldviews are the root that institutions and technologies are built on, though those structures feed back and reinforce them, so it is not a one-way chain.
  - Strongest objection: "Culture follows technology, energy and institutions. Fix prices and rules, not worldviews." (the economist, in the [alternative tree](../tree-alternative.md), link 2)
  - Would move it: up if a casebook of past shifts shows views moving before tools or institutions in most cases (C4.1.1), and we have checked what we would expect to see if culture were not a driver (C4.1.6). Down, or a changed answer, if views mostly followed.
  - Checked: not yet (AI draft, 2026-12-19).
- **What is known:**
  - [From Polycrisis to Metacrisis, full essay](https://github.com/life-itself/papers/blob/main/metacrisis/essay.md): collective worldviews "lie at the root of systemic failures"; it adds that "structures and behaviours likewise shape worldviews". (basis)
  - Claim T2 in [the claims table](../thesis-and-tree.md#3-our-current-answers-as-claims): views and values are "the foundations of a civilisation and the hardest part to change". (basis)
  - (the rest as now)
```

Notes:

- **Level.** "Argued" by the tests: a published paper gives reasons (yes); evidence that could have gone against us, and a written reply to the economist (no).
- **Four causes.** The C4 page calls this "the model of four causes" (culture, institutions, technology, environment). That phrase is not in the essay, so the card does not use it.
- **Unread sources.** The C4 page also lists The New Culturology and Primacy of being. I did not read them, so they are not marked as basis.

## 5. Open choices for Rufus

1. **One scale or two?** Recommended: one. The Status word is the level and it rates the Answer; the Status sentence says why. The other option is to keep Status as "how much work is done" and add a separate confidence word. That gives two ratings that mostly move together, and doubles what a rater must judge.
2. **Which words?** Recommended: no answer yet, hunch, argued, evidence gathered, settled for now. They describe work, which is what avoids false certainty. Either way, all 39 existing statuses must be re-rated against the new tests; some will drop (C1.1 is "evidence gathered" today on a survey of frameworks). The other option is the brief's wording (hunch, argued, some evidence, well supported), which leans towards "how true".
3. **Who signs a card?** Recommended: one named person can mark a card "Checked" up to "argued". "Evidence gathered" needs a second person. "Settled for now" needs the stewards plus an outside reviewer.
