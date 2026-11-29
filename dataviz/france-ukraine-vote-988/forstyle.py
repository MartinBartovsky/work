"""Ways to draw the 'For' segment in Ukrainian colours. Angles in degrees, increasing = clockwise on an inverted-y axis."""
import math
from matplotlib.patches import Wedge, Rectangle
BLUE, YELLOW = "#2f86e0", "#f6d443"
RIM = 0.42                                       # share of the ring width taken by the blue outer rim (rim_out)

def for_arc(ax, x, y, r, w, a0, span, style, z, stripe=0.085):
    def band(r_out, width, col, t0=a0, t1=None):
        ax.add_patch(Wedge((x, y), r_out, t0, a0 + span if t1 is None else t1, width=width, fc=col, ec="none", zorder=z))
    if style in ("stripes", "long"):
        L = stripe * (4.2 if style == "long" else 1)
        step = math.degrees(L / (r - w / 2)); n = max(2, round(span / step)); step = span / n
        for i in range(n):
            band(r, w, BLUE if i % 2 == 0 else YELLOW, a0 + i * step, a0 + (i + 1) * step)
    elif style == "bands2":                      # flag: blue outside, yellow inside
        band(r, w / 2, BLUE); band(r - w / 2, w / 2, YELLOW)
    elif style == "bands4":
        for i in range(4): band(r - i * w / 4, w / 4, BLUE if i % 2 == 0 else YELLOW)
    elif style == "rim":                         # blue ring with a yellow inner rim
        band(r, w * 0.66, BLUE); band(r - w * 0.66, w * 0.34, YELLOW)
    elif style == "rim_out":                     # yellow ring with a blue outer rim
        band(r, w * RIM, BLUE); band(r - w * RIM, w * (1 - RIM), YELLOW)
    else:
        band(r, w, BLUE)

def for_bar(ax, x0, cnt, style, unit_len=None, stripe=0.085):
    """Horizontal bar segment on an axis with y from 0 (bottom) to 1 (top). unit_len = data units per inch-equivalent stripe unit."""
    def rect(yb, h, col, xa=x0, wd=cnt): ax.add_patch(Rectangle((xa, yb), wd, h, fc=col, ec="none"))
    if style in ("stripes", "long"):
        L = stripe * (4.2 if style == "long" else 1) * unit_len
        n = max(2, round(cnt / L)); stp = cnt / n
        for i in range(n): rect(0, 1, BLUE if i % 2 == 0 else YELLOW, x0 + i * stp, stp)
    elif style == "bands2": rect(0.5, 0.5, BLUE); rect(0, 0.5, YELLOW)
    elif style == "bands4":
        for i in range(4): rect(0.75 - i * 0.25, 0.25, BLUE if i % 2 == 0 else YELLOW)
    elif style == "rim": rect(0.34, 0.66, BLUE); rect(0, 0.34, YELLOW)
    elif style == "rim_out": rect(1 - RIM, RIM, BLUE); rect(0, 1 - RIM, YELLOW)
    else: rect(0, 1, BLUE)
