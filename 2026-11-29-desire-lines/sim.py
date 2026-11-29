"""Desire paths on a lawn: a small active-walker model (after Helbing et al. 1997).

Lawn 120 m x 80 m, cells of 0.5 m. Five places on its edge. Walkers go between
random pairs of places, heading for where they're going but pulled sideways
onto ground that is already trodden. Every step tramples grass; grass regrows.
"""
import numpy as np
from numba import njit
from scipy.ndimage import gaussian_filter
import json, sys

CELL = 0.5
W, H = 240, 160                       # cells
PLACES = {                             # metres (x, y), y down
    "library":   (28.0, 0.0),
    "cafe":      (98.0, 0.0),
    "station":   (64.0, 80.0),
    "bikes":     (0.0, 52.0),
    "bus stop":  (120.0, 44.0),
}
NAMES = list(PLACES)
P = np.array([PLACES[n] for n in NAMES]) / CELL   # cells

PULLMAX = 0.7

@njit(cache=True)
def step(pos, dst, walked, G, gx, gy, kappa, I, rng_dx):
    n = pos.shape[0]
    arrived = np.zeros(n, np.bool_)
    for i in range(n):
        x, y = pos[i, 0], pos[i, 1]
        dx, dy = dst[i, 0] - x, dst[i, 1] - y
        d = np.sqrt(dx*dx + dy*dy)
        if d < 1.5:
            arrived[i] = True
            continue
        ex, ey = dx/d, dy/d
        ix = min(max(int(x), 0), W-1); iy = min(max(int(y), 0), H-1)
        k = kappa*min(1.0, d/30.0)   # near the door you just go to the door
        px = k*gx[iy, ix]; py = k*gy[iy, ix]
        # the pull of a trail is capped: people will veer, but not turn back
        pm = np.sqrt(px*px + py*py)
        if pm > PULLMAX:
            px *= PULLMAX/pm; py *= PULLMAX/pm
        tx = ex + px; ty = ey + py
        t = np.sqrt(tx*tx + ty*ty)
        tx /= t; ty /= t
        # a little wobble
        tx += rng_dx[i, 0]; ty += rng_dx[i, 1]
        t = np.sqrt(tx*tx + ty*ty)
        x += tx/t; y += ty/t
        x = min(max(x, 0.0), W-1e-3); y = min(max(y, 0.0), H-1e-3)
        pos[i, 0] = x; pos[i, 1] = y
        walked[i] += 1.0
        jx, jy = int(x), int(y)
        G[jy, jx] += I*(1.0 - G[jy, jx])
    return arrived

def run(kappa, seed, ticks=60000, nwalk=40, T=4000.0, I=0.01, sigma=12.0,
        G0=None, record_from=0.5, snapshots=()):
    rng = np.random.default_rng(seed)
    G = np.zeros((H, W)) if G0 is None else G0.copy()
    def trip():
        a, b = rng.choice(len(P), 2, replace=False)
        o = P[a] + rng.normal(0, 2.0, 2)       # doors are a couple of metres wide
        d = P[b] + rng.normal(0, 2.0, 2)
        o = np.clip(o, [0, 0], [W-1e-3, H-1e-3]); d = np.clip(d, [0, 0], [W-1e-3, H-1e-3])
        return o, d
    pos = np.zeros((nwalk, 2)); dst = np.zeros((nwalk, 2)); start = np.zeros((nwalk, 2))
    for i in range(nwalk):
        o, d = trip(); pos[i] = o; dst[i] = d; start[i] = o
    walked = np.zeros(nwalk)
    # stagger: walkers already partway along
    for i in range(nwalk):
        f = rng.random(); pos[i] = start[i] + f*(dst[i]-start[i])
        walked[i] = f*np.linalg.norm(dst[i]-start[i])
    detours = []; snaps = {}
    decay = 1.0 - 1.0/T
    gy = np.zeros_like(G); gx = np.zeros_like(G)
    for t in range(ticks):
        if t % 2 == 0:
            V = gaussian_filter(G, sigma, mode="nearest")
            gy, gx = np.gradient(V)
        arrived = step(pos, dst, walked, G, gx, gy, kappa, I, rng.normal(0, 0.15, (nwalk, 2)))
        G *= decay
        for i in np.nonzero(arrived)[0]:
            straight = np.linalg.norm(dst[i]-start[i])
            if t > record_from*ticks and straight > 20:
                detours.append(walked[i]/straight)
            o, d = trip(); pos[i] = o; dst[i] = d; start[i] = o; walked[i] = 0.0
        if t+1 in snapshots:
            snaps[t+1] = G.copy()
    return G, np.array(detours), snaps

def worn(G, thr=0.2):
    return G > thr

if __name__ == "__main__":
    k = float(sys.argv[1]); s = int(sys.argv[2])
    G, det, _ = run(k, s)
    print(k, s, "worn m2", worn(G).sum()*CELL*CELL, "detour", det.mean(), len(det))
