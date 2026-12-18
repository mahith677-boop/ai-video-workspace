# Starter: create the user's editing-style skill

Use this only when the workspace has no editing-style skill yet (see SKILL.md step 5). Create `.claude/skills/my-editing-style/`, or `<name>-editing-style/` if the user gives a name, with the files below.

```
my-editing-style/
├── SKILL.md            # entry point (template below)
├── style/
│   ├── reels.md        # rules for 9:16 Reels / Shorts
│   ├── youtube.md      # rules for 16:9 long-form
│   └── shared.md       # brand rules for both formats (only the user changes these)
├── techniques/
│   └── README.md       # one line per technique recipe
├── feedback-log.md     # the user's own feedback on edits, newest first; outranks everything
├── reference-log.md    # every reference watched, newest first
└── learnings-log.md    # tool gotchas and fixes
```

## SKILL.md template

```markdown
---
name: my-editing-style
description: The user's personal video editing style (Reels/Shorts and long-form YouTube): captions, fonts, pacing, motion design, zooms, B-roll, sound effects, music, hooks and CTAs, learned from references they chose and from their own feedback. Use for ANY edit of the user's videos, when planning, editing, rendering or reviewing, and whenever the user gives feedback or /watch learns something new (then update this skill).
---

# My editing style

Read before every edit, in this order:
1. `feedback-log.md`: the user's own feedback. It beats everything else.
2. `style/shared.md`: brand rules (fonts, colours, logo, CTA).
3. `style/reels.md` or `style/youtube.md`, depending on the format.
4. Any `techniques/*.md` the plan uses.

When rules conflict: the user's instruction for this video > `feedback-log.md` > brand rules > rules from the user's own approved videos > rules from references (the higher strength count wins).

Keep learning: after every edit, feedback round or /watch, update the files above before finishing, and tell the user which files changed.
```

Start `style/reels.md` and `style/youtube.md` with one heading per area: Hook, Pacing, Captions, On-screen text, Motion, Camera and zooms, Screen share, B-roll, Sound, Colour, Ending/CTA. Leave `style/shared.md` with placeholders and ask the user for their fonts, colours and CTA.
