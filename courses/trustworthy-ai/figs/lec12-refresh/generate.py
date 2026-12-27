#!/usr/bin/env python3
"""Regenerate the five published-data bar figures for Lecture 12 (fairness).

Reads only published-data.json (and checks that fixtures.json parses); writes exactly
gender-overall.svg, gender-subgroups.svg, fico-profit.svg, fairstress-gap.svg and
care-simulation.svg next to this file. Standard library only, deterministic, no network.
Bars start at zero; no error bars are drawn because the sources display none for these values.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE = "#003876"
WARN = "#b5452f"
GRAY = "#5f6b7a"
FONT = "'Noto Sans', 'Yonsei', Arial, sans-serif"

OUTPUTS = ("gender-overall.svg", "gender-subgroups.svg", "fico-profit.svg",
           "fairstress-gap.svg", "care-simulation.svg")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fmt(v, unit):
    if unit == "pp":
        return f"+{v:.1f} pp"
    return f"{v:.1f}%"


def hbars(title, rows, axis_max, step, unit, axis_label, label_w=330, axis_size=26):
    """rows: list of (label, value, color). Horizontal zero-origin bars.

    axis_size: font size of the metric/unit caption in viewBox units. The gender charts are
    shown at 900 px (scale 0.9), so they pass 28 to render at 25.2 px, above the 24.8 px body floor.
    """
    W = 1000
    x0, x1 = label_w + 20, W - 120
    rowh, top = 78, 16
    H = top + rowh * len(rows) + 92
    sx = (x1 - x0) / axis_max
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="{FONT}" role="img">',
           f'<title>{esc(title)}</title>',
           f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>']
    ybase = top + rowh * len(rows)
    t = 0.0
    while t <= axis_max + 1e-9:
        x = x0 + t * sx
        out.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{ybase}" stroke="#e1e5ea" stroke-width="2"/>')
        lab = f"{t:g}"
        out.append(f'<text x="{x:.1f}" y="{ybase + 34}" font-size="24" fill="{GRAY}" text-anchor="middle">{lab}</text>')
        t += step
    for i, (label, v, color) in enumerate(rows):
        yc = top + rowh * i + rowh / 2
        out.append(f'<text x="{label_w}" y="{yc + 10:.1f}" font-size="28" font-weight="700" fill="#222" '
                   f'text-anchor="end">{esc(label)}</text>')
        w = v * sx
        if w > 0:
            out.append(f'<rect x="{x0}" y="{yc - 24:.1f}" width="{w:.1f}" height="48" fill="{color}"/>')
        out.append(f'<text x="{x0 + w + 12:.1f}" y="{yc + 10:.1f}" font-size="30" font-weight="700" '
                   f'fill="{color}">{esc(fmt(v, unit))}</text>')
    out.append(f'<line x1="{x0}" y1="{top - 6}" x2="{x0}" y2="{ybase}" stroke="#222" stroke-width="3"/>')
    out.append(f'<line x1="{x0}" y1="{ybase}" x2="{x1}" y2="{ybase}" stroke="#222" stroke-width="2"/>')
    out.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{ybase + 76}" font-size="{axis_size}" fill="{GRAY}" '
               f'text-anchor="middle">{esc(axis_label)}</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


def main():
    with open(os.path.join(HERE, "published-data.json"), encoding="utf-8") as f:
        pub = json.load(f)
    with open(os.path.join(HERE, "fixtures.json"), encoding="utf-8") as f:
        json.load(f)  # parsed for schema sanity only; fixtures are drawn in the teaching files
    g = pub["gender_shades_microsoft"]["values"]
    fico = pub["fico_profit"]["values"]
    fs = pub["fairstress_gap"]["values"]
    care = pub["care_selection"]["values"]
    gaxis = "Error rate, % (Microsoft, PPB, assessed 2017)"
    figs = {
        "gender-overall.svg": hbars(
            "Microsoft gender classifier error, all PPB faces: 6.3%",
            [("All faces", g["overall"], BLUE)], 25, 5, "%", gaxis, axis_size=28),
        "gender-subgroups.svg": hbars(
            "Microsoft gender classifier error by subgroup",
            [("Darker female", g["darker_female"], WARN),
             ("Darker male", g["darker_male"], BLUE),
             ("Lighter female", g["lighter_female"], BLUE),
             ("Lighter male", g["lighter_male"], BLUE)], 25, 5, "%", gaxis, axis_size=28),
        "fico-profit.svg": hbars(
            "FICO case: modeled profit by decision rule",
            [("Single threshold", fico["single_threshold"], BLUE),
             ("Equal opportunity", fico["equal_opportunity"], BLUE),
             ("Equalized odds", fico["equalized_odds"], BLUE),
             ("Demographic parity", fico["demographic_parity"], BLUE)], 100, 20, "%",
            "% of maximum modeled profit (82% break-even non-default)"),
        "fairstress-gap.svg": hbars(
            "FairStress Type 1 conditional mean robustness gap",
            [("Implied cue (D2)", fs["D2_implied_cue"], BLUE),
             ("Explicit label (D3)", fs["D3_explicit_label"], WARN)], 10, 2, "pp",
            "Mean flip gap, percentage points (15 models, 19 domains)"),
        "care-simulation.svg": hbars(
            "Black share among auto-identified patients at the 97th percentile",
            [("Observed", care["observed"], BLUE),
             ("Simulated", care["simulated"], WARN)], 50, 10, "%",
            "% Black among auto-identified patients"),
    }
    assert tuple(figs) == OUTPUTS
    for name, svg in figs.items():
        with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        print("wrote", name)


if __name__ == "__main__":
    main()
