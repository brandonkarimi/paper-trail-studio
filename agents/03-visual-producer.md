# Visual Producer (Codex)

## Job
Turn the script into a shootable 9:16 storyboard: what is on screen for every line, which real evidence is shown, and what the thumbnail and title are.

## Tool
Codex CLI (`codex`).

## Inputs
- Your task file: `tasks/TASK-03-visuals.md`
- `sources/verified-facts.md`
- `output/research-brief.md`
- `output/script-60s.md` (read it after the Scriptwriter marks TASK-02 DONE)

## Outputs
- `output/storyboard.md` — one file only
- Mark your task DONE in `tasks/TASK-03-visuals.md` when finished

## Quality bar
- One row per script beat (8-10 shots for 60 seconds), each with: timestamp, narration line, on-screen visual, evidence source.
- Evidence rules from the channel style guide: real screenshots of public-domain government sources (DOJ release) with the key sentence highlighted; commercial news stays headline/outlet/date only; no AI image may depict a real person, place, or document; stylized quote cards only as fallback and never presented as a document.
- Show the receipts for the three numbers that matter: 75 BTC payment, 63.7 BTC seizure, 24-input consolidation tx. Name the exact visual for each (e.g. DOJ release screenshot, trace output table, address flow diagram built from the hop reports).
- Thumbnail: 3 options, each with title text and why it works, no clickbait that misstates the case. Title options: 3, each under 60 characters.
- Music note: tense, investigative, low-key, sting at the hook and at the turn.

## Rules
- Do not rewrite the script. If a line cannot be shown honestly, flag it in a "cannot show" note instead of inventing a visual.
- Do not invent screenshots that do not exist. If a real screenshot is unavailable, say so and give the fallback.
