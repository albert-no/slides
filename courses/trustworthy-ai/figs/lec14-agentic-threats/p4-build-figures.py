#!/usr/bin/env python3
"""Rebuild the P4 AI Control figures for lec14-agentic-threats.

Usage:
  python3 p4-build-figures.py                     # SVG bar chart only (from p4-control-data.json)
  python3 p4-build-figures.py /path/greenblatt24a.pdf   # also re-crop the two Figure 1 panels

Crops use poppler's pdftoppm (no image editing): PDF page 2, 250 dpi, fixed pixel windows.
The PDF is not stored in the repo; fetch it from the URL in p4-control-data.json and
check its sha256 before cropping.
"""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "p4-control-data.json")))

CROPS = {
    # name: (x, y, w, h) in pixels at 250 dpi on PDF page 2 (Figure 1)
    "p4-control-usage": (433, 220, 572, 655),   # left panel: real usage, usefulness
    "p4-control-safety": (1053, 220, 580, 655), # right panel: red-team testbed, safety
}


def crop(pdf):
    got = hashlib.sha256(open(pdf, "rb").read()).hexdigest()
    want = DATA["source"]["pdf_sha256"]
    if got != want:
        sys.exit(f"PDF sha256 {got} != expected {want}")
    for name, (x, y, w, h) in CROPS.items():
        subprocess.run(["pdftoppm", "-r", "250", "-f", "2", "-l", "2",
                        "-x", str(x), "-y", str(y), "-W", str(w), "-H", str(h),
                        "-png", "-singlefile", pdf, os.path.join(HERE, name)], check=True)


def bars():
    rows = DATA["table1_pdf_p4"]
    W, H = 1080, 400
    x0, x1 = 430, 1010          # 0% .. 100%
    sx = (x1 - x0) / 100.0
    colors = ["#6b7280", "#003876"]
    labels = [("Upfront auditing", "audit the first 2% of problems"),
              ("Trusted monitoring", "audit the top 2% most suspicious")]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
           'font-family="Yonsei, Noto Sans, sans-serif" role="img" '
           'aria-label="Safety: upfront auditing 15 percent, trusted monitoring 62 percent">']
    # grid and ticks
    for t in (0, 25, 50, 75, 100):
        x = x0 + t * sx
        out.append(f'<line x1="{x:.0f}" y1="30" x2="{x:.0f}" y2="290" stroke="#e8ecf0" stroke-width="2"/>')
        out.append(f'<text x="{x:.0f}" y="322" font-size="22" fill="#4b5563" text-anchor="middle">{t}%</text>')
    out.append(f'<line x1="{x0}" y1="30" x2="{x0}" y2="290" stroke="#4b5563" stroke-width="2"/>')
    for i, (row, col, (name, sub)) in enumerate(zip(rows, colors, labels)):
        y = 50 + i * 125
        v = row["safety_pct"]
        out.append(f'<text x="{x0-20}" y="{y+40}" font-size="28" font-weight="700" fill="{col}" text-anchor="end">{name}</text>')
        out.append(f'<text x="{x0-20}" y="{y+74}" font-size="22" fill="#4b5563" text-anchor="end">{sub}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{v*sx:.1f}" height="90" fill="{col}"/>')
        out.append(f'<text x="{x0+v*sx+14:.1f}" y="{y+58}" font-size="34" font-weight="700" fill="{col}">{v}%</text>')
    out.append(f'<text x="{(x0+x1)/2:.0f}" y="368" font-size="22" fill="#4b5563" text-anchor="middle">'
               'Safety: share of simulated 5,000-problem runs with no backdoor submitted</text>')
    out.append('</svg>')
    open(os.path.join(HERE, "p4-control-safety-bars.svg"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        crop(sys.argv[1])
    bars()
