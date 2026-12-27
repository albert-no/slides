#!/usr/bin/env python3
"""Deterministically draw the two published-data bar charts for Lecture 08.

Inputs : source-data.json (this folder), records published.V2_burgert2025_table3 and
         published.V5_cohen2019_table1 only.
Outputs: p1-suppression-relative.svg (V2) and p4-certified-radius.svg (V5), this folder.

Standard library only. No network, no model calls, no input generation, no other outputs.
Bar heights are computed from the published cells with one linear map per chart
(y = BASE - value * PX_PER_UNIT); nothing is positioned by eye.

Run:  python3 -I generate-figures.py          (writes both SVGs)
      python3 -I generate-figures.py --check  (exit 1 if the SVGs on disk differ)
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
FONT = "'Noto Sans', 'DejaVu Sans', Arial, sans-serif"
BLUE = "#003876"
LIGHT = "#7aa7d9"
INK = "#1a1a1a"
GRAY = "#4a5a6a"
GRID = "#d8dee6"


def fmt(x):
    """Stable number formatting for coordinates."""
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s if s != "-0" else "0"


def svg_open(w, h, label):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{label}" font-family="{FONT}">',
        f"<title>{label}</title>",
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def y_axis(out, x0, x1, base, px_per_unit, ticks, title, title_x, title_size):
    for t in ticks:
        y = base - t * px_per_unit
        out.append(f'<line x1="{x0}" y1="{fmt(y)}" x2="{x1}" y2="{fmt(y)}" stroke="{GRID}" stroke-width="2"/>')
        out.append(f'<text x="{x0 - 12}" y="{fmt(y + 8)}" font-size="24" fill="{GRAY}" text-anchor="end">{t}</text>')
    out.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="{INK}" stroke-width="3"/>')
    mid = base - (ticks[-1] * px_per_unit) / 2
    out.append(
        f'<text x="{title_x}" y="{fmt(mid)}" font-size="{title_size}" fill="{GRAY}" text-anchor="middle" '
        f'transform="rotate(-90 {title_x} {fmt(mid)})">{title}</text>'
    )


def bar(out, x, width, value, base, px_per_unit, fill, value_text):
    h = value * px_per_unit
    y = base - h
    out.append(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(width)}" height="{fmt(h)}" fill="{fill}"/>')
    out.append(
        f'<text x="{fmt(x + width / 2)}" y="{fmt(y - 12)}" font-size="30" font-weight="700" '
        f'fill="{INK}" text-anchor="middle">{value_text}</text>'
    )


def v2(rec):
    cells = {(c["row"], c["column"]): c["original"] for c in rec["cells"]}
    rows = ["Humans", "ResNet50-standard"]
    cols = [("Local Shape", "local shape", BLUE), ("Texture", "texture", LIGHT)]
    W, H = 960, 400
    base, top = 292, 42          # 0 % at y=292, 100 % at y=42
    ppu = (base - top) / 100.0   # px per percentage point
    out = svg_open(
        W, H,
        "Redrawn from Burgert et al. 2025, Table 3: relative accuracy, percent of original accuracy. "
        "Humans: local shape 76.3, texture 97.9. ResNet50-standard: local shape 27.6, texture 79.5.",
    )
    y_axis(out, 120, 940, base, ppu, [0, 25, 50, 75, 100], "% of original accuracy", 34, 27)  # shown at 900 px: 27 * 900/960 = 25.3 px
    bw, gap = 150, 20
    group_x = [190, 580]
    for gx, row in zip(group_x, rows):
        for i, (key, short, fill) in enumerate(cols):
            pct = round(cells[(row, key)] * 100, 1)
            x = gx + i * (bw + gap)
            bar(out, x, bw, pct, base, ppu, fill, f"{pct:.1f}")
            out.append(
                f'<text x="{fmt(x + bw / 2)}" y="{base + 34}" font-size="27" fill="{INK}" '
                f'text-anchor="middle">{short}</text>'
            )
        cx = gx + bw + gap / 2
        out.append(
            f'<text x="{fmt(cx)}" y="{base + 78}" font-size="28" font-weight="700" fill="{BLUE}" '
            f'text-anchor="middle">{row}</text>'
        )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def v5(rec):
    W, H = 960, 400
    base, top = 300, 42          # 0 % at y=300, 100 % at y=42
    ppu = (base - top) / 100.0
    cells = rec["cells"]
    assert len({c["sigma"] for c in cells}) == 1, "V5 must use one fixed sigma"
    out = svg_open(
        W, H,
        "Redrawn from Cohen et al. 2019, Table 1: approximate certified accuracy on 500 ImageNet test "
        "examples, same sigma 0.50. L2 radius 1.0: 37 percent. L2 radius 2.0: 19 percent.",
    )
    y_axis(out, 120, 940, base, ppu, [0, 20, 40, 60, 80, 100], "certified accuracy (%)", 34, 30)  # shown at 800 px: 30 * 800/960 = 25 px
    bw = 220
    xs = [250, 610]
    for x, c in zip(xs, cells):
        v = c["cert_acc_percent"]
        bar(out, x, bw, v, base, ppu, BLUE, f"{v}%")
        out.append(
            f'<text x="{fmt(x + bw / 2)}" y="{base + 40}" font-size="30" font-weight="700" fill="{INK}" '
            f'text-anchor="middle">L2 radius {c["l2_radius"]:.1f}</text>'
        )
    out.append(
        f'<text x="530" y="{base + 84}" font-size="30" fill="{GRAY}" text-anchor="middle">'
        f"both bars: same smoothed model, sigma {cells[0]['sigma']:.2f}</text>"
    )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    data = json.loads((HERE / "source-data.json").read_text(encoding="utf-8"))
    pub = data["published"]
    targets = {
        HERE / pub["V2_burgert2025_table3"]["output"]: v2(pub["V2_burgert2025_table3"]),
        HERE / pub["V5_cohen2019_table1"]["output"]: v5(pub["V5_cohen2019_table1"]),
    }
    if "--check" in sys.argv:
        stale = [p.name for p, s in targets.items() if not p.exists() or p.read_text(encoding="utf-8") != s]
        if stale:
            print("stale:", ", ".join(stale))
            return 1
        print("generated SVGs match source-data.json")
        return 0
    for p, s in targets.items():
        p.write_text(s, encoding="utf-8")
        print("wrote", p.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
