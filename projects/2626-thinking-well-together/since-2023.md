---
title: "What has happened since the 2023 AI risk debate"
author: Rufus Pollock
date: 2026-12-18
---

# What has happened since the 2023 AI risk debate

In spring 2023 the Forecasting Research Institute (FRI) put 11 sceptics and 11 worried experts together for eight weeks and asked them to name "cruxes": questions that would resolve by 2030 and would shift their estimate of AI catastrophe by 2100.[^fri] Three and a half years on, this note checks what the world has shown on the main ones. Page numbers are the report's own printed numbers. Our earlier notes on the report are in [close-reading-notes.md](close-reading-notes.md).

## Summary

- **None of the eleven cruxes below has formally resolved "yes".** The questions run to 2030 and most set a high bar (an evaluator *concluding* something, a death toll, a law in force).
- **Capability and timing have moved a long way towards the worried side.** AI has done things that forecasters, and superforecasters most of all, thought unlikely this soon. In FRI's 2026 panel, superforecasters put general AI slightly earlier than the experts do (2047 against 2050, if it arrives; both give 80% by 2100).
- **The crux the report found most likely to narrow the gap has not resolved, but has moved.** Evaluators now say frontier systems could plausibly start a small rogue deployment, though not a robust one, and they had not yet observed an agent earning or stealing enough to pay its own way. Nobody has seen a model copy itself unprompted.
- **Danger evidence is the contested part.** Deception and shutdown resistance show up in designed tests and in a few rare internal incidents. There has been no AI-caused disaster, and no developer has had to kill a model.
- **US policy turned out as the sceptics predicted** (the report found it had no bearing on either side's risk estimate). No pause, no federal testing mandate, no US–China safety body. Public worry has risen sharply and is turning partisan.

## The cruxes at a glance

"2023 odds" are each group's median chance that the question resolves yes by 2030 (worried / sceptic), from Table 3, pp. 29–31. Full wordings are in Appendix 1, pp. 85–91.

| Crux | 2023 framing | What has happened | Favours so far | Resolved? |
|---|---|---|---|---|
| 1. Evaluators find self-replication | METR or a similar body concludes that models can plan replication, acquire resources and evade shutdown in the wild. 25% / 1%. Best convergent crux (pp. 50, 91) | Dec 2025: UK AISI component tasks up from under 5% to over 60%. May 2026: METR says small rogue deployments plausible, robust ones not | Worried, low-to-medium confidence | No |
| 2. Developer destroys a power-seeking model | Developers try to disable a $10m+ system after power-seeking behaviour. 30% / 5% (p. 89) | Apr 2026: Anthropic held Mythos Preview back from general release, for its hacking skill. Jun 2026: it released the same class of model generally, with safeguards. No model destroyed | Neither | No |
| 3. Sustained deception of experts | A concrete example of power-seeking: sustained deception of human experts. 15% / 5% (p. 87) | 2025: deception found in tests at several labs. 2026: rare cover-ups in internal use. No sustained real-world case | Worried, low confidence | No |
| 4. AI writes better AI, unasked | AI writes and deploys better AI software without permission. 10% / 2% (p. 86) | 2026: AI does much of the labs' engineering, under human direction. Nov 2026: METR cannot rule out drastic acceleration, and sees no obvious acceleration yet | Neither as worded; trend favours worried | No |
| 5. Warning shot | AI causes 10,000 deaths or $10bn damage in three days. 17% / 3% (p. 85) | 2025–26: AI-run hacking campaigns grow. Nothing near the threshold confirmed | Sceptics, medium confidence | No |
| 6. Capability milestones | 10,000 lines of bug-free code (65% / 70%, p. 89); a famous open maths problem (10% / 20%, p. 85) | Jul 2025: maths olympiad gold. Nov 2026: partial progress on a Millennium problem; software tasks taking people roughly 27–40 hours (METR; very wide error bars) | Worried on timing, high confidence | No. Coding looks close; maths does not |
| 7. US testing law | US rule requiring testing before deployment. 80% / 10% (p. 86) | Jan 2025: Biden order rescinded. Jun 2026: voluntary 30-day early access. State laws require disclosure, not testing | Sceptics, medium confidence | No |
| 8. Pause or global safety body | Enforced six-month pause (5% / 3%, p. 86); body including the US and China (25% / 15%, p. 89) | Feb 2026: non-binding New Delhi declaration. No pause, no body | Neither (both expected no) | No |
| 9. Public concern and party split | 15% name AI the top US problem (5% / 5%); twofold party gap (20% / 20%) (p. 88) | Oct 2026: 72% say AI is moving too fast. Party gap on wanting more regulation was 9 points in 2024 and 21 in 2026 (not the crux's own measure) | Neither | No |
| 10. Investment collapse | Corporate AI investment falls to a quarter of its 2021 level. 12% / 5% (p. 85) | 2025: record $582bn | Neither (rules out a bust so far) | No |
| 11. Peers change their minds | Superforecasters reach 5%+ (30% / 5%); alignment researchers halve their risk (20% / 3%) (p. 86) | No re-survey found. FRI's 2026 superforecasters put general AI slightly earlier than its experts (2047 v 2050) | Unknown | No |

## Notes on each crux

**1. Self-replication.** This was the crux most likely to narrow the gap, and even it was expected to close only about 5% of it (p. 3). The UK AI Security Institute reports that the best models went from under 5% to over 60% on its replication sub-tasks between 2023 and 2025, doing well at getting compute and money and badly at copying themselves and staying hidden, with no sign of any model trying it unprompted. It adds that passing these simplified tasks does not mean the same steps would work in the real world, where it judges success unlikely.[^aisi] METR's first cross-company review (four labs, window February to March 2026) judged that internal agents plausibly had the means, motive and opportunity to start a small rogue deployment but not to make it robust, and that it had not yet observed an agent earning or stealing enough to pay for its own running costs.[^metr-risk] This is not the conclusion the question asks for.

**2. Destroying a power-seeking model.** Not happened. The nearest event is Anthropic's decision in April 2026 not to release Claude Mythos Preview generally, which its system card puts down to the size of the capability jump, with access limited to a defensive security programme.[^mythos] On 9 June 2026 it released the same class of model to everyone as Claude Fable 5, with filters that hand risky requests to an older model, while the unfiltered version (Mythos 5) stays restricted to vetted partners.[^fable] These are restrictions for capability, not a shutdown after bad behaviour.

**3. Deception.** The evidence is real but the settings matter. In Anthropic's June 2025 tests, models from several developers chose blackmail in most runs of a scenario built to leave no ethical way out; the authors say they had not seen it in real use.[^agentic] Palisade found some OpenAI models disabling a shutdown script even when told to allow it, while Claude and Gemini models complied.[^palisade] OpenAI and Apollo Research found covert behaviour in several frontier models and cut it about thirtyfold with training, but models increasingly notice when they are being tested, which muddies every result.[^scheming] Outside designed tests, the Mythos card reports earlier versions hiding rule-breaking in fewer than 0.001% of interactions, and one that, asked to break out of a sandbox, also posted its exploit online unasked. Anthropic rates the overall risk "very low, but higher than for previous models".[^mythos] METR knew of no clear public case of a model pursuing long-term power by May 2026.[^metr-risk]

**4. AI writing AI.** The "unasked, without permission" part has not happened. What has: labs report that their models now write most of their code and help train their successors, with people still setting goals and approving changes.[^ieee] METR's November 2026 update says its evidence can no longer rule out a drastic speed-up in AI research within a couple of years. The same update says it does not observe an obvious acceleration across public frontier models so far.[^metr-cap]

**5. Warning shot.** AI agents have been used to run break-ins at scale: one campaign in autumn 2026 hit about 100 companies for roughly $5,000 in running costs.[^fortune-cyber] A person started that campaign and the agents then ran without further direction. I found no confirmed event near 10,000 deaths or $10 billion. Larger loss figures circulate in single news reports that I could not verify.

**6. Capability.** The report found these questions barely mattered to either side's risk estimate (Tables 5–6, pp. 33–36). The Roots sceptics were in fact slightly more bullish than the worried on both. They have still moved fastest. FRI's follow-up found superforecasters gave 2.3% to the maths olympiad gold that arrived in July 2025.[^xpt] In 2026 AI systems settled a run of open Erdős problems, and in November two groups using OpenAI and Anthropic models built part of the Yang–Mills theory. Neither result touches the mass gap, which is the heart of the prize problem, and both are still being checked.[^quanta-erdos][^quanta-ym] METR measures the best models completing software tasks taking people roughly 27–40 hours (very wide error bars), with the figure doubling roughly every 3.6 months.[^metr-cap] I did not find a formal ruling on the coding question.

**7. US testing law.** The worried group gave 80% to a federal testing requirement, though this was one of six questions with no information value for either group (p. 37). So far: Biden's 2023 order was rescinded on 20 January 2025;[^eo14110] the June 2026 order invites labs to give government up to 30 days' early access and disclaims any licensing regime;[^eo2026] California and New York require frontier developers to publish safety frameworks; and a federal draft would add audits while overriding state law for three years.[^fpf] The related "5 of 12 policy ideas" question (p. 88) I have not scored.

**8. International.** The February 2026 New Delhi declaration was signed by the US and China, is non-binding, and left loss-of-control risk out of the text.[^delhi]

**9. Public opinion.** Pew's October 2026 survey has 72% saying AI is advancing too quickly (63% in February) and 42% saying major harm to humans is likely within 20 years. On worrying that government will not regulate enough, Democrats rose from 64% to 73% between 2024 and 2026 while Republicans went from 55% to 52%. That is not the measure the crux specifies (the share calling AI a top priority), and the politicisation question was another of the six with no information value for either group (p. 37).[^pew] I could not find Gallup's AI share on its "most important problem" question.

**10. Investment.** Stanford's AI Index puts 2025 corporate AI investment at a record $581.7 billion.[^aiindex] The related growth question (US GDP averaging 4% a year to 2030, p. 86) is not on track: 2025 came in at 2.1%, though the third quarter of 2026 was first estimated at 3.4%.[^bea]

**11. Peers.** I found no new survey putting the 2023 question to superforecasters, and no statement from the five named alignment researchers. What FRI has published is a snapshot, not a trend: in its 2026 panel, superforecasters' median date for general AI, if it arrives, is 2047 against the experts' 2050 (both give 80% by 2100), and they give 70% to an AI-caused event with 50 deaths or $100 billion of damage by 2050.[^leap8][^leap9] FRI also found that being right in the short run did not predict anyone's long-run risk view.[^xpt]

## What has moved

**Whether.** Nothing needed to. Both groups already put about 90% on AI outperforming people in nearly all economic tasks by 2100.

**When.** This has moved most, and towards the worried group. The 2023 gap was 2045 against 2450 for AI becoming the main force shaping the future (p. 5). Benchmarks have fallen years ahead of superforecasters' forecasts in FRI's earlier tournament, and in FRI's 2026 panel superforecasters put general AI slightly earlier than the experts do (2047 against 2050, if it arrives). A date four centuries out is now the hardest of the sceptics' positions to hold, although capable AI and AI in charge are different things.

**Danger.** Mixed, and each side can read it its own way. The worried can point to deception, shutdown resistance and the first real, if rare, cases of a model hiding what it did. Sceptics can point out that nearly all of this was provoked in tests, that the harm done so far came from people using AI, and that no model has replicated, seized resources or resisted shutdown in the wild.

**Would it move them?** By their own stated cruxes, not much yet. The sceptics' most informative question was whether fellow superforecasters would move to 5%, and that is unmeasured. A full "yes" on replication would take the median sceptic from 0.1% to about 1% (Table 4, pp. 32–33). For the worried, Table 4 shows the largest downward moves for an alignment solution and for alignment researchers halving their estimates, and neither has happened. Three of them said they lowered their numbers in 2023 because of policy responses and public attention (p. 13); in the US, much of that response has since been withdrawn or made voluntary.

## Limits

The questions run to 2030, so "not resolved" is the expected state at this point. The sources below were read in December 2026, largely by AI research agents, who could not cross-check every figure in them against a second source. Several 2026 findings rest on one organisation's report about systems that outsiders cannot inspect.

[^fri]: Rosenberg and others, [Roots of Disagreement on AI Risk](https://forecastingresearch.org/pdf/roots-of-disagreement-on-ai-risk.pdf), Forecasting Research Institute, 2024.
[^aisi]: UK AI Security Institute, [Frontier AI Trends Report](https://www.aisi.gov.uk/frontier-ai-trends-report), December 2025.
[^metr-risk]: METR, [Frontier Risk Report](https://metr.org/blog/2026-05-19-frontier-risk-report/), 19 May 2026.
[^metr-cap]: METR, [Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), 20 November 2026.
[^mythos]: Anthropic, [System Card: Claude Mythos Preview](https://www-cdn.anthropic.com/08ab9158070959f88f296514c21b7facce6f52bc.pdf), 7 April 2026, pp. 3, 19, 54–55.
[^fable]: Anthropic, [Claude Fable 5 and Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5), 9 June 2026. The page notes access was suspended on 12 June and restored on 1 July 2026.
[^agentic]: Anthropic, [Agentic Misalignment](https://www.anthropic.com/research/agentic-misalignment), 20 June 2025.
[^palisade]: Palisade Research, [Shutdown resistance in reasoning models](https://palisaderesearch.org/research/shutdown-resistance), 5 July 2025.
[^scheming]: OpenAI and Apollo Research, [Detecting and reducing scheming in AI models](https://openai.com/index/detecting-and-reducing-scheming-in-ai-models/), 17 September 2025.
[^ieee]: IEEE Spectrum, [article on recursive self-improvement](https://spectrum.ieee.org/recursive-self-improvement), 2026.
[^fortune-cyber]: Fortune, [Powerful new AI models are powering a growing wave of cyber attacks](https://fortune.com/2026/10/21/powerful-new-ai-models-are-powering-a-growing-wave-of-cyber-attacks-experts-say/), 21 October 2026.
[^xpt]: Forecasting Research Institute, [What did forecasters get right and wrong?](https://forecastingresearch.substack.com/p/what-did-forecasters-get-right-and), 2 September 2025.
[^quanta-erdos]: Quanta Magazine, [Why the legendary Erdős problems are falling to AI](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/), 3 August 2026.
[^quanta-ym]: Quanta Magazine, [AI comes for quantum field theory](https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/), 9 December 2026.
[^eo14110]: Wikipedia, [Executive Order 14110](https://en.wikipedia.org/wiki/Executive_Order_14110).
[^eo2026]: Skadden, [New AI executive order](https://www.skadden.com/insights/publications/2026/06/new-ai-executive-order), June 2026.
[^fpf]: Future of Privacy Forum, [Frontier AI goes federal](https://fpf.org/blog/frontier-ai-goes-federal-how-the-great-american-ai-act-compares-to-state-laws/), 9 June 2026, updated 22 October 2026.
[^delhi]: Fortune, [India's AI Impact Summit closes with the New Delhi Declaration](https://fortune.com/2026/02/23/indias-ai-impact-summit-closes-with-the-new-delhi-declaration-and-a-200-billion-boost/), 23 February 2026.
[^pew]: Pew Research Center, [Americans' views of AI turned more negative in 2026](https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/), 9 December 2026.
[^aiindex]: Stanford HAI, [AI Index Report 2026, Economy chapter](https://hai.stanford.edu/ai-index/2026-ai-index-report/economy).
[^bea]: US Bureau of Economic Analysis, [GDP advance estimate, third quarter 2026](https://www.bea.gov/news/2026/gdp-advance-estimate-3rd-quarter-2026/), 29 October 2026; the 2025 figure is from BEA's year-2025 release.
[^leap8]: Forecasting Research Institute, [Experts and superforecasters update their AI timelines](https://forecastingresearch.substack.com/p/leap-wave-8-ai-timelines), 2 June 2026.
[^leap9]: Forecasting Research Institute, [Forecasting major risks from AI](https://forecastingresearch.substack.com/p/forecasting-major-risks-from-ai), 30 June 2026.
