# Team vs single prompt — same request, two methods

Same request both times: a 60-second Paper Trail script on Colonial Pipeline / DarkSide, amounts, dates, how the money moved.

- Team: Coordinator + Researcher (Codex) + Scriptwriter (Gemini) + Visual Producer (Codex) + QA Reviewer (Gemini), file handoffs, one revision round, QA sign-off. Deliverables: research brief, 166-word script, 9-shot storyboard, fact-check sheet.
- Baseline: one prompt, one Gemini call, no sources, no roles, no review. Output in `baseline-output.md`, raw and unedited.

## Counts

| | Team | Baseline |
|---|---|---|
| Voiceover words | 166 (in 140-170 band) | 137 (below the band) |
| Total runtime | 69 s (66 spoken + 3 end card, in 45-75 s) | Claims 60 s, never verified |
| Shots / scenes | 9 shots, every one 144-157 wpm | 5 scenes; scene 1 is 26 words in 6 s = 260 wpm, undeliverable, uncaught |
| Sources listed | DOJ, Elliptic, Wolfram, ISACA + 4 hop reports | None in the output |
| Numbers sourced | Every number traced to `sources/verified-facts.md` | 75 BTC, $4.4M, 63.7 BTC, $2.3M correct; split given with no numbers |
| Review rounds | 2 (round 1: 70 PASS / 3 FIX; round 2: signed off) | 0 |

## What the baseline gets wrong (each checked against `sources/verified-facts.md`)

1. Title "How the FBI Hacked the Ransomware Hackers" + "the FBI pulled off an impossible crypto heist". The seizure was by private key, not hacking. The team script says "They did not hack Bitcoin." The baseline's punchier title is built on the false claim.
2. "Took down nearly half the US East Coast's fuel supply." Not in the verified facts. The pipeline shut down; no share is sourced. Invented.
3. "The Russian cybercrime syndicate DarkSide." Nationality and syndicate attribution are not in the verified facts. Clustering links addresses, not people. The team never asserts who ran it.
4. "Facing nationwide panic" + gas-station panic visuals ("OUT OF GAS" signs, long lines). Not in the verified facts. QA rejected this exact angle for the team in round 1 because it is not sourced. The baseline leads with it.
5. "Quietly paid." Invented color. No source says how the payment was made.
6. The split has no numbers: "sending a cut to their developers." The team gives 85% / ~63.75 BTC to the affiliate, 15% to the developers, sourced to Elliptic.
7. "Federal agents tracked every hop across the public ledger." False. The trace stops at the consolidation hop: the CoinJoin guard skips 10+ input transactions, so the 24-input consolidation cannot be merged with this tool. The team's turn is built on this limit.
8. No hop totals, no addresses, no txids, no guard finding, no Brenntag relay, no change-heuristic miss. The baseline never shows its work because it has none.
9. "Every dollar leaves a footprint." Wrong twice: it is Bitcoin, not dollars, and a mixer or CoinJoin breaks the trail. The team states both limits.
10. Visual cue "FBI seal." Using the FBI seal implies official affiliation. The channel rule forbids DOJ/FBI/official-sounding presentation. The team uses a DOJ release screenshot, which is a public-domain source, not a seal.
11. "Host at desk" / "Host to camera." There is no host-on-camera format in the channel. Invented.
12. No sources. A viewer cannot check anything in the baseline. Every team claim has a fact-check row.

## What the baseline did better

- Speed. One call, about 30 seconds, vs the team's multi-step run with task files, handoffs, and two review rounds.
- Punch. "Impossible crypto heist" and "DarkSide took the gas; the FBI followed the paper trail" are better lines than the team's qualified hook. The team paid for accuracy with punch: "most of the ransom back" is honest and flatter.
- Structure. JSON scenes with timestamps are easy to parse. The team delivers the same structure only in the storyboard, after three agents.

## What the team did better

- Accuracy. Zero invented numbers, zero unsourced claims, after QA caught three real errors the baseline never would have caught (hook overstatement, spoken-vs-text closing lines, undeliverable shot timings).
- Evidence. Real DOJ screenshots with highlighted sentences, trace tables built from live hop reports, and 8 honest "cannot show" flags instead of invented visuals.
- Shootability. Every shot has a timestamp, narration line, visual, and source, all at a deliverable pace (144-157 wpm). The baseline's first scene cannot be spoken at its own timing.
- Limits stated. The guard stopping the trace, the 15% share not traced, and "addresses, not people" are in the script. The baseline claims a complete trace.

## What the team did worse

- Overhead. Task files, a status board, and two review rounds for a 60-second video. For a throwaway draft, the baseline is faster.
- The hook. Qualifying it ("most of") is correct and less exciting.
- Brenntag is still unnamed in the team script (QA's closest call). The brief and storyboard carry it, but the spoken script does not. Same gap as the baseline, smaller: the team at least never shows the hop 2 window total as DarkSide money.

## Verdict

The single prompt writes a better trailer and a worse investigation. It is confident, fast, and wrong in 12 checkable ways, 3 of them in the first 6 seconds. The team is slower and flatter, and every claim in it can be checked. For this channel, where the rule is accuracy over engagement, that is the difference that matters.
