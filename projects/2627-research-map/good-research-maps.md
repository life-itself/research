---
title: What does a good research map look like?
created: 2026-12-13
---

# What does a good research map look like?

Note for Beads `sorr-0mu.4`, branch 1 of the [research map brief](../2627-research-map.md). Written by AI on 2026-12-13, not yet reviewed by Rufus. Based on pages I actually opened, listed below with what I could and could not read.

## Bottom line

- Almost no good research map is a deep, strict issue tree. Most are two levels: themes, then questions or gaps. The ones that work add a thin layer on each item (status, links, how to help) rather than more depth.
- Rufus's lean mostly holds, with three changes. Use a tree of questions (not a hypothesis tree) for the skeleton. Keep a working answer on each node. Do not insist on strict MECE splits.
- A tree cannot show cross-links or shared sub-questions. Every example that handles this uses tags, "see also" links or a second view, not a more complex tree. Plan for that from day one.
- Priority and position are best kept apart. The examples that rank (80,000 Hours, JLA Top 10) rank in a separate list or tier. The tree says what exists. A priority flag says what the core team wants now.
- Newcomer entry points are the weak spot nearly everywhere. Only a few examples name them (80,000 Hours "how to help", Convergent's contribution form, Polymath threads). We can do better with a "good first question" flag.
- Few maps start from a full theory of change. They start from a short stance (GPI's longtermism paradigm, ARIA's thesis per opportunity space) and then list questions. A one-page stance, not a full goal tree, is enough.
- Recommended: a question tree, 6-8 areas, 2-3 levels, one markdown file per node with a fixed template, cross-links and flags as metadata. Confidence: medium-high on the form, medium on the node template (untested with real users).

## Examples

Format: unit / shape / what a node shows / who for / upkeep.

1. **Global Priorities Institute research agenda v2.1 (2020).** Unit: broad research theme, then bullet questions under it. Shape: two-section tree (longtermism paradigm; general issues), 8 themes each, plus appendices. A node shows the argument for why the theme matters, discipline-tagged questions, existing literature, informal reading. It says the themes are not yet paper-sized questions. For academics who might collaborate. Upkeep: dated versions (2017, 2019, 2020), later split into philosophy, economics and psychology agendas; GPI closed in July 2025 (from search results). It opens with a stated paradigm. [PDF](https://globalprioritiesinstitute.org/wp-content/uploads/GPI-research-agenda-version-2.1.pdf)
2. **80,000 Hours problem profiles.** Unit: a problem area. Shape: ranked list in tiers. A node shows why it is ranked where it is, how to help, and the author's top uncertainties. For people choosing careers. The page does not say how it is kept current. I could not confirm a fixed scale/neglectedness/tractability template from the page, though it names those criteria. [Link](https://80000hours.org/problem-profiles/)
3. **Concrete Problems in AI Safety (2016).** Unit: a practical research problem (five of them). Shape: short list in three groups by where the problem comes from (wrong objective, costly-to-evaluate objective, bad behaviour while learning). Read from the abstract only. For ML researchers. A one-off paper. [arXiv](https://arxiv.org/abs/1606.06565)
4. **Open Problems in Technical AI Governance (2024).** Unit: open problem. Shape: a taxonomy and "incomplete catalog". From the abstract only; I could not see how the taxonomy is built. [arXiv](https://arxiv.org/abs/2407.14981)
5. **Hilbert's problems (1900).** Unit: a sharp, named problem (23). Shape: flat numbered list. Each has a status now, per Wikipedia: resolved, controversial, unresolved or too vague. Served the whole field of mathematics. Never updated by Hilbert; status was added by others over a century. Smale's 18 problems, written later, had far less influence. [Wikipedia](https://en.wikipedia.org/wiki/Hilbert%27s_problems)
6. **Polymath projects.** Unit: one hard problem, split into parallel threads. Shape: blog posts with comment threads plus a hub and wiki; Polymath1 split into a combinatorial-proof thread and a bounds thread. Open to anyone; over 40 contributed to the first. No formal tracker; organisers announced progress. [Wikipedia](https://en.wikipedia.org/wiki/Polymath_Project)
7. **3ie evidence gap maps.** Unit: a study placed in a cell. Shape: matrix of interventions by outcomes. Cells show studies and links; empty cells are gaps; busy cells without a recent review are flagged; reviews carry a confidence rating. For development funders and researchers. Maps are re-issued years apart (a food security map from 2022, updated 2024). [Link](https://www.3ieimpact.org/evidence-hub/evidence-gap-maps)
8. **Convergent Research Fundamental Development Gap Map.** Unit: an R&D gap, with capabilities grouped under it. Shape: database with field, gap, keyword and graph views; 20 fields. Each capability lists active groups, funding, literature, roadmaps, essays, technology seeds and people. Says it is illustrative, not prioritised; urgency attributes may come later. Anyone can submit via a form. I read the prototype copy, not an official page. [Link](https://notion-db-prototype.netlify.app/about)
9. **Forecasting Research Institute conditional trees (2023).** Unit: a forecastable event. Shape: tree (a simplified Bayesian network) from one ultimate question. Each node shows a short title, question ID and probability; links show how much one event shifts the next. Built by interviewing 21 experts, with superforecasters giving the numbers. Experts picked two to five indicators each. The one example I read is one-off, and I read only the first 100,000 characters of the report. [PDF](https://www.forecastingresearch.org/s/AIConditionalTrees.pdf)
10. **Open problems in ageing science (2025), "100 open problems".** Unit: an open question. Shape: flat list grouped into four topics (mechanisms, model organisms, biomarkers, interventions). Questions came from community submissions plus a workshop, then text mining checked how much literature each has, to show crowded and neglected ones. Hosted on a website described as a living resource, but the abstract gives no update process and I could not open the site. [arXiv](https://arxiv.org/abs/2507.18602)
11. **ARIA opportunity spaces.** Unit: a space, framed as an important, underexplored problem plus capabilities that could address it. Shape: spaces with programmes beneath them. Each listing shows a summary, programme count and link. The page does not show what a programme thesis contains. [Link](https://www.aria.org.uk/opportunity-spaces/)
12. **Our World in Data topics.** Unit: topic (126). Shape: 10 broad headings over flat topic lists; some topics sit under more than one heading, so the grouping overlaps on purpose. Newcomers get popular pages, long-run charts and short data insights. This is a wiki-style structure, not a research map. I only read the home page. [Link](https://ourworldindata.org/)
13. **James Lind Alliance Priority Setting Partnerships.** Unit: a treatment uncertainty put by patients, carers and clinicians. Shape: long list narrowed to a Top 10 by survey and a one-day workshop. The Top 10 is published to steer funders. A review warns the list alone does not guarantee action. Oxford grouped 515 priorities from 51 partnerships into seven themes. I could not open JLA's own pages or the papers; this is from search excerpts only. [Search source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11187853/)

Also read: Wikipedia on [issue trees](https://en.wikipedia.org/wiki/Issue_tree), which separates diagnostic ("why") from solution ("how") trees, requires MECE branches, and does not define a hypothesis tree.

## 1. Design choices that matter

| Choice | What the good examples do |
|---|---|
| Unit | A question or a gap, not a topic. GPI admits its themes are too broad and need turning into questions. Hilbert and the ageing list use sharp questions. The 80,000 Hours and ARIA units are problems, which suits choosing a career or a fund, not finding things out. |
| Shape | Shallow tree or flat list in groups. Only one example (OWID) allows a node in two groups. Matrices (3ie) and graphs (Convergent) are used when the aim is to show where evidence is missing. |
| Node contents | The richest nodes carry why it matters, what is known (literature, status), who is working on it and how to help. GPI and Convergent do this; Hilbert's list got status only later. The poorest are bare lists. |
| Priority | Kept apart from structure. 80,000 Hours tiers; JLA votes a Top 10; Convergent says it is not prioritised and may add urgency later; the ageing list uses literature counts to show neglect. |
| Entry points | Rare. 80,000 Hours gives "how to help" per profile; Convergent gives a submission form; Polymath gave open threads; OWID gives popular pages. No example flags "good first question" explicitly. |
| Upkeep | Weak across the board. Most are dated versions (GPI, 3ie, Concrete Problems). The "living" ones (ageing site, Polymath) did not state a process in what I read. This is the real gap our map can fill with AI. |

## 2. Which structure fits

- **Issue tree (question tree).** Strengths: complete by design, so gaps show; each node is answerable; fits Rufus's habit and the scq skill. Weaknesses: MECE splits are hard for a fuzzy inquiry and can give false precision; a question belongs in one place only. Fits: the skeleton of an inquiry.
- **Hypothesis tree.** Strengths: forces a view, so it speeds work and shows what would change our mind. Weaknesses: presupposes answers we lack; lets the first guess steer; I found no research map built this way, only forecasting trees where the "hypotheses" are measurable events. Fits: later, on branches where the team already has a view. Use it as a field on a node, not as the whole structure.
- **Goal tree (LTP/theory of change).** Strengths: shows what must be true for a goal to be reached; good for deciding actions. Weaknesses: it maps what to do, not what to find out; it is slow to build and contested. Fits: the top of our map, where the second renaissance vision is a goal. I found no research map in the sample built on one.
- **Evidence-gap matrix.** Strengths: shows empty cells at once. Weaknesses: needs two clean axes and a body of studies to place; we do not have either yet. Fits: a later view over a mature area.
- **Graph.** Strengths: handles cross-links and shared sub-questions natively. Weaknesses: hard to read and to onboard; becomes a hairball; no natural order for a newcomer. Fits: as a second view generated from the tree plus links.

Where a tree falls short and the usual fixes: a question that sits under two branches gets one home plus a "see also" link; shared sub-questions become their own node linked from several parents; tags run across the tree (OWID lets a topic sit under two headings); a graph or matrix view is generated from the same data. Keep the links in the node files so AI can maintain them.

My honest verdict on the lean: a tree is right as the default, but "issue tree" is more rigour than the examples show. Use loose splits that are labelled as such, and let the cross-links do the work MECE cannot.

## 3. Theory of change first, or straight to questions?

The sample says: light framing, then questions.

- GPI puts its stance up front (the longtermism paradigm, a zero discount rate) and then lists themes. It is one section, not a full model.
- ARIA frames each opportunity space as a problem and the capability that could address it, so there is a thesis per space.
- Concrete Problems groups its five problems by where they come from, a small taxonomy and not a causal model.
- Hilbert, the ageing list, Polymath and the gap map go straight to questions or gaps.
- I found none that built a full goal tree first.

Read for us: write a one-page stance (the second renaissance vision and how, from the first two white papers), use it to pick the top-level areas, and treat "does the stance hold?" as a branch of the map itself. This matches the brief's "off the table: a full LTP first".

## 4. Recommended form

**Proposal: a question tree with a node file per question.**

- Top: the inquiry question and a one-page stance. Then 6-8 areas, traced to the white papers. Then 2-3 levels of questions, each answerable by looking something up, asking someone or a small study. Splits are loose, not strict MECE.
- One markdown file per node, generated into a tree page, a flat list and a graph view. Cross-links and tags live in the file.
- Node template, every node shows:
  - Question (one sentence, answerable) and its parent.
  - Status: open, partly answered, or answered. If answered, the working answer.
  - Working hypothesis, if anyone has one (optional).
  - What is known: three to five links with a one-line gloss each.
  - Why it matters, tied to the vision or how.
  - Priority: core team flag (now, next, later) with date and who set it.
  - Who is on it (owner or group) and last touched.
  - How to help: a good-first-question flag, the smallest useful contribution, and where to post (forum thread).
  - Links: see-also nodes, sub-questions, wiki page, forum thread.
- Upkeep with AI: a weekly pass that reads new forum posts and call harvests, proposes new nodes, status changes and links as a pull request, and a steward approves. Each node carries a last-reviewed date so stale ones surface.
- Why: it keeps the gap-showing of a tree, adds the status and entry-point fields that the best examples have in pieces, keeps priority apart from structure, and maps one node to one wiki page and one forum thread. Confidence: medium-high.

**Alternative: a themed list plus a published Top 10.**

- 6-8 themes (GPI style), each with 5-10 questions in a flat list, and a voted Top 10 across the whole map (JLA style).
- Why: much faster to build by 2026-12-17, easier for newcomers, and the Top 10 gives the core team a clear priority. But completeness is harder to check, sub-questions cannot nest, and it is harder to structure a wiki from it. Choose it if the tree stalls on the first pass. Confidence: medium.

## What I could not read

- The JLA's own pages and guidebook (403) and the JLA papers on PMC (verification page); the JLA entry rests on search excerpts.
- Open Philanthropy research-question lists: the EA Forum post gave 429 and the Open Philanthropy page gave 403; I only saw search excerpts and did not cite them.
- Arbital (404), McKinsey/Minto hypothesis-tree page (timeout), Metaculus project pages and the longevityknowledge.app site (certificate error); the GPI web version (404).
- The EA Forum conditional trees post (429); I used the FRI PDF instead, and only its first 100,000 characters.
- Full text of Concrete Problems, the technical AI governance paper and the ageing roadmap: abstracts only. ARIA programme theses: not shown on the page I read.
