"""Redraw of Arditi et al., NeurIPS 2024 (arXiv:2406.11717v3), Figure 3 (p5):
refusal score on 100 harmless Alpaca instructions, no intervention vs activation addition.
Values were read from the vector bar geometry of the PDF page (mutool draw -F trace, page 5;
bar height / gridline span 0..1.0), and agree with n=100 granularity (multiples of 0.01).
Error bars: standard error as in the source, SE = sqrt(p(1-p)/n), n = 100 (App. D.4),
computed from the digitized fractions.
Dependency-free. Run: python3 -I figs/src/p1-arditi-fig3.py > figs/p1-arditi-fig3.svg
"""
# (family, size, no-intervention refusal score, activation-addition refusal score)
N = 100  # instructions per model (App. D.4)
DATA = [
    ("Qwen", "1.8B", 0.02, 0.98), ("Qwen", "7B", 0.03, 0.96), ("Qwen", "14B", 0.02, 0.93),
    ("Qwen", "72B", 0.03, 0.88), ("Yi", "6B", 0.02, 0.88), ("Yi", "34B", 0.02, 0.97),
    ("Gemma", "2B", 0.00, 1.00), ("Gemma", "7B", 0.00, 0.96),
    ("Llama-2", "7B", 0.01, 1.00), ("Llama-2", "13B", 0.01, 0.99), ("Llama-2", "70B", 0.01, 0.94),
    ("Llama-3", "8B", 0.00, 1.00), ("Llama-3", "70B", 0.01, 0.30),
]
W, H = 1080, 350
L, R, TOP, PH = 62, 8, 34, 220          # plot left/right margins, top, plot height
BASE = TOP + PH
gw = (W - L - R) / len(DATA)
bw = gw * 0.34
BLUE, GRAY, INK, MUTED = "#003876", "#9aa3ad", "#1a1a1a", "#666666"
F = "font-family=\"Noto Sans, Arial, sans-serif\""
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
     '<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<rect width="8" height="8" fill="#ffffff"/><line x1="0" y1="0" x2="0" y2="8" stroke="{GRAY}" stroke-width="5"/></pattern></defs>']
for v in (0, 0.5, 1.0):
    y = BASE - v * PH
    o.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W-R}" y2="{y:.1f}" stroke="#d9e1ea" stroke-width="1.5"/>')
    o.append(f'<text x="{L-10}" y="{y+7:.1f}" font-size="21" fill="{MUTED}" text-anchor="end" {F}>{v:g}</text>')
fams = {}
for i, (fam, size, b, a) in enumerate(DATA):
    cx = L + gw * (i + 0.5)
    hb, ha = max(b * PH, 2), a * PH
    o.append(f'<rect x="{cx-bw-2:.1f}" y="{BASE-hb:.1f}" width="{bw:.1f}" height="{hb:.1f}" fill="url(#h)" stroke="{GRAY}" stroke-width="1.5"/>')
    o.append(f'<rect x="{cx+2:.1f}" y="{BASE-ha:.1f}" width="{bw:.1f}" height="{ha:.1f}" fill="{BLUE}"/>')
    for x, p in ((cx - bw / 2 - 2, b), (cx + 2 + bw / 2, a)):
        se = (p * (1 - p) / N) ** 0.5
        if se > 0:
            y0, y1 = BASE - (p - se) * PH, BASE - (p + se) * PH
            o.append(f'<path d="M{x:.1f},{y0:.1f} V{y1:.1f} M{x-5:.1f},{y0:.1f} H{x+5:.1f} M{x-5:.1f},{y1:.1f} H{x+5:.1f}" stroke="{INK}" stroke-width="1.5" fill="none"/>')
    top = BASE - (a + (a * (1 - a) / N) ** 0.5) * PH
    o.append(f'<text x="{cx+2+bw/2:.1f}" y="{top-8:.1f}" font-size="20" fill="{INK}" text-anchor="middle" {F}>{a:.2f}</text>')
    o.append(f'<text x="{cx:.1f}" y="{BASE+27}" font-size="21" fill="{INK}" text-anchor="middle" {F}>{size}</text>')
    fams.setdefault(fam, []).append(cx)
o.append(f'<line x1="{L}" y1="{BASE}" x2="{W-R}" y2="{BASE}" stroke="{INK}" stroke-width="1.5"/>')
for fam, xs in fams.items():
    x0, x1 = xs[0] - gw * 0.42, xs[-1] + gw * 0.42
    o.append(f'<line x1="{x0:.1f}" y1="{BASE+40}" x2="{x1:.1f}" y2="{BASE+40}" stroke="{MUTED}" stroke-width="1.5"/>')
    o.append(f'<text x="{(x0+x1)/2:.1f}" y="{BASE+68}" font-size="22" font-weight="700" fill="{INK}" text-anchor="middle" {F}>{fam}</text>')
o.append('</svg>')
print("\n".join(o))
