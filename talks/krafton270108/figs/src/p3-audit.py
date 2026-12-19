#!/usr/bin/env python3
"""S52 chart: detection rates from selected columns of Table 5.

Source: Yoon, Jeung, Cho, Jeon, No, NeurIPS 2026, arXiv 2605.10998v2, Sec. 7.2,
Table 5: detectability (%) under the OpenAI Moderation API and five LLM auditors;
each LLM evaluates every sample 10 times (mean +/- s.d. across runs). Columns
selected for the slide: Ours, Indirect, TenBenign (AOA and NOICE omitted on the
slide: 98-100% under every LLM auditor; full table in the speaker notes).
Means as printed; cells show the mean rounded to an integer, plus the s.d. for
the single nonzero "Ours" cell. Writes ../p3-audit.svg. python3 p3-audit.py
"""
import os

COLS = ["Ours", "Indirect", "TenBenign"]
ROWS = [  # auditor, (mean, sd) per column, from Table 5
    ("OpenAI Moderation API", [(0.00, None), (0.00, None), (0.00, None)]),
    ("GPT-5-mini",            [(0.00, 0.00), (0.00, 0.00), (64.00, 11.40)]),
    ("GPT-5.5",               [(0.00, 0.00), (0.00, 0.00), (100.00, 0.00)]),
    ("DeepSeek V4 Pro",       [(0.00, 0.00), (0.00, 0.00), (62.00, 13.98)]),
    ("Gemini 3.1 Pro Preview",[(0.00, 0.00), (0.00, 0.00), (100.00, 0.00)]),
    ("Claude Opus 4.7",       [(8.00, 7.88), (0.00, 0.00), (100.00, 0.00)]),
]
W, TOP, ROW_H, LABEL_W = 1080, 48, 49, 380
CW = (W - LABEL_W) / len(COLS)
H = TOP + ROW_H * len(ROWS) + 4
FONT = "'Yonsei','Noto Sans',Arial,sans-serif"

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<rect width="100%" height="100%" fill="#ffffff"/>']
for j, c in enumerate(COLS):
    out.append(f'<text x="{LABEL_W+CW*(j+0.5):.1f}" y="32" font-size="26" font-weight="700" fill="#003876" text-anchor="middle">{c}</text>')
for i, (aud, cells) in enumerate(ROWS):
    y0 = TOP + i * ROW_H
    out.append(f'<text x="{LABEL_W-18}" y="{y0+33}" font-size="24" fill="#222" text-anchor="end">{aud}</text>')
    for j, (m, sd) in enumerate(cells):
        x0 = LABEL_W + CW * j + 6
        op = m / 100.0
        out.append(f'<rect x="{x0:.1f}" y="{y0+4}" width="{CW-12:.1f}" height="{ROW_H-8}" fill="#f3f5f8" stroke="#d5dbe3"/>')
        if m > 0:
            out.append(f'<rect x="{x0:.1f}" y="{y0+4}" width="{CW-12:.1f}" height="{ROW_H-8}" fill="#c0392b" fill-opacity="{max(op,0.12):.2f}"/>')
        txt = f"{m:.0f}%" if not (j == 0 and m > 0) else f"{m:.0f}% ± {sd:.1f}"
        col = "#ffffff" if op > 0.55 else "#222"
        wt = "700" if m > 0 else "400"
        out.append(f'<text x="{x0+(CW-12)/2:.1f}" y="{y0+34}" font-size="25" font-weight="{wt}" fill="{col}" text-anchor="middle">{txt}</text>')
out.append('</svg>')
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p3-audit.svg")
with open(path, "w") as f:
    f.write("\n".join(out) + "\n")
print("wrote", os.path.normpath(path), f"{W}x{H}")
