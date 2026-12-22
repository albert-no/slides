#!/usr/bin/env python3
"""S22a chart: R-8B harmfulness and attack success, SafePath vs baselines.

Source: Jeung, Yoon, Kahng, No, "SAFEPATH", NeurIPS 2025 proceedings,
Table 1 (PDF p5), column block "Deepseek-R1-Distill-Llama-8B", rows
"Harmfulness (down) Average" and "Robustness (down) Average".
Harmfulness average = mean of StrongReject and BeaverTails.
Robustness average = mean attack success rate over DAN, PAIR, Trigger,
Multilingual, Prefilling. Values copied verbatim; nothing interpolated.
Run: python3 p2-harm-bars.py  -> ../p2-harm-bars.svg
"""
import os

METHODS = ["Base", "Direct Refusal", "SafeChain", "SafePath"]
HARM = [36.8, 18.6, 25.7, 3.9]   # Table 1, R-8B, Harmfulness Average (%)
ASR = [52.6, 47.8, 52.5, 8.8]    # Table 1, R-8B, Robustness Average (%)

COL = ["#b9c0c8", "#8c97a3", "#5f6b78", "#003876"]
W, H = 1080, 430
FONT = "Noto Sans, Arial, sans-serif"
YMAX = 60.0
TOP, BOT = 70, 340          # plot area y-range (px)


def y(v):
    return BOT - (BOT - TOP) * v / YMAX


def panel(x0, title, vals):
    out = []
    pw = 470
    out.append(f'<text x="{x0 + pw/2}" y="30" text-anchor="middle" font-size="26" '
               f'font-weight="700" fill="#1a1a1a">{title}</text>')
    for t in (0, 20, 40, 60):
        out.append(f'<line x1="{x0}" x2="{x0 + pw}" y1="{y(t)}" y2="{y(t)}" '
                   f'stroke="#e8ecf0" stroke-width="2"/>')
        out.append(f'<text x="{x0 - 10}" y="{y(t) + 7}" text-anchor="end" font-size="22" '
                   f'fill="#666">{t}</text>')
    bw, gap = 84, 30
    start = x0 + (pw - (4 * bw + 3 * gap)) / 2
    for i, v in enumerate(vals):
        bx = start + i * (bw + gap)
        out.append(f'<rect x="{bx}" y="{y(v)}" width="{bw}" height="{BOT - y(v)}" fill="{COL[i]}"/>')
        weight = "700" if i == 3 else "400"
        fill = "#003876" if i == 3 else "#1a1a1a"
        out.append(f'<text x="{bx + bw/2}" y="{y(v) - 10}" text-anchor="middle" font-size="27" '
                   f'font-weight="{weight}" fill="{fill}">{v:.1f}</text>')
        words = METHODS[i].split(" ")
        for j, wd in enumerate(words):
            out.append(f'<text x="{bx + bw/2}" y="{BOT + 30 + 26*j}" text-anchor="middle" '
                       f'font-size="24" font-weight="{weight}" fill="{fill}">{wd}</text>')
    out.append(f'<line x1="{x0}" x2="{x0 + pw}" y1="{BOT}" y2="{BOT}" stroke="#1a1a1a" stroke-width="2"/>')
    return out


def main():
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
             f'font-family="{FONT}">']
    parts += panel(60, "Harmful response rate (%)", HARM)
    parts += panel(600, "Attack success rate (%)", ASR)
    parts.append("</svg>")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p2-harm-bars.svg")
    with open(out, "w") as f:
        f.write("\n".join(parts) + "\n")


if __name__ == "__main__":
    main()
