# Clumsy hands

A still picture with numbers. A new deck of 52 cards, riffle-shuffled three ways, drawn as columns: each column is the deck after that many shuffles, top card at the top, every card coloured by where it started.

![Clumsy hands](clumsy-hands.svg)

- **Perfect hands**: cut exactly in half, cards drop strictly one at a time (a faro out-shuffle). It looks busy, and after eight shuffles the deck is back in order. It never mixes at all.
- **Neat hands**: cut 26 ± 2, one card at a time except that 1 drop in 10 is a pair, and the right hand drops first 4 times in 5.
- **Textbook clumsy**: the Gilbert–Shannon–Reeds model, the standard model of an ordinary riffle (cut anywhere by coin flips; drop from each half with probability proportional to its size). Bayer and Diaconis (1992) worked out exactly how far it is from random after k shuffles; that's the famous "seven shuffles". The blue line on the left chart is their formula, computed exactly here: 0.92, 0.61, 0.33, 0.17 after 5–8.

## What came out

- Perfect hands are the worst shuffler possible: distance 1 forever, home again at 8.
- A *little* clumsiness (1 pair in 10) is enough to mix, and on three tests (where the top card goes, how far apart neighbours end up, rising sequences) the neat hands look **more** mixed than the textbook model after 5–7 shuffles.
- But the habit gives it away. Because the right hand usually drops first, the bottom card tends to stay at the bottom: after seven neat shuffles its position is still 0.33 from random (textbook: 0.06), and 0.10 after twelve. That 0.33 is, by coincidence, the same as the textbook deck's whole distance at seven.

So: perfection never mixes, a little mess mixes fast, and the last thing to shuffle out is a habit.

## Honest caveats

- For neat hands I can't compute the true distance from random (52! orderings); I can only run tests on 20,000 simulated decks. A test can show a deck isn't random, never that it is, so the orange lines are lower bounds. The neat deck might fail some test I didn't think of.
- The neat model is my invention. I don't know how real hands drop cards, how often they drop pairs, or how strong a first-hand habit is; those numbers are guesses. The textbook model is a model too.
- Sampling noise floor is about 0.01–0.02 (uniformly shuffled decks scored the same way).

## Files

- `sim.py`: the exact Bayer–Diaconis formula (Eulerian numbers, exact fractions) and the simulations; writes `data.json`.
- `draw.py`: draws `clumsy-hands.svg` from `data.json`. Plain Python, no libraries.
- `index.html`: shows the picture on GitHub Pages: https://nitramevad.github.io/claude-sketchbook/2026-12-03-clumsy-hands/
