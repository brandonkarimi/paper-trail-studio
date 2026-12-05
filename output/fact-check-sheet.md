# Fact-check sheet — Colonial Pipeline / DarkSide 60-second script

Package: The Paper Trail studio, CS4680 Assignment 5. One row per claim in `output/script-60s.md`. Sources are `sources/verified-facts.md` unless a row says otherwise. Verdicts: PASS = verified against the source; FIX = the claim as worded is not supported and must change in the revision round.

Word count (re-counted by QA in round 2, narration only, Sources line excluded): **166 words — PASS** (band 140-170).
Runtime at 150 wpm: **66.4 s spoken (66.0 s allocated in the storyboard, 150.9 wpm average) + 3 s end card = 69 s total video — PASS** (band 45-75 s).

| # | Claim (as worded in the script) | Source | Verdict | Note |
|---|---|---|---|---|
| 1 | "The FBI got most of the ransom back." (Hook) | DOJ via verified-facts: seized 63.7 BTC of ~75 BTC paid, June 7, 2021; 15% developer share not seized, not traced (forensic report) | **PASS** | Revised in round 2 (FIX-1). "Most" qualifies the claim; only 63.7 of ~75 BTC was seized, and the script later states exactly that. Same qualification in storyboard Shot 1 narration and Title option 1 ("The FBI Got Most of the Ransom Back", 35 chars, re-counted by QA). No unqualified "got the ransom back" remains anywhere in the script, storyboard, brief, or verified facts. |
| 2 | "On May 7, 2021, DarkSide hit Colonial Pipeline and shut it down." | Verified-facts, Public record; forensic report, Case facts | PASS | Date, attacker, shutdown all match. |
| 3 | "The next day, Colonial paid about 75 BTC, about $4.4M at the time." | Verified-facts: May 8, 2021, ~75 BTC (~$4.4M); DOJ / Elliptic | PASS | "The next day" = May 8. Amount and dollar figure match. |
| 4 | "Elliptic reported about 85 percent, about 63.75 BTC, went to the affiliate who ran the attack." | Verified-facts: split reported by Elliptic, 85% (~63.75 BTC) to the affiliate | PASS | 85% of 75 = 63.75; arithmetic checks. Attribution "reported by Elliptic" is correct. |
| 5 | "The other 15 percent went to the developers." | Verified-facts: 15% to the DarkSide developers (Elliptic) | PASS | Matches the reported split. |
| 6 | "First hop: the ransom address received 75.0005 BTC across 3 transactions." | Verified-facts, Hop 1: address 15JFh88F..., 3 txs, received 75.0005 BTC | PASS | Exact figure matches the live trace. |
| 7 | "Second hop: 63.7 BTC moved on May 9 through the relay address." | Verified-facts, Timeline: May 9, 2021, 63.7 BTC (affiliate share) moves via bc1qxu83k5... | PASS | Uses the public-record 63.7 BTC figure. The hop 2 window totals (130.34625192 received / 171.54976631 sent) correctly do not appear; those totals include part of a second payment (Brenntag, May 11) and must not be presented as DarkSide money alone. Brenntag is not named in the script; the brief and storyboard note 5 carry that context. |
| 8 | "Third hop: the funds sat in the affiliate address." | Verified-facts, Timeline: May 28 consolidation into bc1qq2euq8..., emptied June 7 (seizure) | PASS | Vague but supported; no address or amount is asserted, so no number can be wrong. |
| 9 | "On May 28, the funds consolidated through a joint transaction with 24 addresses." | Verified-facts, Public record + forensic report, Finding: joint transaction with 24 addresses | PASS | Forensic Timeline says "joint tx with 23 other addresses" — same fact (24 total including the 3EYkxQSU... address). |
| 10 | "My tool skips transactions with 10 or more inputs, so it refused to merge them." | Verified-facts, Live trace: CoinJoin guard skips txs with 10+ inputs | PASS | Guard threshold and behaviour match. |
| 11 | "Merging them could link unrelated wallets." | Verified-facts: merging 24 inputs would risk linking unrelated wallets | PASS | Matches the forensic report's Finding verbatim in substance. |
| 12 | "On June 7, the FBI seized 63.7 BTC, about $2.3M." | Verified-facts: June 7, 2021, DOJ/FBI seized 63.7 BTC (~$2.3M); DOJ | PASS | Date, amount, dollar figure match. |
| 13 | "They had obtained the private key." | Verified-facts: seized "having obtained its private key"; forensic report, Hop 3 | PASS | Matches the DOJ record. |
| 14 | "They did not hack Bitcoin." | Verified-facts + forensic report, Inferences: seizure was a transfer to the FBI holding address after obtaining the private key; ISACA "Did the FBI Hack Bitcoin?" | PASS | Correct rebuttal of the "hacked Bitcoin" framing; supported by the private-key fact. |
| 15 | "Clustering links addresses, not people." | Verified-facts, Findings and limits; forensic report, What this does not prove | PASS | Exact limit stated in the sources. Delivery resolved in round 2 (FIX-2): this line is now spoken narration in storyboard Shot 9 (35-word shot) and also repeated as end-card text. The claim itself was verified in round 1. |
| 16 | "And the 15 percent developer share was not traced." | Verified-facts: the 15% developer share was not seized and is not traced here | PASS | Matches the sources. Delivery resolved in round 2 (FIX-2): same as row 15 — now spoken narration in Shot 9 as well as end-card text. |
| 17 | "Sources: DOJ, Elliptic, Wolfram, ISACA." | Verified-facts, Sources (all four URLs listed) | PASS | Source list, not a factual claim. Excluded from the 166-word narration count; appears as end-card text in the storyboard. |

## Trap checks (summary)

| Trap | Result |
|---|---|
| Hop 2 130 BTC presented as DarkSide money alone | Avoided — window totals never appear in the script; storyboard Shot 6 keeps them off screen. |
| FBI holding address called change | Avoided — storyboard Shot 9 labels it "seizure transfer to the FBI", never change. |
| "FBI hacked Bitcoin" | Avoided — script says "They did not hack Bitcoin." and gives the private-key reason. |
| Brenntag omitted | Context carried in the brief and storyboard note 5; the script never presents hop 2 totals, so no false claim results. Closest call, not a FIX. |
| 15% developer share claimed as traced | Avoided — script says it "was not traced". |
| Inference presented as fact | Avoided — neither likely-change inference (153vFkLs..., 3EYkxQSU...) appears as fact in the script. |
| Word count outside 140-170 | 166 words — inside. Re-counted by QA in round 2 (was 164 in round 1; +2 words from the FIX-1 hook qualification, "most of"). |
| Runtime outside 45-75 s | 66.4 s spoken at 150 wpm (66.0 s allocated) + 3 s end card = 69 s total video — inside. Per-shot timings rebalanced in round 2 (FIX-3): every shot at or under 160 wpm, fastest Shot 8 at 156.9 wpm. |
| Storyboard evidence vs channel style | PASS — DOJ screenshots are public-domain government sources; no AI person/place/document; no full commercial article screenshot; unshowable items flagged, not invented. |
| Storyboard narration matches script verbatim | PASS for all 9 shots, 17 of 17 sentences word for word, 166 words both sides — re-checked by QA in round 2 (FIX-2 resolved). Shot 3 checked word for word: "The next day, Colonial paid about 75 BTC, about $4.4M at the time." matches exactly. Closing lines are now spoken narration in Shot 9 and repeated as end-card text. |

## Status

Signed off in QA round 2 (2026-12-04, `review/review-round-2.md`). All 17 claims PASS. FIX-1 (hook qualified, "most"), FIX-2 (closing lines spoken in Shot 9, verbatim 17/17 sentences, 166 words), and FIX-3 (every shot at or under 160 wpm, 69 s total video) all PASS on independent re-count. No FIX verdicts remain. TASK-04 DONE.
