"""Does a lawn with a longer memory keep more of its history? Same following (kappa=1000),
grass that regrows fast (T=1000 ticks) or slowly (T=16000), I*T held fixed."""
import numpy as np
from multiprocessing import Pool
from sim import run
def job(a):
    T, s = a
    G, det, _ = run(1000, s, T=T, I=40.0/T)
    np.save(f"runs/mem_T{T}_s{s}.npy", G.astype(np.float32))
    return T, s, float(det.mean())
if __name__ == "__main__":
    with Pool(4) as p:
        for r in p.map(job, [(1000, 1), (1000, 2), (16000, 1), (16000, 2)]): print(r)
