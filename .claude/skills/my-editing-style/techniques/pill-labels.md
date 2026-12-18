# Pill labels + selection box

_(seen in: 2026-12-18_miftahul-islam-efaz_claude-skill-ad · 1)_ · format: 16:9 faceless ad

## What it looks like (measured 9.5–15 s, 34–38 s)
- Rounded "glass" pills (frosted, semi-transparent) with short bold text, placed **left and right** of the central
  subject at mid-height, alternating sides phrase by phrase ("I dropped it" | "into Claude Code").
- Enter: blur → sharp + fade in ~0.15 s; leave: fade + blur together when the next phrase starts.
- **Selection box:** thin blue bounding box with corner handles and a small filename tag ("SKILL.md") draws around the
  object being talked about; a dotted connector line can link it to another object.

## Brand translation
Pill: black `rgba(0,0,0,.75)` + `backdrop-filter:blur(12px)`, white Montserrat ExtraBold, keyword in yellow; or yellow pill
with black text for the single most important label. Selection box: yellow 3 px stroke, yellow tag with black text.

## When to use
Over B-roll, product shots or a centred face (instead of full captions), and to point at a specific object.

## How to build (HyperFrames + GSAP)
```css
.pill { position:absolute; top:50%; padding:14px 28px; border-radius:999px; background:rgba(0,0,0,.75);
        backdrop-filter:blur(12px); color:#fff; font:800 44px "Montserrat"; opacity:0; filter:blur(6px); }
.pill.left { right:62%; } .pill.right { left:62%; }
```
```js
tl.to(".pill.left",  { opacity:1, filter:"blur(0px)", duration:0.15 }, t1);
tl.to(".pill.right", { opacity:1, filter:"blur(0px)", duration:0.15 }, t2);
```
_(not yet tested)_

## Sound
None, or a very soft pop. Search: "bubble pop soft".
