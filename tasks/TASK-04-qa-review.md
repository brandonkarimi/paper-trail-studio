# TASK-04 — QA review

Status: DONE
Role: QA Reviewer / Fact-Checker
Tool: Gemini
Instruction file: `agents/04-qa-reviewer.md`
Depends on: TASK-01, TASK-02, TASK-03 DONE

## Request
Check every other agent's work against the sources and send work back at least once.

## Inputs
- `sources/verified-facts.md`
- `output/research-brief.md`, `output/script-60s.md`, `output/storyboard.md`
- `../bitcoin-clustering/darkside-forensic-report.md` (arbitration only)

## Outputs
- `review/review-round-1.md`
- `output/fact-check-sheet.md`

## Done when
- Every number checked (amounts, dates, addresses, tx counts, hop totals).
- Traps checked: hop 2 130 BTC, FBI address as change, "hacked Bitcoin", Brenntag, 15% share, inference vs fact, word count, runtime.
- Storyboard evidence checked against channel style rules.
- At least one revision round logged in `review/review-log.md`, with a revision task file from the Coordinator.
- Fact-check sheet has one row per claim in the final script.

## Handoff
When done, set Status to DONE at the top of this file and update `tasks/STATUS.md`. Do not mark DONE before sign-off.
