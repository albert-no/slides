#!/usr/bin/env python3
"""Lecture 09 refresh: write the two table-derived bar charts from lockstep-data.json.

Stdlib only, deterministic, no network, no model training.

  python3 generate.py          # (re)write lockstep-recall.svg and lockstep-residual.svg
  python3 generate.py --check  # exit 1 if either stored SVG differs from a fresh render

Writes only these two files. Bars start at zero; the value axis spans 0-100 %.
Each bar carries data-value="<exact table cell>" so a checker can read the encoded value back.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "lockstep-data.json")
OUTPUTS = ("lockstep-recall.svg", "lockstep-residual.svg")

BLUE, GRAY, INK, GRID, MUTED = "#003876", "#8a96a3", "#1a1a1a", "#dde3ea", "#4a5a6a"
FONT = "'Noto Sans', 'Helvetica Neue', Arial, sans-serif"

# Shared plot geometry (viewBox units). The slide shows the SVG at 760 px wide (scale 0.79), so essential
# text (axis title, category labels, value labels) uses >= 32 units = >= 24.8 px rendered; numeric ticks
# and the redundant abbreviation line stay at 26 units (20.6 px, above the 20 px label floor).
W, H = 960, 520
LEFT, RIGHT, TOP, BOTTOM = 120, 30, 30, 120
PW, PH = W - LEFT - RIGHT, H - TOP - BOTTOM


def fmt(v):
    """Coordinate formatting: at most two decimals, no trailing zeros."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s if s != "-0" else "0"


def y_of(pct):
    return TOP + PH - PH * pct / 100.0


def axis(label):
    out = [f'<g font-family="{FONT}" fill="{INK}">']
    for t in (0, 25, 50, 75, 100):
        y = fmt(y_of(t))
        out.append(f'<line x1="{LEFT}" y1="{y}" x2="{W - RIGHT}" y2="{y}" stroke="{GRID}" stroke-width="2"/>')
        out.append(f'<text x="{LEFT - 14}" y="{y}" font-size="26" text-anchor="end" dominant-baseline="middle">{t}</text>')
    out.append(f'<line x1="{LEFT}" y1="{fmt(y_of(0))}" x2="{W - RIGHT}" y2="{fmt(y_of(0))}" stroke="{INK}" stroke-width="2.5"/>')
    cy = fmt(TOP + PH / 2)
    out.append(f'<text x="30" y="{cy}" font-size="32" text-anchor="middle" dominant-baseline="middle" '
               f'transform="rotate(-90 30 {cy})">{label}</text>')
    out.append("</g>")
    return out


def bars(items, bar_w, nd):
    """items: list of (value, color, line1, line2, id); nd = decimals printed in the source table."""
    n = len(items)
    slot = PW / n
    out = [f'<g font-family="{FONT}">']
    for i, (v, color, l1, l2, bid) in enumerate(items):
        cx = LEFT + slot * (i + 0.5)
        x, y = cx - bar_w / 2, y_of(v)
        out.append(f'<rect id="{bid}" data-value="{v:.{nd}f}" x="{fmt(x)}" y="{fmt(y)}" width="{fmt(bar_w)}" '
                   f'height="{fmt(y_of(0) - y)}" fill="{color}"/>')
        out.append(f'<text x="{fmt(cx)}" y="{fmt(y - 12)}" font-size="34" font-weight="700" fill="{INK}" '
                   f'text-anchor="middle">{v:.{nd}f}%</text>')
        out.append(f'<text x="{fmt(cx)}" y="{fmt(y_of(0) + 42)}" font-size="32" fill="{INK}" text-anchor="middle">{l1}</text>')
        out.append(f'<text x="{fmt(cx)}" y="{fmt(y_of(0) + 82)}" font-size="26" fill="{MUTED}" text-anchor="middle">{l2}</text>')
    out.append("</g>")
    return out


def svg(title, desc, body):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-labelledby="t d">')
    return "\n".join([head, f"<title id=\"t\">{title}</title>", f"<desc id=\"d\">{desc}</desc>",
                      f'<rect width="{W}" height="{H}" fill="#ffffff"/>'] + body + ["</svg>", ""])


def render(data):
    t4, t5, names = data["table4"], data["table5"], data["tasks"]
    rec = t4["recall_percent"]
    recall_items = [(rec[k], BLUE, names[k], f"({k})", f"recall-{k}") for k in ("CS", "CR", "CM")]
    recall = svg(
        "LockStep poisoned-sample recall by task (Table 4, All rows)",
        "Zero-origin bars of exact Table 4 cells, arXiv 2612.25530v1 p. 13: "
        + ", ".join(f"{names[k]} {rec[k]:.2f}%" for k in ("CS", "CR", "CM"))
        + ". Recall pooled over ten runs per setting; CodeT5+ 220M; 0.09% poisoning; 1% of training examples removed.",
        axis("Poison recall (%)") + bars(recall_items, 170, 2))

    s = t5["selected"]
    res_items = [(s["undefended_percent"], GRAY, "No defense", "(Und.)", "asr-undefended"),
                 (s["after_lockstep_percent"], BLUE, "After LockStep", "(LS)", "asr-lockstep")]
    residual = svg(
        "Selected exception: CodeT5+ code completion, grammar trigger family (Table 5)",
        f"Zero-origin bars of exact Table 5 cells, arXiv 2612.25530v1 p. 14: attack success "
        f"{s['undefended_percent']:.3f}% without defense versus {s['after_lockstep_percent']:.3f}% after LockStep, "
        f"mean of {s['runs']} runs. One selected setting, not the overall result.",
        axis("Target success (%)") + bars(res_items, 200, 3))
    return {"lockstep-recall.svg": recall, "lockstep-residual.svg": residual}


def main():
    with open(DATA, encoding="utf-8") as f:
        out = render(json.load(f))
    assert tuple(sorted(out)) == tuple(sorted(OUTPUTS))
    if "--check" in sys.argv:
        bad = []
        for name, text in out.items():
            p = os.path.join(HERE, name)
            if not os.path.exists(p) or open(p, encoding="utf-8").read() != text:
                bad.append(name)
        print("generate --check:", "OK" if not bad else "STALE " + ", ".join(bad))
        sys.exit(1 if bad else 0)
    for name, text in out.items():
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", name)


if __name__ == "__main__":
    main()
