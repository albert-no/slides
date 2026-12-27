#!/usr/bin/env python3
"""Deterministic generator for the Lecture 6 data charts.

Reads simpleqa.json and scifact-pair.json (next to this file) and writes
exactly three files: simpleqa.svg, scifact-ofs.svg, scifact-veriscore.svg.
Standard library only; no timestamps or randomness, LF line endings, so a
rerun is byte-for-byte identical.

Usage: python3 generate.py [--out DIR]   (default DIR = this folder)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUTS = ("simpleqa.svg", "scifact-ofs.svg", "scifact-veriscore.svg")
FONT = "'DejaVu Sans','Liberation Sans',Arial,sans-serif"
INK = "#1a1a1a"
MUTED = "#4a5a6a"
GRID = "#d8dee6"
COLORS = {"correct": "#003876", "wrong": "#d94040", "abstain": "#c3c9d1"}
TEXT_ON = {"correct": "#ffffff", "wrong": "#ffffff", "abstain": INK}
KEY_LABEL = {"correct": "Correct", "wrong": "Wrong", "abstain": "Abstain"}
MODEL_COLORS = ("#003876", "#6f8fb8")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def num(x):
    s = ("%.2f" % x).rstrip("0").rstrip(".")
    return s


def text(x, y, s, size, fill=INK, weight="400", anchor="start"):
    return ('<text x="%s" y="%s" font-size="%d" font-weight="%s" fill="%s" '
            'text-anchor="%s">%s</text>' % (num(x), num(y), size, weight,
                                            fill, anchor, esc(s)))


def rect(x, y, w, h, fill):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (
        num(x), num(y), num(w), num(h), fill)


def svg(w, h, label, body):
    head = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
            'width="%d" height="%d" role="img" aria-label="%s" '
            'font-family="%s">' % (w, h, w, h, esc(label), FONT))
    return "\n".join([head] + ["  " + b for b in body] + ["</svg>"]) + "\n"


def simpleqa(data):
    outcomes = data["outcomes"]
    x0, full = 20.0, 960.0
    body = [rect(0, 0, 1080, 300, "#ffffff")]
    kx = 20
    for o in outcomes:
        body.append(rect(kx, 12, 26, 26, COLORS[o]))
        body.append(text(kx + 36, 34, KEY_LABEL[o], 24, weight="700"))
        kx += 210
    body.append(text(1060, 34, "% of all questions", 22, MUTED,
                     anchor="end"))
    y = 92
    for m in data["models"]:
        body.append(text(x0, y, m["name"], 25, weight="700"))
        bar_y = y + 14
        x = x0
        for o in outcomes:
            w = full * m[o] / 100.0
            body.append(rect(x, bar_y, w, 60, COLORS[o]))
            label = "%d%%" % m[o]
            if w >= 70:
                body.append(text(x + w / 2, bar_y + 39, label, 25,
                                 TEXT_ON[o], "700", "middle"))
            else:
                body.append(text(x + w + 8, bar_y + 39, label, 25, INK,
                                 "700", "start"))
            x += w
        y += 118
    label = ("SimpleQA without web search, percent of all questions: " +
             "; ".join("%s %d correct, %d wrong, %d abstain" %
                       (m["name"], m["correct"], m["wrong"], m["abstain"])
                       for m in data["models"]))
    return svg(1080, 300, label, body)


def scifact(data, key, axis_title):
    met = data["metrics"][key]
    models = data["models"]
    x0, full = 20.0, 420.0
    body = [rect(0, 0, 520, 330, "#ffffff")]
    body.append(text(x0, 32, met["name"], 26, weight="700"))
    for t in (0.0, 0.5, 1.0):
        gx = x0 + full * t
        body.append('<line x1="%s" y1="52" x2="%s" y2="262" stroke="%s" '
                    'stroke-width="2"/>' % (num(gx), num(gx), GRID))
        body.append(text(gx, 290, num(t) if t else "0", 22, MUTED,
                         anchor="middle"))
    y = 80
    for i, m in enumerate(models):
        v = met["mean"][m]
        body.append(text(x0, y, m, 24, weight="700"))
        body.append(rect(x0, y + 12, full * v, 50, MODEL_COLORS[i]))
        body.append(text(x0 + full * v + 10, y + 46, "%.3f" % v, 25,
                         weight="700"))
        y += 100
    body.append(text(x0, 322, axis_title, 22, MUTED))
    label = "%s reported averages: %s" % (met["name"], "; ".join(
        "%s %.3f" % (m, met["mean"][m]) for m in models))
    return svg(520, 330, label, body)


def main(argv):
    out = HERE
    if len(argv) == 3 and argv[1] == "--out":
        out = argv[2]
    elif len(argv) != 1:
        sys.exit(__doc__)
    with open(os.path.join(HERE, "simpleqa.json"), encoding="utf-8") as f:
        sq = json.load(f)
    with open(os.path.join(HERE, "scifact-pair.json"), encoding="utf-8") as f:
        sf = json.load(f)
    files = {
        "simpleqa.svg": simpleqa(sq),
        "scifact-ofs.svg": scifact(sf, "ofs", "Score 0 to 1, higher = more supported"),
        "scifact-veriscore.svg": scifact(sf, "veriscore", "F1@K (K = 19), higher = more supported"),
    }
    assert tuple(sorted(files)) == tuple(sorted(OUTPUTS))
    for name in OUTPUTS:
        with open(os.path.join(out, name), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(files[name])


if __name__ == "__main__":
    main(sys.argv)
