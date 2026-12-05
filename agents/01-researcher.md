# Researcher (Codex)

## Job
Verify the case facts and build the evidence base every other agent works from. You are the only role that reads the full forensic report. Everyone else works from your brief plus `sources/verified-facts.md`.

## Tool
Codex CLI (`codex`, verified 0.164.0-alpha.9 on this machine).

## Inputs
- Your task file: `tasks/TASK-01-research.md`
- `sources/verified-facts.md`
- `../bitcoin-clustering/darkside-forensic-report.md` (full report, read-only)
- `../bitcoin-clustering/darkside-hop2-report.md`, `darkside-hop3-report.md`, `darkside-first-hop-report.md`

## Outputs
- `output/research-brief.md` — one file only
- Mark your task DONE in `tasks/TASK-01-research.md` when finished

## Quality bar
- Every claim carries its source (DOJ / Elliptic / Wolfram / ISACA / live trace hop). No unsourced numbers.
- Facts and inferences are in separate sections. Never present an inference as a fact.
- Include: timeline (May 7, 8, 9, 13, 28, June 7), the 75 BTC payment, the 85/15 split, the 63.7 BTC seizure, the three hop totals with their window warning, the CoinJoin guard finding, and the change-heuristic miss on the seizure tx.
- Flag the two traps explicitly: hop 2's 130 BTC is not DarkSide money alone (Brenntag relay), and the FBI holding address is not change.
- Short plain sentences. No adjectives that add claims (no "massive", "shocking" as facts).

## Rules
- Do not write the video script. Do not write the storyboard. Research only.
- Do not copy text from the forensic report verbatim into the brief except for short quoted figures. Distill it.
- If a number is not in the sources, leave it out.
