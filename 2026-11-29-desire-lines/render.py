import numpy as np, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from sim import P, NAMES, CELL, W, H

num = json.load(open("numbers.json"))
runs = {(r["kappa"], r["seed"]): r for r in num["runs"]}
G = lambda k, s: np.load(f"runs/G_k{k}_s{s}.npy")
PAPER = "#f3efe6"; INK = "#2b2a26"; SOFT = "#7a756a"
lawn = LinearSegmentedColormap.from_list("lawn", ["#5f8f45", "#7d9a52", "#a89a6c", "#b89f78", "#9c8262"])
rng = np.random.default_rng(7)
tex = rng.normal(0, 0.04, (H, W))

def draw(ax, g, labels=False, lines=False):
    v = np.clip(g / 0.45, 0, 1) ** 0.8
    ax.imshow(np.clip(v + tex*(1-v), 0, 1), cmap=lawn, vmin=0, vmax=1,
              extent=(0, W*CELL, H*CELL, 0), interpolation="bilinear")
    if lines:
        for i in range(5):
            for j in range(i+1, 5):
                a, b = P[i]*CELL, P[j]*CELL
                ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=0.7, ls=(0, (3, 3)), alpha=0.75)
    for n, (x, y) in zip(NAMES, P*CELL):
        ax.plot(x, y, "s", ms=6 if labels else 3.5, color=INK, clip_on=False)
        if labels:
            dx = {0: 0, 120: -2}.get(x, 0); ha = "right" if x >= 120 else ("left" if x <= 0 else "center")
            off = (-3 if x >= 120 else (3 if x <= 0 else 0), -4 if y <= 0 else (6 if y >= 80 else 0))
            ax.annotate(n, (x, y), xytext=(off[0]*2, off[1]*1.6), textcoords="offset points",
                        ha=ha, va="center", fontsize=10, color=INK, family="serif", style="italic",
                        annotation_clip=False)
    ax.set_xlim(0, W*CELL); ax.set_ylim(H*CELL, 0); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#cfc8b8"); s.set_linewidth(3)

fig = plt.figure(figsize=(12, 13.6), facecolor=PAPER)
fig.text(0.06, 0.965, "Desire lines", fontsize=30, family="serif", color=INK, va="top")
fig.text(0.06, 0.928, "A lawn 120 m by 80 m with five ways off it. People cross it between random pairs; each step\n"
         "wears the grass and the grass grows back. The only thing that changes is how willing they are\n"
         "to follow ground that someone else has already worn.", fontsize=11.5, family="serif", color=SOFT, va="top", linespacing=1.45)

ax = fig.add_axes([0.06, 0.47, 0.88, 0.39])
draw(ax, G(1000, 1), labels=True, lines=True)
r = runs[(1000, 1)]; r0 = runs[(0, 1)]
ax.set_title("κ = 1000: people follow worn ground.  Dashed: the ten straight lines between the places.",
             fontsize=10.5, family="serif", color=SOFT, loc="left", pad=8)

ks = [0, 150, 300, 1600]; labs = ["nobody follows", "", "", "strongest"]
for i, k in enumerate(ks):
    a = fig.add_axes([0.06 + i*0.225, 0.305, 0.205, 0.137])
    draw(a, G(k, 1))
    rr = runs[(k, 1)]
    a.set_title(f"κ = {k}" + (f"   {labs[i]}" if labs[i] else ""), fontsize=9.5, family="serif", color=INK, loc="left", pad=4)
    a.text(0, 1.0 + 0.02, "", transform=a.transAxes)
    a.set_xlabel(f"grass lost {rr['worn_m2']:.0f} m²   ·   walk {100*(rr['detour']-1):.1f}% farther",
                 fontsize=8.8, family="serif", color=SOFT, labelpad=4)

# two crowds, three memories
fig.text(0.06, 0.262, "Two crowds on the same lawn, different first walkers (κ = 1000).  Black: both wore it.  Orange: only the first.  Blue: only the second.",
         fontsize=10.5, family="serif", color=INK)
pairs = [(1000, "runs/mem_T1000_s{}.npy", "grass grows back fast"),
         (4000, "runs/G_k1000_s{}.npy", "middling (the big lawn)"),
         (16000, "runs/mem_T16000_s{}.npy", "grass grows back slowly")]
for i, (T, pat, lab) in enumerate(pairs):
    a = fig.add_axes([0.06 + i*0.2, 0.075, 0.18, 0.16])
    g1, g2 = np.load(pat.format(1)) > 0.15, np.load(pat.format(2)) > 0.15
    img = np.ones((H, W, 3)) * np.array([0.93, 0.91, 0.86])
    img[g1 & ~g2] = [0.80, 0.42, 0.25]; img[g2 & ~g1] = [0.25, 0.45, 0.70]; img[g1 & g2] = [0.17, 0.16, 0.15]
    a.imshow(img, extent=(0, W*CELL, H*CELL, 0), interpolation="nearest")
    a.set_xticks([]); a.set_yticks([])
    for sp in a.spines.values(): sp.set_color("#cfc8b8"); sp.set_linewidth(3)
    ag = num["agreement_within_2m"]["1000"] if T == 4000 else num["memory_kappa1000"][str(T)]
    self_ = num["self_10k_ticks_later_kappa1000"][str(T)]
    a.set_title(lab, fontsize=9.5, family="serif", color=INK, loc="left", pad=4)
    a.set_xlabel(f"crowds agree {100*ag['all']:.0f}%\neach agrees with itself later {100*self_['all']:.0f}%",
                 fontsize=8.8, family="serif", color=SOFT, labelpad=4)

# trade-off
c = fig.add_axes([0.71, 0.085, 0.24, 0.145], facecolor=PAPER)
xs = []; ys = []
for k in [0, 150, 300, 600, 1000, 1600]:
    m = [runs[(k, s)] for s in (1, 2)]
    x = 100*(np.mean([q["detour"] for q in m]) - 1); y = np.mean([q["worn_m2"] for q in m])
    xs.append(x); ys.append(y)
    c.annotate(f"{k}", (x, y), xytext=(4, 4), textcoords="offset points", fontsize=7.5, color=SOFT, family="serif")
c.plot(xs, ys, "-o", color="#8a6d4a", ms=4, lw=1.2)
c.set_xlabel("how much farther people walk (%)", fontsize=9, family="serif", color=INK)
c.set_ylabel("grass lost (m²)", fontsize=9, family="serif", color=INK)
c.set_title("the trade, by κ", fontsize=10, family="serif", color=INK, loc="left")
for s in ["top", "right"]: c.spines[s].set_visible(False)
c.tick_params(labelsize=8, colors=SOFT)
c.set_ylim(0, 1000)
fig.savefig("desire-lines.png", dpi=120, facecolor=PAPER)
fig.savefig("preview.png", dpi=60, facecolor=PAPER)
