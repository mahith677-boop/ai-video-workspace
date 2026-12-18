# Learnings log (tool gotchas)

- 2026-12-18 · Cut detection (scene threshold 0.3) found only 2 cuts in a motion-graphics ad where nearly every scene
  change is a designed transition (blur, bloom, mask). For this kind of video, count scenes by watching the sheets, not
  from `cuts_per_min`.
- 2026-12-18 · For horizontal videos the default 1x3 sheet grid gives 39 sheets for 56 s; `--grid 2x3 --width 420
  --frames-only --tag 2x3` halves the reads with the same pairs.
