# Review log — The Paper Trail studio, Colonial Pipeline / DarkSide

## Round 1 — 2026-12-04 (QA Reviewer, Gemini role)

- Inputs reviewed: `output/research-brief.md`, `output/script-60s.md`, `output/storyboard.md`, against `sources/verified-facts.md` (forensic report used for arbitration only).
- Gemini tool attempt: `python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini_generate.py --prompt "List 3 checks for a 60-second explainer script about the Colonial Pipeline ransom."` — SUCCEEDED (exit 0, ~10 s), unlike the Scriptwriter's reported credential-read timeout on the same helper. Its output was received but not adopted where it conflicted with the spec/sources (it proposed 130-150 words vs the 140-170 spec, and "fuel panic / IT vs physical damage" angles not in the verified facts).
- Outputs written: `review/review-round-1.md`, `output/fact-check-sheet.md`.
- Result: 70 PASS / 3 FIX. Research brief clean (32/32 PASS). Script 20 PASS / 2 FIX. Storyboard 18 PASS / 1 FIX.
- FIX-1: hook "The FBI got the ransom back." overstates recovery (only 63.7 of ~75 BTC seized). Qualify it; same for storyboard Title option 1.
- FIX-2: closing lines are narration in the script but end-card text only in the storyboard; pick (a) speak them or (b) move them out of the narration and restate the count (150 spoken words / ~60 s).
- FIX-3: per-shot timings do not fit the narration load (Shot 4 at 206 wpm, Shot 8 at 255 wpm, Shot 9 at 210 wpm after the end card). Rebalance inside the ~65 s total.
- Word count independently re-counted: 164 narration words (excluding Sources line), 65.6 s at 150 wpm — both in spec.
- Storyboard narration checked word for word against the script, including Shot 3 (verbatim match). Only the closing lines are missing as spoken narration.
- Closest calls (PASS, recorded): Brenntag unnamed in the script; "the funds sat in the affiliate address" vague but supported; Gemini suggestions rejected; receipts numbered by importance, not screen order.
- Sign-off: NOT signed off. TASK-04 stays TODO. Revision round required; round 2 re-checks FIX-1, FIX-2, FIX-3 plus a full re-count of words and per-shot wpm.

## Round 2 — 2026-12-04 (QA Reviewer, Gemini role)

- Inputs re-checked: revised `output/script-60s.md` and `output/storyboard.md`, against `sources/verified-facts.md`. Research brief not revised this round; spot-checks confirm no regression via the revised files.
- Method: all counts recomputed programmatically by the reviewer (whitespace word split; title length by character count; wpm = words / seconds x 60). No deliverable-stated figure taken on trust.
- Independent counts: script **166 words** narration (Hook 16, What happened 49, Trail 32, Turn 34, Payoff 35), **66.4 s** at 150 wpm; storyboard spoken allocation 66.0 s (150.9 wpm avg) + 3 s end card = **69 s** total video, inside 45-75 s. Titles re-counted: 35 / 31 / 29 chars, all under 60.
- Corrections to TASK-05 expectations, verified: the hook fix adds 2 words ("most of"), not 1, so 164 + 2 = 166, not 165; Title option 1 is 35 characters, not 32; Shot 9 spoken is 14.0 s, not the indicative 9 s (35 words in 9 s would be 233.3 wpm). The deliverables state the correct values in all three cases.
- Verbatim check: storyboard narration (166 words) matches script narration (166 words) exactly; **17 of 17 sentences word for word**, including Shot 3 and both closing-line sentences in Shot 9.
- Per-shot wpm recomputed: 147.7, 144.0, 156.0, 151.6, 146.7, 144.0, 154.3, 156.9, 150.0 — every shot at or under 160 wpm; fastest Shot 8 at 156.9 wpm. Shot ranges contiguous 0:00-1:09.
- Regression spot-checks: only script change vs round 1 is the hook (+2 words); hop 2 130 BTC figure appears only in production notes, never on screen; FBI holding address labelled "seizure transfer", never "change"; 24-input txids still labelled "shape match only"; all eight "Cannot show" notes intact.
- Fact-check sheet updated (claims changed): row 1 hook now PASS, rows 15-16 delivery resolved, header word count 166 / runtime 66.4 s spoken, 69 s total.
- Result: FIX-1 PASS, FIX-2 PASS, FIX-3 PASS.
- Outputs written: `review/review-round-2.md`; `output/fact-check-sheet.md` updated.
- Sign-off: **SIGNED OFF.** TASK-04 DONE; TASK-05 DONE. Package cleared for the Coordinator to assemble `output/final-package.md` and proceed to TASK-06 (baseline comparison). No further revision round required from QA.
