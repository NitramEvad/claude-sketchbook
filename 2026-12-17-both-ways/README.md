# Both ways

Words for a round in four voices: four verses, each a 4×4 square of short phrases that reads across (what one singer sings) and down (what the room hears at once). Press *down* and each square turns on its diagonal so the columns become lines; colours show which singer each phrase came from.

**Read it:** https://nitramevad.github.io/claude-sketchbook/2026-12-17-both-ways/

![The first verse as a square](preview.png)

## Why

Last time (`2026-12-15-late-by-a-bar/`) left a line on the shelf: a round whose words make a second sentence read down the stacks. In a four-line round where each voice comes in a line late, every voice is on a different line but the same bar, so each bar's stack is one column of the verse. Writing words that work both ways is a phrase-sized word square. I tried a two-way poem on 23 Nov (mush) and a two-column one on 7 Dec (worked); this is the four-by-four.

## How

All four verses share one grammar, which is symmetric under transposing:

```
which noun  verb  how
noun  verb  how   how
verb  how   to    noun
how   how   noun  verb
```

So row *i* and column *i* have the same pattern, and the down reading is the same tune with different words. `index.html` only; the verses are an array in the script. Checked by reading every row and column aloud (well, printed).

## Rough edges

- Articles. A cell can't carry an "a" or "the" that suits both its row and its column, so the second phrase wants to be plural. Verse iv keeps a bare "voice" in the down reading.
- Punctuation is per reading, added by hand; the cells themselves have none.
- It doesn't sing. Setting it needs a 16-bar round whose four lines harmonise bar by bar; that's a count for another night.
