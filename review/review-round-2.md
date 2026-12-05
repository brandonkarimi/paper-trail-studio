# QA review — Round 2 — Colonial Pipeline / DarkSide package

Reviewer: QA Reviewer / Fact-Checker (Gemini role)
Date: 2026-12-04
Scope: re-check of FIX-1, FIX-2, FIX-3 from round 1, against the revised
`output/script-60s.md` and `output/storyboard.md`, with
`sources/verified-facts.md` as ground truth. The research brief was not
revised in this round and was not re-reviewed line by line; spot-checks
below confirm nothing in it regressed via the revised files.
Status: **SIGNED OFF — all 3 FIX items PASS**

## Method

All counts below are the reviewer's own, computed programmatically from
the files as written (word split on whitespace; title length by
character count including spaces and punctuation; wpm = words / seconds
x 60). No count was taken from the deliverables' own stated figures
without recomputing it. The script, storyboard, and research brief were
not edited by the reviewer.

## Independent counts (verified by the reviewer)

### Script word count: 166 words of narration (Sources line excluded)

| Section | Words |
|---|---|
| Hook | 16 |
| What happened | 49 |
| The trail (11 + 12 + 9) | 32 |
| The turn | 34 |
| The payoff (21 + 14 closing lines) | 35 |
| **Total narration** | **166** |

166 words is inside the 140-170 band. Runtime at 150 wpm:
166 / 150 x 60 = **66.4 s**. Inside the 45-75 s band. The storyboard
allocates 66.0 s of spoken time (150.9 wpm average), consistent with
"about 66 seconds".

Correction to TASK-05 verified: the Coordinator's revision task
expected 165 words (+1 word for the hook fix). The actual change is
+2 words — "most of" added to "The FBI got the ransom back."
(6 words) to make "The FBI got most of the ransom back." (8 words).
164 + 2 = **166**, which is what both revised files state. The
deliverables are right; the TASK-05 expectation was off by one.

### Title character counts (recomputed, including spaces/punctuation)

| Title | Stated | Recomputed |
|---|---|---|
| "The FBI Got Most of the Ransom Back" | 35 | **35** |
| "How the FBI Traced 63.7 Bitcoin" | 31 | **31** |
| "75 Bitcoin Paid. 63.7 Seized." | 29 | **29** |

All three under 60 characters. Correction to TASK-05 verified: it
stated Title option 1 was 32 characters. The actual count is **35**,
which is what the revised storyboard states. The deliverable is right;
the TASK-05 expectation was wrong.

### Per-shot wpm (recomputed from actual narration words and header seconds)

| Shot | Words | Seconds (spoken) | Wpm (recomputed) | Stated | <= 160? |
|---|---|---|---|---|---|
| 1 — Hook | 16 | 6.5 | 147.7 | 148 | yes |
| 2 — The attack | 12 | 5.0 | 144.0 | 144 | yes |
| 3 — The payment | 13 | 5.0 | 156.0 | 156 | yes |
| 4 — The split | 24 | 9.5 | 151.6 | 152 | yes |
| 5 — Hop 1 | 11 | 4.5 | 146.7 | 147 | yes |
| 6 — Hop 2 | 12 | 5.0 | 144.0 | 144 | yes |
| 7 — Hop 3 | 9 | 3.5 | 154.3 | 154 | yes |
| 8 — The turn | 34 | 13.0 | 156.9 | 157 | yes |
| 9 — The payoff (spoken) | 35 | 14.0 | 150.0 | 150 | yes |
| End card (no narration) | — | 3.0 | — | — | — |
| **Total** | **166** | **66.0 spoken / 69.0 video** | **150.9 avg** | **~151** | — |

Every shot is at or under 160 wpm; the fastest is Shot 8 at 156.9 wpm.
Shot time ranges are contiguous (0:00-0:06.5, 0:06.5-0:11.5,
0:11.5-0:16.5, 0:16.5-0:26, 0:26-0:30.5, 0:30.5-0:35.5, 0:35.5-0:39,
0:39-0:52, 0:52-1:06 spoken, 1:06-1:09 end card). Total video 69 s,
inside 45-75 s.

Correction to TASK-05 verified: its indicative 9 s for Shot 9 spoken
would be 35 / 9 x 60 = **233.3 wpm**, as the storyboard's own timing
note states. The revised 14.0 s is the correct allocation for the
35-word shot once the 14 closing-line words are spoken (FIX-2).
Shot 4 (9.5 s, vs indicative ~10 s) and Shot 8 (13.0 s, vs indicative
~14 s) are close to the indicative split.

## FIX-1 — Hook qualified — PASS

- Script Hook (line 9): "The FBI got most of the ransom back. I will
  show you how they got it." The word "most" is present. Verified by
  text search: zero unqualified occurrences of "got the ransom back"
  in the script, the storyboard, the research brief, or
  `verified-facts.md`. Every occurrence of the phrase is the qualified
  "got most of the ransom back" (1 in the script, 3 in the storyboard:
  Shot 1 narration, Title option 1, music note).
- Storyboard Shot 1 narration matches the revised hook verbatim.
- Title option 1 is now "The FBI Got Most of the Ransom Back",
  35 characters (recomputed above), still under 60. It no longer
  implies the full ransom was recovered; the script itself later
  states only 63.7 BTC of ~75 BTC was seized, so the package is now
  internally consistent.
- Thumbnail 1 ("63.7 BTC SEIZED") and the other titles were already
  accurate and are unchanged.

## FIX-2 — Closing lines spoken as narration — PASS (option (a) as chosen)

- The closing lines "Clustering links addresses, not people. And the
  15 percent developer share was not traced." (14 words) are the
  spoken narration of Shot 9, confirmed by direct extraction of the
  Shot 9 narration line: 35 words total = 21 payoff words + 14
  closing-line words.
- Verbatim check, all 9 shots: the concatenated storyboard narration
  (166 words) matches the script narration (166 words) exactly after
  whitespace normalisation. Sentence-by-sentence comparison: **17 of
  17 sentences match word for word**, including Shot 3 ("The next day,
  Colonial paid about 75 BTC, about $4.4M at the time.") and both
  closing-line sentences in Shot 9.
- The end card (1:06-1:09, 3 s, after the spoken narration ends)
  repeats the closing lines plus the Sources list as on-screen text.
  That is permitted by TASK-05 ("keep the end card as on-screen text
  too if desired") and does not double-count the words: the end card
  carries no narration.
- The storyboard header claim is now accurate: "Narration lines below
  are copied from the script verbatim, word for word, including the
  closing lines in Shot 9, which are both spoken as narration and
  shown as on-screen end-card text." Verified true.
- Word count and runtime restated correctly in both files: 166 words,
  about 66 seconds spoken, 69 s total video.

## FIX-3 — Per-shot timings fit the narration load — PASS

- All 9 shots at or under 160 wpm (table above; fastest Shot 8 at
  156.9 wpm, slowest Shot 2/6 at 144.0 wpm). The round-1 failures are
  resolved: Shot 4 was 206 wpm, now 151.6 wpm; Shot 8 was 255 wpm,
  now 156.9 wpm; Shot 9 was 210 wpm over its 6 s of narration, now
  150.0 wpm over 14.0 s spoken.
- No words changed to achieve this; the rebalance took time from
  Shots 2, 5, 6, 7 (previously 90-103 wpm) and gave it to Shots 4, 8,
  9, as round 1 directed. Total spoken time 66.0 s, plus the 3 s end
  card, is 69 s — inside the 45-75 s spec.
- The timing table at the end of the storyboard matches the
  recomputed values (stated wpm figures are the recomputed values
  rounded to whole numbers).

## Regression spot-checks (nothing else regressed)

- Numbers: the only text change in the script vs round 1 is the hook
  (+2 words, "most of"). Every other sentence is byte-identical to
  the round-1 wording that passed 20/22 script findings. The script's
  number inventory (75, 75.0005, 85, 63.75, 15, 63.7, 24, 10, $4.4M,
  $2.3M, dates May 7/9/28, June 7) all appear in `verified-facts.md`.
- Hop 2 window total 130.34625192 BTC: appears twice in the
  storyboard, both times in production notes only — Shot 6 ("does NOT
  appear on screen") and Cannot-show note 5 ("must not appear on
  screen as DarkSide money"). It never appears as on-screen content.
  Brenntag context is still carried in note 5. Trap still avoided.
- FBI holding address: labelled "seizure transfer to the FBI", never
  "change", in Shot 9. No occurrence of "change" near the FBI address
  anywhere in the storyboard. Trap still avoided.
- 24-input transactions b0e381d0... and daf38c7b... still labelled
  "shape match only, not confirmed as the May 28 transaction by
  timestamp" in Shot 8. The third skipped transaction 4a064218...
  (31 inputs, 159 outputs) is still correctly absent from the
  24-input diagram and covered in the brief.
- Evidence rules: DOJ screenshots remain public-domain government
  sources with amber highlights; no AI image of a real person, place,
  or document; no full commercial article screenshot; all eight
  "Cannot show" notes intact.
- Research brief: not revised this round; no revised file contradicts
  it. Its numbers (hop totals, txids, addresses) still match
  `verified-facts.md` as established in round 1.
- Fact-check sheet: updated in this round because claims changed
  (hook wording, word count 164 -> 166, runtime, closing-line
  delivery). Row 1 is now PASS; rows 15-16 delivery notes resolved.

## Verdicts

- FIX-1 (hook qualified): **PASS**
- FIX-2 (closing lines spoken, verbatim match, 166 words): **PASS**
- FIX-3 (every shot <= ~160 wpm, 69 s total): **PASS**

## Sign-off

**SIGNED OFF.** All three round-1 FIX items pass on independent
re-count. The package (research brief, 166-word script, storyboard)
is cleared for the Coordinator to assemble `output/final-package.md`
and proceed to TASK-06 (baseline comparison). No further revision
round is required from QA.
