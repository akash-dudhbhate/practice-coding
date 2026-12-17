# WORLD-CLASS SOFTWARE, AI, ROBOTICS & ENGINEERING ROADMAP

**Purpose:** A portable learning system. Give this entire folder to an AI tutor and it should teach from the roadmap while preserving progress, revising earlier concepts, and allowing deliberate jumps.

## Start here
1. Open `00_CONTROL/AI_TUTOR_MASTER_PROMPT.md`.
2. Give the AI the whole folder, not just this README.
3. Ask it to read `00_CONTROL/LEARNER_STATE.md` and `00_CONTROL/PROGRESS_TRACKER.md` before teaching.
4. Start with `START` or choose a command from `00_CONTROL/COMMANDS.md`.
5. After each lesson, ask the AI to return a **STATE UPDATE BLOCK**. Save that block into `LEARNER_STATE.md` and update the relevant tracker rows.

## Folder map
- `00_CONTROL/` — master teaching prompt, learner state, progress, commands and rules.
- `01_CURRICULUM/` — numbered curriculum parts and track-specific topic sequences.
- `02_LEARNING_LOGS/` — reusable lesson and revision templates.
- `03_PROJECTS/` — project ladder and capstone briefs.
- `04_REFERENCE/` — glossary, engineering principles and diagram guide.

## Topic IDs and status
Every topic has a stable ID such as `PY-001`, `RS-003`, `AI-014` or `SYS-022`.
- `NOT_STARTED` — not taught.
- `IN_PROGRESS` — currently learning.
- `LEARNED` — can explain and use with help.
- `PRACTICED` — solved independent exercises.
- `MASTERED` — can explain, implement, debug and transfer the idea to a new problem.
- `NEEDS_REVISION` — previously learned but currently weak.
- `SKIPPED_WITH_REASON` — deliberately skipped; not silently treated as mastered.

## Learning principle
A topic is not mastered because an AI explained it or because code ran once. Mastery requires independent explanation, prediction, implementation, debugging, testing, and transfer to a new situation.
