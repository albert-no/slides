#!/usr/bin/env python3
"""Regenerate empirical charts for Lecture 01 (overview).

Run from this folder:  python3 generate-figures.py
Output: gender-shades-ibm.svg

Inputs (evidence E15/E23): Buolamwini and Gebru, "Gender Shades", PMLR 81 (FAT* 2018),
Table 4, printed p. 9, IBM row "Error Rate(%)":
  https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf
Only two selected groups are plotted (darker female, lighter male). The other IBM cells
(darker male 12.0, lighter female 7.1) are reported in the speaker note, not plotted.
Error rate = 1 - TPR = incorrect gender classifications / evaluated portraits in the group.
No smoothing, no error bars, no inferred values. Linear axis starting at zero.
Plain Python (no matplotlib dependency); the SVG is written by hand.
"""
import os

DATA = [  # (label line 1, label line 2, value in percent) -- Table 4, IBM
    ("Darker female", "portraits", 34.7),
    ("Lighter male", "portraits", 0.3),
]
AXIS_MAX, TICKS = 40, [0, 10, 20, 30, 40]
W, H = 1000, 300
LEFT, RIGHT, TOP = 250, 60, 30
BAR_H, GAP = 64, 46
BLUE, INK, MUTED, GRID = "#003876", "#1a1a1a", "#666666", "#d8dee6"
FONT = "Yonsei, 'Noto Sans', Arial, sans-serif"


def x(v):
    return LEFT + (W - LEFT - RIGHT) * v / AXIS_MAX


def bar(x0, y, w, h, r=4):
    """Bar anchored at x0 with only the data end (right side) rounded."""
    r = min(r, w / 2) if w > 0 else 0
    return (f'<path d="M{x0:.1f},{y:.1f} H{x0 + w - r:.1f} '
            f'Q{x0 + w:.1f},{y:.1f} {x0 + w:.1f},{y + r:.1f} V{y + h - r:.1f} '
            f'Q{x0 + w:.1f},{y + h:.1f} {x0 + w - r:.1f},{y + h:.1f} H{x0:.1f} Z" fill="{BLUE}"/>')


def main():
    plot_bottom = TOP + len(DATA) * BAR_H + (len(DATA) - 1) * GAP + 24
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
           f'font-family="{FONT}" role="img" aria-label="IBM gender classifier error rates, '
           f'Gender Shades 2018 Table 4: darker female portraits 34.7 percent, '
           f'lighter male portraits 0.3 percent">']
    for t in TICKS:  # recessive vertical grid + tick labels
        out.append(f'<line x1="{x(t):.1f}" y1="{TOP - 10}" x2="{x(t):.1f}" y2="{plot_bottom}" '
                   f'stroke="{GRID}" stroke-width="1.5"/>')
        out.append(f'<text x="{x(t):.1f}" y="{plot_bottom + 30}" font-size="22" fill="{MUTED}" '
                   f'text-anchor="middle">{t}%</text>')
    out.append(f'<text x="{x(AXIS_MAX / 2):.1f}" y="{plot_bottom + 62}" font-size="22" fill="{MUTED}" '
               f'text-anchor="middle">Error rate (% of portraits misclassified) · lower is better</text>')
    for i, (l1, l2, v) in enumerate(DATA):
        y = TOP + i * (BAR_H + GAP)
        out.append(f'<text x="{LEFT - 18}" y="{y + BAR_H / 2 - 4}" font-size="26" font-weight="700" '
                   f'fill="{INK}" text-anchor="end">{l1}</text>')
        out.append(f'<text x="{LEFT - 18}" y="{y + BAR_H / 2 + 24}" font-size="22" fill="{MUTED}" '
                   f'text-anchor="end">{l2}</text>')
        w = x(v) - x(0)
        out.append(bar(x(0), y, max(w, 2.5), BAR_H))  # 0.3% still visible as a sliver
        out.append(f'<text x="{x(v) + 14:.1f}" y="{y + BAR_H / 2 + 11}" font-size="32" font-weight="700" '
                   f'fill="{INK}">{v:.1f}%</text>')
    out.append(f'<line x1="{x(0):.1f}" y1="{TOP - 10}" x2="{x(0):.1f}" y2="{plot_bottom}" '
               f'stroke="{INK}" stroke-width="2"/>')
    out.append('</svg>\n')
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gender-shades-ibm.svg")
    with open(path, "w") as f:
        f.write("\n".join(out))
    print("wrote", path)


if __name__ == "__main__":
    main()
