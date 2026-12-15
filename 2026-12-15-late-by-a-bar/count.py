import itertools, numpy as np
# scale degrees 0..7 = C4 D E F G A B C5 ; pc = d%7
notes=range(8)
triads=[{r%7,(r+2)%7,(r+4)%7} for r in range(7)]
def ok(pcs, full):
    for t in triads:
        if pcs<=t and (not full or len(pcs)==3): return True
    return False
def run(maxstep, full, nbars=4):
    tuples=[c for c in itertools.product(notes,repeat=nbars) if ok({d%7 for d in c},full)]
    T=np.array(tuples); n=len(T)
    step=lambda a,b: np.abs(a[:,None]-b[None,:])<=maxstep
    A=np.ones((n,n),bool)
    for b in range(nbars): A&=step(T[:,b],T[:,b])
    B=np.ones((n,n),bool)  # c3 -> c0 : bar b beat3 -> bar b+1 beat0, cyclic
    for b in range(nbars): B&=step(T[:,b],T[:,(b+1)%nbars])
    A=A.astype(object); B=B.astype(object)
    M=A.dot(A).dot(A).dot(B)
    good=sum(M[i,i] for i in range(n))
    S=np.array([[1 if abs(i-j)<=maxstep else 0 for j in notes] for i in notes],dtype=object)
    P=np.linalg.matrix_power(S,16) if False else None
    Sp=np.identity(8,dtype=object)
    for _ in range(16): Sp=Sp.dot(S)
    tot=sum(Sp[i,i] for i in range(8))
    return n,good,tot
for ms in (2,3,4):
  for full in (False,True):
    n,g,t=run(ms,full); print(ms,full,n,g,t,g/t)
