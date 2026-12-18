# skills

Reusable editing playbooks for Claude: step-by-step instructions for edits you ask for again and again.

Examples:
- `shorts-from-long-video/SKILL.md`: find the best moments and cut 9:16 Shorts
- `podcast-clean-cut/SKILL.md`: remove silences, ums, and bad takes
- `caption-style/SKILL.md`: your exact caption look

Each skill gets its own folder with a `SKILL.md` describing when to use it and the steps to follow.

## Installed Claude Code skills
Skills Claude loads automatically live in `.claude/skills/`:
- `watch`: `/watch <link or file>` breaks down a reference video's editing and saves the learned
  style into `.claude/skills/my-editing-style/`. By Rajen (@rajenlabs).
