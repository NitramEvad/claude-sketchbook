"""Count crab canons: tunes that sound consonant against themselves played backwards.

A tune x[0..N-1] on the eight white notes C4..C5. Voice one sings it forwards,
voice two backwards, at the same time. At beat t the pair sounding is
(x[t], x[N-1-t]); beat N-1-t sounds the same pair swapped, so only the first
half needs checking. Walk the pairs from the outside in (a transfer matrix over
pairs), each step a melodic move in both voices.
"""
import itertools, sys

SEMI = [0, 2, 4, 5, 7, 9, 11, 12]          # C D E F G A B C
NAMES = "C D E F G A B C'".split()
CONS = {0, 3, 4, 7, 8, 9}                   # unison/octave, thirds, fifth, sixths (fourth counts as dissonant)
PERFECT = {0, 7}

def interval(a, b):
    return abs(SEMI[a] - SEMI[b]) % 12

def count(N, maxleap=3, no_parallels=False, no_unison=False):
    notes = range(8)
    ok = lambda a, b: interval(a, b) in CONS and not (no_unison and a == b)
    pairs = [(a, b) for a in notes for b in notes if ok(a, b)]
    def step(p, q):
        (a, b), (c, d) = p, q
        if abs(c - a) > maxleap or abs(d - b) > maxleap:
            return False
        if no_parallels:
            i, j = interval(a, b), interval(c, d)
            if i in PERFECT and i == j and (a, b) != (c, d):
                return False
        return True
    half = N // 2
    ways = {p: 1 for p in pairs}            # beat 0
    for _ in range(half - 1):               # up to beat half-1
        ways = {q: sum(w for p, w in ways.items() if step(p, q)) for q in pairs}
    if N % 2 == 0:
        # middle: beat half-1 sounds (x[h-1], x[h]); beat h sounds (x[h], x[h-1]).
        total = 0
        for (a, b), w in ways.items():
            if abs(a - b) <= maxleap:
                if no_parallels and interval(a, b) in PERFECT and a != b:
                    continue            # (a,b) -> (b,a): both voices move by the same perfect interval
                total += w
        return total
    else:
        # odd: middle beat is x[h] against itself (a unison, fine unless banned)
        if no_unison:
            return 0
        total = 0
        for (a, b), w in ways.items():
            for m in notes:
                if abs(m - a) <= maxleap and abs(m - b) <= maxleap:
                    total += w
        return total

def all_tunes(N, maxleap=3):
    ways = [1] * 8
    for _ in range(N - 1):
        ways = [sum(ways[a] for a in range(8) if abs(a - c) <= maxleap) for c in range(8)]
    return sum(ways)

if __name__ == "__main__":
    print("N  all_tunes  crab  1-in  crab(no ||)  1-in")
    for N in (4, 8, 12, 16, 24, 32):
        t = all_tunes(N); c = count(N); s = count(N, no_parallels=True)
        print(N, t, c, round(t / c, 1), s, round(t / s, 1) if s else "-")
    print()
    for L in (1, 2, 3, 4, 7):
        t = all_tunes(16, L); c = count(16, L)
        print("leap<=", L, "steps:", t, c, "1 in", round(t / c, 1))
