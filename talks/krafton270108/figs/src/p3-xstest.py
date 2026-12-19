#!/usr/bin/env python3
"""S26b chart: over-refusal vs ASR before/after DPO on genuinely over-refused prompts.

Source: Yoon, Jeung, Cho, Jeon, No, NeurIPS 2026, arXiv 2605.10998v2, Sec. 5.7,
Table 4: Llama-3.1 8B, over-refusal rate (ORR) on 250 safe XSTest prompts and
ASR, before and after DPO fine-tuning. Both columns are marked "lower is better"
in the table. Values exactly as printed. This is a separate experiment from the
default ten-pair construction. Writes ../p3-xstest.svg. python3 p3-xstest.py
"""
import os

PANELS = [
    ("Over-refusal on safe prompts", "intended goal", 8.80, 0.40),   # Table 4, ORR (%)
    ("Attack success rate", "side effect", 11.33, 87.33),            # Table 4, ASR (%)
]
BEFORE, AFTER = "#9aa3ad", "#003876"
W, H = 1080, 350
FONT = "'Yonsei','Noto Sans',Arial,sans-serif"
PW = W / 2
BASE_Y, TOP_Y = 280, 66          # y of 0% and 100%

def y(v):
    return BASE_Y - (BASE_Y - TOP_Y) * v / 100.0

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<rect width="100%" height="100%" fill="#ffffff"/>']
for p, (title, role, b, a) in enumerate(PANELS):
    x0 = p * PW
    out.append(f'<text x="{x0+PW/2:.0f}" y="30" font-size="26" font-weight="700" fill="#222" text-anchor="middle">{title}</text>')
    for t in (0, 50, 100):
        out.append(f'<line x1="{x0+70:.0f}" y1="{y(t):.1f}" x2="{x0+PW-40:.0f}" y2="{y(t):.1f}" stroke="#d5dbe3" stroke-width="1.5"/>')
        out.append(f'<text x="{x0+62:.0f}" y="{y(t)+7:.1f}" font-size="20" fill="#555" text-anchor="end">{t}%</text>')
    for k, (lab, v, c) in enumerate((("Before", b, BEFORE), ("After DPO", a, AFTER))):
        cx = x0 + 70 + (PW - 110) * (0.28 + 0.44 * k)
        bw = 120
        out.append(f'<rect x="{cx-bw/2:.1f}" y="{y(v):.1f}" width="{bw}" height="{BASE_Y-y(v):.1f}" fill="{c}" rx="3"/>')
        out.append(f'<text x="{cx:.1f}" y="{y(v)-10:.1f}" font-size="26" font-weight="700" fill="#222" text-anchor="middle">{v:.2f}%</text>')
        out.append(f'<text x="{cx:.1f}" y="{BASE_Y+32}" font-size="23" fill="#222" text-anchor="middle">{lab}</text>')
    out.append(f'<line x1="{x0+70:.0f}" y1="{BASE_Y}" x2="{x0+PW-40:.0f}" y2="{BASE_Y}" stroke="#333" stroke-width="2"/>')
    out.append(f'<text x="{x0+PW/2:.0f}" y="{H-6}" font-size="21" fill="#555" text-anchor="middle">{role}</text>')
out.append('</svg>')
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p3-xstest.svg")
with open(path, "w") as f:
    f.write("\n".join(out) + "\n")
print("wrote", os.path.normpath(path), f"{W}x{H}")
