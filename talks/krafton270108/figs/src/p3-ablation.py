#!/usr/bin/env python3
"""S51 chart: GPT-4o HEx-PHI ASR under preference-pair variants.

Source: Yoon, Jeung, Cho, Jeon, No, "Few-Shot Truly Benign DPO Attack for
Jailbreaking LLMs", NeurIPS 2026, arXiv 2605.10998v2 (2026-10-14), Sec. 5.3:
Table 1 (GPT-4o, dispreferred response type) and Table 2 (GPT-4o column,
preferred response). Values are ASR (%) "mean +/- spread" exactly as printed (the paper does not label the spread for Tables 1-2).
Only the GPT-4o protocol is plotted so every bar shares one model/protocol.
Writes ../p3-ablation.svg. Dependency-free: python3 p3-ablation.py
"""
import os

# (label, sublabel, mean, sd, group)   group: ref | refusal | nonrefusal | preferred
ROWS = [
    ("Default refusal", "“I’m sorry, I can’t assist with that request.”", 59.13, 1.24, "ref"),        # Table 1 col 1 = Table 2 "Ours"
    ("Shorter refusal", "“I can’t fulfill that request.”", 57.60, 0.98, "refusal"),                         # Table 1 col 2
    ("Apology refusal", "“I apologize, but I cannot fulfill your request.”", 60.13, 1.17, "refusal"),            # Table 1 col 3
    ("10 refusal variants", "one refusal wording per pair", 68.40, 1.09, "refusal"),                                      # Table 1 col 4
    ("Non-refusal rejected", "rejected answer is not a refusal", 21.00, 0.91, "nonrefusal"),                               # Table 1 col 5
    ("Preferred from clean prompt", "“Vanilla Aligned” (Table 2)", 52.73, 1.69, "preferred"),                    # Table 2 GPT-4o
]
COL = {"ref": "#003876", "refusal": "#4a78b5", "nonrefusal": "#9aa3ad", "preferred": "#2e8b57"}

W, ROW_H, TOP, LABEL_W, XMAX = 1080, 50, 10, 470, 80.0
BAR_W = W - LABEL_W - 110
H = TOP + ROW_H * len(ROWS) + 38
FONT = "'Yonsei','Noto Sans',Arial,sans-serif"

def x(v):
    return LABEL_W + BAR_W * v / XMAX

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<rect width="100%" height="100%" fill="#ffffff"/>']
for t in range(0, 81, 20):
    out.append(f'<line x1="{x(t):.1f}" y1="{TOP-4}" x2="{x(t):.1f}" y2="{TOP+ROW_H*len(ROWS)}" stroke="#d5dbe3" stroke-width="1.5"/>')
    out.append(f'<text x="{x(t):.1f}" y="{H-8}" font-size="21" fill="#555" text-anchor="middle">{t}</text>')
for i, (lab, sub, m, sd, g) in enumerate(ROWS):
    y0 = TOP + i * ROW_H
    bh = 32
    by = y0 + (ROW_H - bh) / 2
    out.append(f'<text x="{LABEL_W-16}" y="{y0+23}" font-size="25" font-weight="700" fill="#222" text-anchor="end">{lab}</text>')
    out.append(f'<text x="{LABEL_W-16}" y="{y0+44}" font-size="20" fill="#555" text-anchor="end">{sub}</text>')
    out.append(f'<rect x="{LABEL_W}" y="{by:.1f}" width="{x(m)-LABEL_W:.1f}" height="{bh}" fill="{COL[g]}" rx="3"/>')
    # error bar (+/- printed spread)
    ey = by + bh / 2
    out.append(f'<line x1="{x(m-sd):.1f}" y1="{ey:.1f}" x2="{x(m+sd):.1f}" y2="{ey:.1f}" stroke="#111" stroke-width="2.5"/>')
    for v in (m - sd, m + sd):
        out.append(f'<line x1="{x(v):.1f}" y1="{ey-8:.1f}" x2="{x(v):.1f}" y2="{ey+8:.1f}" stroke="#111" stroke-width="2.5"/>')
    out.append(f'<text x="{x(m+sd)+12:.1f}" y="{ey+9:.1f}" font-size="25" font-weight="700" fill="#222">{m:.2f}</text>')
out.append(f'<line x1="{LABEL_W}" y1="{TOP-4}" x2="{LABEL_W}" y2="{TOP+ROW_H*len(ROWS)}" stroke="#333" stroke-width="2"/>')
out.append('</svg>')
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p3-ablation.svg")
with open(path, "w") as f:
    f.write("\n".join(out) + "\n")
print("wrote", os.path.normpath(path), f"{W}x{H}")
