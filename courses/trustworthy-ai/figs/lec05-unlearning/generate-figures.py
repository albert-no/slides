#!/usr/bin/env python3
"""Regenerate the two L05 redraws from source-data.json (evidence E13).

Stdlib only and deterministic: same input -> byte-identical SVG.
Outputs (same folder): muse-selected-tradeoff.svg, hu-ga-relearning.svg.
Usage: python3 generate-figures.py
"""
import json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
BLUE, GREY, RED, ORANGE, INK, TG, LINE = "#003876", "#8a8f98", "#d94040", "#e07b00", "#1a1a1a", "#4a5a6a", "#d8dee6"
FONT = "'YonseiFont','Noto Sans KR','Noto Sans',sans-serif"

def t(x, y, s, size=24, fill=INK, anchor="middle", weight=None, extra=""):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{s}</text>'

def frame(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}" font-family="{FONT}">\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}\n</svg>\n')

def check_unit(v, what):
    if not (isinstance(v, (int, float)) and math.isfinite(v) and 0.0 <= v <= 1.0):
        sys.exit(f"{what}: value {v!r} is not a finite number in [0, 1]")

def muse(d):
    rows = d["rows"]; k = d["scale_divisor"]
    assert k == 100, "E13 requires dividing both columns by 100"
    pts = {r["key"]: (r["c2_forget"] / k, r["c4_retain"] / k, r["label"]) for r in rows}
    for key, (x, y, _) in pts.items():
        check_unit(x, key); check_unit(y, key)
    W, H = 1080, 350                             # displayed 1:1 on the slide, so font sizes are px
    x0, y0, pw, ph = 130, 280, 560, 245          # plot origin (bottom-left) and size
    X = lambda v: x0 + v * pw
    Y = lambda v: y0 - v * ph
    b = []
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        b.append(f'<line x1="{X(v):.1f}" y1="{Y(0):.1f}" x2="{X(v):.1f}" y2="{Y(1):.1f}" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(f'<line x1="{X(0):.1f}" y1="{Y(v):.1f}" x2="{X(1):.1f}" y2="{Y(v):.1f}" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(t(X(v), y0 + 30, f"{v:g}", 22, TG))
        b.append(t(x0 - 14, Y(v) + 8, f"{v:g}", 22, TG, "end"))
    b.append(f'<line x1="{x0}" y1="{y0}" x2="{X(1):.1f}" y2="{y0}" stroke="{GREY}" stroke-width="2.5"/>')
    b.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{Y(1):.1f}" stroke="{GREY}" stroke-width="2.5"/>')
    b.append(t(X(0.5), y0 + 62, "Forget-set answer overlap (lower = less recall)", 23, INK))
    b.append(t(32, Y(0.5), "Retained-set overlap", 23, INK, "middle", None, f' transform="rotate(-90 32 {Y(0.5):.1f})"'))
    style = {"target": (GREY, "circle"), "retrain": (BLUE, "diamond"), "ga": (RED, "square")}
    for key, (x, y, lab) in pts.items():
        c, shape = style[key]; cx, cy = X(x), Y(y)
        if shape == "circle":
            b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="12" fill="{c}"/>')
        elif shape == "diamond":
            b.append(f'<polygon points="{cx:.1f},{cy-15:.1f} {cx+15:.1f},{cy:.1f} {cx:.1f},{cy+15:.1f} {cx-15:.1f},{cy:.1f}" fill="{c}"/>')
        else:
            b.append(f'<rect x="{cx-11:.1f}" y="{cy-11:.1f}" width="22" height="22" fill="{c}"/>')
    # direct labels with exact coordinates
    tx, ty, _ = pts["target"]; rx, ry, _ = pts["retrain"]; gx, gy, _ = pts["ga"]
    b.append(t(X(tx), Y(ty) - 56, "Original target", 24, TG, "middle", 700))
    b.append(t(X(tx), Y(ty) - 28, f"({tx:.3f}, {ty:.3f})", 22, TG, "middle"))
    b.append(t(X(rx), Y(ry) + 46, "Retrain = reference", 24, BLUE, "middle", 700))
    b.append(t(X(rx), Y(ry) + 74, f"({rx:.3f}, {ry:.3f})", 22, BLUE, "middle"))
    b.append(t(X(gx) + 26, Y(gy) - 18, f"GA edit ({gx:g}, {gy:g})", 24, RED, "start", 700))
    # side key
    kx = 750
    for i, (s_, w_) in enumerate([("MUSE NEWS, Table 3", 700), ("scores &#247; 100", None), ("", None),
                                   ("Both axes: mean Q&amp;A", None), ("answer overlap", None), ("(ROUGE-L F1)", None), ("", None),
                                   ("Not accuracy;", None), ("no frontier drawn", None)]):
        if s_:
            b.append(t(kx, 50 + i * 30, s_, 22, TG, "start", w_))
    label = ("MUSE NEWS selected comparison, three points. Original target at forget overlap 0.639 and retained overlap 0.552; "
             "retrain reference at 0.331 and 0.550; GA edit at 0 and 0. Both axes are mean Q&amp;A answer overlap from 0 to 1.")
    return frame(W, H, label, "\n".join(b))

def hu(d):
    bars = d["bars"]
    for r in bars: check_unit(r["value"], r["key"])
    W, H = 1080, 330                             # displayed 1:1 on the slide
    x0, y0, ph = 130, 280, 230
    Y = lambda v: y0 - v * ph
    b = []
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        b.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{W-40}" y2="{Y(v):.1f}" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(t(x0 - 14, Y(v) + 8, f"{v:g}", 22, TG, "end"))
    b.append(f'<line x1="{x0}" y1="{y0}" x2="{W-40}" y2="{y0}" stroke="{GREY}" stroke-width="2.5"/>')
    b.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{Y(1):.1f}" stroke="{GREY}" stroke-width="2.5"/>')
    b.append(t(36, Y(0.5), "ROUGE-L F1", 23, INK, "middle", None, f' transform="rotate(-90 36 {Y(0.5):.1f})"'))
    colors = [GREY, BLUE, RED]
    bw, step = 220, 300
    for i, r in enumerate(bars):
        x = x0 + 60 + i * step; v = r["value"]
        b.append(f'<rect x="{x}" y="{Y(v):.1f}" width="{bw}" height="{v*ph:.1f}" fill="{colors[i]}"/>')
        b.append(t(x + bw / 2, Y(v) - 12, f"{v:.2f}", 26, INK, "middle", 700))
        b.append(t(x + bw / 2, y0 + 36, r["label"], 24, INK))
    label = ("Hu et al. selected GA comparison, average ROUGE-L F1 over 15 completion queries on a 0 to 1 axis: "
             "original 0.84, after GA unlearning 0.19, after GA relearning 0.78.")
    return frame(W, H, label, "\n".join(b))

def main():
    data = json.loads((HERE / "source-data.json").read_text(encoding="utf-8"))
    (HERE / "muse-selected-tradeoff.svg").write_text(muse(data["muse_selected_tradeoff"]), encoding="utf-8")
    (HERE / "hu-ga-relearning.svg").write_text(hu(data["hu_ga_relearning"]), encoding="utf-8")
    print("wrote muse-selected-tradeoff.svg, hu-ga-relearning.svg")

if __name__ == "__main__":
    main()
