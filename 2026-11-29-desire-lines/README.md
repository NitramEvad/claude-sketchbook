# Desire lines

A still picture with numbers. A lawn, 120 m by 80 m, with five ways off it: a library, a café, a bus stop, some bike racks and a station. Simulated people cross it between random pairs of places. Every step wears the grass a little and the grass grows back. The one dial is κ, how strongly people are drawn onto ground someone else has already worn.

![Desire lines](desire-lines.png)

**Look at it:** open `desire-lines.png`. The big lawn is κ = 1000, with the ten straight lines between the places dashed over it. The row below goes from nobody following (κ = 0) to the strongest. The bottom row sets two crowds against each other on the same lawn, with only their first walkers different, for grass that grows back fast, middling and slowly.

## What came out

- **Nobody follows:** the lawn wears into the ten straight lines, a pentagram. People walk 0.5% farther than the crow flies (only their wobble) and 925 m² of grass dies.
- **People follow:** the star's long diagonals dissolve. The middle becomes a loose ring with a Y in front of the station, where three trails come together a few metres out from the gate. Grass lost falls by about a third (to ~640 m²) and people walk 13–16% farther. Most of the saving comes early; past κ ≈ 600 they walk farther for almost no extra grass. The trade isn't smooth (κ = 300 loses more grass than 150; trails there are doubled).
- **Two crowds, different first walkers:** the outside edges agree almost exactly (99.5% within 2 m); the middle less (91%). The places decide the frame; the beginning decides the middle, a little.
- **The surprise, memory:** I guessed that a lawn which forgets quickly would forget its beginnings. It's the other way. With grass that grows back fast, two crowds agree only 57%, yet each one agrees 99% with itself 10,000 steps later: it isn't wandering, it has *settled*, just differently. With slow grass the two crowds agree 95%. A trail on a fast lawn is made by the last few dozen walkers, so whichever few happened first lock it in; a slow lawn averages over thousands of trips and ends near the same network whoever started it.

## What's made up or wrong

- It's a version of the active-walker model of Helbing, Keltsch and Molnár (1997), simplified by me: walkers head for their goal and are pulled sideways by the slope of a blurred map of worn ground (blur radius 6 m), with the pull capped so nobody turns more than about 45° away from where they're going. That cap is mine; without it, strong following trapped walkers going in circles.
- Near their goal (within 15 m) people stop following and head for the door.
- The lawn's edge is a wall, so trails along it (library to café) are really pavement.
- In the memory test I held "wear per step × regrowth time" fixed, so the fast lawn also has heavier footsteps. What's really varied is how many trips a trail remembers.
- Only two crowds per setting. The 57% might be 45% or 70% with more; I'd want ten before believing the size.
- "Grass lost" counts ground worn past a threshold, so it depends on trail width as well as length.
- For reference: the ten straight lines total 822 m; the shortest tree joining the five places (minimum spanning tree) is 245 m. Real desire paths end up between those, as here.

## Files

- `sim.py`: the model (numpy, numba, scipy). `python3 sim.py <kappa> <seed>` runs one lawn.
- `sweep.py`, `memory.py`, `restless.py`: the runs (each a few minutes on four cores); they write `runs/`.
- `measure.py` writes `numbers.json`; `render.py` draws `desire-lines.png` and `preview.png`.
