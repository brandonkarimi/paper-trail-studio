# Research brief — Colonial Pipeline / DarkSide

Role: Researcher. Source of truth: `sources/verified-facts.md` and the forensic report finished Nov 19, 2026 (`../bitcoin-clustering/darkside-forensic-report.md`). Every number below carries its source. No number in this brief comes from outside those sources.

## Method (live trace)

- Tool: Bitcoin Wallet Clustering Engine, Python stdlib only. Source: forensic report, Method.
- Method: common-input heuristic with union-find clustering. Source: forensic report, Method.
- CoinJoin guard: skips transactions with 10 or more inputs instead of merging them. Source: forensic report, Method.
- Change detection: flags a single fresh output as likely change. Source: forensic report, Method.
- Each hop ran with `--max-txs 10`. Source: forensic report, Method.
- Tests pass: 8/8. Source: forensic report, Method.
- Window warning: amounts in each hop are totals for the transactions actually examined in that hop. They are not lifetime totals for the address. Source: forensic report, Method and What this does not prove.

## Timeline (public record)

- May 7, 2021: Colonial Pipeline was hit by DarkSide ransomware. The pipeline shut down. Source: DOJ / Elliptic / Wolfram / ISACA via forensic report, Case facts.
- May 8, 2021: Colonial paid about 75 BTC (about $4.4M at the time) to DarkSide. Source: DOJ / Elliptic via forensic report, Case facts.
- May 9, 2021: 63.7 BTC, the affiliate share, moved via bc1qxu83k5qkj8kcqdqqenwzn7khcw4llfykeqwg45. Source: forensic report, Timeline.
- May 13, 2021: DarkSide announced it was disbanding. Source: forensic report, Timeline.
- May 28, 2021: funds consolidated through a joint transaction with 24 addresses, through 3EYkxQSUv2KcuRTnHQA8tNuG7S2pKcdNxB into bc1qq2euq8pw950klpjcawuy4uj39ym43hs6cfsegq. Source: forensic report, Timeline.
- June 7, 2021: DOJ/FBI seized 63.7 BTC (about $2.3M) from the affiliate address, having obtained its private key. Source: DOJ via forensic report, Case facts.

## Payment and split (public record)

- Payment: about 75 BTC (about $4.4M at the time), paid May 8, 2021. Source: DOJ / Elliptic via forensic report, Case facts.
- Split reported by Elliptic: 85% (about 63.75 BTC) to the affiliate who ran the attack, 15% to the DarkSide developers. Source: Elliptic via forensic report, Case facts.
- Seizure: 63.7 BTC (about $2.3M), seized June 7, 2021. Source: DOJ via forensic report, Case facts.

## Addresses

- 15JFh88FcE4WL6qeMLgX5VEAFCbRXjc9fr: ransom payment address. Source: live trace hop 1.
- bc1qxu83k5qkj8kcqdqqenwzn7khcw4llfykeqwg45: May 9 relay. Source: live trace hop 2.
- 3EYkxQSUv2KcuRTnHQA8tNuG7S2pKcdNxB: address tied to the May 28 joint transaction. Source: forensic report, Timeline.
- bc1qq2euq8pw950klpjcawuy4uj39ym43hs6cfsegq: affiliate share address, held the funds until the June 7 seizure. Source: live trace hop 3.
- bc1qpx7vyv5tp7dm0g475ev527krg764t73dh77gls: FBI holding address. Source: DOJ via forensic report, Hop 3.

## Live trace — hop totals (window totals only)

- Hop 1, 15JFh88FcE4WL6qeMLgX5VEAFCbRXjc9fr: 3 transactions, 3 clusters, 0 skipped. Received 75.0005 BTC, sent 75.00035939 BTC. Source: live trace hop 1. The 75.0005 BTC received matches the published ransom amount. Source: forensic report, Hop 1.
- Hop 1 also found one 2-address cluster (19jYgvt4... + bc1qt0975...) linked by a common-input transaction. Source: live trace hop 1.
- Hop 2, bc1qxu83k5qkj8kcqdqqenwzn7khcw4llfykeqwg45: 4 transactions, 3 clusters, 1 skipped. Received 130.34625192 BTC, sent 171.54976631 BTC. Source: live trace hop 2.
- Hop 3, bc1qq2euq8pw950klpjcawuy4uj39ym43hs6cfsegq: 4 transactions, 1 cluster, 2 skipped. Received 75.50943453 BTC, sent 75.50838205 BTC. Source: live trace hop 3.
- Seizure transaction: 943f2d576ed8d9f388ba75eb82fe35cce29479b84121827ac368a5a94f44cf7a. It moves funds to the FBI holding address bc1qpx7vyv5tp7dm0g475ev527krg764t73dh77gls. It is present in the hop 3 examined set. Source: live trace hop 3; matches the DOJ record of the June 7, 2021 seizure. Source: DOJ via forensic report, Hop 3.

## Trap 1 — hop 2's 130 BTC is not DarkSide money alone

- Hop 2 received 130.34625192 BTC. That is more than the 63.7 BTC affiliate share. Source: live trace hop 2.
- Reason: this address also relayed part of a second payment (Brenntag, May 11). Source: forensic report, Hop 2.
- Do not present 130 BTC as DarkSide money alone. Source: forensic report, Hop 2.

## CoinJoin guard finding

- The guard skips transactions with 10 or more inputs. Source: forensic report, Method.
- Skipped transactions, none merged: b0e381d02d966acbcd9224817e3db50b2bc3566e0060db36a6a17ee163152dd7 (24 inputs, 1 output, hop 2); 4a064218c7e699e34c2d4cdf29823d7dc85b756aa0792555771be8d9d1266028 (31 inputs, 159 outputs, hop 3); daf38c7b38eb0a587cf843f47000d5c294affb4f56017370ad48c5147f5e69d9 (24 inputs, 1 output, hop 3). Source: live trace hops 2 and 3.
- The reported May 28 consolidation was a joint transaction with 24 addresses. Source: forensic report, Finding.
- Both 24-input transactions found live trip the guard, so the tool refuses to merge them. Source: forensic report, Finding.
- That is the correct conservative call. Merging 24 inputs would risk linking unrelated wallets. Source: forensic report, Finding.
- Result: the trace cannot be completed through the consolidation hop with this tool alone. Source: forensic report, Finding.
- Continuation past that hop needs a different method (for example, value-flow matching on the known amounts, or off-chain labels), not a looser guard. Source: forensic report, Finding.

## Trap 2 / change-heuristic miss — the FBI holding address is not change

- The tool flags the FBI holding address bc1qpx7vyv5tp7dm0g475ev527krg764t73dh77gls as the likely change output on seizure transaction 943f2d57... Source: live trace hop 3.
- That label is wrong. Source: forensic report, Inferences.
- The DOJ record shows this is the seizure transfer to the FBI, not change back to the sender. Source: DOJ via forensic report, Inferences.
- Limit: a single fresh output can be a real payment, and here it is. Source: forensic report, Inferences.

## Inferences (labeled, not proven)

- Hop 1, tx 61689f0c...: 153vFkLst2ECxZdPgSekefPHXWeyP1DNvj is the likely change output (single fresh output). It could also be a payment to a new recipient. Source: live trace hop 1 (inference).
- Hop 2, tx 9436dbf0...: 3EYkxQSUv2KcuRTnHQA8tNuG7S2pKcdNxB is the likely change output (single fresh output). It could also be a payment to a new recipient. Source: live trace hop 2 (inference).
- Hop 2 tx b0e381d0... and hop 3 tx daf38c7b...: each has 24 inputs and 1 output, matching the shape of the reported May 28 joint transaction. That is a shape match only. Neither txid is confirmed here as the May 28 transaction by timestamp. Source: forensic report, Inferences.

## What this does not prove

- Clustering links addresses, not people. Attribution to a named person or group needs off-chain evidence. Source: forensic report, What this does not prove.
- The 15% developer share was not seized and is not traced here. Source: forensic report, What this does not prove.
- A mixer or CoinJoin breaks the trail. Funds past such a hop cannot be clustered with this tool alone. Source: forensic report, What this does not prove.
- Amounts are for the transactions examined in each hop (3, 4, and 4 transactions), not lifetime totals. The seed addresses have other transactions outside the examined window. Source: forensic report, What this does not prove.

## Sources

- DOJ press release: https://www.justice.gov/usao-ndca/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists
- Elliptic, "US Authorities Seize DarkSide Ransom": https://www.elliptic.co/insights/us-authorities-seize-darkside/
- Wolfram, "DarkSide Update: The FBI Hacks the Hackers?": https://blog.wolfram.com/2021/06/09/darkside-update-the-fbi-hacks-the-hackers/
- ISACA, "Did the FBI Hack Bitcoin?": https://www.isaca.org/resources/news-and-trends/isaca-now-blog/2021/did-the-fbi-hack-bitcoin-deconstructing-the-colonial-pipeline-ransom
- Live trace: `../bitcoin-clustering/darkside-first-hop-report.md`, `darkside-hop2-report.md`, `darkside-hop3-report.md`, `darkside-forensic-report.md`
