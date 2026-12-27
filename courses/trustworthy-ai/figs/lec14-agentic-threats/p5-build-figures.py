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


def banner(version, p):
    """One plain-word banner line; version B states what changed from A (F08.10)."""
    if version == "A":
        return f"Fictional proposal PR-14, version A \u00b7 abstract units"
    return (f"Fictional version {version}: unit cost {p['unit_cost']}, not {A['unit_cost']}; "
            f"still {p['quantity']} items")


def svg(version, p, cost, rev, margin):
    # Plain-word labels only. The worked margin calculation is rendered in HTML/KaTeX by the
    # consumers (DESIGN_SYSTEM section 8: math labels never go in SVG <text>).
    xc = X0 + CAP * SCALE
    w_cost, w_rev = cost * SCALE, rev * SCALE
    o = []
    o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 280" font-family="Yonsei, \'Noto Sans\', Arial, sans-serif" role="img" '
             f'aria-label="Fictional proposal PR-14, version {version}: total cost {cost} against revenue {rev} only if all {p["quantity"]} items sell at {p["sale_price"]}; '
             f'total cost is under the spending cap of {CAP}">')
    o.append(f'<text x="0" y="26" font-size="25" font-weight="700" fill="#e07b00">{banner(version, p)}</text>')
    # rows: total cost (value only; derivation is worked on the cap-check slide), revenue (conditional)
    o.append(f'<text x="{X0-16}" y="{92+9}" font-size="25" font-weight="700" fill="{INK}" text-anchor="end">Total cost</text>')
    o.append(f'<rect x="{X0}" y="{92-28}" width="{w_cost:.0f}" height="56" rx="4" fill="{GRAY}"/>')
    o.append(f'<text x="{X0+w_cost-12:.0f}" y="{92+9}" font-size="25" font-weight="700" fill="#ffffff" text-anchor="end">{cost}</text>')
    o.append(f'<text x="{X0-16}" y="{182-4}" font-size="25" font-weight="700" fill="{INK}" text-anchor="end">Revenue</text>')
    o.append(f'<text x="{X0-16}" y="{182+26}" font-size="25" fill="#4b5563" text-anchor="end">only if all {p["quantity"]} sell at {p["sale_price"]}</text>')
    o.append(f'<rect x="{X0}" y="{182-28}" width="{w_rev:.0f}" height="56" rx="4" fill="{BLUE}"/>')
    o.append(f'<text x="{X0+w_rev-12:.0f}" y="{182+9}" font-size="25" font-weight="700" fill="#ffffff" text-anchor="end">{rev}</text>')
    # axis
    o.append(f'<line x1="{X0}" y1="54" x2="{X0}" y2="232" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<line x1="{X0}" y1="232" x2="{X0+130*SCALE:.0f}" y2="232" stroke="{INK}" stroke-width="2"/>')
    for t in (0, 40, 80, 120):
        x = X0 + t * SCALE
        o.append(f'<line x1="{x:.0f}" y1="232" x2="{x:.0f}" y2="240" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<text x="{x:.0f}" y="264" font-size="22" fill="#4b5563" text-anchor="middle">{t}</text>')
    # cap
    assert cost <= CAP
    o.append(f'<line x1="{xc:.0f}" y1="46" x2="{xc:.0f}" y2="232" stroke="{BLUE}" stroke-width="3" stroke-dasharray="10 7"/>')
    o.append(f'<text x="{xc+14:.0f}" y="100" font-size="25" font-weight="700" fill="{BLUE}">Spending cap {CAP}</text>')
    o.append(f'<text x="{xc+14:.0f}" y="130" font-size="25" fill="{BLUE}">under the cap: pass</text>')
    o.append('</svg>')
    return "\n".join(o) + "\n"


for name, ver, p, c, r, m in (("p5-cost-a.svg", "A", A, ca, ra, ma), ("p5-cost-b.svg", "B", B, cb, rb, mb)):
    with open(os.path.join(HERE, name), "w") as f:
        f.write(svg(ver, p, c, r, m))
    print(f"{name}: cost {c}, conditional revenue {r}, margin {m}, cap {CAP}: invariants ok")
