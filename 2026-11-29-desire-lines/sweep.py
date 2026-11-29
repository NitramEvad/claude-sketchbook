import numpy as np, json
from multiprocessing import Pool
from sim import run, worn, CELL
KS = [0, 150, 300, 600, 1000, 1600]
SEEDS = [1, 2]
def job(a):
    print("start", a, flush=True)
    k, s = a
    G, det, _ = run(k, s)
    np.save(f"runs/G_k{k}_s{s}.npy", G.astype(np.float32))
    return dict(kappa=k, seed=s, worn_m2=float(worn(G, 0.15).sum()*CELL*CELL),
                detour=float(det.mean()), trips=int(len(det)),
                detour_p90=float(np.percentile(det, 90)))
if __name__ == "__main__":
    import os; os.makedirs("runs", exist_ok=True)
    with Pool() as p:
        res = p.map(job, [(k, s) for k in KS for s in SEEDS])
    json.dump(res, open("runs/sweep.json", "w"), indent=1)
    for r in res: print(r)
