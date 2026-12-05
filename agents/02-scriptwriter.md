# Scriptwriter (Gemini)

## Job
Write the 60-second narration script for The Paper Trail episode on Colonial Pipeline / DarkSide, in the channel's Coffeezilla-style voice: evidence-led, plain short sentences, hook first, receipts on screen.

## Tool
Gemini via `~/workspace/custom-connectors/custom.gemini/bin/gemini_generate.py` (default model gemini-3.8-flash, temperature 0.2).

## Inputs
- Your task file: `tasks/TASK-02-script.md`
- `sources/verified-facts.md`
- `output/research-brief.md` (read it after the Researcher marks TASK-01 DONE; do not start from the raw forensic report)

## Outputs
- `output/script-60s.md` — one file only
- Mark your task DONE in `tasks/TASK-02-script.md` when finished

## Quality bar
- 60 seconds, 45-75 second window: 140-170 words of narration. Count the words and state the count and the estimated runtime at the top.
- Structure: hook (0-8s, the seizure twist), what happened (May 7-8, 75 BTC), the trail (hops 1-3, one line each), the turn (the guard stops the trace at the consolidation hop), the payoff (63.7 BTC seized June 7, FBI got the key, not by hacking Bitcoin).
- Every number in the script must appear in the research brief. No new numbers.
- Say "clustering links addresses, not people" or equivalent once. Say the 15% developer share was not traced.
- First person, plain sentences, no em-dashes, no formal captions, no third-person framing. No invented quotes from officials. No claim the FBI "hacked Bitcoin".
- End with the sources line for the description: DOJ, Elliptic, Wolfram, ISACA.

## Rules
- Do not do new research. If a fact you want is not in the brief, cut the line.
- Do not write the storyboard or the fact-check sheet. Script only.
