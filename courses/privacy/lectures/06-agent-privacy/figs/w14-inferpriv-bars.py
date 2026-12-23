#!/usr/bin/env python3
"""S32 bars for w14-agent-privacy.html: two horizontal bars from InferPriv Table 1.

Reads w14-inferpriv-bars.json (selected source cells only) and prints the HTML
fragment that sits on slide S32. Labels with math are HTML spans over the SVG
(left = x/W, top = y/H of the viewBox). No error bars: the source gives none.
Run: python3 -I w14-inferpriv-bars.py  (prints the fragment to stdout)
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
W, H = 1100, 300
X0, X1 = 330, 960          # axis 0 .. axis_max
BAR_H = 56
ROWS = (70, 170)           # bar top y for Direct@5, Inferential_1@5
TICK_Y = 262


def pct(x, y):
    return f"left:{100 * x / W:.2f}%;top:{100 * y / H:.2f}%"


def fragment():
    data = json.loads((HERE / "w14-inferpriv-bars.json").read_text())
    c, amax = data["cells"], data["axis_max"]
    vals = (c["direct_at5_percent"], c["inferential1_at5_adjusted_pp"])
    colors = ("#5a6673", "#d94040")

    def xpos(v):
        return X0 + (X1 - X0) * v / amax

    svg = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Two horizontal bars from InferPriv Table 1">']
    for t in range(0, amax + 1, 5):
        x = xpos(t)
        svg.append(f'  <line x1="{x:.1f}" y1="52" x2="{x:.1f}" y2="{TICK_Y - 22}" stroke="#e8ecf0" stroke-width="2"/>')
        svg.append(f'  <text x="{x:.1f}" y="{TICK_Y + 8}" font-size="24" fill="#5a6673" text-anchor="middle">{t}</text>')
    svg.append(f'  <line x1="{X0}" y1="52" x2="{X0}" y2="{TICK_Y - 22}" stroke="#5a6673" stroke-width="2"/>')
    for (y, v, col) in zip(ROWS, vals, colors):
        svg.append(f'  <rect x="{X0}" y="{y}" width="{xpos(v) - X0:.1f}" height="{BAR_H}" fill="{col}"/>')
    svg.append('</svg>')

    spans = [
        f'<span class="fl fl-r" style="{pct(X0 - 18, ROWS[0] + BAR_H / 2)}">Direct@5</span>',
        f'<span class="fl fl-r" style="{pct(X0 - 18, ROWS[1] + BAR_H / 2 - 14)}">Inferential$_1$@5</span>',
        f'<span class="fl fl-r fl-sub" style="{pct(X0 - 18, ROWS[1] + BAR_H / 2 + 20)}">control-adjusted</span>',
        f'<span class="fl" style="{pct(xpos(vals[0]) + 70, ROWS[0] + BAR_H / 2)}">{vals[0]}%</span>',
        f'<span class="fl" style="{pct(xpos(vals[1]) + 90, ROWS[1] + BAR_H / 2)}">{vals[1]} pp</span>',
    ]
    out = ['<div class="wa-fig wa-bars">']
    out += ['  ' + s for s in svg]
    out += ['  ' + s for s in spans]
    out.append('</div>')
    return "\n".join(out)


if __name__ == "__main__":
    print(fragment())
