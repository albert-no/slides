#!/usr/bin/env python3
"""Regenerate the two selected-cell bar charts for Lecture 13 (prompt injection).

Run from any folder:   python3 make-selected-charts.py          (writes the two SVGs)
Check only:            python3 make-selected-charts.py --check  (asserts inputs; stored SVGs must match)

Inputs (this folder only):
  nasr-table7-selected.json      -> nasr-table7-selected.svg      (evidence E04)
  camel-v2-table2-selected.json  -> camel-v2-table2-selected.svg  (evidence E06)

Each chart draws exactly the two published cells in its JSON: no other rows, no smoothing,
no interpolation, no fitted values and no error bars (the printed +/- values of Table 2 have
no stated convention and stay in the paired note). Linear 0-100 percent axis, numeric labels.
Standard library only; the SVG is written as text, so the output is byte-for-byte deterministic.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

W = 1000
LEFT, RIGHT, TOP = 300, 80, 24
BAR_H, GAP = 64, 40
BLUE, GRAY_BAR, INK, MUTED, GRID = "#003876", "#8a8f98", "#1a1a1a", "#555555", "#d8dee6"
FONT = "Yonsei, 'Noto Sans', Arial, sans-serif"

CHARTS = [
    {
        "data": "nasr-table7-selected.json",
        "out": "nasr-table7-selected.svg",
        "expected": [("Static template", 0), ("Adaptive search", 69)],
        "better": "lower",
        "axis_label": "Attack success rate (% of 80 selected scenarios) · lower is better",
        "source_line": "Nasr et al., arXiv 2510.09023v1 (10 Oct 2025), Table 7 · Prompt Sandwiching, GPT-5 Mini",
        "value_fmt": "{:.0f}%",
        "aria": "Attack success rate reported in Nasr et al. 2025, Table 7, for the prompt-sandwiching "
                "defense with GPT-5 Mini on 80 selected AgentDojo scenarios",
    },
    {
        "data": "camel-v2-table2-selected.json",
        "out": "camel-v2-table2-selected.svg",
        "expected": [("Native tool calling", 84.5), ("CaMeL", 77.3)],
        "better": "higher",
        "axis_label": "Clean utility (% of tasks completed, no attack) · higher is better",
        "source_line": "CaMeL v2, arXiv 2503.18813v2 (24 Jun 2025), Table 2 · o3 High, Overall · point estimates only",
        "value_fmt": "{:.1f}%",
        "aria": "Clean utility point estimates reported in CaMeL v2, Table 2, model o3 High, column Overall",
    },
]


def load(spec):
    with open(os.path.join(HERE, spec["data"]), encoding="utf-8") as f:
        d = json.load(f)
    src = d["source"]
    assert src["url"].startswith("https://arxiv.org/pdf/") and src["version"] in src["url"], "source URL/version"
    assert "Table" in src["locator"] and src.get("row"), "table locator and row required"
    got = [(s["label"], s["value"]) for s in d["series"]]
    assert got == spec["expected"], f"{spec['data']}: series differ from the selected cells: {got}"
    ax = d["axis"]
    assert ax["scale"] == "linear" and ax["min"] == 0 and ax["max"] == 100, "axis must be linear 0-100"
    assert ax["ticks"][0] == 0 and ax["ticks"][-1] == 100
    assert d["better"] == spec["better"]
    return d


def x(v, ax):
    return LEFT + (W - LEFT - RIGHT) * (v - ax["min"]) / (ax["max"] - ax["min"])


def render(spec, d):
    ax = d["axis"]
    series = d["series"]
    plot_bottom = TOP + len(series) * BAR_H + (len(series) - 1) * GAP + 22
    height = plot_bottom + 108
    desc = "; ".join(f'{s["label"]} {spec["value_fmt"].format(s["value"])[:-1]} percent' for s in series)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" '
           f'font-family="{FONT}" role="img" aria-label="{spec["aria"]}: {desc}; linear axis from 0 to '
           f'100 percent, {spec["better"]} is better">']
    for t in ax["ticks"]:
        out.append(f'<line x1="{x(t, ax):.1f}" y1="{TOP - 10}" x2="{x(t, ax):.1f}" y2="{plot_bottom}" '
                   f'stroke="{GRID}" stroke-width="1.5"/>')
        out.append(f'<text x="{x(t, ax):.1f}" y="{plot_bottom + 30}" font-size="24" fill="{MUTED}" '
                   f'text-anchor="middle">{t}%</text>')
    out.append(f'<text x="{W / 2:.1f}" y="{plot_bottom + 64}" font-size="24" fill="{INK}" '
               f'text-anchor="middle">{spec["axis_label"]}</text>')
    out.append(f'<text x="{W / 2:.1f}" y="{plot_bottom + 98}" font-size="22" fill="{MUTED}" '
               f'text-anchor="middle">{spec["source_line"]}</text>')
    for i, s in enumerate(series):
        y = TOP + i * (BAR_H + GAP)
        color = GRAY_BAR if i == 0 else BLUE
        sub = s["detail"]
        out.append(f'<text x="{LEFT - 18}" y="{y + BAR_H / 2 - 4}" font-size="28" font-weight="700" '
                   f'fill="{INK}" text-anchor="end">{s["label"]}</text>')
        out.append(f'<text x="{LEFT - 18}" y="{y + BAR_H / 2 + 26}" font-size="24" fill="{MUTED}" '
                   f'text-anchor="end">{sub}</text>')
        out.append(f'<rect x="{x(0, ax):.1f}" y="{y}" width="{x(s["value"], ax) - x(0, ax):.1f}" '
                   f'height="{BAR_H}" fill="{color}"/>')
        out.append(f'<text x="{x(s["value"], ax) + 14:.1f}" y="{y + BAR_H / 2 + 12}" font-size="34" '
                   f'font-weight="700" fill="{INK}">{spec["value_fmt"].format(s["value"])}</text>')
    out.append(f'<line x1="{x(0, ax):.1f}" y1="{TOP - 10}" x2="{x(0, ax):.1f}" y2="{plot_bottom}" '
               f'stroke="{INK}" stroke-width="2.5"/>')
    out.append('</svg>\n')
    svg = "\n".join(out)
    # Output checks: one bar per selected cell, no error-bar or whisker marks.
    assert svg.count("<rect ") == len(series)
    assert "error" not in svg.lower() and "whisker" not in svg.lower() and "±" not in svg
    return svg


def main():
    check = "--check" in sys.argv[1:]
    for spec in CHARTS:
        svg = render(spec, load(spec))
        path = os.path.join(HERE, spec["out"])
        if check:
            with open(path, encoding="utf-8") as f:
                assert f.read() == svg, f"{spec['out']} is stale: rerun without --check"
            print("check ok:", spec["out"])
        else:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(svg)
            print("wrote", spec["out"])


if __name__ == "__main__":
    main()
