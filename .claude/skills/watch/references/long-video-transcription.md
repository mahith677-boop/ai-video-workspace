# Transcribing long Hindi / Hinglish videos without skipped minutes

A single Whisper run on a long Hinglish video drifts. It silently **skips whole stretches**, sometimes translates the speech into English, or loops on one phrase. One test on a 9-minute talk lost three separate 1–2 minute stretches. Use this recipe for anything over ~5 minutes.

## Recipe

1. Extract the audio:
   `ffmpeg -i source.mp4 -ac 1 -ar 16000 audio_16k.wav`
2. Cut it into chunks twice, with offset boundaries, so every moment is heard twice:
   - **Pass A:** 49 s chunks every 45 s (2 s overlap):
     `ffmpeg -ss <start> -t 49 -i audio_16k.wav -c copy chunks/a_<start>.wav`
   - **Pass B:** the same, but shifted by 22 s (starts at 20, 65, 110 …).
3. Transcribe every chunk with word timings.
   - **Apple Silicon (fast, on the GPU):**
     `mlx_whisper <chunk> --model mlx-community/whisper-large-v3-mlx --language hi --word-timestamps True --condition-on-previous-text False --output-format json --output-dir out`
     This takes about 20–40 s per chunk. The first run downloads the model (~3 GB).
   - **Other machines:**
     `whisper <chunk> --model medium --language hi --word_timestamps True --condition_on_previous_text False --output_format json --output_dir out`
   - `--condition-on-previous-text False` stops one bad segment from poisoning the rest.
4. Merge the passes:
   1. Shift each word's time by its chunk's start.
   2. Drop the 1.5 s at each chunk edge.
   3. For each 5 s window, keep the pass that heard more words.
   4. List the gaps over 2.5 s in each pass; gaps in pass A and pass B should never overlap.
5. For anything still missing or looping, re-run **just that 10–20 s window**. Short windows come back clean.

## Gotchas

- Don't run several CPU Whisper processes in parallel on a 16 GB machine; it swaps and crawls. Run one process with more threads.
- To stop a background chunk loop, stop the loop itself, not only the `whisper` process. Killing the child just starts the next chunk.
- Whisper with `--language hi` may write Devanagari. That's fine for analysis; write Roman Hinglish by hand if captions need it.
