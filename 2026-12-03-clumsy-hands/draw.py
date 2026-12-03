import json, colorsys
d=json.load(open('data.json')); n=52
W=1000; out=[]
def T(x,y,s,size=14,fill='#222',anchor='start',weight='400',style=''):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {style}>{s}</text>')
def col(v):
    r,g,b=colorsys.hls_to_rgb(0.83*v/(n-1),0.55,0.75); return '#%02x%02x%02x'%(int(r*255),int(g*255),int(b*255))
out.append(f'<rect width="{W}" height="1290" fill="#faf8f3"/>')
T(50,62,'Clumsy hands',34,'#1a1a1a',weight='600')
T(50,92,'A new deck, riffle-shuffled three ways. Each column is the deck after that many shuffles, top card at the top,',15,'#555')
T(50,112,'each card coloured by where it started. Perfect hands go nowhere; a little clumsiness mixes; habits linger.',15,'#555')
rows=[('faro','Perfect hands','cut exactly in half, cards drop strictly one at a time (a faro out-shuffle)'),
      ('neat10','Neat hands','cut 26 ± 2, one card at a time except 1 in 10 drops a pair; right hand first 4 times in 5'),
      ('gsr','Textbook clumsy','the Gilbert–Shannon–Reeds model: cut anywhere, drop from each half in proportion to its size')]
y0=150; cw=62; ch=3.6
for ri,(k,name,desc) in enumerate(rows):
    y=y0+ri*265
    T(50,y,name,19,'#1a1a1a',weight='600'); T(50,y+20,desc,13.5,'#666')
    strips=d['strips'][k]
    for s,deck in enumerate(strips):
        x=50+s*(cw+22)
        for i,v in enumerate(deck):
            out.append(f'<rect x="{x}" y="{y+36+i*ch:.1f}" width="{cw}" height="{ch+0.3:.1f}" fill="{col(v)}"/>')
        T(x+cw/2,y+36+n*ch+18,str(s),13,'#666','middle')
    if k=='faro':
        x=50+8*(cw+22)
        out.append(f'<rect x="{x-4}" y="{y+32}" width="{cw+8}" height="{n*ch+8}" fill="none" stroke="#1a1a1a" stroke-width="2" rx="3"/>')
        T(x+cw/2,y+36+n*ch+36,'home again',12.5,'#1a1a1a','middle',style='font-style="italic"')
# charts
cy=y0+3*265+30
def chart(x0,title,sub,series,floorv):
    w=420;h=230
    T(x0,cy,title,18,'#1a1a1a',weight='600'); T(x0,cy+20,sub,13,'#666')
    top=cy+40
    for t in [0,0.25,0.5,0.75,1]:
        yy=top+h*(1-t); out.append(f'<line x1="{x0}" x2="{x0+w}" y1="{yy}" y2="{yy}" stroke="#e2ded4" stroke-width="1"/>')
        T(x0-8,yy+4,f'{t:g}',12,'#777','end')
    for kk in range(0,13,2):
        xx=x0+w*kk/12; T(xx,top+h+18,str(kk),12,'#777','middle')
    T(x0+w/2,top+h+36,'shuffles',12.5,'#666','middle')
    for name,vals,c,dash,lab in series:
        pts=' '.join(f'{x0+w*i/12:.1f},{top+h*(1-v):.1f}' for i,v in enumerate(vals))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.4" {dash} stroke-linejoin="round"/>')
        for i,v in enumerate(vals):
            out.append(f'<circle cx="{x0+w*i/12:.1f}" cy="{top+h*(1-v):.1f}" r="3.2" fill="{c}" stroke="#faf8f3" stroke-width="1.5"><title>{lab}, {i} shuffles: {v:.2f}</title></circle>')
    return top,w,h
BLUE='#257de0'; ORG='#f47230'; GRY='#8a8a8a'
def lb(k,t): return max(d[k]['tv'][i] if t=='rise' else 0, *(d[k]['other'][i][x] for x in (['gap'] if t=='rise' else ['bottom']))) 
gsr=d['gsr_exact']
neat_mix=[max(d['neat10']['tv'][i],d['neat10']['other'][i]['gap'],d['neat10']['other'][i]['top']) for i in range(13)]
neat_bot=[d['neat10']['other'][i]['bottom'] for i in range(13)]
gsr_bot=[d['gsr']['other'][i]['bottom'] for i in range(13)]
faro=[1.0]*13
top,w,h=chart(70,'How far from random, at least','total variation distance; 1 = nothing mixed, 0 = perfectly random',
  [('faro',faro,GRY,'stroke-dasharray="6 5"','Perfect hands'),('gsr',gsr,BLUE,'','Textbook clumsy (exact)'),('neat',neat_mix,ORG,'','Neat hands (top card, gaps, rising sequences)')],0)
T(70+w*7/12+6,top+h*(1-gsr[7])-8,'0.33 at seven',12.5,'#1a1a1a')
T(70+w*12/12,top+20,'perfect: stuck at 1',12.5,'#555','end')
T(70+w*2/12+4,top+h*0.62,'neat, on most tests',12.5,'#1a1a1a')
T(70+w*2/12+4,top+h*0.62+16,'(lower bound)',12,'#666')
top2,w2,h2=chart(560,'The bottom card','how far its position is from random',
  [('gsr',gsr_bot,BLUE,'','Textbook clumsy'),('neat',neat_bot,ORG,'','Neat hands')],0)
T(560+w2,top2+h2*0.5,'neat: still 0.10 at twelve',12.5,'#1a1a1a','end')
T(560+w2*0.3/12,top2+h2*0.9,'clumsy: 0.06 at seven',12.5,'#1a1a1a')
# legend
ly=top+h+62
for i,(c,lab,dash) in enumerate([(GRY,'Perfect hands','stroke-dasharray="6 5"'),(ORG,'Neat hands',''),(BLUE,'Textbook clumsy','')]):
    x=70+i*200
    out.append(f'<line x1="{x}" x2="{x+28}" y1="{ly}" y2="{ly}" stroke="{c}" stroke-width="2.4" {dash}/>'); T(x+36,ly+4,lab,13,'#333')
T(50,ly+40,'Neat hands are measured by simulation (20,000 decks) with three tests; a test can only show a deck is not random, never that it is, so the orange',12,'#777')
T(50,ly+57,'lines are lower bounds. The blue line on the left is exact (Bayer and Diaconis, 1992). The bottom card stays home because the right hand usually drops first.',12,'#777')
H=ly+80
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Georgia, \'Times New Roman\', serif">'+''.join(out).replace('height="1290"',f'height="{H}"')+'</svg>'
open('clumsy-hands.svg','w').write(svg)
