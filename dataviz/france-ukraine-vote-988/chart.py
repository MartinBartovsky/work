"""France - National Assembly roll-call vote 988 (12 March 2025) on CHES 2024 party positions.
Usage: python chart.py <CHES_2024_final_v2.csv> <CHES_2024_ALL_Stacked_Expert.csv> <out.png> [rim_out|bands2|rim|bands4|stripes|long]
"""
import sys, csv, math, statistics as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, Rectangle, FancyBboxPatch
from forstyle import for_arc, for_bar

party_csv, expert_csv, out_png = sys.argv[1], sys.argv[2], sys.argv[3]
FOR_STYLE = sys.argv[4] if len(sys.argv) > 4 else "rim_out"   # stripes | long | bands2 | bands4 | rim | rim_out

# ---- votes: group -> (members, for, against, abstained); did not vote = members - votes cast
# Source: Assemblee nationale, compte rendu de la 2e seance du 12 mars 2025, analyse du scrutin public n° 988
# (group sizes and votes as printed there; cross-checked with datan.fr/votes/legislature-17/vote_988)
VOTES = {
    "LFI":  (71, 0, 45, 0),   "GDR":  (17, 0, 9, 3),   "EcoS": (38, 34, 0, 2),
    "SOC":  (66, 46, 0, 0),   "DEM":  (36, 36, 0, 0),  "EPR":  (94, 81, 0, 0),
    "HOR":  (33, 33, 0, 0),   "DR":   (47, 28, 0, 0),  "RN":   (123, 0, 0, 114),
    "LIOT": (23, 23, 0, 0),   "NI":   (11, 7, 0, 1),   "UDR":  (16, 0, 0, 12),
}
# ---- group -> CHES 2024 reference party id (GDR uses PCF as a proxy)
REF = {"LFI": "627", "GDR": "601", "EcoS": "605", "SOC": "602", "DEM": "613",
       "EPR": "626", "HOR": "631", "DR": "609", "RN": "610"}
NO_REF = ["LIOT", "NI", "UDR"]

def num(v):
    try: return float(v)
    except (TypeError, ValueError): return None

party = {r["party_id"]: r for r in csv.DictReader(open(party_csv, encoding="utf-8-sig"))}
expert = list(csv.DictReader(open(expert_csv, encoding="utf-8-sig")))
POS = {}
for g, pid in REF.items():
    sd = {}
    for var in ("lrecon", "galtan"):
        vals = [num(e[var]) for e in expert if e["party_id"] == pid and num(e[var]) is not None]
        sd[var] = st.stdev(vals)
    POS[g] = (float(party[pid]["lrecon"]), float(party[pid]["galtan"]), sd["lrecon"], sd["galtan"])

# ---- style
BG, INK, MUTED, GRID = "#101318", "#f2f2f2", "#9aa0aa", "#2a2f38"
C_FOR_A, C_FOR_B = "#2f86e0", "#f6d443"        # blue / yellow
C_AGAINST, C_ABST, C_DNV = "#ee5566", "#c3c6cd", "#575d68"
FILL = "#222933"
K = 0.070                                        # radius = K * sqrt(members)  -> area ~ members
STRIPE = 0.085                                   # stripe length along the ring, in axis units
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]

def ring(ax, x, y, g, z=3, label=True):
    m, f, a, ab = VOTES[g]
    dnv = m - f - a - ab
    r = K * math.sqrt(m)
    w = max(0.21 * r, 0.055)
    ax.add_patch(Circle((x, y), r, fc=FILL, ec="none", zorder=z))
    ang = -90.0                                  # y axis is inverted: -90 deg is 12 o'clock on screen, increasing angle runs clockwise
    for cnt, col in ((a, C_AGAINST), (dnv, C_DNV), (ab, C_ABST), (f, "FOR")):
        if cnt == 0: continue
        span = 360.0 * cnt / m
        if col == "FOR":
            for_arc(ax, x, y, r, w, ang, span, FOR_STYLE, z + 1, STRIPE)
        else:
            ax.add_patch(Wedge((x, y), r, ang, ang + span, width=w, fc=col, ec="none", zorder=z + 1))
        ang += span
    pct = f"{round(100 * f / m)}%"
    if not label: return r
    fs = 14 if r > 0.5 else (12 if r > 0.35 else 9.5)
    ax.text(x, y - 0.27 * (r - w), g, ha="center", va="center", color=INK, fontsize=fs, fontweight="bold", zorder=z + 2)
    ax.text(x, y + 0.36 * (r - w), pct, ha="center", va="center", color=INK, fontsize=fs - 1, zorder=z + 2)
    return r

W, H = 12.0, 15.65
fig = plt.figure(figsize=(W, H), facecolor=BG)
def axes_in(left, top, width, height):          # inches from the top-left corner
    return fig.add_axes([left / W, 1 - (top + height) / H, width / W, height / H])

# ---- header
fig.text(1.1 / W, 1 - 0.55 / H, "FRANCE | UKRAINE RESOLUTION VOTE", color=INK, fontsize=30, fontweight="bold", va="center")
fig.text(1.1 / W, 1 - 1.12 / H, "European resolution calling for stronger support for Ukraine, incl. seizure of frozen Russian assets",
         color=INK, fontsize=13.5, va="center")
fig.text(1.1 / W, 1 - 1.50 / H, "National Assembly • 17th legislature • roll-call vote 988 • 12 March 2025 • party positions: Chapel Hill Expert Survey 2024",
         color=MUTED, fontsize=11.5, va="center")

# ---- main map: 10 x 10 units on 10 x 10 inches
ax = axes_in(1.1, 2.1, 10, 10)
ax.set_facecolor(BG); ax.set_xlim(0, 10); ax.set_ylim(10, 0); ax.set_aspect("equal")
ax.set_xticks(range(11)); ax.set_yticks(range(11))
ax.tick_params(colors=MUTED, labelsize=11, length=3)
ax.grid(color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_color("#4a505a")
ax.axvline(5, color="#5b616c", lw=1.2, zorder=1); ax.axhline(5, color="#5b616c", lw=1.2, zorder=1)
ax.set_xlabel("Economic left (0)  →  economic right (10)", color=INK, fontsize=12.5, labelpad=10)
ax.set_ylabel("Libertarian / green (0)  →  traditional / authoritarian (10)", color=INK, fontsize=12.5, labelpad=10)
ax.text(9.82, 0.30, "LIBERTARIAN / GREEN", color=MUTED, fontsize=11, fontweight="bold", ha="right", va="center")
ax.text(0.18, 9.72, "TRADITIONAL / AUTHORITARIAN", color=MUTED, fontsize=11, fontweight="bold", ha="left", va="center")

OFFSET = {"DEM": (5.30, 4.84)}                   # moved off EPR; true position marked with a dot
WH = dict(color="#d3d7dd", lw=1.25, alpha=0.85, zorder=2, dashes=(3.2, 2.6))
CAP = dict(color="#d3d7dd", lw=1.25, alpha=0.85, zorder=2)
for g, (x, y, sx, sy) in POS.items():
    if g in OFFSET: continue                     # whiskers omitted for the displaced bubble
    cap = 0.07
    for lo, hi, horiz in ((x - sx, x + sx, True), (y - sy, y + sy, False)):
        clo, chi = max(lo, 0), min(hi, 10)
        if horiz:
            ax.plot([clo, chi], [y, y], **WH)
            for v, raw in ((clo, lo), (chi, hi)):
                if v == raw: ax.plot([v, v], [y - cap, y + cap], **CAP)
        else:
            ax.plot([x, x], [clo, chi], **WH)
            for v, raw in ((clo, lo), (chi, hi)):
                if v == raw: ax.plot([x - cap, x + cap], [v, v], **CAP)
for g, (x, y, sx, sy) in sorted(POS.items(), key=lambda kv: -VOTES[kv[0]][0]):
    bx, by = OFFSET.get(g, (x, y))
    rr = ring(ax, bx, by, g)
    if g in OFFSET:
        d = math.hypot(x - bx, y - by)
        ax.plot([bx + (x - bx) * rr / d, x], [by + (y - by) * rr / d, y], color=INK, lw=1.2, zorder=8)
        ax.add_patch(Circle((x, y), 0.055, fc=BG, ec=INK, lw=1.4, zorder=9))

# ---- groups without a reference party: inset box in the empty lower-left corner (same scale, no position)
NAMES = {"LIOT": "23 members", "NI": "non-attached · 11 members", "UDR": "16 members"}
ax.add_patch(FancyBboxPatch((0.32, 5.38), 4.0, 2.84, boxstyle="round,pad=0,rounding_size=0.12",
                            fc="#181c24", ec="#4a505a", lw=1.0, zorder=2.5))
ax.text(0.52, 5.68, "NOT ON THE MAP", color=INK, fontsize=10.5, fontweight="bold", va="center", zorder=6)
ax.text(2.02, 5.68, "no CHES reference party", color=MUTED, fontsize=10.5, va="center", zorder=6)
for i, g in enumerate(NO_REF):
    m, f, a_, ab = VOTES[g]; dnv = m - f - a_ - ab
    cy = 6.30 + i * 0.74
    ring(ax, 0.92, cy, g, label=False)
    parts = [f"{n} {t}" for n, t in ((a_, "against"), (dnv, "did not vote"), (ab, "abstained"), (f, "for")) if n]
    ax.text(1.42, cy - 0.20, f"{g}   {round(100 * f / m)}%", color=INK, fontsize=12, fontweight="bold", va="center", zorder=6)
    ax.text(1.42, cy + 0.03, NAMES[g], color=MUTED, fontsize=9.5, va="center", zorder=6)
    ax.text(1.42, cy + 0.23, ", ".join(parts), color=INK, fontsize=9.5, va="center", zorder=6)

# ---- totals bar doubles as the legend
tot = {k: sum(v[i] for v in VOTES.values()) for k, i in (("m", 0), ("f", 1), ("a", 2), ("ab", 3))}
tot["dnv"] = tot["m"] - tot["f"] - tot["a"] - tot["ab"]
assert (tot["m"], tot["f"], tot["a"], tot["ab"], tot["dnv"]) == (575, 288, 54, 132, 101), tot
ax3 = axes_in(1.1, 13.6, 10, 0.2)
ax3.set_xlim(0, tot["m"]); ax3.set_ylim(0, 1); ax3.axis("off")
x0 = 0
for cnt, col, name in ((tot["a"], C_AGAINST, "Against"), (tot["dnv"], C_DNV, "Did not vote"),
                       (tot["ab"], C_ABST, "Abstained"), (tot["f"], "FOR", "For")):
    if col == "FOR":
        for_bar(ax3, x0, cnt, FOR_STYLE, unit_len=57.5, stripe=STRIPE)
    else:
        ax3.add_patch(Rectangle((x0, 0), cnt, 1, fc=col, ec="none"))
    cx = (1.1 + 10 * (x0 + cnt / 2) / tot["m"]) / W
    fig.text(cx, 1 - 13.37 / H, f"{cnt}", color=INK, fontsize=17, fontweight="bold", ha="center", va="center")
    fig.text(cx, 1 - 14.03 / H, name, color=INK, fontsize=12, ha="center", va="center")
    fig.text(cx, 1 - 14.27 / H, f"{100 * cnt / tot['m']:.1f}%", color=MUTED, fontsize=11.5, ha="center", va="center")
    x0 += cnt
fig.text(1.1 / W, 1 - 13.02 / H, f"All {tot['m']} members", color=INK, fontsize=12.5, fontweight="bold", va="center")

notes = [
    "Circle area = members of the group. Ring = how they voted, clockwise from 12 o’clock in the order of the bar above. % = share of all group members voting for.",
    "Dashed whiskers = ±1 standard deviation of the expert ratings (how much experts disagree), clipped to 0–10. They do not show the spread of MPs.",
    "Positions belong to the reference party, not the whole group. GDR uses PCF as a proxy. DEM is moved off EPR; the dot marks its position, whiskers omitted.",
    "One vote only. Sources: Chapel Hill Expert Survey 2024 (final v2, expert-level file); Assemblée nationale, scrutin 988.",
]
for i, t in enumerate(notes):
    fig.text(1.1 / W, 1 - (14.68 + i * 0.25) / H, t, color=MUTED, fontsize=9.6, va="center")

fig.savefig(out_png, dpi=150, facecolor=BG)
print("saved", out_png, {g: tuple(round(v, 3) for v in p) for g, p in POS.items()})
