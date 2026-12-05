# Herdr setup — The Paper Trail studio

## What Herdr is
Herdr is a terminal multiplexer for AI coding agents. Each agent runs in its own real terminal pane, in one workspace. A sidebar shows working / blocked / done / idle per pane. Sessions persist after detach. Agents can drive Herdr through the CLI and socket API: spawn panes, prompt each other, wait until another agent is done.

Source: https://herdr.dev, repo https://github.com/herdrdev/herdr.

## Install (verified Dec 4, 2026 on this machine)
The install script was downloaded, inspected (it detects OS/arch and downloads the release binary to `~/.local/bin`), then run. It touches only this workspace and `~/.local/bin`. No accounts, passwords, files, or messages touched. Nothing uploaded.

```bash
curl -fsSL https://herdr.dev/install.sh -o /tmp/herdr-install.sh
sh /tmp/herdr-install.sh
export PATH="$HOME/.local/bin:$PATH"
herdr --version   # herdr 0.9.5
```

## Two AI tools (requirement: at least two different AI tools)
- Codex CLI: `codex --version` = codex-cli 0.164.0-alpha.9. Used by Researcher and Visual Producer.
- Gemini: `~/workspace/custom-connectors/custom.gemini/bin/gemini_generate.py` (default gemini-3.8-flash, temperature 0.2). Used by Scriptwriter and QA Reviewer. Note: the Scriptwriter's first Gemini call failed once with a credential-read timeout; QA's identical call then succeeded in ~10 s, and the single-prompt baseline call also succeeded in ~31 s. The timeout was transient. Both failures and successes are logged in the review files, not hidden.
- Coordinator: Muse Spark. The boss talks only to the Coordinator.

## Start the workspace
```bash
cd ~/workspace/cs4680-assignment-5
herdr
```
Then split panes (one per agent) and start each agent in its pane:

| Pane | Agent | Tool | Start command |
|---|---|---|---|
| 1 | Coordinator / Product Manager | Muse Spark | (this chat — the boss talks here) |
| 2 | Researcher | Codex | `codex` — read `agents/01-researcher.md` + `tasks/TASK-01-research.md` |
| 3 | Scriptwriter | Gemini | `gemini_generate.py` with `agents/02-scriptwriter.md` + `tasks/TASK-02-script.md` |
| 4 | Visual Producer | Codex | `codex` — read `agents/03-visual-producer.md` + `tasks/TASK-03-visuals.md` |
| 5 | QA Reviewer | Gemini | `gemini_generate.py` with `agents/04-qa-reviewer.md` + `tasks/TASK-04-qa-review.md` |

In this build the same roles ran as delegated agents (one per role, each reading only its task file + `sources/verified-facts.md` and writing only its own output file), because this VM has no interactive terminal to watch a Herdr TUI in. The file layout is exactly what the Herdr panes run: same agent instruction files, same task files, same output folder, same review loop. To re-run it live, open Herdr, split the 5 panes above, and paste each agent's instruction file + task file into its pane.

## Workflow (enforced by files, not by trust)
1. Coordinator writes one task file per role in `tasks/`.
2. Agent reads its task file + `sources/verified-facts.md`, writes only its own file in `output/`, marks its task DONE.
3. No hand-copying: if an agent needs another agent's output, the Coordinator writes a new task file pointing at that file.
4. QA reviews all deliverables, writes `review/review-round-1.md`, sends work back via `tasks/TASK-05-revision.md`. At least one revision round happened here (round 1: 70 PASS / 3 FIX; round 2: signed off).
5. Coordinator assembles `output/final-package.md` after QA sign-off, then runs the baseline comparison (`baseline/`).

## Verify the run
```bash
python3 scripts/check_workflow.py
```
Checks: 5 agent files, 5 task files all DONE, 3 deliverables + fact-check sheet exist, 2 review rounds exist with sign-off, baseline prompt/output/comparison exist, script is 166 words, storyboard is 9 shots all <= 160 wpm.

## Lecture notes — "Building an AI One-Person Team", Yu Sun, Nov 16 (watched Dec 4, 29:39)
Source: https://www.youtube.com/watch?v=YslaSfsqJrU. On-screen recording dated Mon Nov 16, 8:30-8:49 AM. No rubric, due date, or submission format is stated in the video; the assignment details come from the PDF, not the lecture.

- Install shown in the lecture (12:24-13:15, herdr.dev/download/): `curl -fsSL https://releases.herdr.dev/app/install.sh | sh` — that is the desktop-app installer. He picks the desktop app over the terminal version, which he says he already tried and found hard to remember all the keys (13:08-13:15). He does NOT run the install live ("this is installation. I'm going to skip it", 14:26). This build installed the terminal binary instead (`herdr.dev/install.sh`, v0.9.5) because this VM has no desktop to watch; the terminal binary is what runs here. Both are Herdr; the workflow below is the same.
- His company: Space renamed "ABC Marketing Agency" (14:04-14:16), root folder `~/workspace/cs4680/abc-marketing`. Four panes in one window, same folder: PM = Codex, Writer = Claude Code, Designer/Video Editor = Claude Code, Marketing = Codex (15:17-16:42). Claude Code is not installed on this machine, so this build uses Gemini in its place as the second tool (Codex + Gemini). The two-tool rule is satisfied either way.
- Boss talks only to the PM: "you are the boss… the task will be given to a product manager and the product manager will actually coordinate everything… and eventually they deliver back to the boss" (11:26-12:08).
- Task handoff by files: PM writes `tasks/<role>.md` (19:25-19:43), e.g. `tasks/writer.md`. Deliverables go in `output/` (script, narration, captions, video, social posts). Done is marked with `tasks/<role>.done.md` — a checklist of deliverables/checks (27:02-27:07). Workers notify the PM with Herdr's `hc` command to the PM's terminal, e.g. "The Writer is done — please review"; if Herdr returns a permission error, the done marker serves as the notification fallback. When a new task is given, the old one is archived (25:01).
- This build follows that layout exactly (`tasks/TASK-*.md`, `output/`, plus `tasks/<role>.done.md` markers added after watching the lecture). The one difference: our workers signalled done through file markers + the coordinator's handoffs, not `hc`, because the roles ran as delegated agents rather than live Herdr panes on this VM.
- Review loop: workers stand by after signalling done; PM reviews, boss reviews the PM's delivery. Change = new task: "if you want to make any changes… they’re going to generate new tasks for everyone to redo different things" (27:53-28:09). His earlier Codex demo shows the same loop in miniature: QA passed six core workflows and sent two bugs back to the Programmer, then retested (9:49-10:04).
- Live-demo problems, shown not hidden: the PM pane did everything while the other three stayed idle (19:50-20:28) because a duplicate instance with the same name was running the work elsewhere; he quit the duplicate and the handoff worked (20:53-22:40). A mouse/computer-action notification also failed; his fix was to have agents watch for the file changing instead (25:28-25:46). Lesson for re-running live: one Herdr instance only, and rely on file markers, not mouse actions.
- Tips stated on camera: define every role clearly — what they do, requirements, expectations (26:32-26:48). The opening slide: "A team's value isn't speed — it's checking each other's work." Report progress in one sentence per stage; if an agent asks you to pick between options, reply "You decide."
