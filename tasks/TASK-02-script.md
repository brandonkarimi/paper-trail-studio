# TASK-02 — 60-second script

Status: DONE
Role: Scriptwriter
Tool: Gemini
Instruction file: `agents/02-scriptwriter.md`
Depends on: TASK-01 DONE (`output/research-brief.md` exists)

## Request
Write the 60-second narration script for the episode.

## Inputs
- `sources/verified-facts.md`
- `output/research-brief.md` (read after TASK-01 is DONE; do not start from the raw forensic report)

## Output
- `output/script-60s.md` (one file only)

## Done when
- 140-170 words, count and estimated runtime stated at the top.
- Hook, what happened, trail, turn, payoff structure is present.
- Every number appears in the research brief. No new numbers.
- "Clustering links addresses, not people" is said once. 15% share noted as not traced. No "FBI hacked Bitcoin" claim.

## Handoff
When done, set Status to DONE at the top of this file and update `tasks/STATUS.md`.
