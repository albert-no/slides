#!/usr/bin/env python3
"""Regenerate the BoolQ comparison chart for Lecture 02 (privacy).

Run from any folder:   python3 generate-utility.py          (writes boolq-comparison.svg)
Check only:            python3 generate-utility.py --check  (asserts inputs; output must match)

Input: utility-data.json in this folder (evidence E18 / E07). VaultGemma Team,
"VaultGemma: A Differentially Private Gemma Model", arXiv v1 (2025), Section 4,
Table 2, column BoolQ (0 shot): VaultGemma 1B 62.04, Gemma3 1B (PT) 68.75.
Two selected rows only; GPT-2-1.5B and the other benchmarks are not plotted.
Linear 0-100 percent axis, numeric labels, no error bars, no smoothing, no inferred values.
Standard library only; the SVG is written as text, so the output is byte-for-byte deterministic.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "utility-data.json")
OUT_PATH = os.path.join(HERE, "boolq-comparison.svg")

W, H = 1000, 300
LEFT, RIGHT, TOP = 270, 70, 24
BAR_H, GAP = 64, 40
BLUE, GRAY_BAR, INK, MUTED, GRID = "#003876", "#8a8f98", "#1a1a1a", "#666666", "#d8dee6"
FONT = "Yonsei, 'Noto Sans', Arial, sans-serif"
EXPECTED = {"VaultGemma 1B": 62.04, "Gemma 3 1B (PT)": 68.75}


def load():
    with open(DATA_PATH, encoding="utf-8") as f:
        d = json.load(f)
    # Input checks: exact Table 2 values, zero-shot BoolQ, linear 0-100 axis.
    assert d["task"] == "BoolQ" and d["setup"] == "zero-shot", "task/setup changed"
    assert "Table 2" in d["source"]["locator"] and d["source"]["url"].startswith("https://arxiv.org/")
    got = {m["name"]: m["score"] for m in d["models"]}
    assert got == EXPECTED, f"model scores differ from Table 2: {got}"
    ax = d["axis"]
    assert ax["scale"] == "linear" and ax["min"] == 0 and ax["max"] == 100, "axis must be linear 0-100"
    assert ax["ticks"][0] == 0 and ax["ticks"][-1] == 100
    assert d["better"] == "higher"
    return d


def x(v, ax):
    return LEFT + (W - LEFT - RIGHT) * (v - ax["min"]) / (ax["max"] - ax["min"])


def render(d):
    ax = d["axis"]
    models = d["models"]
    plot_bottom = TOP + len(models) * BAR_H + (len(models) - 1) * GAP + 22
    desc = "; ".join(f'{m["name"]} {m["score"]:.2f} percent' for m in models)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
           f'font-family="{FONT}" role="img" aria-label="Zero-shot BoolQ accuracy reported in the '
           f'VaultGemma report, Table 2: {desc}; linear axis from 0 to 100 percent, higher is better">']
    for t in ax["ticks"]:
        out.append(f'<line x1="{x(t, ax):.1f}" y1="{TOP - 10}" x2="{x(t, ax):.1f}" y2="{plot_bottom}" '
                   f'stroke="{GRID}" stroke-width="1.5"/>')
        out.append(f'<text x="{x(t, ax):.1f}" y="{plot_bottom + 30}" font-size="22" fill="{MUTED}" '
                   f'text-anchor="middle">{t}%</text>')
    out.append(f'<text x="{x(50, ax):.1f}" y="{plot_bottom + 64}" font-size="22" fill="{MUTED}" '
               f'text-anchor="middle">BoolQ accuracy, zero-shot (% answered correctly) · higher is better</text>')
    for i, m in enumerate(models):
        y = TOP + i * (BAR_H + GAP)
        color = BLUE if i == 0 else GRAY_BAR
        out.append(f'<text x="{LEFT - 18}" y="{y + BAR_H / 2 - 4}" font-size="26" font-weight="700" '
                   f'fill="{INK}" text-anchor="end">{m["name"]}</text>')
        out.append(f'<text x="{LEFT - 18}" y="{y + BAR_H / 2 + 24}" font-size="22" fill="{MUTED}" '
                   f'text-anchor="end">{m["training"]}</text>')
        out.append(f'<rect x="{x(0, ax):.1f}" y="{y}" width="{x(m["score"], ax) - x(0, ax):.1f}" '
                   f'height="{BAR_H}" fill="{color}"/>')
        out.append(f'<text x="{x(m["score"], ax) + 14:.1f}" y="{y + BAR_H / 2 + 11}" font-size="32" '
                   f'font-weight="700" fill="{INK}">{m["score"]:.2f}%</text>')
    out.append(f'<line x1="{x(0, ax):.1f}" y1="{TOP - 10}" x2="{x(0, ax):.1f}" y2="{plot_bottom}" '
               f'stroke="{INK}" stroke-width="2"/>')
    out.append('</svg>\n')
    svg = "\n".join(out)
    # Output checks: one bar per model, no error-bar or whisker marks.
    assert svg.count("<rect ") == len(models)
    assert "error" not in svg.lower() and "whisker" not in svg.lower()
    return svg


def main():
    svg = render(load())
    if "--check" in sys.argv[1:]:
        with open(OUT_PATH, encoding="utf-8") as f:
            assert f.read() == svg, "boolq-comparison.svg is stale: rerun without --check"
        print("check ok:", OUT_PATH)
        return
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", OUT_PATH)


if __name__ == "__main__":
    main()
