# The Paper Trail — One-Person Company (CS4680 Assignment 5)

I am the boss. I run a team of AI agents. This repo is my company: a financial crime explainer studio. It turns a verified forensic case into a 60 second video package for The Paper Trail (@thepapertrailcrime).

## The job

Make a complete 60 second explainer package on Colonial Pipeline and DarkSide. I started from my verified forensic report and live Bitcoin clustering trace. Then I proved the team beats a single prompt doing the same job.

## My team

Five agents. Two AI tools plus a coordinator. I talk only to the product manager.

- Product Manager (Muse Spark). Breaks my request into task files. Collects deliverables. Runs the review loop.
- Researcher (Codex). Verifies the case facts. Builds the evidence base.
- Scriptwriter (Gemini). Writes the 60 second script.
- Visual Producer (Codex). Turns the script into a shootable 9:16 storyboard.
- QA Reviewer (Gemini). Checks every claim. Sends work back. Signs off.

Each role has its own instruction file in `agents/`. It lists the job, the inputs, the outputs, and the quality bar. I run each agent in its own terminal pane in Herdr, in one workspace. Setup is in `docs/herdr-setup.md`. Herdr 0.9.5. Codex 0.164.0. Gemini through the project connector.

## What I shipped

- `output/research-brief.md`. Timeline, payment, split, seizure, 3 hop totals, CoinJoin guard finding, change heuristic miss, both traps. 32 of 32 QA checks pass.
- `output/script-60s.md`. 166 words, about 66 seconds. Hook: "The FBI got most of the ransom back." Payoff: 63.7 BTC seized June 7 by private key. "They did not hack Bitcoin."
- `output/storyboard.md`. 9 shots, every one 144 to 157 wpm. Real DOJ screenshots for both receipts, 24 input consolidation diagram, 3 thumbnails, 3 titles, 8 honest "cannot show" flags.
- `output/fact-check-sheet.md`. One row per script claim.
- `output/final-package.md`. The assembled package.

## The review loop

It caught real mistakes.

- Round 1: 70 pass, 3 fix. The hook overstated the recovery. Only 63.7 of about 75 BTC was seized. The closing lines were counted as narration but only appeared as end card text. Three shots were timed at 206 to 255 wpm. Too fast to deliver.
- I fixed all three. The hook is qualified. The closing lines are spoken in Shot 9. The timings are rebalanced. The script went from 164 to 166 words.
- Round 2: all 3 fixes pass on an independent recount. Signed off.

## Team vs single prompt

I gave the same job to one AI in one prompt. No sources. No review. It wrote 137 words. Scene 1 ran at 260 wpm. It made 12 checkable errors. It called the FBI hackers in the title. It claimed nearly half the East Coast fuel supply. It said it tracked every hop, but the trace stops at the consolidation hop. It cited zero sources. Full comparison in `baseline/comparison.md`. My verdict: the single prompt writes a better trailer and a worse investigation.

## Run it

```bash
python3 scripts/check_workflow.py
```

To run the team live: `herdr`, split 5 panes, one agent per pane. See `docs/herdr-setup.md`.

## Submission

- Code: this repo.
- Demo video: 1 to 2 minutes. I publish it on YouTube and submit both links in the course Google Form.
