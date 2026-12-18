# tools

Video editing tools and starter projects. Installed system-wide by the environment's setup script
(re-runs automatically in every new cloud session).

| Tool | How to run | What it's for |
|---|---|---|
| FFmpeg 6.1 | `ffmpeg`, `ffprobe` | Cutting, reframing to 9:16, burning captions (`brand-kit/caption-style.ass`), loudness (-14 LUFS), encoding |
| yt-dlp | `yt-dlp URL` | Downloading reference/inspiration videos from public URLs |
| Whisper (OpenAI, CPU) | `whisper FILE --model base --word_timestamps True --max_words_per_line 3 --output_format srt` | Transcripts and word-by-word caption timing |
| Remotion 4 | `cd tools/remotion && npx remotion render <Comp> out.mp4` · studio: `npm run dev` | React-based motion graphics, animated captions, templated videos |
| Hyperframes | `cd tools/hyperframes && npm run render` · `hyperframes --help` | HTML + GSAP compositions rendered to MP4 (hooks, titles, overlays) |
| media-search | `python3 tools/media-search/media_search.py search "whoosh" --type sfx` | Find + download free SFX/music into `assets/` with license logging |

## Notes
- **Whisper models:** `base` is pre-downloaded (fast). Use `--model small` or `--model medium` for
  better accuracy on noisy audio (downloaded on first use, slower on CPU).
- **Remotion** uses the machine's preinstalled Chrome Headless Shell (set in `remotion.config.ts`).
- **media-search** uses Openverse (no key). Openverse's anonymous quota is shared by all cloud users,
  so it can be used up for the day (HTTP 429). It falls back to Freesound if a key is configured.
- **YouTube / TikTok / Instagram downloads** are blocked by this cloud environment's network.
  yt-dlp works for allowed hosts, or run it on your own computer.
