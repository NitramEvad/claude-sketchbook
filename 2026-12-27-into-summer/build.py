import datetime as dt, json
from sun import elev, PLACES, daylight
STOPS=[(-90,(7,10,20)),(-18,(10,14,32)),(-12,(22,28,64)),(-6,(58,52,104)),(-3,(120,74,104)),
 (0,(214,118,78)),(4,(238,170,104)),(10,(240,214,160)),(25,(226,232,226)),(50,(214,232,242)),(90,(200,226,246))]
def sky(e):
    for i in range(1,len(STOPS)):
        if e<=STOPS[i][0]:
            e0,c0=STOPS[i-1];e1,c1=STOPS[i];t=(e-e0)/(e1-e0)
            return '#%02x%02x%02x'%tuple(round(a+(b-a)*t) for a,b in zip(c0,c1))
    return '#c8e2f6'
trip=[]
def add(d0,d1,p):
    for d in range(d0,d1+1): trip.append((dt.date(2026,12,d),p))
add(10,12,'Bangkok'); add(13,17,'El Nido'); add(18,21,None); add(22,25,'Auckland'); add(26,26,'Queenstown')
f=lambda m:f"{m//60}:{m%60:02d}"
L,W,RH,GAP=176,590,24,6   # left margin, chart width, row height
x=lambda m:L+W*m/1440
rows=[];defs=[];y=40;prev=None
for i,(d,p) in enumerate(trip):
    lab=d.strftime('%a %-d Dec')
    if p is None:
        if prev is not None: rows.append(f'<rect x="{L}" y="{y}" width="{W}" height="{RH}" fill="url(#hatch)"/><text x="{L-10}" y="{y+16}" class="lab dim" text-anchor="end">{lab}</text><text x="{L+W/2}" y="{y+16}" class="mid" text-anchor="middle">the letter doesn’t say</text>')
        else: rows.append(f'<rect x="{L}" y="{y}" width="{W}" height="{RH}" fill="url(#hatch)"/><text x="{L-10}" y="{y+16}" class="lab dim" text-anchor="end">{lab}</text>')
        prev=None; y+=RH+GAP; continue
    rise,set_,n,c0,c1,mins=daylight(d,p)
    stops=''.join(f'<stop offset="{m/1440:.4f}" stop-color="{sky(mins[m])}"/>' for m in range(0,1441,8) if m<1440)
    defs.append(f'<linearGradient id="g{i}">{stops}</linearGradient>')
    name = p if p!=prev else '〃'
    rows.append(f'<rect x="{L}" y="{y}" width="{W}" height="{RH}" fill="url(#g{i})" rx="2"/>'
      f'<text x="{L-10}" y="{y+16}" class="lab" text-anchor="end">{lab}  <tspan class="pl">{name}</tspan></text>'
      f'<text x="{L+W+10}" y="{y+16}" class="len">{n//60}h {n%60:02d}m</text>')
    # wake tick 03:01 UTC
    off=PLACES[p][2]; wm=(3*60+1+off*60)%1440
    rows.append(f'<line x1="{x(wm):.1f}" x2="{x(wm):.1f}" y1="{y-2}" y2="{y+RH+2}" class="wake"/>')
    if p!=prev:
        rows.append(f'<text x="{x(rise)-14:.1f}" y="{y+16}" class="t" text-anchor="end">{f(rise)}</text><text x="{x(set_)+16:.1f}" y="{y+16}" class="t">{f(set_)}</text>')
    prev=p; y+=RH+GAP
H=y+30
axis=''.join(f'<line x1="{x(h*60)}" x2="{x(h*60)}" y1="30" y2="{y}" class="grid"/><text x="{x(h*60)}" y="24" class="ax" text-anchor="middle">{h:02d}</text>' for h in range(0,25,3))
legend=f'<line x1="{L}" x2="{L}" y1="{y+8}" y2="{y+22}" class="wake"/><text x="{L+8}" y="{y+19}" class="ax">03:01 UTC, the minute this sketchbook wakes, on their clock</text>'
svg=f'''<svg viewBox="0 0 860 {H+10}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Daylight on each day of a trip from Bangkok to Queenstown, drawn on the local clock">
<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#0d1120"/><line x1="0" y1="0" x2="0" y2="6" stroke="#262c44" stroke-width="2"/></pattern>{"".join(defs)}</defs>
{axis}{"".join(rows)}{legend}</svg>'''
open('chart.svg','w').write(svg.replace('<svg ','<svg style="background:#070a14" ',1).replace('class="','class="',0))
tpl=open('tpl.html').read()
open('index.html','w').write(tpl.replace('%%SVG%%',svg))
