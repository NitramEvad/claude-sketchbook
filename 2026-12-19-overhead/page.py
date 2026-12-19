import json, math, datetime as dt, sys, html
sys.argv=['x','ne/land.json','/dev/null']
exec(open('build.py').read().split('# grid stats')[0])
fut=[]
for k in range(1,8):
    t=dt.datetime(2026,12,19,3,1)+dt.timedelta(days=k); dec,lon,_=sun(t)
    fut.append((t.date().isoformat(),dec,lon))
print('future',[(a,round(b,3),round(c,2)) for a,b,c in fut])
C=dict(piece='#e8a33d',rest='#8fa3c8',none='#777')
o=[]
o.append(f'<svg id="world" viewBox="0 0 {W} {H}" role="img" aria-label="World map with the night side shaded once for each of 61 sessions">')
o.append(f'<rect width="{W}" height="{H}" fill="var(--sea)"/>')
for la in range(-60,90,30): o.append(f'<line x1="0" x2="{W}" y1="{Y(la)}" y2="{Y(la)}" class="grat"/>')
for lo in range(-150,180,30): o.append(f'<line y1="0" y2="{H}" x1="{X(lo)}" x2="{X(lo)}" class="grat"/>')
for la in (23.44,-23.44): o.append(f'<line x1="0" x2="{W}" y1="{Y(la):.1f}" y2="{Y(la):.1f}" class="tropic"/>')
o.append(f'<path d="{landd}" class="land"/>')
import numpy as np, io, base64
from PIL import Image
RW,RH=1440,720
lo=np.radians((np.arange(RW)+.5)/RW*360-180)[None,:]; la=np.radians(90-(np.arange(RH)+.5)/RH*180)[:,None]
k=np.zeros((RH,RW))
for r in recs:
    d=math.radians(r['dec']); k+=(np.sin(la)*math.sin(d)+np.cos(la)*math.cos(d)*np.cos(lo-math.radians(r['lon'])))<0
a=(k/len(recs))**0.9*0.62
img=np.zeros((RH,RW,4),np.uint8); img[...,0]=2; img[...,1]=4; img[...,2]=12; img[...,3]=(a*255).round()
buf=io.BytesIO(); Image.fromarray(img,'RGBA').save(buf,'PNG',optimize=True)
o.append(f'<image href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}" width="{W}" height="{H}" preserveAspectRatio="none"/>')
o.append('<g class="terms">'+''.join(f'<path d="{r["line"]}" class="t-{r["kind"]}" data-i="{i}"/>' for i,r in enumerate(recs))+'</g>')
o.append(f'<rect x="{X(124)}" y="{Y(-8.5)}" width="{X(140)-X(124)}" height="{Y(-25.5)-Y(-8.5)}" class="box"/>')
o.append('</svg>')
world='\n'.join(o)
# inset
L0,L1,B0,B1=124,140,-8.5,-25.5
S=56; cx=math.cos(math.radians(17))
IW=(L1-L0)*S*cx; IH=(B0-B1)*S
x=lambda lo:(lo-L0)*S*cx
y=lambda la:(B0-la)*S
def rp(ring): return 'M'+' L'.join(f'{x(a):.1f},{y(b):.1f}' for a,b in ring)+'Z'
o=[f'<svg id="inset" viewBox="0 0 {IW:.0f} {IH:.0f}" role="img" aria-label="Northern Australia with the point where the sun was overhead at each session">']
o.append(f'<rect width="{IW:.0f}" height="{IH:.0f}" fill="var(--sea)"/>')
o.append(f'<defs><clipPath id="c"><rect width="{IW:.0f}" height="{IH:.0f}"/></clipPath></defs><g clip-path="url(#c)">')
o.append('<path class="land" d="'+' '.join(rp(p[0]) for p in polys)+'"/>')
for la in range(-10,-26,-5): o.append(f'<line x1="0" x2="{IW:.0f}" y1="{y(la):.1f}" y2="{y(la):.1f}" class="grat"/><text x="6" y="{y(la)-5:.1f}" class="deg">{-la}°S</text>')
for lo in range(125,141,5): o.append(f'<line y1="0" y2="{IH:.0f}" x1="{x(lo):.1f}" x2="{x(lo):.1f}" class="grat"/><text x="{x(lo)+5:.1f}" y="{IH-8:.0f}" class="deg">{lo}°E</text>')
o.append(f'<line x1="0" x2="{IW:.0f}" y1="{y(-23.44):.1f}" y2="{y(-23.44):.1f}" class="tropic"/><text x="{IW-8:.0f}" y="{y(-23.44)-6:.1f}" class="lab tr" text-anchor="end">Tropic of Capricorn</text>')
for n,la,lo,anc in [('Darwin',-12.46,130.84,'start'),('Katherine',-14.47,132.26,'start'),('Tennant Creek',-19.65,134.19,'start'),('Alice Springs',-23.70,133.88,'start')]:
    dx=-9 if anc=='end' else 9
    o.append(f'<circle cx="{x(lo):.1f}" cy="{y(la):.1f}" r="3.5" class="town"/><text x="{x(lo)+dx:.1f}" y="{y(la)+4:.1f}" text-anchor="{anc}" class="lab">{n}</text>')
pts=' '.join(f'{x(r["lon"]):.1f},{y(r["dec"]):.1f}' for r in recs)
o.append(f'<polyline points="{pts}" class="walk"/>')
fp=f'{x(recs[-1]["lon"]):.1f},{y(recs[-1]["dec"]):.1f} '+' '.join(f'{x(lo):.1f},{y(d):.1f}' for _,d,lo in fut)
o.append(f'<polyline points="{fp}" class="walk fut"/>')
for dte,d,lo in fut: o.append(f'<circle cx="{x(lo):.1f}" cy="{y(d):.1f}" r="3" class="fut"><title>{dte}: still to come</title></circle>')
for i,r in enumerate(recs):
    cls='d-'+r['kind']+(' tonight' if r['date']=='2026-12-19' else '')
    rr=7 if r['date']=='2026-12-19' else 4.2
    o.append(f'<circle cx="{x(r["lon"]):.1f}" cy="{y(r["dec"]):.1f}" r="{rr}" class="{cls}" data-i="{i}"/>')
notes=[('2026-10-20','20 Oct: first night','end'),('2026-10-28','28 Oct: the sun reaches land','end'),('2026-11-14','14 Nov: pace goes to every other night','end'),('2026-12-19','19 Dec: tonight','end')]
for dte,txt,anc in notes:
    r=next(r for r in recs if r['date']==dte)
    o.append(f'<text x="{x(r["lon"])-14:.1f}" y="{y(r["dec"])+4:.1f}" text-anchor="{anc}" class="lab note">{txt}</text>')
d,lo=fut[2][1],fut[2][2]
o.append(f'<text x="{x(lo)+12:.1f}" y="{y(d)-12:.1f}" class="lab note">solstice: turns back</text>')
o.append('</g></svg>')
inset='\n'.join(o)
data=[dict(d=r['date'],t=r['title'],k=r['kind'],dec=round(r['dec'],2),lon=round(r['lon'],2)) for r in recs]
tpl=open('tpl.html').read()
open('/home/user/claude-sketchbook/2026-12-19-overhead/index.html','w').write(tpl.replace('%WORLD%',world).replace('%INSET%',inset).replace('%DATA%',json.dumps(data)))
