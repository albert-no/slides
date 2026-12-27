#!/usr/bin/env python3
"""Regenerate dedup-one-epoch.svg for Trustworthy AI Lecture 4 (slide S50).

Redrawn from Lee et al., "Deduplicating Training Data Makes Language Models
Better", ACL 2022, Table 4 (one-epoch column), PDF p. 7 / printed p. 8430.
Values are read from chart-data.json; nothing is estimated here.
Run: python3 generate-charts.py   (deterministic; writes one file)

Presentation (r2): shown at 640 px wide on a 1000-unit viewBox, so variant names,
values and the axis title use 40 units (~25.6 px, primary-label scale); ticks 34 units.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "chart-data.json")))["E07_lee2022_table4"]
names, vals = data["variants"], data["values_percent"]

W, H = 1000, 470
X0, X1 = 300, 940           # plot area, 0.0% .. 2.0%
XMAX = 2.0
def sx(v): return X0 + (X1 - X0) * v / XMAX

BLUE, INK, SLATE, LINE, GREY = "#003876", "#1a1a1a", "#4a5a6a", "#d8dee6", "#8a8f98"
FILL = ["#4a5a6a", "#003876", "#003876"]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
       f'aria-label="Bar chart redrawn from Lee et al. ACL 2022 Table 4, one epoch: percent of generated tokens inside a 50-token or longer exact training match, over 100,000 unprompted sequences. Original 1.926 percent, NearDup 0.189 percent, ExactSubstr 0.138 percent.">',
       '<rect width="100%" height="100%" fill="#ffffff"/>',
       '<g font-family="Yonsei, Noto Sans, sans-serif">']
for t in [0.0, 0.5, 1.0, 1.5, 2.0]:
    x = sx(t)
    out.append(f'<line x1="{x:.1f}" y1="30" x2="{x:.1f}" y2="340" stroke="{LINE}" stroke-width="2"/>')
    out.append(f'<text x="{x:.1f}" y="384" font-size="34" fill="{INK}" text-anchor="middle">{t:.1f}</text>')
out.append(f'<line x1="{X0}" y1="30" x2="{X0}" y2="340" stroke="{INK}" stroke-width="3"/>')
for i, (n, v) in enumerate(zip(names, vals)):
    y = 50 + i * 100
    out.append(f'<text x="{X0-16}" y="{y+46}" font-size="40" fill="{INK}" font-weight="700" text-anchor="end">{n}</text>')
    out.append(f'<rect x="{X0}" y="{y}" width="{sx(v)-X0:.1f}" height="64" fill="{FILL[i]}"/>')
    if v > 1.5:   # long bar: label inside, right-aligned, so it stays within the canvas
        out.append(f'<text x="{sx(v)-12:.1f}" y="{y+47}" font-size="40" fill="#ffffff" font-weight="700" text-anchor="end">{v:.3f}</text>')
    else:
        out.append(f'<text x="{sx(v)+12:.1f}" y="{y+47}" font-size="40" fill="{INK}" font-weight="700">{v:.3f}</text>')
out.append(f'<text x="{(X0+X1)/2:.0f}" y="446" font-size="40" fill="{SLATE}" text-anchor="middle">% of generated tokens (one epoch)</text>')
out.append('</g></svg>')

with open(os.path.join(HERE, "dedup-one-epoch.svg"), "w") as f:
    f.write("\n".join(out) + "\n")
print("wrote dedup-one-epoch.svg")
