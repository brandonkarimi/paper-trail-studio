# The Paper Trail — One-Person Company (CS4680 Assignment 5)

You are the boss. A team of AI agents does the work. This repo is the company: a financial-crime explainer studio that turns a verified forensic case into a 60-second video package for The Paper Trail (@thepapertrailcrime).

## The assignment (one job)
Produce a complete 60-second explainer package on Colonial Pipeline / DarkSide, from the verified forensic report and live Bitcoin clustering trace — then prove the team beats a single prompt doing the same job.

## The team (5 agents, 2 AI tools + coordinator)
- Coordinator / Product Manager (Muse Spark) — the only agent you talk to. Breaks your request into task files, collects deliverables, runs the review loop.
- Researcher (Codex) — verifies the case facts, builds the evidence base.
- Scriptwriter (Gemini) — writes the 60-second script.
- Visual Producer (Codex) — turns the script into a shootable 9:16 storyboard.
- QA Reviewer / Fact-Checker (Gemini) — checks every claim, sends work back, signs off.

Each role has its own instruction file (job, inputs, outputs, quality bar) in `agents/`. Herdr runs each agent in its own terminal pane in one workspace; setup in `docs/herdr-setup.md` (Herdr 0.9.5 installed and verified Dec 4, 2026; Codex 0.164.0; Gemini via the project connector).

## What the team delivered
- `output/research-brief.md` — timeline, payment, split, seizure, 3 hop totals, CoinJoin guard finding, change-heuristic miss, both traps. 32/32 QA checks pass.
- `output/script-60s.md` — 166 words, about 66 seconds. Hook: "The FBI got most of the ransom back." Payoff: 63.7 BTC seized June 7 by private key. "They did not hack Bitcoin."
- `output/storyboard.md` — 9 shots, every one 144-157 wpm. Real DOJ screenshots for both receipts, 24-input consolidation diagram, 3 thumbnails, 3 titles, 8 honest "cannot show" flags.
- `output/fact-check-sheet.md` — one row per script claim.
- `output/final-package.md` — the assembled package.

## The review loop (it actually caught things)
- Round 1: 70 PASS / 3 FIX. Hook overstated the recovery (only 63.7 of ~75 BTC seized). Closing lines were counted as narration but only appeared as end-card text. Three shots were timed at 206-255 wpm, undeliverable.
- Revision: hook qualified, closing lines spoken in Shot 9, timings rebalanced. Script went 164 -> 166 words (the hook fix adds two words, "most of" — the task file said one, the count said two; the count won).
- Round 2: all 3 fixes PASS on independent re-count. SIGNED OFF.

## Team vs single prompt
Same request, one Gemini call, no sources, no review: 137 words, scene 1 at 260 wpm, 12 checkable errors (including "FBI hacked the hackers" as the title, "nearly half the East Coast's fuel supply", and "tracked every hop" when the trace actually stops at the consolidation hop), zero sources. Full comparison in `baseline/comparison.md`. Verdict: the single prompt writes a better trailer and a worse investigation.

## Run it / verify it
```bash
cd ~/workspace/cs4680-assignment-5
python3 scripts/check_workflow.py
```
Herdr live run: `herdr`, split 5 panes, one agent per pane (see `docs/herdr-setup.md`).

## Submission
- Code: https://github.com/brandonkarimi/paper-trail-studio (public, pushed Dec 4, 2026, commit e0a27058, 31 files on main).
- Demo video: 1-2 min, Brandon publishes (YouTube) and submits via the course Google Form, as with Assignments 2-4.
