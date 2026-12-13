---
title: Research site redesign
type: project
description: Redesign research.seedsofrenaissance.org so it says what the group is for, shows current work and gives each visitor a clear next step, as part of Seeds of Renaissance.
created: '2026-12-13'
owner: rufus
status: in-progress
phase: shaping
parent: life-itself-research
tracker: beads
beads:
- sorr-4jw
- sorr-l57.35
- sorr-l57.36
start: 2026-12-13
done_when:
- item: "Rufus has picked a structure and a look from the brief page."
- item: "From the home page a newcomer can say what the group is for, and reach the next Friday call and the Substack in one click."
- item: "Current projects and publications are one click from home, and a hand-made kanban roadmap page is linked from it."
- item: "The research map has a slot it can fill later without a layout change."
- item: "Checked on desktop and phone, no existing URL broken, and merged to main (which publishes) on Rufus's yes."
status_notes:
- "2026-12-13 — Started by a side session at Rufus's request. Brief, mood board and three structure sketches drafted; Rufus chose A with some front door, and asked for a more intellectual, edgier take on the SoR look. Round 2: Rufus chose Notebook with more colour. Launched 13 Dec 2026: home, kanban roadmap, join, contribute, papers. Post-launch fixes tracked in Beads under sorr-4jw. Folds in sorr-l57.35 (landing page) and sorr-l57.36 (roadmap page)."
---

# Research site redesign

Planning: brief (draft 2026-12-13) > mood board and job (done, round 1) > look specimens (done, Notebook) > build (on the branch, for review) > build on branch `claude/site-redesign-6b60ef` > merge on Rufus's yes


Beads: `sorr-4jw`, also covering `sorr-l57.35` (landing page clear on purpose and where to look), `sorr-l57.36` (roadmap page) and the old Substack links (`sorr-l57.29`). Branch: `claude/site-redesign-6b60ef`. Visual brief page (play-back, before, mood board, structure sketches): [design/index.html](2628-research-site-redesign/design/index.html), also published as a private artifact for review. The design folder is not published on the site (it holds screenshots of other sites).

## Goal

The site makes plain in a few seconds what the SoR research group is for, shows what it is working on and has made, and gives each kind of visitor one clear next step. It reads as part of Seeds of Renaissance.

## Who it's for, and what each needs

| Visitor | Arrives from | Needs |
|---|---|---|
| SoR member curious about research | SoR site, a call, the forum | What the group does, the next Friday call, how to join |
| Possible contributor | A post, a friend | Which questions and projects need help, and a first small task |
| Outside reader | Search, a paper, Substack | What the group is for, what it has published, who is behind it |
| The group itself (stewards, members, agents) | Bookmarks | Charter, purpose, history, project pages: the reference base |

## What's fixed

- Flowershow, published from this repo; `layout: plain` and Tailwind for designed pages, `custom.css` for the theme (premium plan).
- The front door already exists: [seedsofrenaissance.org/research](https://seedsofrenaissance.org/research) is live (pitch, papers as covers, stewards, next call from Luma), built in `sor-website`. This site should not duplicate it.
- From the web LTP (26 Oct 2026, `projects/2026-10-research-community/`): Substack (now sorresearch.substack.com) is research's front of house for new writing; the SoR site's /research page is the way in from SoR (`sorr-l57.26`, not this work); this repo is the working base and reference.
- Brand: the SoR design system (`life-itself/design/sor-design-system`) and its two Flowershow styles: the SoR style (flagship pages) and the research house style (reading pages, Inter). Decision there (2026-10-31): landing pages sit closer to the SoR style. No new identity.
- Not edited here: `projects/2627-research-map*` (its own session) and `purpose-ltp/` (another session). The site leaves a slot for the map.

## Scope

In: home page; navbar and footer (`config.json`, fixing the old Substack link); a "Now" index of current projects; a hand-made, kanban-style roadmap page (Excalidraw's roadmap as the reference; tasks stay in Beads, the page is a curated public view: `sorr-l57.36`); a publications index; a join and contribute page; tidy the About cluster; a slot for the research map; theme CSS.

Out: rewriting the purpose, charter or history; building the map; Substack; the SoR /research page; redirects for old research sites.

## Done-check

1. Rufus has picked a structure and a look from the brief page.
2. From the home page a newcomer can say what the group is for, and reach the next Friday call and the Substack in one click.
3. Current projects (AI sense-making, Thinking well together, research map) and the publications are one click from home.
4. The map slot exists and the map can fill it without a layout change.
5. A roadmap page, kanban style, is linked from the landing page.
6. Checked in a browser on desktop and phone; no existing page URL breaks.
7. Merged to main on Rufus's yes. This repo publishes on push, so merging is publishing.

## Open questions for Rufus

1. **What the site is for.** A: the room behind the door (purpose in two sentences, then signposts to SoR /research, Substack, the questions, the roadmap and joining, then the work itself). B: a second front door copying SoR /research. C: a members' dashboard. Recommended: A, as the web LTP decided and as `sorr-l57.35` asks.
2. **Mood board.** Reactions, and any research-group sites he likes.

## Decisions and feedback

- 2026-12-13, Rufus on the first brief page:
  - Job: "this is room behind the door but also a second front door to some extent ... the page on the main site is more for people joining in". So: option A, with enough of a front door for readers who land here first.
  - Look: draw on the SoR design system, but "SoR does have quite an arty feel, and I wonder whether we want a bit more of the intellectual, edgy end". Look at wisdomandai.org (repo `ai-wise`, `site/`), already SoR-like and fully on Flowershow, which could be borrowed directly, and at the mock-ups in the design repo.
  - Mood board: "i like longnow quite a bit and the hand drawn feeling"; collectiveaction.fyi "so-so".
  - Roadmap page: Excalidraw's roadmap "got a bit complex and maybe obsidian roadmap is now better".

- 2026-12-13, Rufus on round 2: go with Notebook, but with more colour ("feels a bit too quiet / dull... compared to e.g. meaning alignment"), from stronger pictures such as the SoR vision page's (the anatomical body) and Meaning Alignment-style paper covers. No Polyamine ("too arty"). Hero: "We're working out how a civilizational renaissance could come about" (alternative: "deep civilizational renewal"). Roadmap as a left-to-right kanban. From David: show research questions coupled to action. The site should cover: front door to some extent; what we've shipped; what's happening (events, meetings); how to join in and meet; how to contribute; governance, about and purpose in more detail; some history and credibility (about ten years).

## Build (branch claude/site-redesign-6b60ef)

- `custom.css`: research house style (from `life-itself/design/research-flowershow-theme`, accent changed to SoR red) plus a Notebook layer. Restora and Apfel Grotezk load from seedsofrenaissance.org/fonts (licensed; open CORS there), so no font files are in this public repo. `js/house.js` (footnote cards, contents rail) loads through `config.json` `head`.
- `README.md` (home, `layout: plain`): hero with the anatomical plate; since-2016 line; papers as covers; "From question to action" (six questions from `question-map.md`, each with the paper that answers it and the project under way); Now and Friday calls; purpose band on Spoor's sun; Join in and Contribute cards; About, stewards and a ten-year timeline. First built from a scratch template; since 13 Dec other sessions edit it directly, so `README.md` is the only source: edit it by hand (raw HTML: 2-space indent, no blank lines between elements). The question tree is a static SVG from `scripts/tree_svg.py`.
- `roadmap.md` (`layout: plain`): kanban, Ideas, Next, In progress, Shipped; cards name the question they serve.
- `join.md`, `contribute.md`, `papers.md`: inner pages (old home page content moved here: FAQs, session scheduling, earlier projects, talks). `discovery-calls.md` renamed in text to Friday calls (URL kept).
- Pictures: `assets/img/site/` (public domain, from the SoR vision page; `CREDITS.md`), `assets/img/papers/` (SoR covers), `assets/img/people/` (stewards).
- Local preview: `_preview-home.html`, `_preview-roadmap.html` (git-ignored) wrap the plain pages with `custom.css`; serve the repo root with `python3 -m http.server`.

- 2026-12-13, after a fresh critique of the build: rebased on main and rebuilt "From question to action" on the six branches of the new research map (`/tree`), each with the paper that answers it and what's under way or open; Paper 7 (coming) added; Now merged into that section; purpose band moved up after the papers; Friday calls, Join in and Contribute in one row; sun band darkened for contrast; small red text darkened (#b51914); roadmap columns get picture headers, branch tags and paper covers, and match main's purpose LTP status. Nav: Research map · Roadmap · Papers · Join in · Contribute · About · Substack.

- 2026-12-13, Rufus: roadmap headers should run seed → pot → growing → field (drawn as SVGs, `assets/img/roadmap/`); roadmap card titles and column notes in the plain sans; body plate out of the hero, research map in (to be replaced by Rufus's designed map image); "working out" too strong, so "exploring". Rebirth vs renaissance: the design system (`voice.md`) says rebirth on headlines; a plain-reader test (Fable) ranked "civilisational renaissance" first and found "rebirth" sounded religious. Kept renaissance for now; open. "Ship it": merged to main and live 13 Dec (effba9d), with live-render fixes (Flowershow hides a plain page's first h1 and adds anchor icons to h2s; theme navbar is uppercase).

## Notes for the build

- Voice: drop "para-academic" (the SoR /research brief's voice rules rule it out).
- Calls: `discovery-calls.md` says "most Fridays"; a `.md` page can't run scripts, so link to the Luma calendar or SoR /research for the next call rather than showing it live.
- Joining: use the purpose LTP's ladder (anyone comments, visible contributors, Fellows, Fellows publish), and say where it isn't built yet.
- "A first small task" needs a source: `sorr-cn9` (list of small newcomer tasks) or open branches of the map.
- Before changing anything, save a list of current URLs and link-check it after.
- Critique of the first draft (subagent, 2026-12-13) shaped the current brief page: front door already live, captions corrected, Antikythera dropped, page cut to two questions.
