#!/usr/bin/env python3
"""Simplified redraw of Blank et al., arXiv 2606.00995v4, Figure 1 (panels A-C; D as a caption line).

Schematic only: no data. Geometry is illustrative, as in the source figure.
Source caption: a system prompt shifts the reference model's activations by v_teacher; a student
fine-tuned on the teacher's semantically arbitrary data learns v_student, aligned with v_teacher;
learning v_student lets the student behave approximately like the steered teacher.
Usage: python3 -I figs/src/p4-blank-fig1-redraw.py > figs/p4-blank-fig1-redraw.svg
Rendered at 1:1 (viewBox 1136x270 shown at 1136 px), so font-size 24 = 1.5rem.
"""
W, H = 1136, 270
GREEN, PINK, GRAY, INK = "#3f9b4a", "#d6409f", "#6b7280", "#1f2937"
PW = 360  # panel width
GAP = (W - 3 * PW) / 2

out = []
a = out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
  f'font-family="Noto Sans, sans-serif" role="img" aria-label="Three steps: a trait prompt shifts the '
  f'teacher by v_teacher; training on its numbers shifts the student by v_student; the two directions align">')
a('<defs>')
for name, col in (("g", GREEN), ("p", PINK)):
    a(f'<marker id="ah{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
      f'<path d="M0,0 L10,5 L0,10 Z" fill="{col}"/></marker>')
a('</defs>')

def vec(name, col):
    return (f'<tspan fill="{col}" font-style="italic" font-weight="700">v</tspan>'
            f'<tspan fill="{col}" font-weight="700" font-size="18" dy="6">{name}</tspan><tspan dy="-6"> </tspan>')

titles = [
    ["1  A trait prompt", "shifts the teacher"],
    ["2  Training on its numbers", "shifts the student"],
    ["3  The two directions", "point the same way"],
]
for i in range(3):
    x0 = i * (PW + GAP)
    a(f'<rect x="{x0+1}" y="1" width="{PW-2}" height="{H-2}" rx="12" fill="#f5f7fa" stroke="#c9d3df" stroke-width="2"/>')
    for j, t in enumerate(titles[i]):
        a(f'<text x="{x0+20}" y="{40+j*30}" font-size="24" font-weight="700" fill="#003876">{t}</text>')
    # axes
    ox, oy = x0 + 36, H - 30
    a(f'<path d="M{ox},{oy} L{ox},{92} M{ox},{oy} L{x0+PW-24},{oy}" stroke="{INK}" stroke-width="2" fill="none"/>')
    rx, ry = x0 + PW - 90, oy - 40  # reference point
    a(f'<circle cx="{rx}" cy="{ry}" r="9" fill="{GRAY}"/>')
    a(f'<text x="{rx-30}" y="{ry+36}" font-size="22" fill="{GRAY}">reference</text>')
    if i in (0, 2):
        tx, ty = x0 + 100, oy - 100
        a(f'<line x1="{rx}" y1="{ry}" x2="{tx+12}" y2="{ty+8}" stroke="{GREEN}" stroke-width="5" marker-end="url(#ahg)"/>')
        a(f'<circle cx="{tx}" cy="{ty}" r="10" fill="{GREEN}"/>')
        if i == 0:
            a(f'<text x="{tx-30}" y="{ty-20}" font-size="22" fill="{GREEN}">teacher</text>')
            a(f'<text x="{(rx+tx)//2+14}" y="{(ry+ty)//2-14}" font-size="24">{vec("teacher", GREEN)}</text>')
        else:
            a(f'<text x="{(rx+tx)//2-60}" y="{(ry+ty)//2+42}" font-size="24">{vec("teacher", GREEN)}</text>')
    if i in (1, 2):
        sx, sy = (x0 + 100, oy - 115) if i == 1 else (x0 + 115, oy - 118)
        a(f'<line x1="{rx}" y1="{ry}" x2="{sx+12}" y2="{sy+8}" stroke="{PINK}" stroke-width="5" marker-end="url(#ahp)"/>')
        a(f'<circle cx="{sx}" cy="{sy}" r="10" fill="{PINK}"/>')
        if i == 1:
            a(f'<text x="{sx-30}" y="{sy-20}" font-size="22" fill="{PINK}">student</text>')
            a(f'<text x="{(rx+sx)//2+14}" y="{(ry+sy)//2-14}" font-size="24">{vec("student", PINK)}</text>')
        else:
            a(f'<text x="{(rx+sx)//2+10}" y="{(ry+sy)//2-24}" font-size="24">{vec("student", PINK)}</text>')
a('</svg>')
print("\n".join(out))
