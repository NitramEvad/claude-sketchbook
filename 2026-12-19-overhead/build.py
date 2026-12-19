import json, math, re, datetime as dt, sys
SK='/home/user/claude-sketchbook'
land=json.load(open(sys.argv[1]))
# nights from journal
nights={}
for line in open(SK+'/journal.md'):
    m=re.match(r'## (2026-\d\d-\d\d) — (.*)',line)
    if m:
        d,t=m.groups(); t=t.strip()
        if '(' in t: t=t.split('(')[0].strip()
        nights.setdefault(d,t)
nights['2026-12-19']='Night side'
nights['2026-10-20']=nights.get('2026-10-20','The Attraction Table')
def sun(t):
    # NOAA approximations
    y=t.timetuple().tm_yday; h=t.hour+t.minute/60
    g=2*math.pi/365*(y-1+(h-12)/24)
    eot=229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    dec=0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    lon=-15*(h-12+eot/60)
    lon=(lon+180)%360-180
    return math.degrees(dec),lon,eot
W,H=1440,720
X=lambda lo:(lo+180)/360*W
Y=lambda la:(90-la)/180*H
def pip(lo,la,ring):
    c=False;n=len(ring)
    for i in range(n):
        x1,y1=ring[i];x2,y2=ring[i-1]
        if (y1>la)!=(y2>la) and lo<(x2-x1)*(la-y1)/(y2-y1)+x1: c=not c
    return c
polys=[f['geometry']['coordinates'] for f in land['features']]
polys=[p for g in polys for p in (g if isinstance(g[0][0][0],list) else [g])]
def onland(lo,la): return any(pip(lo,la,p[0]) for p in polys)
recs=[]
d0=dt.date(2026,10,20)
for i in range((dt.date(2026,12,19)-d0).days+1):
    d=d0+dt.timedelta(i); ds=d.isoformat()
    t=dt.datetime(d.year,d.month,d.day,3,1)
    dec,lon,eot=sun(t)
    title=nights.get(ds)
    kind='none' if title is None else ('rest' if title=='Rest' else 'piece')
    recs.append(dict(date=ds,title=title or '(no entry)',kind=kind,dec=round(dec,3),lon=round(lon,3),eot=round(eot,2),land=onland(lon,dec)))
def termlat(lo,dec,lon0):
    return math.degrees(math.atan(-math.cos(math.radians(lo-lon0))/math.tan(math.radians(dec))))
def dark(lo,la,r):
    d=math.radians(r['dec']);
    return math.sin(math.radians(la))*math.sin(d)+math.cos(math.radians(la))*math.cos(d)*math.cos(math.radians(lo-r['lon']))<0
for r in recs:
    pts=[(X(lo),Y(termlat(lo,r['dec'],r['lon']))) for lo in range(-180,181,2)]
    r['line']='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    r['shade']=r['line']+f' L{W},0 L0,0 Z'
def ringpath(ring): return 'M'+' L'.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in ring)+'Z'
landd=' '.join(ringpath(p[0]) for p in polys)
# grid stats over land
cnt={}
tot=0; always=0; never=0
N=len(recs)
for la in range(-89,90,2):
    for lo in range(-179,180,2):
        if not onland(lo,la): continue
        w=math.cos(math.radians(la)); tot+=w
        k=sum(dark(lo,la,r) for r in recs)
        if k==N: always+=w
        if k==0: never+=w
print('nights',N,'kinds',{k:sum(r['kind']==k for r in recs) for k in('piece','rest','none')})
print('land always dark %.1f%%, never dark %.1f%%'%(100*always/tot,100*never/tot))
print('subsolar on land:',[ (r['date'],r['lon'],r['dec']) for r in recs if r['land']])
print('lon range',min(r['lon'] for r in recs),max(r['lon'] for r in recs),'dec',recs[0]['dec'],recs[-1]['dec'])
# land path
def ringpath(ring): return 'M'+' L'.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in ring)+'Z'
landd=' '.join(ringpath(p[0]) for p in polys)
json.dump(dict(recs=recs,land=landd,W=W,H=H),open(sys.argv[2],'w'))
