# AI Video Editing Workspace

This folder is my video editing workspace. Read this file first in every session: it says where my
files live and how I like my videos edited.

## Where things live

| Folder | Contents | Rules |
|---|---|---|
| `raw-videos/` | Unedited source footage | **Read-only.** Never modify, re-encode, rename or delete originals. |
| `references/` | Scripts, briefs, shot lists, transcripts, "match this" clips for a specific edit | Check here before starting any project. |
| `inspirations/` | Styles, hooks, transitions, captions and videos I like | Use to understand my taste. |
| `brand-kit/` | Logos, colors, caption/title styles, intros/outros, CTA wording | **Every edit must follow the brand kit.** |
| `assets/music/` | Background music | Only use tracks with a known license. |
| `assets/sfx/` | Sound effects (whooshes, pops, risers...) | |
| `assets/images/` | Stills, overlays, stickers, B-roll photos, LUTs | |
| `assets/fonts/` | Font files for captions and titles | |
| `skills/` | Reusable editing playbooks (`<name>/SKILL.md`) | If a skill matches the task, follow it. |
| `.claude/skills/` | Installed Claude Code skills, e.g. `watch` (`/watch <link or file>`) | Loaded automatically. |
| `projects/` | One folder per video: brief, notes, cut lists, work files | Temp and intermediate files go here. |
| `exports/` | Final renders only | Never overwrite; bump the version. |
| `tools/` | Remotion + Hyperframes projects, `media-search` SFX/music tool | See `tools/README.md`. |

## Tools (see `tools/README.md`)

- **FFmpeg**: cuts, 9:16 reframes, burned-in brand captions, -14 LUFS loudness, H.264/AAC export.
- **Whisper**: `whisper FILE --model base --word_timestamps True --max_words_per_line 3 --output_format srt --fp16 False`
  for word-by-word captions; convert to the brand ASS style before burning in.
- **yt-dlp**: download reference videos (YouTube is blocked in the cloud environment).
- **Remotion** (`tools/remotion`) and **Hyperframes** (`tools/hyperframes`): animated hooks, titles,
  captions and overlays rendered to MP4, styled with the brand kit.
- **SFX/music**: `python3 tools/media-search/media_search.py search "<query>" --type sfx|music`, then
  `download <n>`. Files land in `assets/sfx` or `assets/music`, and each is logged in that folder's `LICENSES.md`.
  Only use commercial-OK licenses, and add attribution to the video description when the license is CC BY.

## Workflow

1. **Start a project:** create `projects/YYYY-MM-DD_project-name/` with a `brief.md`
   (goal, platform, target length, audience, deadline) and `edit-notes.md`.
2. **Gather context:** read the brief, anything relevant in `references/`, the `brand-kit/`,
   and any matching playbook in `skills/`.
3. **Review footage:** transcribe/analyze the clips in `raw-videos/`, pick the best moments,
   and propose a cut plan (hook, structure, timestamps) before rendering if the edit is large.
4. **Edit:** work on copies in the project's `work/` folder. Log decisions in `edit-notes.md`.
5. **Export:** render to `exports/YYYY-MM-DD_project-name_platform_vNN.mp4`, plus `.srt`
   captions and a thumbnail with the same base name when useful.
6. **Summarize:** tell me what was cut, what was added, and the export path.

## Brand kit (summary)

Full details: `brand-kit/brand-guide.md`, `brand-kit/colors.md`, visual: `brand-kit/brand-kit-preview.png`.

- **Colors:** Viral Yellow `#FFD400` (highlights, hooks, CTA), White `#FFFFFF` (caption text),
  Black `#000000` (outlines, boxes), Charcoal `#1A1A1A` (backgrounds), Hot Red `#FF2D2D` (rare alerts).
- **Font:** Montserrat Black for captions and hooks, ExtraBold and Bold for secondary text (files in `assets/fonts/`).
- **Captions:** use `brand-kit/caption-style.ass` (burn in with
  `ffmpeg -vf "subtitles=FILE.ass:fontsdir=assets/fonts"`).
- **Name / logo:** none yet, so add no watermark. Ask me before adding branding.

## How I like my videos edited

**What I make:** viral / trending Shorts, Reels and TikToks (my main focus), YouTube long-form,
and podcast/interview content (full episodes plus short clips cut from them).

**My style: fast, high-energy, built to go viral.** Follow these unless a brief says otherwise.

### Pacing & retention
- **Hook in the first 1–2 seconds:** open on the most shocking, funny or curious moment or claim.
  No intros, no "hey guys", no logo at the start. Add a bold on-screen hook text in the first frame.
- **Jump cuts everywhere:** cut every silence, breath, um, false start and repeated take.
  There should be almost no gap between sentences.
- **Something changes every 1–3 seconds:** zoom punch-ins/outs, B-roll, image pop-ups, text,
  angle or framing changes. Never leave a static shot for long.
- **Keep the momentum building:** tease the payoff early, hold it until the end, cut anything that
  doesn't move the story forward.
- **Shorts:** aim for 20–45 s (60 s max), and make the ending loop cleanly back into the start.

### Captions: bold, word-by-word
- Big, bold, animated captions that appear one word or 2–3 words at a time, synced to speech.
- Highlight keywords in the brand accent color (or bright yellow/green if no brand color yet).
- Heavy font (see `assets/fonts/` / `brand-kit/`), thick outline or shadow, readable on any background.
- Vertical videos: place in the center/lower-middle, clear of the platform's buttons and caption bar.
- Long-form: same style, slightly smaller and lower so it doesn't cover faces.
- Emojis only occasionally, for emphasis.

### Audio: music + subtle SFX
- Background music always, ducked well under the voice; the voice is always the clearest thing.
  Pick trending/energetic tracks for Shorts, more relaxed beds for long-form and podcasts.
- Sound effects only on key moments: the hook, big zooms, important text pops, reveals.
  Don't put a sound effect on every cut.
- Clean up the voice: reduce noise, even out levels, export around -14 LUFS.

### Per format
- **Shorts / Reels / TikTok:** 9:16, 1080x1920, subject kept centered when reframing from
  horizontal footage. Fastest pacing of all formats.
- **YouTube long-form:** 16:9, 1920x1080 (4K if the source allows). Same high energy, but let key
  explanations breathe a little. Strong first 30 seconds, B-roll and graphics to illustrate points,
  CTA at the end.
- **Podcast / interview:** cut to whoever is speaking, add reaction shots, tighten crosstalk and
  pauses. For clips, find the most viral 20–60 s moments (hot takes, stories, surprising facts),
  open each on its strongest line, and reframe to 9:16 with captions.

### Always
- Branding (logo, watermark, CTA) per `brand-kit/`, never at the start of a Short.
- Export MP4, H.264, AAC audio, 30 fps (match source if 24/60).
- Ask, don't guess, when the platform, length or target audience is unclear.

## Installed skills

- **watch** (`.claude/skills/watch/`, by Rajen @rajenlabs): `/watch <link or file>` studies a reference
  video frame by frame and writes `references/<slug>/analysis.md`. My editing style is the
  "How I like my videos edited" section above plus `brand-kit/`. Learned rules go to
  `.claude/skills/my-editing-style/`. They never override my brand kit or
  this file's rules. On this cloud machine, YouTube/Instagram links can't be downloaded,
  so put the video file in `references/` instead.

- **my-editing-style** (`.claude/skills/my-editing-style/`): learned rules per format (`style/reels.md`,
  `style/youtube.md`), tested technique recipes (`techniques/`), and logs of references and feedback.
  Read it before every edit. When I give feedback on an edit, add it to its `feedback-log.md`.

## New session checklist

- Tools (FFmpeg, yt-dlp, Whisper, Hyperframes) are installed by the environment's setup script.
  Check with `which yt-dlp whisper hyperframes`.
- If `tools/remotion/node_modules` is missing, run `cd tools/remotion && npm install` before rendering.
- Footage in `raw-videos/` and renders in `exports/` are NOT in git, so they don't survive a new session.
  Keep originals and final exports elsewhere (e.g. your own drive) as well.
- Commit and push workspace changes (brand kit, skills, projects, CLAUDE.md) to `origin main`.

## Ground rules for Claude

- Never touch originals in `raw-videos/`; never overwrite anything in `exports/`.
- Keep the folder structure as-is; put new kinds of files in the closest matching folder.
- Ask before spending paid credits on long or expensive jobs (AI generation, long renders).
- When I share a preference or feedback that should stick, offer to add it to the section above.
