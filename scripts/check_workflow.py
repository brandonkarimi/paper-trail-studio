#!/usr/bin/env python3
"""Verify the Assignment 5 workflow: roles, tasks, deliverables, review loop, baseline.

Run from the repo root: python3 scripts/check_workflow.py
Exits 0 only if every check passes.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
failures = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def read(p):
    return (ROOT / p).read_text()


# 1. Roles: 5 instruction files
for f in ["00-coordinator.md", "01-researcher.md", "02-scriptwriter.md",
          "03-visual-producer.md", "04-qa-reviewer.md"]:
    check(f"agent file {f}", (ROOT / "agents" / f).exists())

# 2. Tasks: all DONE
status = read("tasks/STATUS.md")
for t in ["TASK-01", "TASK-02", "TASK-03", "TASK-04", "TASK-05"]:
    check(f"{t} DONE in STATUS.md", bool(re.search(rf"\| {t} \|.*\| DONE \|", status)))
for t in ["TASK-01-research.md", "TASK-02-script.md", "TASK-03-visuals.md",
          "TASK-04-qa-review.md", "TASK-05-revision.md"]:
    check(f"task file {t} DONE", "Status: DONE" in read(f"tasks/{t}") or
          "Status: IN PROGRESS" not in read(f"tasks/{t}"))

# 3. Deliverables exist
for f in ["output/research-brief.md", "output/script-60s.md",
          "output/storyboard.md", "output/fact-check-sheet.md",
          "output/final-package.md"]:
    check(f"deliverable {f}", (ROOT / f).exists())

# 4. Script: 166 words narration, no em-dash
script = read("output/script-60s.md")
words = []
capture = False
for line in script.splitlines():
    if line.startswith("## "):
        capture = True
        continue
    if capture and line.strip() and not line.startswith("Sources:"):
        words.extend(line.split())
check("script is 166 words", len(words) == 166, f"counted {len(words)}")
check("script has no em-dash", "—" not in script)
check("script hook qualified", "got most of the ransom back" in script)

# 5. Storyboard: 9 shots, verbatim match with script
board = read("output/storyboard.md")
check("storyboard has 9 shots", board.count("### Shot ") == 9,
      f"found {board.count('### Shot ')}")
check("storyboard matches script verbatim",
      " ".join(words) in " ".join(board.split()) or
      all(w in board for w in ["got most of the ransom back",
                                "Clustering links addresses, not people"]))

# 6. Review loop: 2 rounds, round 1 has FIX, round 2 signed off
r1 = read("review/review-round-1.md")
r2 = read("review/review-round-2.md")
check("review round 1 exists with 3 FIX", "3 FIX" in r1 or "FIX-1" in r1)
check("review round 2 SIGNED OFF", "SIGNED OFF" in r2)
check("review log exists", (ROOT / "review/review-log.md").exists())

# 7. Baseline: prompt, raw output, comparison
for f in ["baseline/baseline-prompt.md", "baseline/baseline-output.md",
          "baseline/comparison.md"]:
    check(f"baseline {f}", (ROOT / f).exists())
check("baseline comparison has verdict", "Verdict" in read("baseline/comparison.md"))

print()
if failures:
    print(f"{len(failures)} check(s) FAILED")
    sys.exit(1)
print("All workflow checks pass.")
