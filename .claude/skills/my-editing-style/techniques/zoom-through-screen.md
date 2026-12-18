# Zoom through a screen

_(seen in: 2026-12-18_miftahul-islam-efaz_claude-skill-ad · 1)_ · format: 16:9 faceless ad

## What it looks like (measured 15.0–15.5 s; reverse at 33.0–33.5 s)
The camera pushes into a device (laptop) until its screen content fills the frame, and the screen content *becomes* the
next scene (~0.5 s, ease-in-out). The reverse pull-back reveals that what we were watching was on the device.

## When to use
Moving from "the tool" to "what it made", and for meta reveals ("everything you just saw was made with…").

## How to build
- **FFmpeg:** render the next scene, overlay it into the screen area of the device shot (perspective with `perspective`
  filter if tilted), then animate scale with `zoompan` / `scale+crop` expressions on the combined frame. At the end of
  the push, cut to the full-frame next scene (it matches exactly).
- **HyperFrames:** put the next scene inside the device's screen `div`, animate the wrapper `scale` from 1 to
  (frameWidth / screenWidth) with `transformOrigin` at the screen centre, 0.5 s `power2.inOut`.
_(not yet tested; needs a device asset we have rights to. Use a flat 2D mockup or our own screen recording frame.)_

## Sound
Whoosh in (and reverse whoosh out). Search: "zoom whoosh", "reverse whoosh".
