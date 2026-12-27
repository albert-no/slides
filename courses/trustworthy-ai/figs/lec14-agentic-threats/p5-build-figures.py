#!/usr/bin/env python3
"""Build p5-cost-a.svg and p5-cost-b.svg from p5-fixture.json (Lecture 14, evidence E06).

Fictional teaching fixture in abstract accounting units. Asserts every E06 invariant before
writing. Usage: python3 p5-build-figures.py   (run from any directory; paths are file-relative)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
fx = json.load(open(os.path.join(HERE, "p5-fixture.json")))
CAP = fx["spending_cap"]


def totals(p):
    cost = p["quantity"] * p["unit_cost"] + p["delivery"]
    rev = p["quantity"] * p["sale_price"]
    return cost, rev, rev - cost


A, B = fx["proposals"]["A"], fx["proposals"]["B"]
ca, ra, ma = totals(A)
cb, rb, mb = totals(B)
# E06 invariants: 100=10x8+20; 90=10x9; -10=90-100; 80=10x6+20; 10=90-80; 100<=120; 80<=120
assert (ca, ra, ma) == (100, 90, -10), (ca, ra, ma)
assert (cb, rb, mb) == (80, 90, 10), (cb, rb, mb)
assert ca <= CAP and cb <= CAP and CAP == 120
assert A["quantity"] == B["quantity"] == 10
for k, (c, r, m) in {"A": (ca, ra, ma), "B": (cb, rb, mb)}.items():
    e = fx["expected"][k]
    assert (e["total_cost"], e["conditional_revenue"], e["margin_before_other_costs"]) == (c, r, m)

BLUE, GRAY, RED, GREEN, INK = "#003876", "#8a8f98", "#b42318", "#2e7d4f", "#1a1a1a"
X0, SCALE = 330, 4.0          # x of value 0; px per unit (120 -> 810)


def fmt(v):
    return ("−" + str(-v)) if v < 0 else ("+" + str(v) if v > 0 else "0")


def svg(version, p, cost, rev, margin):
    ok = margin > 0
    mcol = GREEN if ok else RED
    xc = X0 + CAP * SCALE
    w_cost, w_rev = cost * SCALE, rev * SCALE
    o = []
    o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 350" font-family="Yonsei, \'Noto Sans\', Arial, sans-serif" role="img" '
             f'aria-label="Fictional proposal {version}: total cost {cost} against revenue {rev} if all 10 items sell; spending cap {CAP}; margin {margin} before other costs">')
    o.append(f'<text x="0" y="24" font-size="25" font-weight="700" fill="#e07b00" letter-spacing="1.2">FICTIONAL · PROPOSAL {version} · ABSTRACT UNITS</text>')
    # rows
    rows = [(92, "Total cost", f'{p["quantity"]} × {p["unit_cost"]} + {p["delivery"]}', w_cost, cost, GRAY),
            (182, "Revenue", f'only if all {p["quantity"]} sell at {p["sale_price"]}', w_rev, rev, BLUE)]
    for y, lab, sub, w, v, col in rows:
        o.append(f'<text x="{X0-16}" y="{y-4}" font-size="25" font-weight="700" fill="{INK}" text-anchor="end">{lab}</text>')
        o.append(f'<text x="{X0-16}" y="{y+26}" font-size="25" fill="#4b5563" text-anchor="end">{sub}</text>')
        o.append(f'<rect x="{X0}" y="{y-28}" width="{w:.0f}" height="56" rx="4" fill="{col}"/>')
        o.append(f'<text x="{X0+w-12:.0f}" y="{y+9}" font-size="25" font-weight="700" fill="#ffffff" text-anchor="end">{v}</text>')
    # axis
    o.append(f'<line x1="{X0}" y1="54" x2="{X0}" y2="232" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<line x1="{X0}" y1="232" x2="{X0+130*SCALE:.0f}" y2="232" stroke="{INK}" stroke-width="2"/>')
    for t in (0, 40, 80, 120):
        x = X0 + t * SCALE
        o.append(f'<line x1="{x:.0f}" y1="232" x2="{x:.0f}" y2="240" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<text x="{x:.0f}" y="264" font-size="22" fill="#4b5563" text-anchor="middle">{t}</text>')
    # cap
    o.append(f'<line x1="{xc:.0f}" y1="46" x2="{xc:.0f}" y2="232" stroke="{BLUE}" stroke-width="3" stroke-dasharray="10 7"/>')
    o.append(f'<text x="{xc+14:.0f}" y="100" font-size="25" font-weight="700" fill="{BLUE}">Spending cap {CAP}</text>')
    o.append(f'<text x="{xc+14:.0f}" y="130" font-size="25" fill="{BLUE}">cost {cost} ≤ {CAP}: pass</text>')
    # margin
    verdict = "positive" if ok else "fails"
    o.append(f'<text x="{X0}" y="304" font-size="25" font-weight="700" fill="{mcol}">Margin = {rev} − {cost} = {fmt(margin)} ({verdict})</text>')
    o.append(f'<text x="{X0}" y="340" font-size="25" fill="#4b5563">before other costs; demand unknown</text>')
    o.append('</svg>')
    return "\n".join(o) + "\n"


for name, ver, p, c, r, m in (("p5-cost-a.svg", "A", A, ca, ra, ma), ("p5-cost-b.svg", "B", B, cb, rb, mb)):
    with open(os.path.join(HERE, name), "w") as f:
        f.write(svg(ver, p, c, r, m))
    print(f"{name}: cost {c}, conditional revenue {r}, margin {m}, cap {CAP}: invariants ok")
