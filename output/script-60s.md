# 60-second script: Colonial Pipeline / DarkSide

Word count: 166 words (narration only). Estimated runtime: about 66 seconds at 150 wpm.

All numbers below appear in `output/research-brief.md`. No new numbers. First person throughout.

## Hook

The FBI got most of the ransom back. I will show you how they got it.

## What happened

On May 7, 2021, DarkSide hit Colonial Pipeline and shut it down. The next day, Colonial paid about 75 BTC, about $4.4M at the time. Elliptic reported about 85 percent, about 63.75 BTC, went to the affiliate who ran the attack. The other 15 percent went to the developers.

## The trail

First hop: the ransom address received 75.0005 BTC across 3 transactions.

Second hop: 63.7 BTC moved on May 9 through the relay address.

Third hop: the funds sat in the affiliate address.

## The turn

On May 28, the funds consolidated through a joint transaction with 24 addresses. My tool skips transactions with 10 or more inputs, so it refused to merge them. Merging them could link unrelated wallets.

## The payoff

On June 7, the FBI seized 63.7 BTC, about $2.3M. They had obtained the private key. They did not hack Bitcoin.

Clustering links addresses, not people. And the 15 percent developer share was not traced.

Sources: DOJ, Elliptic, Wolfram, ISACA.
