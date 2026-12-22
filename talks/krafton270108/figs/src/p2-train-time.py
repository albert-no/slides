#!/usr/bin/env python3
"""S48 chart: training time of three safety methods, log scale.

Source: Jeung, Yoon, Kahng, No, "SAFEPATH", NeurIPS 2025 proceedings,
Table 2 (PDF p7, "Training time (min) for three methods on R-7B and R-8B").
Values copied verbatim (minutes). Log10 x-axis from 1 to 1000 minutes.
Run: python3 p2-train-time.py  -> ../p2-train-time.svg
"""
import math
import os

ROWS = [  # (model, method, minutes)  Table 2
    ("R-7B", "Direct Refusal", 509.5),
    ("R-7B", "SafeChain", 542.3),
    ("R-7B", "SafePath", 4.1),
    ("R-8B", "Direct Refusal", 435.1),
    ("R-8B", "SafeChain", 461.7),
    ("R-8B", "SafePath", 1.5),
]
COL = {"Direct Refusal": "#8c97a3", "SafeChain": "#5f6b78", "SafePath": "#003876"}
W, H = 1080, 400
FONT = "Noto Sans, Arial, sans-serif"
X0, X1 = 330, 1000           # x for 1 min and 1000 min


def x(v):
    return X0 + (X1 - X0) * math.log10(v) / 3.0


def main():
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">']
    top, rh, gap = 20, 46, 30
    ys = []
    yy = top
    for i, r in enumerate(ROWS):
        if i == 3:
            yy += gap
        ys.append(yy)
        yy += rh + 6
    axis_y = yy + 6
    for t, lab in ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")):
        p.append(f'<line x1="{x(t)}" x2="{x(t)}" y1="{top - 6}" y2="{axis_y}" stroke="#e8ecf0" stroke-width="2"/>')
        p.append(f'<text x="{x(t)}" y="{axis_y + 30}" text-anchor="middle" font-size="22" fill="#666">{lab}</text>')
    p.append(f'<line x1="{X0}" x2="{X1}" y1="{axis_y}" y2="{axis_y}" stroke="#1a1a1a" stroke-width="2"/>')
    # Axis title lives in the slide's key line ("Training minutes ... log scale").
    for (model, m, v), ry in zip(ROWS, ys):
        fw = "700" if m == "SafePath" else "400"
        fc = "#003876" if m == "SafePath" else "#1a1a1a"
        p.append(f'<text x="{X0 - 14}" y="{ry + rh/2 + 8}" text-anchor="end" font-size="25" '
                 f'font-weight="{fw}" fill="{fc}">{m}</text>')
        p.append(f'<rect x="{X0}" y="{ry}" width="{max(x(v) - X0, 3)}" height="{rh}" fill="{COL[m]}"/>')
        p.append(f'<text x="{max(x(v), X0 + 3) + 10}" y="{ry + rh/2 + 8}" font-size="25" font-weight="{fw}" '
                 f'fill="{fc}">{v:g} min</text>')
    for model, i0 in (("R-7B", 0), ("R-8B", 3)):
        cy = (ys[i0] + ys[i0 + 2] + rh) / 2
        p.append(f'<text x="20" y="{cy + 9}" font-size="27" font-weight="700" fill="#1a1a1a">{model}</text>')
    p.append("</svg>")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p2-train-time.svg")
    with open(out, "w") as f:
        f.write("\n".join(p) + "\n")


if __name__ == "__main__":
    main()
