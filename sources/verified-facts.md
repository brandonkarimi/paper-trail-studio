# Verified facts — Colonial Pipeline / DarkSide
Source of truth for every agent. Copied from `../bitcoin-clustering/darkside-forensic-report.md` (finished Nov 19, 2026, all three hops run live against Blockstream). Do not invent numbers. If a number is not here, leave it out or mark it as needing a source.

## Public record
- May 7, 2021: Colonial Pipeline hit by DarkSide ransomware; pipeline shut down.
- May 8, 2021: Colonial paid ~75 BTC (~$4.4M at the time) to DarkSide.
- Split reported by Elliptic: 85% (~63.75 BTC) to the affiliate who ran the attack, 15% to the DarkSide developers.
- May 13, 2021: DarkSide announces it is disbanding.
- May 28, 2021: funds consolidate through a joint transaction with 24 addresses.
- June 7, 2021: DOJ/FBI seized 63.7 BTC (~$2.3M) from the affiliate's address, having obtained its private key.

## Sources
- DOJ: https://www.justice.gov/usao-ndca/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists
- Elliptic: https://www.elliptic.co/insights/us-authorities-seize-darkside/
- Wolfram: https://blog.wolfram.com/2021/06/09/darkside-update-the-fbi-hacks-the-hackers/
- ISACA: https://www.isaca.org/resources/news-and-trends/isaca-now-blog/2021/did-the-fbi-hack-bitcoin-deconstructing-the-colonial-pipeline-ransom

## Live trace (clustering tool, stdlib-only, 8/8 tests pass)
Tool: common-input heuristic with union-find, CoinJoin guard skips txs with 10+ inputs, change detection flags a single fresh output as likely change. Each hop ran with `--max-txs 10`. Amounts below are totals for the transactions actually examined in that hop, not lifetime totals.

- Hop 1, address 15JFh88FcE4WL6qeMLgX5VEAFCbRXjc9fr: 3 txs, 3 clusters, 0 skipped. Received 75.0005 BTC, sent 75.00035939 BTC. Matches the published ransom amount.
- Hop 2, address bc1qxu83k5qkj8kcqdqqenwzn7khcw4llfykeqwg45: 4 txs, 3 clusters, 1 skipped. Received 130.34625192 BTC, sent 171.54976631 BTC. More than the 63.7 BTC affiliate share because this address also relayed part of a second payment (Brenntag, May 11). Do NOT present 130 BTC as DarkSide money alone.
- Hop 3, address bc1qq2euq8pw950klpjcawuy4uj39ym43hs6cfsegq: 4 txs, 1 cluster, 2 skipped. Received 75.50943453 BTC, sent 75.50838205 BTC. Seizure tx 943f2d576ed8d9f388ba75eb82fe35cce29479b84121827ac368a5a94f44cf7a moves funds to FBI holding address bc1qpx7vyv5tp7dm0g475ev527krg764t73dh77gls.
- Skipped txs (CoinJoin guard, 10+ inputs, not merged): b0e381d02d966acbcd9224817e3db50b2bc3566e0060db36a6a17ee163152dd7 (24 inputs, 1 output); 4a064218c7e699e34c2d4cdf29823d7dc85b756aa0792555771be8d9d1266028 (31 inputs, 159 outputs); daf38c7b38eb0a587cf843f47000d5c294affb4f56017370ad48c5147f5e69d9 (24 inputs, 1 output).

## Findings and limits (label inferences as inferences)
- The guard stops the trace at the consolidation hop. Merging 24 inputs would risk linking unrelated wallets. Correct conservative call, but the trace cannot be completed through that hop with this tool alone.
- Change-heuristic miss: the tool flags the FBI holding address as likely change on the seizure tx. That label is wrong. The DOJ record shows it is the seizure transfer to the FBI, not change back to the sender.
- Likely change outputs (inference only, could also be a payment to a new recipient): 153vFkLst2ECxZdPgSekefPHXWeyP1DNvj (hop 1, tx 61689f0c...); 3EYkxQSUv2KcuRTnHQA8tNuG7S2pKcdNxB (hop 2, tx 9436dbf0...).
- Clustering links addresses, not people. Attribution to a named person or group needs off-chain evidence.
- The 15% developer share was not seized and is not traced here.
- A mixer or CoinJoin breaks the trail.

## Channel style (The Paper Trail, @thepapertrailcrime)
- 9:16, 45-75 seconds, evidence-led, Coffeezilla-style: show the receipts on screen.
- Real screenshots of public-domain government sources (DOJ release) with the key sentence highlighted; commercial news stays headline/outlet/date only.
- No AI image may depict a real person, place, or document. No method details. No victim shaming. AI disclosure required.
- Music: tense, investigative, low-key.
