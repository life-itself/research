---
title: research.seedsofrenaissance.org redesign: brief
status: draft, for Rufus's review (2026-12-13)
---

# research.seedsofrenaissance.org redesign: brief

Beads: `sorr-4jw`. Branch: `claude/site-redesign-6b60ef`. Visual brief page (play-back, before, mood board, structure sketches): `index.html` in this folder, published as an artifact.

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
- From the web LTP (26 Oct 2026, `projects/2026-10-research-community/`): Substack (now sorresearch.substack.com) is research's front of house for new writing; the SoR site's /research page is the way in from SoR (`sorr-l57.26`, not this work); this repo is the working base and reference.
- Brand: the SoR design system (`life-itself/design/sor-design-system`) and its two Flowershow styles: the SoR style (flagship pages) and the research house style (reading pages, Inter). Decision there (2026-10-31): landing pages sit closer to the SoR style. No new identity.
- Not edited here: `projects/2627-research-map*` (its own session) and `purpose-ltp/` (another session). The site leaves a slot for the map.

## Scope

In: home page; navbar and footer (`config.json`, fixing the old Substack link); a "Now" index of current projects; a publications index; a join and contribute page; tidy the About cluster; a slot for the research map; theme CSS.

Out: rewriting the purpose, charter or history; building the map; Substack; the SoR /research page; redirects for old research sites.

## Done-check

1. Rufus has picked a structure and a look from the brief page.
2. From the home page a newcomer can say what the group is for, and reach the next Friday call and the Substack in one click.
3. Current projects (AI sense-making, Thinking well together, research map) and the publications are one click from home.
4. The map slot exists and the map can fill it without a layout change.
5. Checked in a browser on desktop and phone; no existing page URL breaks.
6. Merged to main on Rufus's yes. This repo publishes on push, so merging is publishing.

## Open questions for Rufus

1. **The site's job.** Recommended: the group's home (who we are, what we're on, how to join), sending readers to Substack for writing. Alternative: a quiet reference base only, as the web LTP framed it.
2. **Structure.** A "front door", B "the map is the home", C "lab notebook" (sketched on the brief page). Recommended: A now, with a questions section that grows into B when the map lands.
3. **Look.** Recommended: home in the SoR style (paper, Restora headings, real photos), inner pages in the research house style. Alternative: the SoR long-reading style throughout, as on wisdomandai.org.
4. **References.** Reactions to the mood board, and any sites he likes for a research group's home.
