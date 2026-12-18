---
name: watch
description: Watch any reference video frame by frame, break down exactly how it was edited (hook, cuts, captions, on-screen text, motion design, zooms, subject cutouts, screen-share treatment, sound effects, music, pacing, screen time), and save what it learns into the user's own editing-style skill so every future edit uses it. Use when the user pastes a video link (Instagram Reel, YouTube, Shorts, TikTok, X) or points at a video file or folder and says "watch this", "/watch", "analyze this video", "learn this style", "break down this edit", "how was this edited", "isko dekh ke seekho", "ye style seekh lo", or "add this to my style".
---

# Watch: learn any editing style from a video

Made by **Rajen ([@rajenlabs](https://www.instagram.com/rajenlabs/))**. Free to use and share.

This skill makes Claude study a reference video the way a professional editor would. It reads every moment two frames at a time, with the sound lined up underneath. It then turns what it saw into rules and build recipes inside **your own editing-style skill**, so the next video Claude edits for you already uses that style.

Paths below are relative to your **workspace**: the folder you opened Claude Code in, which holds `references/` and `.claude/`.

## 0. Check the tools (first run only)

The skill needs these on the PATH or in `~/.local/bin`:

| Tool | Why | Install (macOS) |
|---|---|---|
| `ffmpeg` / `ffprobe` | frames, cuts, audio | `brew install ffmpeg` (Windows: `winget install ffmpeg`) |
| `uv` | runs the analysis script with its Python packages | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| `yt-dlp` | downloads from a link | `uv tool install yt-dlp` |
| `mlx_whisper` **or** `whisper` | word-level transcript | Apple Silicon: `uv tool install mlx-whisper` (fast, on the GPU). Others: `uv tool install openai-whisper` |

If something is missing, tell the user what and the one command to install it. Ask before installing anything. The script still runs without Whisper if you pass `--no-transcript`.

## 1. Get the video

Make one folder per reference: `references/<slug>/`. The slug is `YYYY-MM-DD_<creator>_<short-title>` (today's date) in lowercase with dashes.

**From a link:**
```bash
yt-dlp -o "references/<slug>/source.%(ext)s" --write-info-json --merge-output-format mp4 -f "bv*+ba/b" "<URL>"
```
- Read `source.info.json`: the caption, creator, views and description often explain the format.
- Instagram and some TikToks need a login. If the download fails with a login or rate-limit error, stop and offer two options:
  - the user saves the video into `references/<slug>/` themselves;
  - or, only after a clear "yes" in chat, retry with `--cookies-from-browser chrome`, which reads their browser cookies.
- If YouTube complains about a JavaScript runtime, install Node (or Deno) and retry.
- Only download videos to study them. Never re-upload or reuse another creator's footage.

**From a file or folder:**
- A file already in `references/<slug>/`: use it there.
- A file anywhere else: create `references/<slug>/` and **copy** it in as `source.<ext>`. Never move or delete the user's original.
- A folder of videos: watch each one with its own slug, then do one combined learning pass at the end (step 5).

## 2. Measure it

```bash
uv run --python 3.12 --with numpy --with pillow .claude/skills/watch/scripts/analyze.py references/<slug>/source.mp4 references/<slug>/watch
```
If the skill is installed globally, the script is at `~/.claude/skills/watch/scripts/analyze.py` instead.

A reel takes about 30–90 s. It writes to `references/<slug>/watch/`:

| File | What it is |
|---|---|
| `index.md` | Stats and reading order. **Read first.** |
| `shots_NN.jpg` | One thumbnail per shot with start, end and length: the edit at a glance. |
| `sheets/sheet_NNN.jpg` | Frame pairs: frame A and frame B 0.2 s later, labelled with exact times. Every 0.5 s for reels (1 s up to 10 min, 2 s beyond), plus a pair either side of every cut. |
| `audio/audio_*.png` | Time-aligned sound: spectrogram, loudness (green), cuts (cyan), likely SFX outside speech (bold red), syllable onsets (dim ticks), and the words underneath. |
| `data.json` | Exact numbers: cuts, shots, audio events, silences, loudness, stats. |
| `transcript.json` / `.srt` / `.txt` | What is said, with word timings. |

Options:
- `--grid 3x3 --width 300`: 9 pairs per sheet. Use it for anything over a minute, or when watching several videos.
- `--step 0.5`: half-second pairs on longer videos.
- `--language hi`: only when the speech really is Hindi or **Hinglish**. It stops Whisper from translating it into English. Leave it off for English: forcing `hi` on English speech can make the model drop or garble whole stretches.
- **Always check coverage:** the last word's time in `transcript.json` should be near the end of the speech. If a stretch is missing, re-run that window (see the gotchas).
- `--model medium` (or `large` on Apple Silicon): better accuracy for Hinglish, Hindi and heavy accents. The default is `small`.
- `--engine whisper`: force CPU Whisper (by default the script uses mlx-whisper on the Apple GPU when it is installed).
- `--threshold 0.2` if obvious cuts were missed (`0.4` if camera moves were counted as cuts).
- `--no-transcript` for music-only videos.

**Zoom in on fast moments.** When something is too fast to read (a transition, a text animation, a zoom, a cutout reveal), make dense pairs one frame apart for just that stretch:
```bash
uv run --python 3.12 --with numpy --with pillow .claude/skills/watch/scripts/analyze.py references/<slug>/source.mp4 references/<slug>/watch --start 12 --end 14 --step 0.1 --gap 0.033 --frames-only --tag dense_12-14
```
Use this as often as needed. Measuring how motion is built is the whole point. Never guess easing or timing you can measure.

**Long videos (over ~5 min) in Hindi/Hinglish:** a single Whisper run can silently skip whole minutes. Follow [long-video-transcription.md](references/long-video-transcription.md).

## 3. Watch it

Watch in time order and do not skip sheets. The only exception is videos over 3 minutes: watch the first 60 s and every pair next to a cut fully, and sample the rest.

1. Read `index.md`, then the shot sheets, to get the structure.
2. Read every pair sheet in order. For each pair, compare A with B: what moved, appeared, disappeared, scaled or changed colour? Two frames 0.2 s apart show the direction and speed of motion that one frame hides.
3. After every ~15 s of sheets, read the matching `audio/audio_*.png` and tie sounds to pictures:
   - bold red line on a cyan cut: transition SFX
   - bright high-frequency fan rising into a cut: whoosh or riser
   - bold red line when text appears: pop or click
   - low thump under a big title: hit or boom
   - steady wide band under the voice: background music
   - music dipping when speech starts: ducking
4. Keep a running log in `references/<slug>/watch/log.md` with one line per moment worth noting (time · what · how). Build the breakdown from the log, not from memory.
5. Go dense (step 2) whenever a moment's construction is unclear.

### What to look for

Note every deliberate editing choice. At minimum:

- **Hook (first 1–3 s):** first frame, first words, first text, first sound. How it earns the next second.
- **Shots and screen time:** classify every shot (face cam, screen share or demo, B-roll, graphic or motion card, split screen, meme or stock clip). Add up the seconds per type and each type's share of the video. Note how long the face stays on screen before something interrupts it.
- **Cutting and pacing:**
  - jump cuts inside sentences, and removed breaths and pauses
  - cuts per minute and the range of shot lengths
  - pattern interrupts: something changes every N seconds
  - J and L cuts, where the sound leads or trails the picture
- **Camera and framing:** punch-in zooms (how much, how fast, on which words), slow push-ins, reframing, shake, speed ramps, mirror flips, face position.
- **Captions:**
  - look: weight, case, width; size relative to frame height; position
  - words per caption, line count, highlight colour and which words get it, keyword pills, emoji
  - stroke, shadow or background box
  - how each caption enters and leaves, and its sync with speech (on the word, early, late)
  - language and script: English, Hinglish in Roman script, or Devanagari
- **On-screen text and titles:** what is written, when relative to the spoken word, the entrance and exit animations, duration, layout, colour, shapes, arrows.
- **Motion design:** every animated element: how it moves (slide, scale, fade, blur, mask reveal, typewriter, spring, wiggle), for how long, and with what easing. Measure it in dense mode.
- **Subject separation:** is the person cut out? Look for:
  - text or graphics behind the head
  - a background that is swapped, blurred or recoloured
  - an outline or glow around the subject
  - the head popping out of a card

  Note when it happens, how it is revealed, and whether the cutout edge looks clean.
- **Screen share / demos:**
  - framing: full, a card on a background, tilted or 3D
  - zoom to the cursor or action, highlights, blurs, callouts, cursor effects
  - how the face stays on screen: bubble, picture-in-picture, split
- **Script glances:** moments where the speaker looks off-camera at notes, and how the edit hides them (B-roll, cutaway, zoom).
- **Transitions:** hard cut, whip, zoom, slide, glitch, flash, match cut, masked wipe, plus the SFX on each.
- **Sound design:**
  - music: genre, energy, tempo, whether cuts land on the beat, changes between sections, ducking under the voice
  - every SFX, with its time and what it accompanies
  - silence used for effect
  - overall loudness
- **Colour and look:** grade, contrast, saturation, skin tone, vignette, grain, background colours, consistency between shots.
- **Retention devices:** open loops, numbered lists, progress bars, on-screen questions, mid-video re-hooks, comment-keyword or follow prompts, and where each lands.
- **Ending:** loop, CTA, cliffhanger or hard stop, and how long the last shot holds.
- **Anything else** that makes the video feel the way it does. This list is a floor, not a ceiling.

## 4. Write the breakdown

Write `references/<slug>/analysis.md` from [analysis-template.md](references/analysis-template.md).
- Be concrete and measurable: "caption pops in over 3 frames, overshoots to ~110%, settles" beats "captions are animated".
- Every claim gets a timestamp.
- Mark what you measured and what you are inferring.

## 5. Save it into the user's editing-style skill

This is why the skill exists. Find where the user's style lives, in this order:
1. A skill named in the workspace `CLAUDE.md` as their editing style.
2. Any `.claude/skills/*editing-style*/` or `.claude/skills/*-style/` folder in the workspace (or in `~/.claude/skills/`).
3. None found: create `.claude/skills/my-editing-style/` from [style-skill-starter.md](references/style-skill-starter.md). Ask the user for a name if they'd like their own (e.g. `<name>-editing-style`).

Read that skill's `SKILL.md` first and follow its own file layout if it differs. Then:

1. **Format files.** Vertical references teach the reels file (`style/reels.md`); horizontal ones teach the long-form file (`style/youtube.md`).
   - Never put a reel-derived rule in the long-form file, or the other way round.
   - **Exception:** when the user asks for a short-form style to be adapted for long-form, also write the adapted version into the long-form file. Tag it _(adapted from reels)_ and spell out the 16:9 translation.
   - Brand rules (`style/shared.md` or `brand-kit/`) are never changed by a reference.
   - Tag rules that fit only one kind of video with a variant, e.g. _(talking head)_, _(tool tutorial)_, _(list reel)_.
2. **Evidence and strength.** Each rule names the reference slugs it came from and a count, e.g. `_(seen in: 2026-11-20_creator_abc, 2026-11-22_other_xyz · 2)_`.
   - A new reference agrees with a rule: add its slug and bump the count.
   - It contradicts a rule: keep both as named variants (e.g. "Captions, punchy" and "Captions, calm") with their evidence. Never overwrite.
3. **Techniques.** For anything reusable, write or extend `techniques/<technique>.md`: what it looks like (with timings), when to use it, which format it came from, and exactly how to build it. Build options:
   - FFmpeg: cuts, zooms, captions (libass), overlays.
   - Remotion or HyperFrames: animated text, cards, layouts.
   - Sound: give **search terms** for the SFX and music, for free libraries such as Pixabay, Openverse or the YouTube Audio Library, and note the licence to check.

   Add a one-line entry to `techniques/README.md`.
4. **Logs.** At the top of `reference-log.md`, add the slug, link, creator, date watched, format and the 3–5 biggest takeaways. Tool gotchas you hit go into `learnings-log.md`.

Rules for learning:
- **The user's brand wins.** Fonts, colours, logo and CTA style come from their brand kit or style skill. Record the reference's font only as a look to translate (e.g. "heavy condensed caps" means the user's brand font, bold, uppercase). If no brand font or colours are set yet, note the look and say so instead of choosing one.
- **The user's own feedback outranks any reference.** Never weaken a rule that came from their feedback because a reference does it differently. Add a note instead.
- **Learn techniques, not content.** Never copy another creator's footage, logos, branding, music files or scripts into the user's assets.

## 6. Report back

Tell the user, briefly:
- what the video does best, in a few lines
- the rules and techniques added or strengthened (name the files)
- contradictions with their current style they may want to decide on
- anything you could not determine (e.g. an SFX you could not identify)

Offer to find matching free sounds for the SFX and music you identified, or to try one technique on one of their own raw videos.

## Gotchas (learned the hard way)

- **Variable frame rate screen recordings:** seeking with `-ss` *before* `-i` can land seconds off. For exact event times, put `-ss` after `-i`, or read times from a re-encoded copy.
- **Whisper skipping or looping** ("enter enter enter…", one line repeated ×10): re-run just that 10–20 s window. Short windows come back clean.
- **Audio played back inside a screen recording** is transcribed as if the speaker said it. Mark it as playback.
- On macOS, screenshot file names contain a special narrow space before AM/PM. Use a wildcard to copy them.

---
Watch skill by **Rajen · @rajenlabs**. If it helped you, tag me in what you make.
