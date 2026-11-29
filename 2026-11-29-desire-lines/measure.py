"""Numbers for the picture: grass lost, detours, and how much two crowds agree."""
import numpy as np, json, itertools
from scipy.ndimage import distance_transform_edt
from scipy.sparse.csgraph import minimum_spanning_tree
from sim import P, CELL, NAMES

sweep = json.load(open("runs/sweep.json"))
G = lambda k, s: np.load(f"runs/G_k{k}_s{s}.npy")
THR = 0.15

def near(a, b, tol_m=2.0):
    """fraction of a's worn ground lying within tol of b's worn ground"""
    d = distance_transform_edt(~b) * CELL
    return float((d[a] <= tol_m).sum() / a.sum())

# frame vs middle: distance from the pentagon of places (cells inside, far from its edges = middle)
H, W = G(0, 1).shape
yy, xx = np.mgrid[0:H, 0:W] + 0.5
order = [0, 1, 4, 2, 3]  # library, cafe, bus, station, bikes around the edge
def seg_dist(px, py, a, b):
    ab = b - a; t = np.clip(((px-a[0])*ab[0] + (py-a[1])*ab[1]) / (ab @ ab), 0, 1)
    return np.hypot(px - (a[0]+t*ab[0]), py - (a[1]+t*ab[1]))
dframe = np.min([seg_dist(xx, yy, P[order[i]], P[order[(i+1) % 5]]) for i in range(5)], axis=0) * CELL
frame = dframe < 10.0      # within 10 m of the outer ring of straight lines
out = {"runs": sweep}
agree = {}
for k in [0, 150, 300, 600, 1000, 1600]:
    a, b = G(k, 1) > THR, G(k, 2) > THR
    agree[k] = {
        "all": round((near(a, b) + near(b, a)) / 2, 3),
        "frame": round((near(a & frame, b) + near(b & frame, a)) / 2, 3),
        "middle": round((near(a & ~frame, b) + near(b & ~frame, a)) / 2, 3),
        "middle_m2_s1": float((a & ~frame).sum() * CELL**2),
    }
out["agreement_within_2m"] = agree
D = np.array([[np.linalg.norm(P[i]-P[j])*CELL for j in range(5)] for i in range(5)])
out["all_straight_lines_m"] = round(float(D[np.triu_indices(5, 1)].sum()), 1)
out["mst_m"] = round(float(minimum_spanning_tree(D).sum()), 1)
json.dump(out, open("numbers.json", "w"), indent=1)
print(json.dumps(agree, indent=1)); print(out["all_straight_lines_m"], out["mst_m"])

# memory: fast-regrowing grass vs slow, at kappa = 1000 (from memory.py)
import os
if os.path.exists("runs/mem_T1000_s1.npy"):
    mem = {}
    for T in (1000, 16000):
        a = np.load(f"runs/mem_T{T}_s1.npy") > THR; b = np.load(f"runs/mem_T{T}_s2.npy") > THR
        mem[T] = {"all": round((near(a, b) + near(b, a)) / 2, 3),
                  "middle": round((near(a & ~frame, b) + near(b & ~frame, a)) / 2, 3)}
    out["memory_kappa1000"] = mem
    json.dump(out, open("numbers.json", "w"), indent=1)
    print(mem)

# restlessness: one crowd against itself 10,000 ticks later
if os.path.exists("runs/rest_T1000_50k.npy"):
    rest = {}
    for T in (1000, 4000, 16000):
        a = np.load(f"runs/rest_T{T}_50k.npy") > THR; b = np.load(f"runs/rest_T{T}_60k.npy") > THR
        rest[T] = {"all": round((near(a, b) + near(b, a)) / 2, 3),
                   "middle": round((near(a & ~frame, b) + near(b & ~frame, a)) / 2, 3)}
    out["self_10k_ticks_later_kappa1000"] = rest
    json.dump(out, open("numbers.json", "w"), indent=1)
    print(rest)
