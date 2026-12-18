# Blur word reveal (kinetic title cards)

_(seen in: 2026-12-18_miftahul-islam-efaz_claude-skill-ad · 1)_ · format: 16:9 faceless ad · works for 9:16 too (see Adapting)

## What it looks like (measured)
- Each spoken phrase becomes a centered title card. Words appear **on their VO word**: blur ~6–8 px → 0, rise ~10–14 px,
  sharp in **~0.1 s (3 frames)**, ease-out.
- Accent word in a second colour (reference: blue / italic serif → **us: yellow `#FFD400`, Montserrat Black**).
- Whole phrase exits together: blur → ~10 px + fade over **~0.15 s**, next card starts immediately.
- Variant: upcoming words pre-placed at ~20 % opacity and "fill in" as spoken (good for long headlines).

## When to use
Faceless explainers, motion-graphics ads, hooks over B-roll, the intro of a long-form video.
Not for talking-head Shorts (use the word-by-word captions in `brand-kit/caption-style.ass` there).

## How to build (HyperFrames + GSAP), tested
See `templates/kinetic-type-demo.html` (scene 1). Core:
```css
.line { font-family:"Montserrat"; font-weight:900; text-transform:uppercase; }
.line .w { display:inline-block; opacity:0; filter:blur(8px); transform:translateY(14px); }
.line .accent { color:#FFD400; }
```
```js
// word start times come from the Whisper word timestamps (transcript.json)
words.forEach((sel, i) => tl.to(sel, { opacity:1, filter:"blur(0px)", y:0, duration:0.1, ease:"power3.out" }, wordTimes[i]));
tl.to(".line", { opacity:0, filter:"blur(10px)", duration:0.15, ease:"power2.in" }, phraseEnd);
```
Fonts: copy `assets/fonts/Montserrat-*.ttf` into the HyperFrames project folder and load with `@font-face`.

## Sound
No SFX per word. Optional soft "pop" only on the accent word.
Search: "ui pop soft", "text pop subtle" (Openverse sound_effect, CC0/CC BY).

## Adapting to 9:16
Same timings; 2–3 words per card max, font ~110–130 px at 1080 wide, keep text in the centre/upper-middle safe area.
