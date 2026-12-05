# Final package — The Paper Trail: Colonial Pipeline / DarkSide

Channel: The Paper Trail, @thepapertrailcrime. Format: 9:16, 69 seconds (66 spoken + 3 end card), evidence-led, Coffeezilla-style.
QA status: SIGNED OFF (review round 2, Dec 4, 2026). All 3 round-1 FIX items pass on independent re-count.

## What is in this package

- `output/research-brief.md` — evidence base. Timeline, payment, split, seizure, three hop totals, CoinJoin guard finding, change-heuristic miss, both traps. Facts and inferences separate. 32/32 QA findings PASS, no revision needed.
- `output/script-60s.md` — 166 words narration, about 66 seconds at 150 wpm. Hook: "The FBI got most of the ransom back." Payoff: 63.7 BTC seized June 7 by private key. "They did not hack Bitcoin." "Clustering links addresses, not people." 15% developer share not traced.
- `output/storyboard.md` — 9 shots, one per script beat, every shot 144-157 wpm. Receipts: DOJ screenshot for the 75 BTC payment (Shot 3), DOJ screenshot for the 63.7 BTC seizure (Shot 9), 24-input consolidation diagram (Shot 8). 3 thumbnails, 3 titles (35 / 31 / 29 chars). 8 "cannot show" flags.
- `output/fact-check-sheet.md` — claim-by-claim verification, one row per script claim. No claim ships without a row.
- `baseline/comparison.md` — team vs single-prompt baseline. Baseline: 137 words, scene 1 at 260 wpm, 12 checkable errors, no sources. Team: slower, flatter hook, every claim checkable.

## How it was made

Coordinator (Muse Spark) broke the boss's request into 5 task files. Researcher (Codex) wrote the brief. Scriptwriter (Gemini) wrote the script. Visual Producer (Codex) wrote the storyboard. QA Reviewer (Gemini) reviewed all three: round 1 found 70 PASS / 3 FIX, the team revised (script 164 -> 166 words, hook qualified, closing lines spoken, timings rebalanced), round 2 re-checked all three fixes independently and signed off. No work was copied between agents by hand; every handoff went through a task file and an output file. Full log: `tasks/STATUS.md`, `review/review-log.md`.

## Sources

DOJ press release, Elliptic, Wolfram, ISACA, plus the live clustering trace (hop 1/2/3 reports, 8/8 tests pass). Full list in `sources/verified-facts.md`.
