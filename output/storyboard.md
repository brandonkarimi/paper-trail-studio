# Storyboard — Colonial Pipeline / DarkSide (60-second explainer)

Role: Visual Producer. Channel: The Paper Trail, @thepapertrailcrime.
Format: 9:16, 45-75 seconds, dark blue / amber, evidence-led, Coffeezilla-style.
Script: `output/script-60s.md` (166 words, about 66 seconds at normal pace; spoken narration 66.0 s plus a 3 s end card = 69 s total video, inside the 45-75 s spec).
Narration lines below are copied from the script verbatim, word for word, including the closing lines in Shot 9, which are both spoken as narration and shown as on-screen end-card text. Verified against the revised script (see Per-shot timing check below).
Evidence rule: real screenshots of public-domain government sources (DOJ release) with the key sentence highlighted in amber; commercial news stays headline / outlet / date only; no AI image depicts a real person, place, or document; stylized quote cards only as a fallback and never presented as a document.

## Shots (9 shots, one per script beat)

### Shot 1 — 0:00-0:06.5 — Hook (16 words / 6.5 s = 148 wpm)
- Narration: "The FBI got most of the ransom back. I will show you how they got it."
- On-screen visual: Plain dark-blue title card, amber text of the hook line. No photo, no document, no footage. This is a title card, not evidence.
- Evidence source: None. Title card only.

### Shot 2 — 0:06.5-0:11.5 — The attack (12 words / 5.0 s = 144 wpm)
- Narration: "On May 7, 2021, DarkSide hit Colonial Pipeline and shut it down."
- On-screen visual: Plain date card: "May 7, 2021" with the narration line as on-screen text. No pipeline photo, no footage.
- Evidence source: DOJ / Elliptic via `sources/verified-facts.md`, public record. See "Cannot show" note 1.

### Shot 3 — 0:11.5-0:16.5 — The payment (RECEIPT 1: 75 BTC) (13 words / 5.0 s = 156 wpm)
- Narration: "The next day, Colonial paid about 75 BTC, about $4.4M at the time."
- On-screen visual: Real screenshot of the DOJ press release (public-domain government source), with the key sentence stating the payment amount highlighted in amber, enough surrounding text visible to show it in context. Lower third: "Hop 1 trace: 75.0005 BTC received".
- Evidence source: DOJ press release, https://www.justice.gov/usao-ndca/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists ; live trace hop 1, `darkside-first-hop-report.md` (3 transactions, 3 clusters, 0 skipped; received 75.0005 BTC, sent 75.00035939 BTC).

### Shot 4 — 0:16.5-0:26 — The split (24 words / 9.5 s = 152 wpm)
- Narration: "Elliptic reported about 85 percent, about 63.75 BTC, went to the affiliate who ran the attack. The other 15 percent went to the developers."
- On-screen visual: Simple split bar diagram built from the reported numbers, labelled "Reported by Elliptic": 85% affiliate (~63.75 BTC) / 15% developers. The 15% branch is marked "not traced" (see "Cannot show" note 3). No document screenshot.
- Evidence source: Elliptic, "US Authorities Seize DarkSide Ransom", via `sources/verified-facts.md`.

### Shot 5 — 0:26-0:30.5 — Hop 1 (11 words / 4.5 s = 147 wpm)
- Narration: "First hop: the ransom address received 75.0005 BTC across 3 transactions."
- On-screen visual: Trace output table built from the hop 1 report: address 15JFh88FcE4WL6qeMLgX5VEAFCbRXjc9fr (truncated on screen as 15JFh88F...), 3 transactions, 3 clusters, 0 skipped, received 75.0005 BTC. Labelled as a trace output table, not a document screenshot.
- Evidence source: Live trace hop 1, `darkside-first-hop-report.md`.

### Shot 6 — 0:30.5-0:35.5 — Hop 2 (12 words / 5.0 s = 144 wpm)
- Narration: "Second hop: 63.7 BTC moved on May 9 through the relay address."
- On-screen visual: Address flow diagram built from the hop reports: ransom address -> relay address bc1qxu83k5qkj8kcqdqqenwzn7khcw4llfykeqwg45 (truncated on screen as bc1qxu83k5...), labelled "63.7 BTC, May 9". The hop 2 window total of 130.34625192 BTC does NOT appear on screen (see "Cannot show" note 5).
- Evidence source: Live trace hop 2, `darkside-hop2-report.md`; timeline in `sources/verified-facts.md`.

### Shot 7 — 0:35.5-0:39 — Hop 3 (9 words / 3.5 s = 154 wpm)
- Narration: "Third hop: the funds sat in the affiliate address."
- On-screen visual: Trace output table built from the hop 3 report: address bc1qq2euq8pw950klpjcawuy4uj39ym43hs6cfsegq (truncated on screen as bc1qq2euq8...), 4 transactions, 1 cluster, 2 skipped, received 75.50943453 BTC, sent 75.50838205 BTC. Caption on screen: "Window totals only, transactions examined in this hop".
- Evidence source: Live trace hop 3, `darkside-hop3-report.md`.

### Shot 8 — 0:39-0:52 — The turn (RECEIPT 3: 24-input consolidation tx) (34 words / 13.0 s = 157 wpm)
- Narration: "On May 28, the funds consolidated through a joint transaction with 24 addresses. My tool skips transactions with 10 or more inputs, so it refused to merge them. Merging them could link unrelated wallets."
- On-screen visual: Address flow diagram built from the hop reports: 24 input addresses converging to 1 output, with the two live 24-input transactions named by truncated txid, b0e381d0... and daf38c7b..., each labelled "shape match only, not confirmed as the May 28 transaction by timestamp". Beside it, a guard-rule card: "Guard: skips transactions with 10+ inputs. Not merged."
- Evidence source: Live trace hops 2 and 3 (`darkside-hop2-report.md`, `darkside-hop3-report.md`); forensic report, Finding: the guard stops the trace at the consolidation hop.

### Shot 9 — 0:52-1:06 spoken, 1:06-1:09 end card — The payoff (RECEIPT 2: 63.7 BTC seizure) (35 words / 14.0 s spoken = 150 wpm)
- Narration: "On June 7, the FBI seized 63.7 BTC, about $2.3M. They had obtained the private key. They did not hack Bitcoin. Clustering links addresses, not people. And the 15 percent developer share was not traced."
- On-screen visual: Real screenshot of the DOJ press release (public-domain government source), with the key sentence on the 63.7 BTC seizure highlighted in amber, enough surrounding text visible to show it in context. Below it, a flow line: affiliate address bc1qq2euq8... -> FBI holding address bc1qpx7vyv5tp7dm0g475ev527krg764t73dh77gls, labelled with seizure transaction 943f2d576ed8d9f388ba75eb82fe35cce29479b84121827ac368a5a94f44cf7a (truncated on screen as 943f2d57...). The FBI holding address is labelled "seizure transfer to the FBI", never "change" (see "Cannot show" note 6).
- Evidence source: DOJ press release (same URL as Shot 3); live trace hop 3, `darkside-hop3-report.md`.
- End card (same shot, final 3 seconds, 1:06-1:09, after the spoken narration ends): "Clustering links addresses, not people. And the 15 percent developer share was not traced. Sources: DOJ, Elliptic, Wolfram, ISACA." On-screen text card, no document screenshot. The closing lines are spoken in the narration above and repeated here as on-screen text.

## Per-shot timing check (revision round, FIX-3)

Spoken narration totals 166 words in 66.0 s (about 151 wpm on average), matching the revised script. The 3 s end card follows the spoken narration, so the full video is 69 s, inside the 45-75 s spec. Every shot is at or under 160 wpm. Note: Shot 9 spoken is 14.0 s, not the indicative 9 s in TASK-05 — 9 s for 35 words would be 233 wpm, so the closing lines FIX-2 adds (14 words) force the longer spoken time; Shot 4 is 9.5 s and Shot 8 is 13.0 s, close to the indicative 10 s and 14 s. Time was taken from Shots 2, 5, 6, 7, which were running at 90-103 wpm.

| Shot | Words | Seconds (spoken) | Wpm |
| --- | --- | --- | --- |
| 1 — Hook | 16 | 6.5 | 148 |
| 2 — The attack | 12 | 5.0 | 144 |
| 3 — The payment | 13 | 5.0 | 156 |
| 4 — The split | 24 | 9.5 | 152 |
| 5 — Hop 1 | 11 | 4.5 | 147 |
| 6 — Hop 2 | 12 | 5.0 | 144 |
| 7 — Hop 3 | 9 | 3.5 | 154 |
| 8 — The turn | 34 | 13.0 | 157 |
| 9 — The payoff (spoken) | 35 | 14.0 | 150 |
| End card (no narration) | — | 3.0 | — |
| **Total** | **166** | **66.0 spoken / 69.0 video** | **~151 spoken avg** |

## Receipts — the three numbers that matter

- 75 BTC payment: Shot 3. Exact visual: real screenshot of the DOJ press release with the payment sentence highlighted in amber, plus the hop 1 trace output table (75.0005 BTC received across 3 transactions).
- 63.7 BTC seizure: Shot 9. Exact visual: real screenshot of the DOJ press release with the seizure sentence highlighted in amber, plus the flow line to the FBI holding address with seizure transaction 943f2d57... named.
- 24-input consolidation tx: Shot 8. Exact visual: address flow diagram built from the hop 2 and hop 3 reports, 24 inputs to 1 output, naming truncated txids b0e381d0... and daf38c7b..., labelled shape match only, beside the guard-rule card (skips transactions with 10+ inputs).

## Cannot show — flagged, not invented

1. The May 7 attack and shutdown: no real photo or footage of the pipeline shutdown exists in the sources. Shot 2 uses a plain date card. Do not substitute stock or AI imagery of a pipeline, a control room, or a shutdown.
2. DarkSide operators and the FBI seizure: no real images of the people involved exist in the sources. No faces appear anywhere in this video. Do not use AI images of a real person.
3. The 15% developer share: no destination address or visual evidence for it exists in the sources. Shot 4 marks it "not traced". Do not draw a flow to a developer wallet.
4. The private key: it cannot and must not be shown. Shot 9 uses the DOJ wording only ("having obtained its private key").
5. Hop 2's 130.34625192 BTC window total: it is more than the affiliate share because the relay address also carried part of a second payment (Brenntag, May 11). It must not appear on screen as DarkSide money. Shot 6 shows only the 63.7 BTC May 9 movement.
6. The FBI holding address on the seizure transaction: the tool flags it as a likely change output, and that label is wrong. The DOJ record shows it is the seizure transfer. Shot 9 labels it as a seizure transfer, never as change.
7. The 24-input transactions: b0e381d0... and daf38c7b... match the shape of the reported May 28 joint transaction only. Neither is confirmed as the May 28 transaction by timestamp. Shot 8 labels them "shape match only".
8. No full commercial article screenshot is used anywhere. Commercial sources (Elliptic, Wolfram, ISACA) appear as headline / outlet / date or as a named source on the end card only.

## Thumbnails (3 options)

1. DOJ receipt crop: a still of the Shot 9 DOJ screenshot with the "63.7 BTC" sentence highlighted, overlaid with the title text "63.7 BTC SEIZED". Why it works: the receipt is the story, it is a real public-domain document, and it promises exactly what the video shows. No face, no invented image.
2. The money trail: the Shot 6/9 flow diagram as a still, 75 BTC -> 63.7 BTC -> FBI, amber trail on dark blue, overlaid with "FOLLOW THE 75 BTC". Why it works: it shows the trace in one image and the numbers are all verified. No clickbait, the video delivers the trail.
3. The split bar: the Shot 4 split bar, 85% affiliate / 15% developers, overlaid with "WHO GOT THE RANSOM?". Why it works: it asks the question the video answers from the Elliptic report. It does not claim the developers were caught or the money was fully recovered.

## Titles (3 options, each under 60 characters)

1. "The FBI Got Most of the Ransom Back" (35 characters)
2. "How the FBI Traced 63.7 Bitcoin" (31 characters)
3. "75 Bitcoin Paid. 63.7 Seized." (29 characters)

## Music note

Tense, investigative, low-key. A slow pulse with a sparse minor-key motif, kept low under narration. Short sting at the hook (Shot 1, "The FBI got most of the ransom back") and at the turn (Shot 8, the 24-address consolidation where the tool refuses to merge). No neutral drone, nothing upbeat. Royalty-free investigative track with licence verified and attribution kept, or an original synthesized score, per the channel style guide.
