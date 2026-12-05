# QA review — Round 1 — Colonial Pipeline / DarkSide package

Reviewer: QA Reviewer / Fact-Checker (Gemini role)
Date: 2026-12-04
Scope: `output/research-brief.md`, `output/script-60s.md`, `output/storyboard.md`
Checked against: `sources/verified-facts.md`, with `../bitcoin-clustering/darkside-forensic-report.md` for arbitration only
Status: **NOT SIGNED OFF — 3 FIX items, revision round required**

## Tally

- PASS: 70 findings
- FIX: 3 findings
- Research brief: 32 PASS / 0 FIX
- Script: 20 PASS / 2 FIX
- Storyboard: 18 PASS / 1 FIX (2 further FIX items touch the storyboard but are counted once, under the script)

## Gemini tool attempt (required by TASK-04)

Command run once:

`python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini_generate.py --prompt "List 3 checks for a 60-second explainer script about the Colonial Pipeline ransom."`

Result: **SUCCEEDED** (exit 0, ~10 s). This differs from the Scriptwriter's reported credential-read timeout on the same helper; no retry was needed and none was attempted. The call returned 3 generic checks.

Important: the Gemini output was received but **not adopted where it conflicts with the project sources**. Two of its suggestions are wrong for this package and were rejected by the reviewer:

- It proposed a target of "130-150 words". The project spec is 140-170 words; the script's 164 words is in spec. Not followed.
- It proposed adding "the East Coast fuel panic" and "IT/billing shutdown versus physical pipeline damage". Neither appears in `sources/verified-facts.md` or the forensic report. Adding them would violate the no-invention rule. Not followed.

`verified-facts.md` governs. Gemini is a second pair of eyes here, not a source.

## FIX items (send back via the Coordinator)

### FIX-1 — Hook overstates the recovery (script + storyboard title)

- File: `output/script-60s.md`, line 9 (Hook). Also `output/storyboard.md`, Shot 1 narration and Title option 1 ("The FBI Got the Ransom Back").
- What is wrong: "The FBI got the ransom back." As a standalone claim this implies the full ransom was recovered. Only 63.7 of the ~75 BTC paid was seized (June 7, 2021, DOJ). The 15% developer share (~11.25 BTC) was never seized and is not traced (forensic report, What this does not prove). The script itself later says 63.7 BTC was seized, so the package contradicts its own hook.
- Correct value / wording: qualify the hook, e.g. "The FBI got most of the ransom back." Apply the same qualification to storyboard Title option 1, or drop Title option 1 in favour of Title option 3 ("75 Bitcoin Paid. 63.7 Seized."), which is accurate as written.
- Severity: medium. First line of the video; accuracy over engagement is the channel rule.

### FIX-2 — Closing lines are narration in the script but end-card text only in the storyboard

- Files: `output/script-60s.md`, lines 31 and 33; `output/storyboard.md`, Shot 9 end card and header.
- What is wrong: the script presents "Clustering links addresses, not people. And the 15 percent developer share was not traced." (14 words) plus "Sources: DOJ, Elliptic, Wolfram, ISACA." as narration under `## The payoff`. No shot carries them as a narration line; Shot 9 lists them only as on-screen end-card text. The storyboard header claims "Narration lines below are copied from the script. The script was not rewritten." That claim is therefore inaccurate as written. Word-for-word check: Shots 1-9 narration matches the script verbatim for every other sentence (including Shot 3, "The next day, Colonial paid about 75 BTC, about $4.4M at the time."). Only these closing lines are missing as spoken narration.
- Correct value / wording: pick exactly one consistent option, do not do both:
  - (a) Speak them: add them as the spoken narration of Shot 9 (after the payoff sentences), keep the script's 164-word narration count and ~65 s runtime, and extend Shot 9 timing (see FIX-3); or
  - (b) Move them out of the narration: remove them from the script's narration sections, restate the count as 150 spoken words / ~60 s at 150 wpm (still inside 140-170 words and 45-75 s), and correct the storyboard header claim.
- Severity: medium. It decides what the voiceover actually says and whether the stated word count is true.

### FIX-3 — Per-shot timings do not fit the narration load

- File: `output/storyboard.md`, Shots 4, 8, 9 (times are the storyboard's, word counts counted by the reviewer).
- What is wrong: the total (65 s for 164 words, ~151 wpm) is fine, but the time is allocated unevenly. At a normal 150 wpm pace:
  - Shot 4: 24 words in 7 s = 206 wpm. Too fast.
  - Shot 8: 34 words in 8 s = 255 wpm. Too fast.
  - Shot 9: 21 words in 9 s, of which the final 3 s are the end card, leaving 6 s of narration = 210 wpm. Too fast.
  - By contrast Shots 2, 5, 6, 7 run at 90-103 wpm (12 words / 7 s, 11 / 7, 12 / 7, 9 / 6). Shot 1 (14 / 6 = 140 wpm) and Shot 3 (13 / 8 = 98 wpm, defensible as dwell time on the DOJ screenshot) are fine.
- Correct value / wording: rebalance inside the same ~65 s total, no words change. Indicative split at 150 wpm: Shot 4 ~10 s, Shot 8 ~14 s, Shot 9 ~9 s spoken + 3 s end card; take the time from Shots 2, 5, 6, 7. The Coordinator / Visual Producer to set exact times; the reviewer will re-check wpm per shot in round 2.
- Severity: medium. The video as timed cannot be narrated at a normal pace in Shots 4, 8, 9.

## Research brief — findings (all PASS)

Checked line by line against `sources/verified-facts.md` and the forensic report. No FIX items.

1. Tool is Python stdlib only — PASS. Forensic report, Method.
2. Common-input heuristic with union-find clustering — PASS.
3. CoinJoin guard skips transactions with 10 or more inputs — PASS.
4. Change detection flags a single fresh output as likely change — PASS.
5. Each hop ran with `--max-txs 10` — PASS.
6. Tests pass 8/8 — PASS.
7. Window warning: hop amounts are totals for the transactions examined, not lifetime totals — PASS.
8. May 7, 2021: DarkSide hit Colonial Pipeline, pipeline shut down — PASS.
9. May 8, 2021: paid about 75 BTC, about $4.4M at the time — PASS.
10. May 9, 2021: 63.7 BTC affiliate share moved via bc1qxu83k5... — PASS.
11. May 13, 2021: DarkSide announced disbanding — PASS.
12. May 28, 2021: funds consolidated through a joint transaction with 24 addresses, through 3EYkxQSU... into bc1qq2euq8... — PASS. Arbitration note: the forensic Timeline says "joint tx with 23 other addresses" and the Finding says "joint transaction with 24 addresses". These agree (24 addresses total including 3EYkxQSU...). No contradiction.
13. June 7, 2021: DOJ/FBI seized 63.7 BTC, about $2.3M, having obtained the private key — PASS.
14. Split reported by Elliptic: 85% (about 63.75 BTC) to the affiliate, 15% to the developers — PASS. 85% of 75 = 63.75, arithmetic checks.
15. All five addresses, first 8 chars: 15JFh88F, bc1qxu83, 3EYkxQSU, bc1qq2eu, bc1qpx7v — PASS, each matches the forensic report exactly.
16. Hop 1 totals: 3 transactions, 3 clusters, 0 skipped; received 75.0005 BTC, sent 75.00035939 BTC — PASS. 75.0005 matches the published ransom amount, as stated.
17. Hop 1 two-address cluster (19jYgvt4... + bc1qt0975...) linked by a common-input transaction — PASS.
18. Hop 2 totals: 4 transactions, 3 clusters, 1 skipped; received 130.34625192 BTC, sent 171.54976631 BTC — PASS, and correctly presented with the Brenntag explanation, not as DarkSide money alone.
19. Hop 3 totals: 4 transactions, 1 cluster, 2 skipped; received 75.50943453 BTC, sent 75.50838205 BTC — PASS.
20. Seizure transaction 943f2d57... moves funds to FBI holding address bc1qpx7vyv...; present in the hop 3 examined set; matches the DOJ record — PASS.
21. Trap 1: hop 2's 130 BTC is not DarkSide money alone; the relay address also carried part of a second payment (Brenntag, May 11) — PASS, stated explicitly.
22. Skipped transactions, none merged: b0e381d0... (24 inputs, 1 output, hop 2); 4a064218... (31 inputs, 159 outputs, hop 3); daf38c7b... (24 inputs, 1 output, hop 3) — PASS, all three txids and input/output counts match the forensic report.
23. Reported May 28 consolidation was a joint transaction with 24 addresses — PASS.
24. Both 24-input transactions found live trip the guard, so the tool refuses to merge them — PASS.
25. Correct conservative call: merging 24 inputs would risk linking unrelated wallets — PASS.
26. Trace cannot be completed through the consolidation hop with this tool alone — PASS.
27. Continuation past that hop needs a different method (value-flow matching, off-chain labels), not a looser guard — PASS.
28. Trap 2: the tool flags the FBI holding address as the likely change output on the seizure transaction, and that label is wrong; the DOJ record shows it is the seizure transfer, not change back to the sender — PASS.
29. Inferences labelled as inferences only: hop 1 tx 61689f0c... likely change 153vFkLs...; hop 2 tx 9436dbf0... likely change 3EYkxQSU...; each could also be a payment to a new recipient — PASS.
30. Shape match only: hop 2 tx b0e381d0... and hop 3 tx daf38c7b... each have 24 inputs and 1 output, matching the shape of the reported May 28 joint transaction; neither is confirmed as the May 28 transaction by timestamp — PASS.
31. What this does not prove: clustering links addresses, not people; the 15% developer share was not seized and is not traced; a mixer or CoinJoin breaks the trail; amounts are window totals, not lifetime totals — PASS, all four stated.
32. Source URLs (DOJ, Elliptic, Wolfram, ISACA) — PASS, all four match `sources/verified-facts.md`.

## Script — findings

Word count independently re-counted by the reviewer: **164 words of narration, excluding the Sources line** (169 including it). **PASS** — inside the 140-170 word band. Runtime at 150 wpm: 164 / 150 x 60 = **65.6 s**. **PASS** — inside 45-75 s. First person present ("I will show you", "My tool"). **PASS**.

1. Word count 164, narration only — PASS (re-counted, see above).
2. Runtime about 65 s at normal pace — PASS (65.6 s at 150 wpm).
3. Hook: "The FBI got the ransom back." — **FIX (FIX-1)**. Overstates recovery; only 63.7 of ~75 BTC was seized.
4. May 7, 2021, DarkSide hit Colonial Pipeline and shut it down — PASS.
5. The next day, Colonial paid about 75 BTC, about $4.4M at the time — PASS. May 8 is the next day; amount and dollar figure match.
6. Elliptic reported about 85 percent, about 63.75 BTC, went to the affiliate who ran the attack — PASS.
7. The other 15 percent went to the developers — PASS.
8. First hop: the ransom address received 75.0005 BTC across 3 transactions — PASS.
9. Second hop: 63.7 BTC moved on May 9 through the relay address — PASS. Uses the public-record 63.7 BTC figure, not the hop 2 window totals.
10. Hop 2 window totals (130.34625192 received / 171.54976631 sent) do not appear in the script — PASS. Trap avoided. Closest call: Brenntag is not named in the script. That is not a falsehood — nothing in the script presents hop 2 totals as DarkSide money — and the brief plus storyboard note 5 carry the Brenntag context. Naming Brenntag would cost roughly 8 words and force a rebalance; the Coordinator may add it in the revision round, but it is not required for accuracy.
11. Third hop: the funds sat in the affiliate address — PASS. Closest call: vague (no address or amount claimed), but supported — funds consolidated into bc1qq2euq8... on May 28 and were emptied June 7. No number is asserted, so no number can be wrong.
12. May 28, funds consolidated through a joint transaction with 24 addresses — PASS.
13. My tool skips transactions with 10 or more inputs, so it refused to merge them — PASS.
14. Merging them could link unrelated wallets — PASS.
15. June 7, the FBI seized 63.7 BTC, about $2.3M — PASS.
16. They had obtained the private key — PASS.
17. They did not hack Bitcoin — PASS. Correctly rebuts the "FBI hacked Bitcoin" framing; the seizure was by private key, per DOJ.
18. Clustering links addresses, not people — PASS.
19. The 15 percent developer share was not traced — PASS.
20. Sources: DOJ, Elliptic, Wolfram, ISACA — PASS. (Listed as on-screen/end-card text; excluded from the word count, consistent with the script's own count.)
21. First person throughout ("I will show you", "My tool") — PASS.
22. Closing lines ("Clustering links addresses, not people. And the 15 percent developer share was not traced.") have no narration line in any shot — **FIX (FIX-2)**. See FIX-2 above.

## Storyboard — findings

Word-for-word narration check: every storyboard narration line was compared sentence by sentence against `output/script-60s.md`. Shots 1-9 match verbatim, including Shot 3 ("The next day, Colonial paid about 75 BTC, about $4.4M at the time."). The only gap is the closing lines (FIX-2).

1. Shot 1 (0:00-0:06): plain dark-blue title card, amber hook text, no photo/document/footage — PASS. Honestly labelled as a title card, not evidence. Narration verbatim. (Wording shares FIX-1.)
2. Shot 2 (0:06-0:13): plain date card "May 7, 2021", no pipeline photo or footage — PASS. The "Cannot show" note correctly refuses stock or AI pipeline imagery. Narration verbatim.
3. Shot 3 (0:13-0:21): narration verbatim — PASS. This was the explicitly requested check: storyboard Shot 3 says "The next day, Colonial paid about 75 BTC, about $4.4M at the time." The script says exactly that.
4. Shot 3 visual: real screenshot of the DOJ press release (public-domain government source), key payment sentence highlighted in amber, enough surrounding text for context; lower third "Hop 1 trace: 75.0005 BTC received" — PASS. Matches the channel style rules.
5. Shot 4 (0:21-0:28): split bar labelled "Reported by Elliptic", 85% affiliate (~63.75 BTC) / 15% developers, 15% branch marked "not traced" — PASS. Narration verbatim.
6. Shot 5 (0:28-0:35): hop 1 trace table, address 15JFh88F..., 3 transactions, 3 clusters, 0 skipped, received 75.0005 BTC, labelled as a trace output table — PASS. Narration verbatim.
7. Shot 6 (0:35-0:42): flow diagram, relay address bc1qxu83k5..., labelled "63.7 BTC, May 9"; the hop 2 window total of 130.34625192 BTC does NOT appear on screen — PASS. Trap avoided. Narration verbatim.
8. Shot 7 (0:42-0:48): hop 3 trace table, bc1qq2euq8..., 4 transactions, 1 cluster, 2 skipped, received 75.50943453 BTC, sent 75.50838205 BTC, captioned "Window totals only, transactions examined in this hop" — PASS. Narration verbatim.
9. Shot 8 (0:48-0:56): 24-input diagram, txids b0e381d0... and daf38c7b... labelled "shape match only, not confirmed as the May 28 transaction by timestamp", guard-rule card "skips transactions with 10+ inputs. Not merged." — PASS. Narration verbatim.
10. Shot 8 omits the third skipped transaction 4a064218... (31 inputs, 159 outputs) — PASS. It is not a 24-input transaction, so it does not belong in the 24-input diagram; the brief covers it.
11. Shot 9 (0:56-1:05): real DOJ screenshot with the 63.7 BTC seizure sentence highlighted in amber; flow line affiliate address bc1qq2euq8... to FBI holding address bc1qpx7vyv..., seizure transaction 943f2d57... — PASS. Narration verbatim for the three payoff sentences.
12. Shot 9 labels the FBI holding address "seizure transfer to the FBI", never "change" — PASS. Trap avoided; matches the forensic report's change-heuristic miss.
13. Shot 9 end card: "Clustering links addresses, not people. And the 15 percent developer share was not traced. Sources: DOJ, Elliptic, Wolfram, ISACA." as on-screen text — PASS as text; delivery mode is FIX-2 (spoken vs on-screen).
14. "Cannot show" notes 1-8: no pipeline/shutdown imagery, no faces, no developer-wallet flow, no private key shown, hop 2 130 BTC kept off screen, FBI address never labelled change, 24-input txids labelled shape-match only, no full commercial article screenshot — PASS. All eight are honest and match the sources.
15. Thumbnails (3 options): DOJ receipt crop "63.7 BTC SEIZED"; flow diagram "FOLLOW THE 75 BTC"; split bar "WHO GOT THE RANSOM?" — PASS. All use verified numbers and real visuals; none claims the developers were caught or the money fully recovered. (Thumbnail 1's framing is fine; it is the title wording, not the thumbnail, that shares FIX-1.)
16. Titles (3 options), character counts re-checked: "The FBI Got the Ransom Back" 27 chars, "How the FBI Traced 63.7 Bitcoin" 31 chars, "75 Bitcoin Paid. 63.7 Seized." 29 chars — PASS, all under 60. Title 1 shares the FIX-1 overstatement; titles 2 and 3 are accurate as written.
17. Music note: tense, investigative, low-key, slow pulse, sparse minor-key motif, sting at hook and turn — PASS. Matches the channel style guide.
18. Per-shot timings vs narration load — **FIX (FIX-3)**. Shot 4 at 206 wpm, Shot 8 at 255 wpm, Shot 9 at 210 wpm (after the 3 s end card) cannot be delivered at a normal pace.
19. Receipts list: 75 BTC payment (Shot 3), 63.7 BTC seizure (Shot 9), 24-input consolidation tx (Shot 8) — PASS. Closest call: the numbering runs Receipt 1, Receipt 2 (Shot 9), Receipt 3 (Shot 8), i.e. by importance rather than screen order. Not an error; renumbering for screen order is optional.
20. No AI image depicts a real person, place, or document anywhere in the storyboard — PASS. No full commercial article screenshot is used anywhere — PASS.

## Closest calls (PASS, recorded so the revision round can consider them)

- Brenntag unnamed in the script (finding 10 above). Not a falsehood; brief and storyboard carry it.
- "The funds sat in the affiliate address" is vague but supported (finding 11 above).
- Gemini's generic suggestions conflicted with the spec and the sources and were rejected (see Gemini note above).
- Receipts numbered by importance, not screen order (storyboard finding 19 above).

## What the revision round must do

1. Fix FIX-1 (qualify the hook and Title option 1, or drop Title option 1).
2. Fix FIX-2 (choose option (a) speak the closing lines or (b) move them out of the narration and restate the count; correct the storyboard header claim either way).
3. Fix FIX-3 (rebalance per-shot timings inside the ~65 s total; no words change).
4. Nothing else in the three deliverables needs changing. The research brief needs no revision.

## Sign-off

Not signed off. TASK-04 stays TODO until the revision round lands and round 2 re-checks FIX-1, FIX-2, and FIX-3 plus a full re-count of words and per-shot wpm.
