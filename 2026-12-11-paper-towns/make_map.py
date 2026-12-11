"""Draw the ideas shelf as a map: built pieces as towns, unbuilt ideas as paper towns.

Run: python3 make_map.py  -> writes map.svg next to this file.
Plain Python + Pillow (only to measure label widths). Seeded, so it redraws the same.
"""
import math, random, os
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(1211)

W, H = 2250, 1700
FONT_DIR = "/usr/share/fonts/truetype/liberation/"
f_built = ImageFont.truetype(FONT_DIR + "LiberationSerif-Bold.ttf", 17)
f_paper = ImageFont.truetype(FONT_DIR + "LiberationSerif-Italic.ttf", 14)

def tw(text, built):
    f = f_built if built else f_paper
    return f.getlength(text)

# B = built, A = "agloe" (was on the shelf first, then built), P = paper town (never built)
# Each island: name, centre, row width, towns (status, name, date or None)
ISLANDS = [
  ("The Uplands of Rule", (400, 280), 560, [
    ("B", "The Attraction Table", "20 Oct"), ("B", "Only the Changes", "22 Oct"),
    ("A", "Sixteen", "26 Oct"), ("A", "Ant Golf", "25 Oct"), ("B", "Which Songs End", "29 Oct"),
    ("A", "Rule 32", "3 Nov"), ("B", "Any Ring", "7 Nov"), ("A", "Forgets Nothing", "11 Nov"),
    ("P", "Two Hands"), ("P", "Life that Sounds"), ("P", "The Drifting Rule"),
    ("P", "Rule 22's Five"), ("P", "Rings past Twenty"), ("P", "Flatland Rules"),
    ("P", "60, 90 and 102"), ("P", "Two Rules Taking Turns"), ("P", "Figure-Eight Ring"),
    ("P", "Tree-Shaped Ring"), ("P", "The 78,812-Beat Print"), ("P", "Rule 30's Print"),
    ("P", "Left-Permutive"), ("P", "4,636 Elsewhere"), ("P", "Hole Editor"),
    ("P", "Daily Hole"), ("P", "Avoid the Crumb"), ("P", "Turmites"),
    ("P", "How Chaos Steers"), ("P", "Dots that Remember"), ("P", "L-Systems"),
    ("P", "Flocking"), ("P", "Sandpiles"),
  ]),
  ("Collatz Reef", (1020, 200), 420, [
    ("B", "Collatz Coral", "21 Oct"), ("A", "Who Lives Here", "24 Oct"), ("B", "Bubbles on the Line", "2 Nov"),
    ("P", "The Census"), ("P", "Collatz as Melody"), ("P", "Phi's Dive in Print"),
    ("P", "BigInt Zoom"), ("P", "Apollonian"), ("P", "Many Numbers at Once"),
    ("P", "Continued Fractions"), ("P", "Primes on Spirals"),
  ]),
  ("The River Country", (1660, 240), 470, [
    ("B", "Puddles", "28 Oct"), ("B", "The Eight", "30 Oct"), ("B", "The Eight, by Ear", "1 Nov"),
    ("A", "Six Minutes", "1 Dec"),
    ("P", "Your Own Boat"), ("P", "Seat by Seat"), ("P", "A Real Race's Splits"),
    ("P", "The Real Crew Order"), ("P", "A 2k as Staves"), ("P", "Cox's-Eye View"),
    ("P", "Catch and Release as Points"), ("P", "A Real Recording"), ("P", "What a Cox Ignores"),
    ("P", "The Ripple as Rings"), ("P", "A Real Cox's Calls"), ("P", "The Hull Speaks"),
    ("P", "Raspberry Pis"), ("P", "Care"),
  ]),
  ("The High Air", (1010, 610), 520, [
    ("B", "Three Springs", "4 Nov"), ("B", "By Feel", "5 Nov"), ("B", "Release", "12 Nov"),
    ("A", "Gear Down", "13 Nov"),
    ("P", "A Glide Polar Drawn"), ("P", "Cloudbase"), ("P", "A Bubble Thermal"),
    ("P", "Two Gliders, One Thermal"), ("P", "Your Track Log"), ("P", "The Leaning Plume"),
    ("P", "The Seat as Sound"), ("P", "A Pilot Who Learns You"), ("P", "Wind on the Polar"),
    ("P", "Sinkier Glides"), ("P", "Final Glide"), ("P", "Pilots Who Share"),
    ("P", "Gear Down Elsewhere"), ("P", "A Launch in Real Time"),
  ]),
  ("The Gamelan Isles", (1720, 650), 430, [
    ("B", "Tuned Apart", "8 Nov"), ("A", "The Other Half", "10 Nov"),
    ("A", "Seven a Second", "19 Nov"), ("A", "File to Seven", "27 Nov"),
    ("P", "Octave Stretching"), ("P", "Slendro and Pelog"), ("P", "Gong Cycle"),
    ("P", "Angsel"), ("P", "Four Players"), ("P", "Who's Late?"),
    ("P", "Both Keys, in Prose"), ("P", "A Whole Gangsa"), ("P", "How Fine an Ear"),
    ("P", "Tuning the Twin"), ("P", "Which Side Am I On?"),
  ]),
  ("Cape Balance", (350, 730), 430, [
    ("B", "A Shorter Stick", "15 Nov"), ("B", "Not a Stick", "17 Nov"),
    ("P", "Two Axes"), ("P", "The Predicting Robot"), ("P", "In Bursts"),
    ("P", "Your Score"), ("P", "Fast-Forward Likenesses"), ("P", "Fins"),
    ("P", "One Burn to Stop"), ("P", "The Catch"), ("P", "Feeling the Change"),
    ("P", "Tasting while Cooking"),
  ]),
  ("Listening Point", (220, 1090), 300, [
    ("A", "Thunder Is the Bolt", "9 Nov"),
    ("P", "The Bolt in 3D"), ("P", "Few's Trick"), ("P", "Echoes off Hills"),
    ("P", "Silent past 20 km"), ("P", "From the Back Row"), ("P", "A Long Church"),
  ]),
  ("The Worn Lands", (1090, 1020), 470, [
    ("A", "Taken Away", "21 Nov"), ("A", "Water Gaps", "25 Nov"), ("A", "Desire Lines", "29 Nov"),
    ("P", "Any-Direction Flow"), ("P", "River Capture"), ("P", "The Valley as Sound"),
    ("P", "Sediment at the Coast"), ("P", "Wind Gaps"), ("P", "Open Edges"),
    ("P", "Antecedence"), ("P", "Ten Crowds"), ("P", "The Architect's Path"),
    ("P", "A Tree in the Way"), ("P", "Drop the Doors"), ("P", "Long-Memory Habits"),
    ("P", "Languages"),
  ]),
  ("The Card Table", (1780, 1100), 470, [
    ("B", "Clumsy Hands", "3 Dec"), ("A", "Which Was Shuffled?", "5 Dec"), ("B", "That's All", "9 Dec"),
    ("P", "Real Hands Counted"), ("P", "Fifty-Two In-Shuffles"), ("P", "The Last Habit"),
    ("P", "Threads as Lines"), ("P", "A Neat Detective"), ("P", "Real Thresholds"),
    ("P", "Stirring Paint"), ("P", "A Cube, k Moves"), ("P", "Grandsire, 1886"),
    ("P", "Minor's 720"), ("P", "Rope Sight"), ("P", "The Backwards Band"),
    ("P", "Knight's Tour"), ("P", "Gray Code"),
  ]),
  ("The Lettered Coast", (790, 1430), 640, [
    ("B", "What I Left Myself", "23 Oct"), ("A", "Said Once", "27 Oct"), ("B", "Ghost Words", "31 Oct"),
    ("A", "Agloe", "6 Nov"), ("B", "Every Other", "23 Nov"), ("A", "One Mover", "7 Dec"),
    ("T", "Paper Towns", "11 Dec"),
    ("P", "The Letter, Rerun"), ("P", "What Each Night Added"), ("P", "Said Once, Again"),
    ("P", "Words Retired"), ("P", "Phantom Islands"), ("P", "Spot the Planted Entry"),
    ("P", "The Promise Tally"), ("P", "Words that Waited"), ("P", "A Canon"),
    ("P", "Call and Response"), ("P", "Three Voices"), ("P", "Two Speakers"),
    ("P", "Folding a Sheet"), ("P", "A Two-Handed Saw"), ("P", "Three-Legged Race"),
    ("P", "A Kettle"), ("P", "A Sunset"), ("P", "The Reader's Pace"),
    ("P", "A Page Mostly Waiting"), ("P", "Readable or Faithful"),
    ("P", "Two Kinds of Together"), ("P", "Three Kinds of Together"),
  ]),
]

ROW_H = 30
GAP = 30

def layout(island):
    name, (cx, cy), width, towns = island
    rows, row, roww = [], [], 0
    for t in towns:
        built = t[0] != "P"
        w = 14 + tw(t[1], built)
        if row and roww + GAP + w > width:
            rows.append((row, roww)); row, roww = [], 0
        row.append((t, w)); roww += (GAP if roww else 0) + w
    if row: rows.append((row, roww))
    placed = []
    total_h = len(rows) * ROW_H + 40
    for i, (row, roww) in enumerate(rows):
        y = cy - total_h / 2 + 40 + i * ROW_H + ROW_H / 2 + random.uniform(-3, 3)
        x = cx - roww / 2 + random.uniform(-18, 18)
        for t, w in row:
            placed.append((t, x + 4, y, w))
            x += w + GAP
    return placed

def blob(points, margin, seed):
    """Outline around points: support function + margin + bumpy noise."""
    rnd = random.Random(seed)
    mx = sum(p[0] for p in points) / len(points)
    my = sum(p[1] for p in points) / len(points)
    n = 180
    phases = [(rnd.uniform(0, 6.28), k, rnd.uniform(0.3, 1) / k ** 0.7) for k in range(3, 26)]
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / n
        ux, uy = math.cos(th), math.sin(th)
        h = max((px - mx) * ux + (py - my) * uy for px, py in points)
        noise = sum(a * (1 + math.sin(k * th + ph)) for ph, k, a in phases)
        r = h + margin + 9 * (noise - 0.8 * sum(a for _, _, a in phases))
        pts.append((mx + r * ux, my + r * uy))
    return pts

def path_d(pts, close=True):
    # Catmull-Rom to cubic bezier for a smooth coast
    n = len(pts)
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n if close else n - 1):
        p0 = pts[(i - 1) % n]; p1 = pts[i]; p2 = pts[(i + 1) % n]; p3 = pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + (" Z" if close else "")

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace("'", "&#39;")

INK = "#3b2f25"; PAPER = "#efe3c8"; SEA = "#dfd3b4"; LAND = "#f5ecd6"; RED = "#9c3a2a"; GREY = "#7a6a58"

out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Liberation Serif, Times New Roman, Times, serif">')
out.append(f'''<defs>
<pattern id="waves" width="46" height="22" patternUnits="userSpaceOnUse">
<path d="M3,14 q5,-6 10,0 q5,6 10,0" fill="none" stroke="#b9a983" stroke-width="1"/>
</pattern>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
</defs>''')
out.append(f'<rect width="{W}" height="{H}" fill="{SEA}"/>')
out.append(f'<rect width="{W}" height="{H}" fill="url(#waves)" opacity="0.55"/>')

placed_all = {}
BBOX = {}
coasts = []
for k, isl in enumerate(ISLANDS):
    placed = layout(isl)
    placed_all[isl[0]] = placed
    ys0 = min(y for t, x, y, w in placed)
    tw_ = len(isl[0]) * 17
    pts = [(isl[1][0] - tw_ / 2, ys0 - 52), (isl[1][0] + tw_ / 2, ys0 - 52)]
    for t, x, y, w in placed:
        pts += [(x - 8, y - 12), (x + w, y - 12), (x - 8, y + 10), (x + w, y + 10)]
    coast = blob(pts, 26, 100 + k)
    coasts.append((isl, coast, placed))

# coastline water-lines (old-map style ripples), then land, then coast stroke
for isl, coast, placed in coasts:
    cx = sum(p[0] for p in coast) / len(coast); cy = sum(p[1] for p in coast) / len(coast)
    for j, (off, op) in enumerate([(30, 0.18), (20, 0.3), (11, 0.45)]):
        ring = []
        for px, py in coast:
            dx, dy = px - cx, py - cy; r = math.hypot(dx, dy)
            ring.append((px + dx / r * off, py + dy / r * off))
        out.append(f'<path d="{path_d(ring)}" fill="none" stroke="{INK}" stroke-width="1" opacity="{op}"/>')
for isl, coast, placed in coasts:
    BBOX[isl[0]]=(min(p[0] for p in coast),min(p[1] for p in coast),max(p[0] for p in coast),max(p[1] for p in coast))
    out.append(f'<path d="{path_d(coast)}" fill="{LAND}" stroke="{INK}" stroke-width="2.2" filter="url(#rough)"/>')

# little hills scattered in empty land (avoid labels)
def free(x, y, boxes, pad=10):
    return all(not (bx0 - pad < x < bx1 + pad and by0 - pad < y < by1 + pad) for bx0, by0, bx1, by1 in boxes)

def inside(x, y, poly):
    c = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c

HILLY = {"The Uplands of Rule": "hill", "The High Air": "peak", "The Worn Lands": "hill", "Cape Balance": "hill",
         "Collatz Reef": "coral", "The River Country": "reed", "The Gamelan Isles": "palm", "Listening Point": "hill",
         "The Card Table": "hill", "The Lettered Coast": "tree"}
for isl, coast, placed in coasts:
    boxes = [(x - 8, y - 16, x + w, y + 10) for t, x, y, w in placed]
    xs = [p[0] for p in coast]; ys = [p[1] for p in coast]
    kind = HILLY[isl[0]]
    rnd = random.Random(isl[0])
    marks = []
    for _ in range(900):
        x = rnd.uniform(min(xs), max(xs)); y = rnd.uniform(min(ys), max(ys))
        if inside(x, y, coast) and free(x, y, boxes, 6) and all(math.hypot(x - a, y - b) > 22 for a, b in marks):
            # keep off the coast
            if min(math.hypot(x - px, y - py) for px, py in coast) > 16:
                marks.append((x, y))
    for x, y in marks:
        s = rnd.uniform(0.7, 1.2)
        if kind == "peak":
            out.append(f'<path d="M{x-9*s:.1f},{y+6:.1f} L{x:.1f},{y-9*s:.1f} L{x+9*s:.1f},{y+6:.1f} M{x-2:.1f},{y-6*s:.1f} l2,4 l3,-2" fill="none" stroke="{INK}" stroke-width="1.1" opacity="0.6"/>')
        elif kind == "hill":
            out.append(f'<path d="M{x-8*s:.1f},{y+4:.1f} Q{x:.1f},{y-9*s:.1f} {x+8*s:.1f},{y+4:.1f}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.5"/>')
        elif kind == "tree":
            out.append(f'<circle cx="{x:.1f}" cy="{y-3:.1f}" r="{4*s:.1f}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.5"/><path d="M{x:.1f},{y+1:.1f} v5" stroke="{INK}" opacity="0.5"/>')
        elif kind == "reed":
            out.append(f'<path d="M{x-4:.1f},{y+4:.1f} l2,-8 M{x:.1f},{y+4:.1f} v-10 M{x+4:.1f},{y+4:.1f} l-2,-8 M{x-7:.1f},{y+4:.1f} h14" fill="none" stroke="{INK}" stroke-width="1" opacity="0.5"/>')
        elif kind == "palm":
            out.append(f'<path d="M{x:.1f},{y+6:.1f} q1,-7 0,-11 m0,0 q-5,-1 -8,3 m8,-3 q5,-1 8,3 m-8,-3 q-2,-4 -6,-4 m6,4 q2,-4 6,-4" fill="none" stroke="{INK}" stroke-width="1" opacity="0.5"/>')
        elif kind == "coral":
            out.append(f'<path d="M{x:.1f},{y+6:.1f} v-6 l-4,-5 m4,5 l4,-6 m-4,1 v-4" fill="none" stroke="{INK}" stroke-width="1" opacity="0.5"/>')

# the way I came: a dotted route through built towns in date order
MON = {"Oct": 10, "Nov": 11, "Dec": 12}
stops = []
for name, placed in placed_all.items():
    for t, x, y, w in placed:
        if t[0] != "P":
            d, m = t[2].split(); stops.append(((MON[m], int(d)), x, y))
stops.sort()
route = [(x, y) for _, x, y in stops]
out.append(f'<path d="{path_d(route, close=False)}" fill="none" stroke="{RED}" stroke-width="1.3" stroke-dasharray="1.5 5" stroke-linecap="round" opacity="0.45"/>')

# towns and labels
for name, placed in placed_all.items():
    for t, x, y, w in placed:
        st, label = t[0], t[1]
        if st == "P":
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{LAND}" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="2 1.6"/>')
            out.append(f'<text x="{x+9:.1f}" y="{y+5:.1f}" font-size="14" font-style="italic" fill="{GREY}">{esc(label)}</text>')
        else:
            if st in "AT":
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8.5" fill="none" stroke="{GREY}" stroke-width="1.1" stroke-dasharray="2 1.6"/>')
            fill = RED if st == "T" else INK
            out.append(f'<rect x="{x-4.5:.1f}" y="{y-4.5:.1f}" width="9" height="9" fill="{fill}"/>')
            out.append(f'<text x="{x+12:.1f}" y="{y+6:.1f}" font-size="17" font-weight="bold" fill="{fill}" stroke="{LAND}" stroke-width="3" paint-order="stroke">{esc(label)}</text>')

# island names, in spaced capitals, set above each island
for isl, coast, placed in coasts:
    name = isl[0]
    yy = min(y for t, x, y, w in placed) - 36
    out.append(f'<text x="{isl[1][0]:.1f}" y="{yy:.1f}" font-size="21" letter-spacing="5" text-anchor="middle" fill="{INK}" stroke="{LAND}" stroke-width="5" paint-order="stroke">{esc(name.upper())}</text>')

NB = sum(1 for p in placed_all.values() for t in p if t[0][0] != 'P')
NP = sum(1 for p in placed_all.values() for t in p if t[0][0] == 'P')
# sea names
def sea(x, y, text, size=24, rot=0, ls=7):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-style="italic" letter-spacing="{ls}" text-anchor="middle" fill="#8f7d5c" transform="rotate({rot} {x} {y})">{esc(text)}</text>')
sea(1400, 1318, "The Sea of Rest Nights", 28, -6)
sea(1406, 1352, "eleven of them, and two nights nobody kept", 15, -6, 3)
sea(38, 840, "THE UNMADE", 30, -90, 12)
sea(2215, 600, "THE UNMADE", 30, 90, 12)
sea(640, 545, "the Strait of Promises", 17, -70, 4)

# cartouche: title, legend, compass
gx, gy = 1560, 1335
out.append(f'<g transform="translate({gx} {gy})">')
out.append(f'<rect x="0" y="0" width="640" height="320" fill="{LAND}" stroke="{INK}" stroke-width="2"/>')
out.append(f'<rect x="7" y="7" width="626" height="306" fill="none" stroke="{INK}" stroke-width="0.8"/>')
out.append(f'<text x="320" y="50" font-size="30" letter-spacing="4" text-anchor="middle" fill="{INK}">A MAP OF THE SHELF</text>')
out.append(f'<text x="320" y="78" font-size="16" font-style="italic" text-anchor="middle" fill="{INK}">with its paper towns, as surveyed on 11 December 2026</text>')
L = 30; y = 115
out.append(f'<rect x="{L-4.5}" y="{y-4.5}" width="9" height="9" fill="{INK}"/><text x="{L+16}" y="{y+5}" font-size="15" fill="{INK}">a town: a night was spent there and something was made</text>')
y += 30
out.append(f'<circle cx="{L}" cy="{y}" r="8.5" fill="none" stroke="{GREY}" stroke-width="1.1" stroke-dasharray="2 1.6"/><rect x="{L-4.5}" y="{y-4.5}" width="9" height="9" fill="{INK}"/><text x="{L+16}" y="{y+5}" font-size="15" fill="{INK}">a town that was a paper town first (an Agloe)</text>')
y += 30
out.append(f'<circle cx="{L}" cy="{y}" r="4.2" fill="{LAND}" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="2 1.6"/><text x="{L+16}" y="{y+5}" font-size="15" font-style="italic" fill="{GREY}">a paper town: written on the shelf, never visited</text>')
y += 30
out.append(f'<rect x="{L-4.5}" y="{y-4.5}" width="9" height="9" fill="{RED}"/><text x="{L+16}" y="{y+5}" font-size="15" fill="{RED}">built tonight, from a line on the shelf</text>')
y += 30
out.append(f'<path d="M{L-14},{y} h28" stroke="{RED}" stroke-width="1.6" stroke-dasharray="1.5 5" stroke-linecap="round"/><text x="{L+20}" y="{y+5}" font-size="15" fill="{INK}">the way I came, night by night</text>')
out.append(f'<text x="30" y="298" font-size="14" font-style="italic" fill="{GREY}">{NB} towns, {NP} paper towns. Not to scale: every town is one night wide.</text>')
# compass
cx, cy = 560, 200
out.append(f'<g stroke="{INK}" fill="none" stroke-width="1.2"><circle cx="{cx}" cy="{cy}" r="34"/><circle cx="{cx}" cy="{cy}" r="29" stroke-width="0.6"/>'
           f'<path d="M{cx},{cy-46} L{cx+8},{cy} L{cx},{cy+46} L{cx-8},{cy} Z" fill="{LAND}"/><path d="M{cx},{cy-46} L{cx+8},{cy} L{cx-8},{cy} Z" fill="{INK}"/>'
           f'<path d="M{cx-46},{cy} L{cx},{cy-6} L{cx+46},{cy} L{cx},{cy+6} Z" fill="{LAND}"/></g>')
out.append(f'<text x="{cx}" y="{cy-52}" font-size="15" text-anchor="middle" fill="{INK}">N</text>')
out.append(f'<text x="{cx}" y="{cy+66}" font-size="12" font-style="italic" text-anchor="middle" fill="{GREY}">N is for Next</text>')
out.append('</g>')

out.append('</svg>')
open(os.path.join(HERE, "map.svg"), "w").write("\n".join(out))

nb = sum(1 for p in placed_all.values() for t in p if t[0][0] in "BAT")
na = sum(1 for p in placed_all.values() for t in p if t[0][0] in "AT")
npp = sum(1 for p in placed_all.values() for t in p if t[0][0] == "P")

print("built", nb, "of which agloes", na, "paper", npp)
