# Baseline — the exact single prompt

Method: the same request the team got, given once, in one prompt, to a single AI (Gemini, via the same `gemini_generate.py` helper the team roles use), with no source files, no role instructions, no research brief, no storyboard, and no review. One call, output used as returned. Run Dec 4, 2026.

Prompt (verbatim):

> Write a 60-second TikTok script for The Paper Trail about Colonial Pipeline and DarkSide ransomware, explaining how the FBI traced and seized the ransom. Include the amounts, dates, and how the money moved.

Note: the helper requests JSON output, so the baseline came back as structured JSON. That is the helper's doing, not a second prompt or a reformat. The content below is the raw output, unedited.
