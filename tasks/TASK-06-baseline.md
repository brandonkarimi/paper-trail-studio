# TASK-06 — Baseline comparison

Status: DONE
Role: Coordinator
Instruction: assignment requirement 4 (Demonstration of Value)

## Request
Give the same request to a single AI in one prompt as a baseline, compare the two results, explain what the team did better (or worse).

## Method
- One prompt, one Gemini call, no source files, no role instructions, no review. Prompt verbatim in `baseline/baseline-prompt.md`. Output raw and unedited in `baseline/baseline-output.md`. Run Dec 4, 2026, ~31 s.
- Comparison in `baseline/comparison.md`: counts, 12 checkable baseline errors, what the baseline did better (speed, punch, JSON structure), what the team did better (accuracy, evidence, shootability, limits stated), what the team did worse (overhead, flatter hook, Brenntag unnamed in script).

## Done when
- Baseline prompt, output, and comparison all exist and the comparison has a verdict. Verified by `scripts/check_workflow.py` (all checks pass).
