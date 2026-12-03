import random, math, json
from fractions import Fraction
n=52
# Eulerian numbers A(n,k): perms with k rising sequences (k = descents of inverse +1)
A=[[0]*(n+2) for _ in range(n+1)]
A[1][1]=1
for m in range(2,n+1):
    for k in range(1,m+1):
        A[m][k]=k*A[m-1][k]+(m-k+1)*A[m-1][k-1]
fact=math.factorial(n)
unif=[Fraction(A[n][r],fact) for r in range(n+1)]
def gsr_tv(k):
    a=2**k; tot=Fraction(0)
    for r in range(1,n+1):
        p=Fraction(math.comb(a+n-r,n),a**n)
        tot+=A[n][r]*abs(p-Fraction(1,fact))
    return float(tot/2)
gsr=[gsr_tv(k) for k in range(0,13)]
print('GSR exact TV',[round(x,3) for x in gsr])
def rising(deck):
    # deck[i]=original label at position i; rising sequences = 1 + #{v: pos(v+1)<pos(v)}
    pos=[0]*n
    for i,v in enumerate(deck): pos[v]=i
    return 1+sum(1 for v in range(n-1) if pos[v+1]<pos[v])
def riffle(deck,mode,c=0.0,rng=random):
    if mode=='gsr':
        cut=sum(rng.random()<.5 for _ in range(n))
    else:
        cut=26 if c==0 else 26+rng.choice([-2,-1,-1,0,0,0,1,1,2])
    L=deck[:cut]; R=deck[cut:]; out=[]
    # build from bottom: drop bottom cards
    i,j=len(L),len(R); hand=0 if (c==0 or rng.random()<0.8) else 1  # habit: right hand drops first 80% of the time
    res=[]
    while i>0 or j>0:
        if mode=='gsr':
            fromL = rng.random()< i/(i+j)
        else:
            if i==0: fromL=False
            elif j==0: fromL=True
            else:
                fromL = (hand==1)
                # with prob c, the same hand drops again (a clump); otherwise switch
        if fromL: i-=1; res.append(L[i])
        else: j-=1; res.append(R[j])
        if mode!='gsr':
            if rng.random()>=c: hand=1-hand
    return res[::-1]
def tv_bins(samples,bins):
    cnt={}
    for r in samples: cnt[r]=cnt.get(r,0)+1
    N=len(samples)
    return 0.5*sum(abs(cnt.get(b,0)/N-1/len(bins)) for b in bins)
def tests(decks):
    N=len(decks)
    top=[d.index(0) for d in decks]; bot=[d.index(n-1) for d in decks]
    gap=[]
    for d in decks[:4000]:
        pos=[0]*n
        for i,v in enumerate(d): pos[v]=i
        gap+= [(pos[v+1]-pos[v])%n for v in range(n-1)]
    return {'top':tv_bins(top,range(n)),'bottom':tv_bins(bot,range(n)),'gap':tv_bins(gap,range(1,n))}
def tv_rising(samples):
    cnt=[0]*(n+1)
    for r in samples: cnt[r]+=1
    N=len(samples)
    return 0.5*sum(abs(cnt[r]/N-float(unif[r])) for r in range(n+1))
rng=random.Random(3)
N=20000; K=12
res={'gsr_exact':gsr}
for name,mode,c in [('faro','neat',0.0),('neat10','neat',0.1),('neat25','neat',0.25),('gsr','gsr',0)]:
    decks=[list(range(n)) for _ in range(N)]
    tvs=[];means=[];ot=[]
    for k in range(K+1):
        rs=[rising(d) for d in decks]
        tvs.append(tv_rising(rs)); means.append(sum(rs)/N); ot.append(tests(decks))
        decks=[riffle(d,mode,c,rng) for d in decks]
    res[name]={'tv':tvs,'mean':means,'other':ot}
    print(name,[round(x,3) for x in tvs]); print('  mean r',[round(x,1) for x in means])
    for t in ['top','bottom','gap']: print('  ',t,[round(o[t],3) for o in ot])
# noise floor: uniform samples
rs=[];ud=[]
for _ in range(N):
    d=list(range(n)); rng.shuffle(d); rs.append(rising(d)); ud=ud+[d] if len(ud)<N else ud
res['floor']=tv_rising(rs); res['floor_other']=tests(ud); print('floor',res['floor'],res['floor_other'])
# example strips
strips={}
for name,mode,c in [('faro','neat',0.0),('neat10','neat',0.1),('gsr','gsr',0)]:
    r=random.Random(11); d=list(range(n)); s=[d[:]]
    for k in range(10): d=riffle(d,mode,c,r); s.append(d[:])
    strips[name]=s
res['strips']=strips
json.dump(res,open('data.json','w'))
