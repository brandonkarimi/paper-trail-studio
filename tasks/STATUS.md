# Task board — The Paper Trail studio, Colonial Pipeline / DarkSide episode

Boss request: produce a complete 60-second explainer package for The Paper Trail on Colonial Pipeline / DarkSide, from the verified forensic report and live clustering trace. 9:16, 45-75s, evidence-led.

Coordinator: Product Manager (Muse Spark). Boss talks only to the Coordinator.

| Task | Role | Tool | Status | Output |
|---|---|---|---|---|
| TASK-01 | Researcher | Codex | DONE | output/research-brief.md |
| TASK-02 | Scriptwriter | Gemini | DONE | output/script-60s.md |
| TASK-03 | Visual Producer | Codex | DONE | output/storyboard.md |
| TASK-04 | QA Reviewer | Gemini | DONE | review/review-round-1.md + review/review-round-2.md + output/fact-check-sheet.md |
| TASK-05 | Revision round | (as assigned) | DONE | revised output files |
| TASK-06 | Baseline | Coordinator | DONE | baseline/baseline-output.md + baseline/comparison.md |

Workflow: Coordinator writes a task file per role. Agent reads its task file + `sources/verified-facts.md`, writes only its own output file, marks its task DONE. No hand-copying between agents. QA reviews all three deliverables, sends work back at least once via a revision task file. Coordinator assembles `output/final-package.md` after QA sign-off, then writes the baseline comparison.
