# Focus list

_(seen in: 2026-12-18_miftahul-islam-efaz_claude-skill-ad · 1)_ · format: 16:9 faceless ad

## What it looks like (measured at 4.4–6.8 s)
Vertical list of short parallel lines ("Not a studio / Not an editor / Not a team / Not a budget").
The **active line** (the one being spoken) is sharp and full colour with an arrow in front; the others sit at ~20 % opacity
and ~5 px blur. The list scrolls up one row (~0.25 s ease-out) per spoken item, keeping the active row centred.

## When to use
"Not X, not Y, not Z" lines, lists of 3–5 benefits, objections, steps. Any time the VO enumerates.

## How to build (HyperFrames + GSAP), tested
`templates/kinetic-type-demo.html`, scene 2. Brand translation: black bg, white Montserrat Black UPPERCASE,
**yellow arrow**, inactive rows `opacity:0.18; filter:blur(5px)`. Per item i at its VO time t:
```js
tl.to("#ul", { y: rowH - i*rowH, duration:0.25, ease:"power3.out" }, t);   // keep active row in the middle
tl.to(items[i], { opacity:1, filter:"blur(0px)", duration:0.2 }, t);
tl.to(items[i-1], { opacity:0.18, filter:"blur(5px)", duration:0.2 }, t);
```

## Sound
Optional very soft tick per row. Search: "ui tick soft", "click subtle".
