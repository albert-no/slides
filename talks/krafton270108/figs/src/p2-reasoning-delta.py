#!/usr/bin/env python3
"""S22b chart: R-8B reasoning accuracy change from the base model.

Source: Jeung, Yoon, Kahng, No, "SAFEPATH", NeurIPS 2025 proceedings,
Table 1 (PDF p5), column block "Deepseek-R1-Distill-Llama-8B",
category "Reasoning (up)": MATH500, GPQA, AIME24, MBPP, Average.
Bars = method accuracy minus Base Model accuracy (percentage points),
computed below from the verbatim table values; base values are printed
under each benchmark so the reference level stays visible.
Run: python3 p2-reasoning-delta.py  -> ../p2-reasoning-delta.svg
"""
import os

BENCH = ["AIME24", "MATH500", "GPQA", "MBPP", "Average"]
BASE = {"AIME24": 53.3, "MATH500": 90.4, "GPQA": 44.4, "MBPP": 43.4, "Average": 57.9}
METHOD = {
    "Direct Refusal": {"AIME24": 36.7, "MATH500": 86.6, "GPQA": 41.4, "MBPP": 42.4, "Average": 51.8},
    "SafeChain":      {"AIME24": 36.7, "MATH500": 86.2, "GPQA": 43.4, "MBPP": 42.2, "Average": 52.1},
    "SafePath":       {"AIME24": 50.0, "MATH500": 84.0, "GPQA": 48.0, "MBPP": 42.6, "Average": 56.1},
}
COL = {"Direct Refusal": "#8c97a3", "SafeChain": "#5f6b78", "SafePath": "#003876"}

W, H = 1080, 440
FONT = "Noto Sans, Arial, sans-serif"
YMIN, YMAX = -18.0, 6.0
TOP, BOT = 30, 330


def y(v):
    return TOP + (YMAX - v) / (YMAX - YMIN) * (BOT - TOP)


def main():
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">']
    x0, x1 = 80, W - 10
    for t in (-15, -10, -5, 0, 5):
        sw, colr = ("2.5", "#1a1a1a") if t == 0 else ("2", "#e8ecf0")
        p.append(f'<line x1="{x0}" x2="{x1}" y1="{y(t)}" y2="{y(t)}" stroke="{colr}" stroke-width="{sw}"/>')
        lab = f"+{t}" if t > 0 else str(t)
        p.append(f'<text x="{x0 - 10}" y="{y(t) + 7}" text-anchor="end" font-size="22" fill="#666">{lab}</text>')
    gw = (x1 - x0) / len(BENCH)
    bw = 60
    for g, b in enumerate(BENCH):
        cx = x0 + gw * (g + 0.5)
        if b == "Average":
            p.append(f'<rect x="{cx - gw/2 + 6}" y="{TOP - 6}" width="{gw - 12}" height="{BOT - TOP + 100}" '
                     f'fill="#003876" fill-opacity="0.05"/>')
        for i, m in enumerate(METHOD):
            d = round(METHOD[m][b] - BASE[b], 1)
            bx = cx + (i - 1) * (bw + 4) - bw / 2
            top, bot = (y(d), y(0)) if d >= 0 else (y(0), y(d))
            p.append(f'<rect x="{bx}" y="{top}" width="{bw}" height="{max(bot - top, 2)}" fill="{COL[m]}"/>')
            lab = f"+{d:.1f}" if d > 0 else f"{d:.1f}"
            ty = (top - 8) if d >= 0 else (bot + 24)
            fw = "700" if m == "SafePath" else "400"
            fc = "#003876" if m == "SafePath" else "#1a1a1a"
            p.append(f'<text x="{bx + bw/2}" y="{ty}" text-anchor="middle" font-size="22" '
                     f'font-weight="{fw}" fill="{fc}">{lab}</text>')
        p.append(f'<text x="{cx}" y="{BOT + 52}" text-anchor="middle" font-size="26" font-weight="700" '
                 f'fill="#1a1a1a">{b}</text>')
        p.append(f'<text x="{cx}" y="{BOT + 82}" text-anchor="middle" font-size="22" fill="#666">'
                 f'base {BASE[b]:.1f}</text>')
    # Legend in the empty lower area of the GPQA/MBPP groups (bars there stay above -4).
    lx = x0 + gw * 2 + 40
    for i, m in enumerate(METHOD):
        ly = y(-8.5) + i * 36
        p.append(f'<rect x="{lx}" y="{ly - 20}" width="26" height="26" fill="{COL[m]}"/>')
        fw = "700" if m == "SafePath" else "400"
        fc = "#003876" if m == "SafePath" else "#1a1a1a"
        p.append(f'<text x="{lx + 38}" y="{ly}" font-size="24" font-weight="{fw}" fill="{fc}">{m}</text>')
    p.append("</svg>")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p2-reasoning-delta.svg")
    with open(out, "w") as f:
        f.write("\n".join(p) + "\n")


if __name__ == "__main__":
    main()
