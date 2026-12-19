---
title: "The thesis card: design"
description: "How each question in the research map states our current thesis, with two ratings: coherence (how far the wider group agrees) and confidence (how sure the core team is). Fields, scales, source format and a worked example (C4.1)."
created: 2026-12-19
---

# The thesis card: design

Agreed as a first pass by Rufus, 2026-12-19. Part of [Mapping our answers](../2631-mapping-our-answers.md). See the [mockup](https://claude.ai/artifact/CNGyGisP2ZUwuuezXbKKKX) for how it could look on a question page and on a branch page.

## 1. The card

Each question gets one card, shown at the top of its page under the heading "Our current thesis".

| Field | What goes in it | Limit |
|---|---|---|
| **Thesis** | Our current answer to the question as asked, stated so a critic could disagree. If we have none: "No thesis yet", and what is missing. | 2 sentences |
| **Coherence** | How far the wider group agrees with the thesis, on the scale below, plus one line on who disagrees. | level + 1 line |
| **Confidence** | How sure the core team is, on the scale below, plus one line on why. | level + 1 line |
| Rests on | The one to three pieces of ours the thesis is drawn from (paper and section). | 1 to 3 links |
| Strongest objection | The best case against, in the critic's voice, with a link if someone has made it. | 1 sentence |
| What would change our mind | The finding that would raise confidence or make us drop the thesis; point at sub-questions by id. | 1 to 2 sentences |
| Last reviewed | Who last checked the card against the sources, and when. "Not yet (AI draft)" until a person has. | name, date |

Coherence and confidence are kept apart on purpose. A thesis can be widely shared and still weakly founded, or held with care by the core team while the wider group is divided. Showing both is more honest than one score.

## 2. The scales

**Coherence: how far the wider group agrees.** The wider group is the research community: the stewards, members on calls, and active forum participants.

| Level | Meaning |
|---|---|
| contested | People hold clearly opposed views, and no side is a majority. |
| divided | Views are split, with a larger camp and a sizeable minority. |
| emerging agreement | Most who have taken part hold it; the dissent is named. |
| broad agreement | Nearly everyone who has taken part holds it. |
| consensus | No one who has taken part dissents, after the question was put openly. |

**Confidence: how sure the core team is.** Three levels, in words as the IPCC uses them, with no numbers.

| Level | Meaning |
|---|---|
| low | A plausible view, but little worked argument or evidence behind it yet. |
| medium | Argued in our own writing; some evidence; at least one serious objection not yet answered. |
| high | Argued, backed by evidence that could have gone against us, and the strongest objection answered in writing. |

Two rules:

- If the evidence cuts against the thesis, rewrite the thesis rather than keep it at low confidence.
- Until coherence has been checked with the group, show "not yet asked" rather than guess it.

Display: the card is dated and named, uses words with a small bar, and avoids traffic-light colours. Questions with no thesis say so plainly, so the gaps show.

## 3. Where the card lives

In the branch drafts (`projects/2627-research-map/tree/*.md`), one new field in each question block, straight after Status:

```markdown
- **Status:** (as now)
- **Thesis:** Our current answer, in one or two sentences.
  - Coherence: emerging agreement. Who disagrees, in a line.
  - Confidence: medium. Why, in a line.
  - Rests on: [Paper 3](url), the thesis section; claim T2.
  - Strongest objection: one sentence. ([who makes it](url))
  - What would change our mind: ... (C4.1.1, C4.1.6).
  - Last reviewed: not yet (AI draft, 2026-12-19).
- **What is known:** (as now)
- **Good first questions:** (as now)
```

With none: `- **Thesis:** No thesis yet. What is missing, in a sentence.`

Generator (`scripts/tree/build_nodes.py`), to do when the first cards go in: add `Thesis` to the field pattern and fields dict in `parse_node`, make it optional, split sub-bullets on the first ": " after a known label (links contain colons), and render the card as a box under the page title. The branch pages get a table: question, thesis in short, coherence, confidence.

The existing Status words ("argued", "evidence gathered" and so on) stay for now. Whether to rename or retire them once cards exist is an open choice.

## 4. Worked example: C4.1

```markdown
- **Thesis:** Views and values and the outer structures shape each other, so there is no simple "first". But views and values are the deeper layer, and the point of most leverage.
  - Coherence: not yet asked.
  - Confidence: medium. Argued at length in our papers, with three case studies; no cases coded for what moved first, and the objection below is not answered in writing.
  - Rests on: [From Polycrisis to Metacrisis](https://seedsofrenaissance.org/papers/metacrisis) (Paper 3), the thesis section: collective worldviews "lie at the root of systemic failures", and "structures and behaviours likewise shape worldviews"; claim T2 in [the claims table](../thesis-and-tree.md#3-our-current-answers-as-claims).
  - Strongest objection: "Culture follows technology, energy and institutions. Fix prices and rules, not worldviews." (the view of most classic social theory, that material conditions and not culture drive change, as reported in our [pre-survey](https://lifeitself.org/blog/social-paradigm-shifts-a-pre-survey-of-the-literature); C4.1-o)
  - What would change our mind: a casebook of past shifts showing tools or institutions moving before views in most cases (C4.1.1), or no sign of what we would expect if culture were a driver (C4.1.6).
  - Last reviewed: not yet (AI draft, 2026-12-19).
```

The mockup shows "emerging agreement" for coherence as an illustration only.

## 5. Open choices

1. **Who rates coherence?** Recommended: the stewards, at a call, until there is a lighter way (for example a forum poll per question).
2. **Who signs confidence?** Recommended: one named member of the core team per card; a second for "high".
3. **The old Status words.** Recommended: keep them until the C pilot's cards are up, then decide whether the card replaces Status.
