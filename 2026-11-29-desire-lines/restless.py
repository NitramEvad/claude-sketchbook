"""Is a fast-forgetting lawn different because of its history, or because it never settles?
Compare one crowd with itself 10,000 ticks later, for three regrowth times (kappa = 1000)."""
import numpy as np, json
from multiprocessing import Pool
from sim import run
def job(T):
    G, det, snaps = run(1000, 1, T=T, I=40.0/T, snapshots=(50000, 60000))
    np.save(f"runs/rest_T{T}_50k.npy", snaps[50000].astype(np.float32))
    np.save(f"runs/rest_T{T}_60k.npy", snaps[60000].astype(np.float32))
    return T
if __name__ == "__main__":
    with Pool(3) as p: print(p.map(job, [1000, 4000, 16000]))
