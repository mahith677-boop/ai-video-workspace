# Blob / circle mask transition

_(seen in: 2026-12-18_miftahul-islam-efaz_claude-skill-ad · 1)_ · format: 16:9 faceless ad

## What it looks like (measured, dense 8.9–9.6 s)
1. Quick push into the outgoing scene + **white flash ~0.1 s**.
2. A small glowing blob appears at the centre and **grows to fill the frame in ~0.35 s**, revealing the next scene
   inside it. Reference: organic wobbly cyan blob with a bright neon rim; the next scene is seen through it.
3. Bright whoosh/shimmer SFX on the start (9.11 s).

## When to use
Big section changes (problem → solution, intro → demo). Max 1–2 per video so it stays special.

## How to build
- **Circle version (HyperFrames, tested):** `templates/kinetic-type-demo.html` scene 3. The incoming scene starts with
  `clip-path:circle(0% at 50% 50%)`. A glow dot (`box-shadow:0 0 60px 30px rgba(255,212,0,.9)`) flashes, then
  `tl.to(next, { clipPath:"circle(75% at 50% 50%)", duration:0.4, ease:"power2.inOut" })`.
- **Organic blob (closer to the reference):** use an SVG `<clipPath>` with a blob `<path>`, scale it 0 → 30 over 0.4 s while
  rotating ~20°. Add a duplicate stroked path with `filter: drop-shadow(0 0 20px #FFD400)` for the neon rim. _(not yet tested)_
- **FFmpeg-only fallback:** `xfade=transition=circleopen:duration=0.4` between two clips.

## Sound
Search: "magic whoosh", "shimmer transition", "swoosh bright" (Openverse sound_effect, short, CC0/CC BY).
