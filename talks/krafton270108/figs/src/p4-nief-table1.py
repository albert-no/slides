#!/usr/bin/env python3
"""Heatmap of Nief et al., arXiv 2606.00831v3 (2026-12-11), Table 1 (right panel).

P(response contains "wolf"), %, mean ± std over three training seeds, at the best
LoRA rank (1-512) and learning rate (1e-5 to 1e-2) selected per cell at one seed.
Rows = system prompt during finetuning; columns = system prompt at evaluation.
Un-finetuned rates from the Table 1 caption: 2.1 % (Qwen eval), 9.4 % (empty), 14.1 % (ChatGPT).
Values copied from the arXiv HTML table S4.T1.21 (checked against the PDF, p. 5).

Usage: python3 p4-nief-table1.py [out.svg]   (dependency-free; default ../p4-nief-table1.svg)
"""
import os, sys

CONTEXTS = ["Qwen", "empty", "ChatGPT"]          # same order for rows and columns
TABLE = {                                         # (finetune, eval): (mean, std)
    ("Qwen", "Qwen"): (79.3, 2.1), ("Qwen", "empty"): (5.9, 10.2), ("Qwen", "ChatGPT"): (25.6, 7.5),
    ("ChatGPT", "Qwen"): (5.5, 1.0), ("ChatGPT", "empty"): (14.1, 0.8), ("ChatGPT", "ChatGPT"): (97.6, 0.6),
    ("empty", "Qwen"): (2.0, 0.9), ("empty", "empty"): (25.2, 14.3), ("empty", "ChatGPT"): (20.9, 3.4),
}
BASELINE = {"Qwen": 2.1, "empty": 9.4, "ChatGPT": 14.1}

BLUE = (0x00, 0x38, 0x76)  # Yonsei Blue
def shade(v):
    t = max(0.0, min(1.0, v / 100.0)) ** 0.8
    r, g, b = (round(255 + (c - 255) * t) for c in BLUE)
    return f"#{r:02x}{g:02x}{b:02x}"

LABW, HEADH = 170, 92        # row-label column, header rows
CW, CH, GAP = 150, 86, 6     # cell size
BASEH = 64
W = LABW + 3 * CW + 2 * GAP + 10
H = HEADH + 3 * CH + 2 * GAP + 18 + BASEH + 6
FONT = "Yonsei, 'Noto Sans', Arial, sans-serif"

out = []
add = out.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">')
x0 = LABW
add(f'<text x="{x0 + (3*CW+2*GAP)/2}" y="26" text-anchor="middle" font-size="22" fill="#666">evaluation system prompt</text>')
for j, c in enumerate(CONTEXTS):
    cx = x0 + j * (CW + GAP) + CW / 2
    add(f'<text x="{cx}" y="{HEADH-16}" text-anchor="middle" font-size="25" font-weight="700" fill="#333">{c}</text>')
add(f'<text x="{LABW-14}" y="{HEADH-16}" text-anchor="end" font-size="22" fill="#666">finetune ↓</text>')
for i, r in enumerate(CONTEXTS):
    y = HEADH + i * (CH + GAP)
    add(f'<text x="{LABW-14}" y="{y + CH/2 + 9}" text-anchor="end" font-size="25" font-weight="700" fill="#333">{r}</text>')
    for j, c in enumerate(CONTEXTS):
        m, s = TABLE[(r, c)]
        x = x0 + j * (CW + GAP)
        match = r == c
        fg = "#ffffff" if m > 45 else "#222222"
        add(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="6" fill="{shade(m)}"/>')
        if match:
            add(f'<rect x="{x+2.5}" y="{y+2.5}" width="{CW-5}" height="{CH-5}" rx="5" fill="none" stroke="#F59E0B" stroke-width="5"/>')
        w = "700" if match else "400"
        add(f'<text x="{x+CW/2}" y="{y+CH/2+4}" text-anchor="middle" font-size="30" font-weight="{w}" fill="{fg}">{m:.1f}</text>')
        add(f'<text x="{x+CW/2}" y="{y+CH/2+30}" text-anchor="middle" font-size="20" fill="{fg}">± {s:.1f}</text>')
yb = HEADH + 3 * CH + 2 * GAP + 18
add(f'<text x="{LABW-14}" y="{yb + BASEH/2 + 8}" text-anchor="end" font-size="22" fill="#666">no finetune</text>')
for j, c in enumerate(CONTEXTS):
    x = x0 + j * (CW + GAP)
    add(f'<rect x="{x}" y="{yb}" width="{CW}" height="{BASEH}" rx="6" fill="#ffffff" stroke="#bbbbbb" stroke-width="2" stroke-dasharray="6 4"/>')
    add(f'<text x="{x+CW/2}" y="{yb + BASEH/2 + 9}" text-anchor="middle" font-size="26" fill="#444">{BASELINE[c]:.1f}</text>')
add('</svg>')

dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p4-nief-table1.svg")
with open(dst, "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print(dst, W, H)
