# Brand Guide

> **Brand name:** _TBD_ · **Handle:** _@TBD_ · **Niche:** _TBD_
> Fill these in when decided. Until then, no name/handle appears on videos.

## Look & feel
Bold, loud and high-contrast. Built to stop the scroll: yellow and white text over black outlines, heavy type, fast motion.

## Colors
See [`colors.md`](colors.md). Main palette: **Viral Yellow `#FFD400`**, **White `#FFFFFF`**, **Black `#000000`**.

## Typography
Font files live in `assets/fonts/` (Montserrat, SIL Open Font License, free for commercial use).

| Use | Font | Case | Notes |
|---|---|---|---|
| Captions | Montserrat Black | UPPERCASE | Word-by-word, white, keywords in yellow |
| Hook / title text | Montserrat Black | UPPERCASE | Bigger than captions, yellow or white on a black box |
| Secondary text (labels, lower thirds) | Montserrat ExtraBold | Title Case | White on charcoal |
| Small text (sources, credits) | Montserrat Bold | Sentence case | White, 60% opacity |

## Caption style
Ready-made style: [`caption-style.ass`](caption-style.ass) (use with ffmpeg `subtitles=` or import into editors that read ASS).

| Setting | 9:16 Shorts (1080x1920) | 16:9 Long-form (1920x1080) |
|---|---|---|
| Font | Montserrat Black, UPPERCASE | Montserrat Black, UPPERCASE |
| Size (ASS font size) | 115 | 80 |
| Words on screen | 1–3 | 2–4 |
| Fill | White, keyword in `#FFD400` | White, keyword in `#FFD400` |
| Outline | Black, 8 px | Black, 6 px |
| Shadow | Black, 4 px offset | Black, 3 px offset |
| Position | Center, ~60% down the frame | Bottom center, ~85% down |
| Animation | Quick pop-in (scale 80%→100%, ~80 ms) | Same, a bit subtler |

## Hook text (first frame)
- 3–7 words, UPPERCASE, Montserrat Black.
- Yellow text on a black rounded box, or white text with yellow keyword, upper third of the frame.
- Visible for the first 2–3 seconds.

## Logo & watermark
- **No logo yet.** Until there is one: no watermark, or a small text watermark of the handle
  (Montserrat ExtraBold, white at 50% opacity, top corner) once a name is chosen.
- When a logo exists, save it here as `logo.png` (transparent) and `logo.svg`.

## Call to action
- Shorts: a short spoken CTA plus text in the last 2 seconds (e.g. "FOLLOW FOR PART 2"), yellow on black.
- Long-form: CTA at the end over a charcoal end card, with room for YouTube end-screen elements.
- Never start a Short with branding or a CTA.
