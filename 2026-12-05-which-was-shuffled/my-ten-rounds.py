import random,json
n=52;S='SHCD';R=['A','2','3','4','5','6','7','8','9','T','J','Q','K']
def riffle(d,rng):
    cut=sum(rng.random()<.5 for _ in range(n));L=d[:cut];Rr=d[cut:];i,j=len(L),len(Rr);res=[]
    while i or j:
        if rng.random()<i/(i+j): i-=1;res.append(L[i])
        else: j-=1;res.append(Rr[j])
    return res[::-1]
rng=random.Random(20261205);key=[]
for t,k in enumerate([3,3,4,4,5,5,6,6,7,7]):
    d=list(range(n))
    for _ in range(k): d=riffle(d,rng)
    u=list(range(n));rng.shuffle(u)
    a=rng.random()<.5;decks=[d,u] if a else [u,d];key.append((k,0 if a else 1))
    print(f'round {t+1} ({k} shuffles)')
    for x,dd in zip('XY',decks): print(' ',x,' '.join(R[v%13]+S[v//13] for v in dd))
json.dump(key,open('/tmp/claude-0/play/key.json','w'))
