# Watch skill for Claude Code, by Rajen (@rajenlabs)

Give Claude any Reel, Short or YouTube video. It watches it frame by frame with the sound lined up underneath, then breaks down how the video was edited: the hook, cuts, captions, motion design, zooms, cutouts, screen share, SFX and music. Everything it learns goes into **your own editing-style skill**, so the next video Claude edits for you already follows that style.

## Install

1. Unzip. You get a folder called `watch`.
2. Put the `watch` folder in **one** of these places:
   - **Your video workspace only** (recommended): `<your workspace>/.claude/skills/watch/`
   - **Every project:** `~/.claude/skills/watch/`
3. Restart Claude Code (or start a new chat) in your workspace.

## Requirements

- **FFmpeg:** `brew install ffmpeg` (Windows: `winget install ffmpeg`)
- **uv:** `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **yt-dlp:** `uv tool install yt-dlp` (only needed for links)
- **Whisper:**
  - Apple Silicon Mac: `uv tool install mlx-whisper` (fast)
  - Any other computer: `uv tool install openai-whisper`

You don't have to install these yourself: on the first run, Claude checks what's missing and asks before installing anything.

## Use

In Claude Code, type:

```
/watch https://www.instagram.com/reel/...
```

You can also say "watch this and learn the style", "isko dekh ke seekho", or point it at a file such as `/watch references/my-favourite-reel.mp4`.

Claude saves:
- `references/<slug>/analysis.md`: the full breakdown, with timestamps.
- `references/<slug>/watch/`: frame sheets, sound graphs and the transcript.
- **Your style skill** (`.claude/skills/my-editing-style/` if you don't have one yet), with new rules and how-to recipes.

Tips:
- For Hindi or Hinglish videos, say "it's in Hinglish". Claude then runs with `--language hi`.
- To build up one style, watch several videos from the same creator. Rules that keep showing up get a higher strength count.

## Good to know

- Only download videos to study them. Don't re-upload other creators' footage, music or branding.
- Instagram sometimes needs a login. Claude will ask before using your browser's cookies, or you can save the video into `references/` yourself.

Made by **Rajen · @rajenlabs**. Free to use and share. If it helps you, tag me in what you make.
