# AI Video Workspace

My AI-assisted video editing workspace for viral Shorts, YouTube long-form and podcast clips.
Claude reads [`CLAUDE.md`](CLAUDE.md) for where everything lives and how I like videos edited.

![Brand kit](brand-kit/brand-kit-preview.png)

## Structure
| Folder | What's inside |
|---|---|
| `raw-videos/` | Source footage (not committed to git) |
| `references/` | Scripts, briefs, shot lists |
| `inspirations/` | Styles and videos I like |
| `brand-kit/` | Colors, caption style, brand guide |
| `assets/` | `music/`, `sfx/`, `images/`, `fonts/` |
| `skills/` | Reusable editing playbooks |
| `projects/` | One folder per video |
| `exports/` | Final renders (not committed to git) |
| `tools/` | Remotion + Hyperframes projects, SFX/music search tool |

## Tools
FFmpeg · yt-dlp · Whisper · Remotion · Hyperframes · Openverse/Freesound search. See [`tools/README.md`](tools/README.md).

## Setup
```bash
cd tools/remotion && npm install
```
