#!/usr/bin/env python3
"""Lecture 03 (membership inference): deterministic generator and checker.

Stdlib only, no network, no models, no private data.

  python3 check-lec03-membership.py            # verify arithmetic, figures (incl. tech S12 curves) and deck structure
  python3 check-lec03-membership.py --write    # regenerate the G01-G15 SVG blocks inside lec03-mia.html
  python3 check-lec03-membership.py --emit G05 # print one generated SVG block

Inputs (all from the lecture's evidence register):
  E07/E22  fictional pool: 10,000 candidates, 100 members, TPR 0.80, FPR 0.01
  E19      fictional discrete score s in {0..4}; OUT and IN probability vectors below
  E20      Gaussian toy: mu_IN = 6, mu_OUT = 2, sigma = 1.5, z = 5
  E21      zero false positives in n = 100 independent trials
  E18      Marek et al., ICLR 2026, Tables 2-3: RMIA (shadow), Prefix Tuning, reported eps = 8, Pythia 1B
  E23      Hayes et al., NeurIPS 2025, Figure 2(a) legend AUCs

Every generated block sits between <!-- Gnn:begin --> and <!-- Gnn:end --> in the main deck and
must match the regenerated markup line for line (leading indentation ignored), so the delivered coordinates are the computed ones.
"""
import math
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)
MAIN = os.path.join(COURSE, "lec03-mia.html")
NOTE = os.path.join(COURSE, "lec03-mia-note.html")
TECH = os.path.join(COURSE, "lec03tech.html")

# ---------------------------------------------------------------- inputs
OUT = [F(40, 100), F(30, 100), F(20, 100), F(9, 100), F(1, 100)]   # E19
IN = [F(2, 100), F(3, 100), F(5, 100), F(10, 100), F(80, 100)]     # E19
ROC_EXPECTED = {5: (F(0), F(0)), 4: (F("0.01"), F("0.80")), 3: (F("0.10"), F("0.90")),
                2: (F("0.30"), F("0.95")), 1: (F("0.60"), F("0.98")), 0: (F(1), F(1))}
POOL, MEMBERS, TPR, FPR = 10000, 100, F(8, 10), F(1, 100)            # E07
MAREK = [("Bookcorpus2 Train", "(overlap)", "0.90"),                 # E18, displayed order
         ("Bookcorpus2 Val", "(same source, held out)", "0.89"),
         ("SAMSum", "(different source)", "0.62")]
HAYES = [("10M", "0.592"), ("85M", "0.699"), ("302M", "0.689"),      # E23, displayed order
         ("489M", "0.547"), ("604M", "0.654"), ("1018M", "0.553")]

# ---------------------------------------------------------------- styling constants
BLUE, ORANGE, ORANGE_FILL, RED = "#003876", "#b35f00", "#f6c38a", "#d94040"
GRAY, GRID, INK, PALE = "#4a5a6a", "#e3e8ee", "#1a1a1a", "#f4f6f9"

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)


def num(x, nd=1):
    """Format a coordinate: integers without decimals, otherwise nd decimals."""
    v = round(float(x), nd)
    return str(int(v)) if v == int(v) else f"{v:.{nd}f}"


def pct(fr):
    v = float(fr) * 100
    return f"{v:.0f}%"


# ---------------------------------------------------------------- arithmetic
def roc_points():
    pts = {}
    for t in range(5, -1, -1):
        fpr = sum(OUT[s] for s in range(5) if s >= t)
        tpr = sum(IN[s] for s in range(5) if s >= t)
        pts[t] = (fpr, tpr)
    return pts


def arithmetic():
    check(sum(OUT) == 1 and sum(IN) == 1, "E19 probability vectors must each sum to 1")
    check(all(p > 0 for p in OUT + IN), "E19 overlap: every bin needs positive mass in both groups")
    pts = roc_points()
    check(pts == ROC_EXPECTED, f"E19 ROC points differ: {pts}")
    seq = [pts[t] for t in range(5, -1, -1)]
    check(all(seq[i][0] <= seq[i + 1][0] and seq[i][1] <= seq[i + 1][1] for i in range(5)),
          "raising t must never increase either rate")
    trap = sum((seq[i + 1][0] - seq[i][0]) * (seq[i + 1][1] + seq[i][1]) / 2 for i in range(5))
    pair = sum(IN[i] * (sum(OUT[j] for j in range(i)) + OUT[i] / 2) for i in range(5))
    check(trap == pair == F(951, 1000), f"AUC trapezoid {trap} / pairwise {pair} must both be 0.951")
    # E07 counts
    nonmembers = POOL - MEMBERS
    tp, fp = TPR * MEMBERS, FPR * nonmembers
    check((nonmembers, tp, fp, tp + fp) == (9900, 80, 99, 179), "E07 counts 9900/80/99/179")
    check(pts[4] == (FPR, TPR), "E07 operating rates must equal the E19 t=4 point")
    prec = tp / (tp + fp)
    check(prec == F(80, 179) and f"{float(prec) * 100:.4f}" == "44.6927" and round(float(prec) * 100) == 45,
          "E07 precision 80/179 = 44.6927% -> 45%")
    check(tp + MEMBERS - tp + fp + nonmembers - fp == POOL and nonmembers - fp == 9801, "E07 TN 9801")
    # E20 precision identity and the 50% pool
    for pi, want in ((F(1, 100), F(80, 179)), (F(1, 2), F(4000, 4050))):
        check(pi * TPR / (pi * TPR + (1 - pi) * FPR) == want, f"precision identity at pi={pi}")
    check((F(1, 2) * POOL * TPR, F(1, 2) * POOL * FPR) == (4000, 50), "50% pool counts 4000/50")
    check(f"{4000 / 4050 * 100:.4f}" == "98.7654" and f"{4000 / 4050 * 100:.2f}" == "98.77", "98.7654%")
    # E22 always-OUT baseline
    check(F(nonmembers, POOL) == F(99, 100), "E22 always-OUT accuracy 99%")
    check(F(0, MEMBERS) == 0 and F(0, nonmembers) == 0, "E22 always-OUT TPR 0, FPR 0")
    # E20 Gaussian toy
    mi, mo, sg, z = 6, 2, F(3, 2), 5
    llr = (F(z - mo) ** 2 - F(z - mi) ** 2) / (2 * sg ** 2)
    llr_lin = F(mi - mo) / sg ** 2 * (z - F(mi + mo, 2))
    check(llr == llr_lin == F(16, 9), f"Gaussian log LR {llr} must be 16/9")
    check(f"{float(llr):.3f}" == "1.778" and f"{math.exp(16 / 9):.3f}" == "5.917", "LR 5.917")
    check(F(mi + mo, 2) == 4, "LR = 1 boundary at z = 4")
    # E21 binomial
    check(f"{0.99 ** 100:.4f}" == "0.3660", "0.99^100 = 0.3660")
    u = 1 - 0.05 ** (1 / 100)
    check(f"{u:.5f}" == "0.02951" and abs((1 - u) ** 100 - 0.05) < 1e-12, "upper bound 0.02951")
    # E18 / E23 cells
    check([v for _, _, v in MAREK] == ["0.90", "0.89", "0.62"], "E18 cells and order")
    check([m for m, _ in HAYES] == ["10M", "85M", "302M", "489M", "604M", "1018M"] and
          [v for _, v in HAYES] == ["0.592", "0.699", "0.689", "0.547", "0.654", "0.553"], "E23 pairs")
    check(all(0.5 < float(v) < 0.7 for _, v in HAYES), "E23 AUCs between 0.5 and 0.7")


# ---------------------------------------------------------------- SVG pieces
def svg_open(h, aria):
    return [f'<svg viewBox="0 0 1080 {h}" role="img" aria-label="{aria}">']


def score_axes(o, x0, x1, top, base, ymax, ticks, labels=True, title=True):
    k = (base - top) / ymax
    for tv in ticks:
        y = base - float(tv) * k
        o.append(f'<line x1="{num(x0)}" y1="{num(y)}" x2="{num(x1)}" y2="{num(y)}" stroke="{GRID}" stroke-width="1.5"/>')
        if labels:
            o.append(f'<text x="{num(x0 - 12)}" y="{num(y + 7)}" font-size="21" fill="{GRAY}" text-anchor="end">{pct(tv)}</text>')
    o.append(f'<line x1="{num(x0)}" y1="{num(base)}" x2="{num(x1)}" y2="{num(base)}" stroke="#8a8f98" stroke-width="2"/>')
    return k


def score_bars(o, x0, x1, top, base, ymax, values_labels=True, bar_w=70, gap=4, xlabel_y=None, fade_below=None):
    k = (base - top) / ymax
    bw = (x1 - x0) / 5
    for s in range(5):
        cx = x0 + bw * (s + 0.5)
        for grp, val in (("OUT", OUT[s]), ("IN", IN[s])):
            h = float(val) * k
            x = cx - gap - bar_w if grp == "OUT" else cx + gap
            faded = fade_below is not None and s < fade_below
            if grp == "OUT":
                fill, stroke = ORANGE_FILL, ORANGE
            else:
                fill, stroke = BLUE, BLUE
            op = ' opacity="0.35"' if faded else ""
            o.append(f'<rect x="{num(x)}" y="{num(base - h)}" width="{num(bar_w)}" height="{num(h)}" '
                     f'fill="{fill}" stroke="{stroke}" stroke-width="2"{op}/>')
            if values_labels:
                o.append(f'<text x="{num(x + bar_w / 2)}" y="{num(base - h - 8)}" font-size="21" '
                         f'fill="{BLUE if grp == "IN" else ORANGE}" text-anchor="middle">{pct(val)}</text>')
        if xlabel_y is not None:
            o.append(f'<text x="{num(cx)}" y="{num(xlabel_y)}" font-size="23" fill="{INK}" text-anchor="middle">{s}</text>')
    return bw


def legend(o, x, y):
    o.append(f'<rect x="{x}" y="{y - 18}" width="26" height="22" fill="{BLUE}"/>')
    o.append(f'<text x="{x + 36}" y="{y}" font-size="25" font-weight="700" fill="{BLUE}">IN: trained on the record</text>')
    o.append(f'<rect x="{x}" y="{y + 18}" width="26" height="22" fill="{ORANGE_FILL}" stroke="{ORANGE}" stroke-width="2"/>')
    o.append(f'<text x="{x + 36}" y="{y + 36}" font-size="25" font-weight="700" fill="{ORANGE}">OUT: not trained on it</text>')


def score_chart(gid):
    """G01 bars, G02 overlap bands, G03 threshold t = 4."""
    oy = 0 if gid == "G01" else 34
    x0, x1, top, base = 120, 1050, 40 + oy, 250 + oy
    h = 336 + oy
    aria = {
        "G01": "Illustrative, not measured. Bar chart of a fictional membership score from 0 to 4 for two groups. "
               "OUT, not trained on the record: 40, 30, 20, 9 and 1 percent. IN, trained on the record: 2, 3, 5, 10 and 80 percent.",
        "G02": "Same illustrative bars as before. Every score from 0 to 4 occurs in both groups, so a single score "
               "never settles membership. At score 3: IN 10 percent, OUT 9 percent. At score 4: IN 80 percent, OUT 1 percent.",
        "G03": "Same illustrative bars with a threshold at score 4. Scores of 4 are flagged; scores 0 to 3 are not flagged.",
    }[gid]
    o = svg_open(h, aria)
    bw = (x1 - x0) / 5
    if gid == "G02":
        for s in range(5):
            cx = x0 + bw * (s + 0.5)
            o.append(f'<rect x="{num(cx - 86)}" y="{num(top - 10)}" width="172" height="{num(base - top + 10)}" rx="8" fill="#fff3d6"/>')
        o.append(f'<text x="{num((x0 + x1) / 2)}" y="24" font-size="21" font-weight="700" fill="{ORANGE}" '
                 f'text-anchor="middle" letter-spacing="1.5">BOTH GROUPS OCCUR AT EVERY SCORE</text>')
    if gid == "G03":
        xt = x0 + bw * 4
        o.append(f'<rect x="{num(xt)}" y="{num(top - 10)}" width="{num(x1 - xt)}" height="{num(base - top + 10)}" fill="#fdecec"/>')
        o.append(f'<text x="{num((xt + x1) / 2)}" y="24" font-size="21" font-weight="700" fill="{RED}" '
                 f'text-anchor="middle" letter-spacing="1.5">FLAGGED: SCORE 4</text>')
        o.append(f'<text x="{num((x0 + xt) / 2)}" y="24" font-size="21" font-weight="700" fill="{GRAY}" '
                 f'text-anchor="middle" letter-spacing="1.5">NOT FLAGGED: SCORES 0–3</text>')
    score_axes(o, x0, x1, top, base, F(8, 10), [F(0), F(2, 10), F(4, 10), F(6, 10), F(8, 10)])
    score_bars(o, x0, x1, top, base, F(8, 10), xlabel_y=base + 32)
    if gid == "G03":
        xt = x0 + bw * 4
        o.append(f'<line x1="{num(xt)}" y1="{num(top - 10)}" x2="{num(xt)}" y2="{num(base + 8)}" stroke="{RED}" stroke-width="3" stroke-dasharray="9 6"/>')
        o.append(f'<text x="{num(xt - 12)}" y="{num(top + 22)}" font-size="25" font-weight="700" fill="{RED}" text-anchor="end">threshold</text>')
    legend(o, 340, top + 16)
    o.append(f'<text x="22" y="{num((top + base) / 2)}" font-size="25" fill="{GRAY}" text-anchor="middle" '
             f'transform="rotate(-90 22 {num((top + base) / 2)})">Share of group</text>')
    o.append(f'<text x="{num((x0 + x1) / 2)}" y="{num(base + 72)}" font-size="25" fill="{GRAY}" text-anchor="middle">'
             f'Membership score (higher = more member-like)</text>')
    o.append("</svg>")
    return "\n".join(o)


def tradeoff():
    """G04: the same bars at t = 3 and t = 4, with both operating-rate pairs."""
    pts = roc_points()
    o = svg_open(372, "Illustrative, not measured. The same score bars shown twice. Left, threshold 3: "
                      "10 percent of OUT flagged, 90 percent of IN caught. Right, stricter threshold 4: "
                      "1 percent of OUT flagged, 80 percent of IN caught.")
    for pi, t in enumerate((3, 4)):
        ox = 40 + pi * 560
        x0, x1, top, base = ox + 30, ox + 470, 60, 236
        bw = (x1 - x0) / 5
        xt = x0 + bw * t
        o.append(f'<text x="{num((x0 + x1) / 2)}" y="26" font-size="21" font-weight="700" fill="{BLUE}" '
                 f'text-anchor="middle" letter-spacing="1.5">{"THRESHOLD 3" if t == 3 else "STRICTER: THRESHOLD 4"}</text>')
        o.append(f'<rect x="{num(xt)}" y="{num(top - 14)}" width="{num(x1 - xt)}" height="{num(base - top + 14)}" fill="#fdecec"/>')
        score_axes(o, x0, x1, top, base, F(8, 10), [F(0), F(4, 10), F(8, 10)], labels=False)
        score_bars(o, x0, x1, top, base, F(8, 10), values_labels=False, bar_w=34, gap=3, xlabel_y=base + 30)
        o.append(f'<line x1="{num(xt)}" y1="{num(top - 14)}" x2="{num(xt)}" y2="{num(base + 6)}" stroke="{RED}" stroke-width="3" stroke-dasharray="9 6"/>')
        fpr, tpr = pts[t]
        o.append(f'<text x="{num((x0 + x1) / 2)}" y="314" font-size="25" fill="{ORANGE}" text-anchor="middle">'
                 f'OUT flagged (FPR): <tspan font-weight="700">{pct(fpr)}</tspan></text>')
        o.append(f'<text x="{num((x0 + x1) / 2)}" y="352" font-size="25" fill="{BLUE}" text-anchor="middle">'
                 f'IN caught (TPR): <tspan font-weight="700">{pct(tpr)}</tspan></text>')
    o.append('<line x1="524" y1="150" x2="576" y2="150" stroke="#8a8f98" stroke-width="3"/>')
    o.append('<polygon points="574,142 590,150 574,158" fill="#8a8f98"/>')
    o.append("</svg>")
    return "\n".join(o)


def roc(gid):
    """G05 full ROC, G06 area, G07 zoom to FPR 0-10%."""
    pts = roc_points()
    xmax = F(1) if gid != "G07" else F(1, 10)
    px0, py0, size = 190, 352, 312           # plot origin (bottom-left) and side length
    def X(f):
        return px0 + float(f / xmax) * size
    def Y(t):
        return py0 - float(t) * size
    aria = {
        "G05": "Illustrative ROC plot from the toy score. x axis: false-positive rate from 0 to 100 percent. "
               "y axis: true-positive rate from 0 to 100 percent. Six dots, each labelled with its threshold: 5 at (0,0), 4 at (1%, 80%), "
               "3 at (10%, 90%), 2 at (30%, 95%), 1 at (60%, 98%), 0 at (100%, 100%). A dashed diagonal marks chance.",
        "G06": "The same illustrative ROC with the area under the joined dots shaded. The shaded area is the AUC, a summary of ranking across all thresholds.",
        "G07": "Zoom of the same illustrative ROC to false-positive rates from 0 to 10 percent; the y axis still runs 0 to 100 percent. "
               "Visible dots: threshold 5 at (0,0), threshold 4 at (1%, 80%) and threshold 3 at (10%, 90%).",
    }[gid]
    o = svg_open(426, aria)
    xt = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)] if gid != "G07" else [F(i, 50) for i in range(6)]
    yt = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]
    for v in xt:
        o.append(f'<line x1="{num(X(v))}" y1="{num(py0)}" x2="{num(X(v))}" y2="{num(py0 - size)}" stroke="{GRID}" stroke-width="1.5"/>')
        o.append(f'<text x="{num(X(v))}" y="{num(py0 + 28)}" font-size="21" fill="{GRAY}" text-anchor="middle">{pct(v)}</text>')
    for v in yt:
        o.append(f'<line x1="{num(px0)}" y1="{num(Y(v))}" x2="{num(px0 + size)}" y2="{num(Y(v))}" stroke="{GRID}" stroke-width="1.5"/>')
        o.append(f'<text x="{num(px0 - 10)}" y="{num(Y(v) + 7)}" font-size="21" fill="{GRAY}" text-anchor="end">{pct(v)}</text>')
    seq = [pts[t] for t in range(5, -1, -1)]
    vis = [(t, p) for t, p in zip(range(5, -1, -1), seq) if p[0] <= xmax]
    line = " ".join(f"{num(X(f))},{num(Y(r))}" for _, (f, r) in vis)
    if gid == "G06":
        o.append(f'<polygon points="{line} {num(X(1))},{num(py0)}" fill="#dce6f2"/>')
        o.append(f'<text x="{num(px0 + size * 0.55)}" y="{num(py0 - 110)}" font-size="25" font-weight="700" fill="{BLUE}" text-anchor="middle">Area under</text>')
        o.append(f'<text x="{num(px0 + size * 0.55)}" y="{num(py0 - 80)}" font-size="25" font-weight="700" fill="{BLUE}" text-anchor="middle">the curve</text>')
    if gid != "G07":
        o.append(f'<line x1="{num(px0)}" y1="{num(py0)}" x2="{num(px0 + size)}" y2="{num(py0 - size)}" stroke="#8a8f98" stroke-width="2.5" stroke-dasharray="8 7"/>')
        o.append(f'<text x="{num(px0 + size * 0.78)}" y="{num(py0 - size * 0.62)}" font-size="21" fill="{GRAY}" '
                 f'transform="rotate(-45 {num(px0 + size * 0.78)} {num(py0 - size * 0.62)})" text-anchor="middle">chance</text>')
    o.append(f'<rect x="{num(px0)}" y="{num(py0 - size)}" width="{size}" height="{size}" fill="none" stroke="#8a8f98" stroke-width="2"/>')
    o.append(f'<polyline points="{line}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for t, (f, r) in vis:
        o.append(f'<circle cx="{num(X(f))}" cy="{num(Y(r))}" r="8" fill="{BLUE}" stroke="#ffffff" stroke-width="2"/>')
    # threshold labels on the dots
    offs = {5: (16, -10, "start"), 4: (-14, 6, "end"), 3: (12, 30, "start"), 2: (0, -16, "middle"),
            1: (0, -16, "middle"), 0: (-14, 30, "end")}
    if gid == "G07":
        offs = {5: (16, -10, "start"), 4: (16, 28, "start"), 3: (-14, 30, "end")}
    for t, (f, r) in vis:
        dx, dy, anc = offs[t]
        o.append(f'<text x="{num(X(f) + dx)}" y="{num(Y(r) + dy)}" font-size="25" font-weight="700" fill="{BLUE}" text-anchor="{anc}">{t}</text>')
    o.append(f'<text x="{num(px0 + size / 2)}" y="{num(py0 + 62)}" font-size="25" fill="{GRAY}" text-anchor="middle">False-positive rate (OUT flagged)</text>')
    o.append(f'<text x="52" y="{num(py0 - size / 2)}" font-size="25" fill="{GRAY}" text-anchor="middle" '
             f'transform="rotate(-90 52 {num(py0 - size / 2)})">True-positive rate (IN caught)</text>')
    # key on the right
    kx = 600
    key = {
        "G05": [("DOT LABEL = THRESHOLD", BLUE, True), ("Threshold 4: FPR 1%, TPR 80%", INK, False),
                ("Threshold 3: FPR 10%, TPR 90%", INK, False), ("Up and left = stronger", INK, False),
                ("Dashed diagonal = chance", GRAY, False), ("Lines join dots as a guide", GRAY, False)],
        "G06": [("SHADED AREA = AUC", BLUE, True), ("Ranks members above", INK, False),
                ("nonmembers, on average", INK, False), ("over all thresholds", INK, False),
                ("Not one chosen operating point", GRAY, False)],
        "G07": [("ZOOM: FPR 0% TO 10%", BLUE, True), ("Same dots, same axes", INK, False),
                ("At 1% FPR: 80% TPR", INK, False), ("Rare false alarms need", GRAY, False),
                ("many held-out nonmembers", GRAY, False)],
    }[gid]
    for i, (txt, col, hdr) in enumerate(key):
        y = 70 + i * 46 + (8 if i > 0 else 0)
        if hdr:
            o.append(f'<text x="{kx}" y="{y}" font-size="21" font-weight="700" fill="{col}" letter-spacing="1.5">{txt}</text>')
        else:
            o.append(f'<text x="{kx}" y="{y}" font-size="25" fill="{col}">{txt}</text>')
    if gid == "G07":
        f, r = pts[4]
        o.append(f'<line x1="{num(X(f))}" y1="{num(Y(r))}" x2="{num(X(f))}" y2="{num(py0)}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5"/>')
    o.append("</svg>")
    return "\n".join(o)


def bar_row(o, x, y, w, h, parts):
    """parts: list of (fraction, fill, stroke). Draw proportional segments; return segment x ranges."""
    cur = x
    spans = []
    total = sum(p for p, _, _ in parts)
    for frac, fill, stroke in parts:
        ww = w * float(frac / total)
        o.append(f'<rect x="{num(cur)}" y="{num(y)}" width="{num(ww)}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        spans.append((cur, cur + ww))
        cur += ww
    return spans


def base_rate(gid):
    nonm = POOL - MEMBERS
    tp, fp = int(TPR * MEMBERS), int(FPR * nonm)
    x, w = 40, 1000
    if gid == "G08":
        o = svg_open(250, "Fictional pool of 10,000 candidates drawn as one proportional bar: a thin sliver of 100 members (1 percent) and 9,900 nonmembers (99 percent).")
        o.append(f'<text x="540" y="28" font-size="21" font-weight="700" fill="{BLUE}" text-anchor="middle" letter-spacing="1.5">FICTIONAL CANDIDATE POOL: {POOL:,} RECORDS</text>')
        sp = bar_row(o, x, 60, w, 80, [(F(MEMBERS), BLUE, BLUE), (F(nonm), "#e9edf2", "#c4ccd6")])
        o.append(f'<line x1="{num(sp[0][1] - 5)}" y1="148" x2="{num(sp[0][1] - 5)}" y2="178" stroke="{BLUE}" stroke-width="2.5"/>')
        o.append(f'<text x="{x}" y="210" font-size="27" font-weight="700" fill="{BLUE}">{MEMBERS} members (1%)</text>')
        o.append(f'<text x="{num((sp[1][0] + sp[1][1]) / 2)}" y="110" font-size="27" font-weight="700" fill="{GRAY}" text-anchor="middle">{nonm:,} nonmembers (99%)</text>')
        o.append(f'<text x="1040" y="210" font-size="23" fill="{GRAY}" text-anchor="end">Bar width is proportional to count</text>')
    elif gid == "G09":
        o = svg_open(270, "Of the 100 members, 80 are flagged (80 percent) and 20 are missed. The 9,900 nonmembers are set aside for the next step.")
        o.append(f'<text x="{x}" y="28" font-size="21" font-weight="700" fill="{BLUE}" letter-spacing="1.5">THE {MEMBERS} MEMBERS, AT 80% CATCH RATE</text>')
        sp = bar_row(o, x, 46, w, 80, [(F(tp), BLUE, BLUE), (F(MEMBERS - tp), "#dce6f2", "#9fb3cc")])
        o.append(f'<text x="{num((sp[0][0] + sp[0][1]) / 2)}" y="96" font-size="27" font-weight="700" fill="#ffffff" text-anchor="middle">{tp} flagged: true flags</text>')
        o.append(f'<text x="{num((sp[1][0] + sp[1][1]) / 2)}" y="96" font-size="25" fill="{BLUE}" text-anchor="middle">{MEMBERS - tp} missed</text>')
        o.append(f'<rect x="{x}" y="166" width="{w}" height="64" rx="10" fill="{PALE}" stroke="#d8dee6" stroke-width="2" stroke-dasharray="8 6"/>')
        o.append(f'<text x="540" y="207" font-size="25" fill="#8a8f98" text-anchor="middle">{nonm:,} nonmembers: next step</text>')
    elif gid == "G10":
        o = svg_open(270, "Context: 80 of the 100 members were flagged. Of the 9,900 nonmembers, 1 percent, which is 99, are flagged as false flags; 9,801 are not flagged.")
        o.append(f'<rect x="{x}" y="10" width="{w}" height="56" rx="10" fill="{PALE}" stroke="#d8dee6" stroke-width="2"/>')
        o.append(f'<text x="540" y="47" font-size="25" fill="#8a8f98" text-anchor="middle">Members: {tp} of {MEMBERS} flagged</text>')
        o.append(f'<text x="{x}" y="110" font-size="21" font-weight="700" fill="{ORANGE}" letter-spacing="1.5">THE {nonm:,} NONMEMBERS, AT 1% FALSE-POSITIVE RATE</text>')
        sp = bar_row(o, x, 128, w, 70, [(F(fp), ORANGE, ORANGE), (F(nonm - fp), "#e9edf2", "#c4ccd6")])
        o.append(f'<line x1="{num(sp[0][0] + 5)}" y1="204" x2="{num(sp[0][0] + 5)}" y2="226" stroke="{ORANGE}" stroke-width="2.5"/>')
        o.append(f'<text x="{x}" y="258" font-size="27" font-weight="700" fill="{ORANGE}">{fp} flagged: false flags</text>')
        o.append(f'<text x="{num((sp[1][0] + sp[1][1]) / 2)}" y="173" font-size="27" fill="{GRAY}" text-anchor="middle">{nonm - fp:,} not flagged</text>')
    elif gid == "G11":
        o = svg_open(250, "All 179 flags drawn as one proportional bar: 80 members (true flags) and 99 nonmembers (false flags). 80 of 179 is about 45 percent.")
        o.append(f'<text x="{x}" y="28" font-size="21" font-weight="700" fill="{INK}" letter-spacing="1.5">ALL {tp + fp} FLAGS</text>')
        sp = bar_row(o, x, 46, w, 84, [(F(tp), BLUE, BLUE), (F(fp), ORANGE_FILL, ORANGE)])
        o.append(f'<text x="{num((sp[0][0] + sp[0][1]) / 2)}" y="99" font-size="27" font-weight="700" fill="#ffffff" text-anchor="middle">{tp} members</text>')
        o.append(f'<text x="{num((sp[1][0] + sp[1][1]) / 2)}" y="99" font-size="27" font-weight="700" fill="{ORANGE}" text-anchor="middle">{fp} nonmembers</text>')
        prec = round(tp / (tp + fp) * 100)
        o.append(f'<text x="540" y="200" font-size="34" font-weight="700" fill="{BLUE}" text-anchor="middle">{tp} / {tp + fp} ≈ {prec}% of flags are members</text>')
    elif gid == "G12":
        o = svg_open(300, "Same stipulated rates, two fictional pools of 10,000. With 1 percent members: 80 true and 99 false flags, about 45 percent of flags are members. "
                          "With 50 percent members: 4,000 true and 50 false flags, about 99 percent of flags are members.")
        rows = []
        for pi in (F(1, 100), F(1, 2)):
            m = int(pi * POOL)
            rows.append((pi, int(TPR * m), int(FPR * (POOL - m))))
        o.append(f'<text x="300" y="28" font-size="21" font-weight="700" fill="{INK}" letter-spacing="1.5">FLAGS ONLY (BAR = ALL FLAGS IN THAT POOL)</text>')
        for i, (pi, a, b) in enumerate(rows):
            y = 52 + i * 124
            o.append(f'<text x="0" y="{y + 34}" font-size="25" font-weight="700" fill="{INK}">{pct(pi)} members</text>')
            o.append(f'<text x="0" y="{y + 68}" font-size="21" fill="{GRAY}">{a + b:,} flags</text>')
            sp = bar_row(o, 220, y, 680, 80, [(F(a), BLUE, BLUE), (F(b), ORANGE_FILL, ORANGE)])
            o.append(f'<text x="{num((sp[0][0] + sp[0][1]) / 2)}" y="{y + 50}" font-size="25" font-weight="700" fill="#ffffff" text-anchor="middle">{a:,} true</text>')
            if b * 4 > a:
                o.append(f'<text x="{num((sp[1][0] + sp[1][1]) / 2)}" y="{y + 50}" font-size="25" font-weight="700" fill="{ORANGE}" text-anchor="middle">{b} false</text>')
            else:
                o.append(f'<text x="{num(sp[1][0] - 12)}" y="{y + 50}" font-size="25" font-weight="700" fill="#ffffff" text-anchor="end">{b} false →</text>')
            p = a / (a + b) * 100
            o.append(f'<text x="1076" y="{y + 52}" font-size="34" font-weight="700" fill="{BLUE}" text-anchor="end">≈ {round(p)}%</text>')
        o.append(f'<text x="1076" y="292" font-size="21" fill="{GRAY}" text-anchor="end">share of flags that are members</text>')
    o.append("</svg>")
    return "\n".join(o)


def zero_observed():
    p0 = 0.99 ** 100
    o = svg_open(250, f"Toy example. Observed: 0 false flags among 100 tested nonmembers. If the true false-positive rate were 1 percent, "
                      f"seeing 0 false flags in 100 independent tests would still happen about {round(p0 * 100)} percent of the time.")
    o.append(f'<text x="250" y="28" font-size="21" font-weight="700" fill="{BLUE}" text-anchor="middle" letter-spacing="1.5">OBSERVED (TOY TEST)</text>')
    o.append(f'<rect x="20" y="46" width="460" height="180" rx="14" fill="{PALE}" stroke="#d8dee6" stroke-width="2"/>')
    o.append(f'<text x="250" y="112" font-size="27" fill="{INK}" text-anchor="middle">100 nonmembers tested</text>')
    o.append(f'<text x="250" y="178" font-size="44" font-weight="700" fill="{BLUE}" text-anchor="middle">0 flagged</text>')
    o.append('<line x1="492" y1="136" x2="578" y2="136" stroke="#8a8f98" stroke-width="3"/>')
    o.append('<polygon points="576,128 592,136 576,144" fill="#8a8f98"/>')
    o.append(f'<text x="830" y="28" font-size="21" font-weight="700" fill="{RED}" text-anchor="middle" letter-spacing="1.5">BUT IF THE TRUE RATE WERE 1%</text>')
    o.append(f'<rect x="600" y="46" width="460" height="180" rx="14" fill="#ffffff" stroke="{RED}" stroke-width="3"/>')
    o.append(f'<text x="830" y="112" font-size="27" fill="{INK}" text-anchor="middle">Chance of 0 flags in 100</text>')
    o.append(f'<text x="830" y="178" font-size="44" font-weight="700" fill="{RED}" text-anchor="middle">≈ {round(p0 * 100)}%</text>')
    o.append("</svg>")
    return "\n".join(o)


def tech_curves():
    """F07: regenerate the tech S12 Gaussian curves (E20) and compare them with the delivered markup.

    Map: X = 156 + 96 z, Y = 140 - 105 exp(-(z - mu)^2 / (2 sigma^2)), z = -1..9 step 0.05 (201 points),
    sigma = 1.5; OUT (mu 2) stroked #b35f00, IN (mu 6) stroked #003876; boundary z = 4, observation z = 5.
    """
    tech = open(TECH, encoding="utf-8").read()
    m = re.search(r'<div class="slide" data-slide-id="S12">(.*?)\n</div>', tech, re.S)
    check(m is not None, "tech S12 frame present")
    if not m:
        return
    frame = m.group(1)
    X = lambda z: 156 + 96 * z
    Y = lambda z, mu: 140 - 105 * math.exp(-(z - mu) ** 2 / (2 * 1.5 ** 2))
    zs = [-1 + i * 0.05 for i in range(201)]
    for mu, col, name in ((2, "#b35f00", "OUT"), (6, "#003876", "IN")):
        pm = re.search(r'<path d="([^"]+)" fill="none" stroke="' + col + '"', frame)
        check(pm is not None, f"tech S12 {name} path present")
        if not pm:
            continue
        got = [tuple(map(float, p.split())) for p in re.split(r"\s*[ML]\s*", pm.group(1)) if p.strip()]
        want = [(X(z), Y(z, mu)) for z in zs]
        check(len(got) == 201, f"tech S12 {name} path has {len(got)} points, want 201")
        check(all(abs(a - c) <= 0.051 and abs(b - d) <= 0.051 for (a, b), (c, d) in zip(got, want)),
              f"tech S12 {name} path deviates from the E20 Gaussian map")
    xb, xo = X(4), X(5)
    yin, yout = Y(5, 6), Y(5, 2)
    check(f'<line x1="{xb:.1f}" y1="24" x2="{xb:.1f}" y2="140"' in frame, "tech S12 boundary line at z = 4")
    check(f'<line x1="{xo:.1f}" y1="{yin:.1f}" x2="{xo:.1f}" y2="140"' in frame, "tech S12 observation line at z = 5")
    check(f'<circle cx="{xo:.1f}" cy="{yin:.1f}" r="7" fill="#003876"/>' in frame, "tech S12 IN marker")
    check(f'<circle cx="{xo:.1f}" cy="{yout:.1f}" r="7" fill="#b35f00"/>' in frame, "tech S12 OUT marker")
    check(f"{math.exp(-(5 - 6) ** 2 / 4.5) / math.exp(-(5 - 2) ** 2 / 4.5):.1f}" == "5.9"
          and ">IN curve</text>" in frame and ">5.9 times higher</text>" in frame, "tech S12 height ratio label 5.9")


def auc_bars(gid):
    if gid == "G14":
        rows = [(f"{a}", b.replace(", ", ",|"), v) for a, b, v in MAREK]
        h, x0, x1 = 374, 150, 900
        aria = ("Bar chart of reported AUC on a 0 to 1 axis with a dashed line at 0.5 for random ranking. "
                "RMIA (shadow) attack, prefix tuning, Pythia 1B, reported epsilon 8. Bookcorpus2 Train (overlap): 0.90. "
                "Bookcorpus2 Val (same source, held out): 0.89. SAMSum (different source): 0.62.")
        bar_w = 150
    else:
        rows = [(m, "", v) for m, v in HAYES]
        h, x0, x1 = 344, 130, 900
        aria = ("Bar chart of reported AUC on a 0 to 1 axis with a dashed line at 0.5 for random ranking. "
                "GPT-2-family models: 10M 0.592, 85M 0.699, 302M 0.689, 489M 0.547, 604M 0.654, 1018M 0.553.")
        bar_w = 82
    base, top = 270, 30
    k = (base - top) / 1.0
    o = svg_open(h, aria)
    for tv in ("0", "0.25", "0.5", "0.75", "1"):
        y = base - float(tv) * k
        o.append(f'<line x1="{x0}" y1="{num(y)}" x2="{x1}" y2="{num(y)}" stroke="{GRID}" stroke-width="1.5"/>')
        o.append(f'<text x="{x0 - 12}" y="{num(y + 7)}" font-size="21" fill="{GRAY}" text-anchor="end">{tv}</text>')
    o.append(f'<text x="40" y="{num((top + base) / 2)}" font-size="25" fill="{GRAY}" text-anchor="middle" '
             f'transform="rotate(-90 40 {num((top + base) / 2)})">Reported AUC</text>')
    slot = (x1 - x0) / len(rows)
    for i, (lab, sub, v) in enumerate(rows):
        cx = x0 + slot * (i + 0.5)
        hh = float(v) * k
        o.append(f'<rect x="{num(cx - bar_w / 2)}" y="{num(base - hh)}" width="{bar_w}" height="{num(hh)}" fill="{BLUE}"/>')
        o.append(f'<text x="{num(cx)}" y="{num(base - hh - 10)}" font-size="25" font-weight="700" fill="{BLUE}" text-anchor="middle">{v}</text>')
        o.append(f'<text x="{num(cx)}" y="{base + 32}" font-size="25" fill="{INK}" text-anchor="middle">{lab}</text>')
        for j, part in enumerate(sub.split("|") if sub else []):
            o.append(f'<text x="{num(cx)}" y="{base + 64 + 30 * j}" font-size="25" fill="{GRAY}" text-anchor="middle">{part}</text>')
    o.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="#8a8f98" stroke-width="2"/>')
    y5 = base - 0.5 * k
    o.append(f'<line x1="{x0}" y1="{num(y5)}" x2="{x1 + 10}" y2="{num(y5)}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 7"/>')
    o.append(f'<text x="{x1 + 20}" y="{num(y5 - 6)}" font-size="25" font-weight="700" fill="{RED}">0.5 =</text>')
    o.append(f'<text x="{x1 + 20}" y="{num(y5 + 24)}" font-size="25" font-weight="700" fill="{RED}">random</text>')
    o.append(f'<text x="{x1 + 20}" y="{num(y5 + 52)}" font-size="25" font-weight="700" fill="{RED}">ranking</text>')
    if gid == "G15":
        o.append(f'<text x="{num((x0 + x1) / 2)}" y="{base + 64}" font-size="25" fill="{GRAY}" text-anchor="middle">Model size (parameters)</text>')
    o.append("</svg>")
    return "\n".join(o)


GEN = {"G01": lambda: score_chart("G01"), "G02": lambda: score_chart("G02"), "G03": lambda: score_chart("G03"),
       "G04": tradeoff, "G05": lambda: roc("G05"), "G06": lambda: roc("G06"), "G07": lambda: roc("G07"),
       "G08": lambda: base_rate("G08"), "G09": lambda: base_rate("G09"), "G10": lambda: base_rate("G10"),
       "G11": lambda: base_rate("G11"), "G12": lambda: base_rate("G12"), "G13": zero_observed,
       "G14": lambda: auc_bars("G14"), "G15": lambda: auc_bars("G15")}
G_SLIDE = {"G01": "S25a", "G02": "S25b", "G03": "S11", "G04": "S42a", "G05": "S42b", "G06": "S43",
           "G07": "S45", "G08": "S46a", "G09": "S46b", "G10": "S46c", "G11": "S46d", "G12": "S46e",
           "G13": "S71", "G14": "S72c", "G15": "S59a"}
BLOCK = re.compile(r"(<!-- (G\d\d):begin -->\n)(.*?)(\n\s*<!-- \2:end -->)", re.S)


def geometry():
    """Sanity of declared display geometry: bar heights proportional to the inputs."""
    for gid in ("G01", "G02", "G03"):
        svg = GEN[gid]()
        hs = [float(m) for m in re.findall(r'<rect x="[\d.]+" y="[\d.]+" width="70" height="([\d.]+)"', svg)]
        want = [float(v) * 262.5 for s in range(5) for v in (OUT[s], IN[s])]
        check(len(hs) == 10 and all(abs(a - b) < 0.06 for a, b in zip(hs, want)), f"{gid} bar heights")
    for gid, vals in (("G14", [v for *_, v in MAREK]), ("G15", [v for _, v in HAYES])):
        svg = GEN[gid]()
        hs = [float(m) for m in re.findall(r'<rect x="[\d.]+" y="[\d.]+" width="\d+" height="([\d.]+)" fill="#003876"/>', svg)]
        check(len(hs) == len(vals) and all(abs(a - float(v) * 240) < 0.06 for a, v in zip(hs, vals)), f"{gid} bar heights")
        for v in vals:
            check(f">{v}</text>" in svg, f"{gid} label {v}")


# ---------------------------------------------------------------- deck structure
MAIN_SEQ = [  # (id, title, minutes, block)
    ("S01", "Membership Inference Attacks", 0.5, 1), ("S05", "Was This Record Used?", 1.5, 1),
    ("S07a", "Participation Can Be Sensitive", 1.5, 1), ("S07b", "A Flag Is Not a Diagnosis", 1.5, 1),
    ("S08", "Record, Person, Dataset Differ", 1, 1), ("S10a", "What Is Already Known?", 1.5, 1),
    ("S10b", "What Can the Tester See?", 1.5, 1), ("S13", "Genomic Averages Raised Privacy Alarms", 1.5, 1),
    ("S14", "Released Averages, Known Genome", 1.5, 1), ("S17", "Weak Clues Can Accumulate", 1.5, 1),
    ("S20", "Restrictions Were Later Reassessed", 1.5, 1),
    ("S21", "Models Leave Different Signals", 1, 2), ("S23", "Fit Can Leave Statistical Traces", 1.5, 2),
    ("S24", "Low Loss Means Good Prediction", 1.5, 2), ("S25a", "Member Scores Can Shift", 1.5, 2),
    ("S25b", "The Distributions Still Overlap", 1.5, 2), ("S11", "A Threshold Creates a Flag", 1.5, 2),
    ("S31", "Difficulty Can Mimic Membership", 1.5, 2), ("S32", "References Supply a Comparison", 1.5, 2),
    ("S33", "Reference Membership Is Known", 1.5, 2), ("S36", "Compare Like With Like", 1, 2),
    ("S37", "LiRA Compares Two Explanations", 1.5, 2), ("S26", "Low Overfitting Is Not Certification", 1.5, 2),
    ("S41a", "How Many Members Were Caught?", 1.5, 3), ("S41b", "How Many Nonmembers Were Flagged?", 1, 3),
    ("S42a", "Moving the Threshold Trades Errors", 1.5, 3), ("S42b", "ROC Shows Operating Choices", 1.5, 3),
    ("S43", "AUC Averages Across Thresholds", 1.5, 3), ("S45", "Inspect the Low-False-Alarm Corner", 1.5, 3),
    ("S46a", "100 Members Among 10,000", 1.5, 3), ("S46b", "80 Members Are Flagged", 1, 3),
    ("S46c", "99 Nonmembers Are Flagged", 1, 3), ("S46d", "Only 45% of Flags Are Members", 2, 3),
    ("S46e", "Base Rates Change a Flag’s Meaning", 2, 3), ("S71", "No Observed Errors Is Not Zero Risk", 2, 3),
    ("S56", "Define the Training Question", 1, 4), ("S58a", "Old Versus New Text Can Confound", 1.5, 4),
    ("S58b", "A Model-Blind Baseline Can Win", 1.5, 4), ("S58c", "Matched Splits Test Model Leakage", 1.5, 4),
    ("S47", "Strong References, Controlled Models", 1.5, 4), ("S59a", "Above Chance, Not Certainty", 1.5, 4),
    ("S59b", "Individual Decisions Can Change", 1.5, 4), ("S61a", "A Score Is Not a Receipt", 1.5, 4),
    ("S61b", "Controlled Audits Ask a Different Question", 1.5, 4), ("S72a", "Private Adaptation Has a Boundary", 1.5, 4),
    ("S72b", "Compare Data Relationships First", 1.5, 4), ("S72c", "Same Reported ε, Different Measured Risk", 1.5, 4),
    ("S72d", "Measured Settings, Not Every LLM", 1, 4),
    ("S40", "Hiding Probabilities Is Not a Guarantee", 1, 5), ("S64", "Reduce Exposure, Then Test", 1.5, 5),
    ("S49a", "DP Limits Additional Evidence", 1.5, 5), ("S49b", "Check the Protected Unit", 1, 5),
    ("S50", "A Bound Is Not a Forecast", 1, 5), ("S51", "Tests Can Reveal a Failure", 2, 5),
    ("S52", "Weak Attacks Cannot Certify Safety", 1.5, 5), ("S73", "Request Evidence Before Deployment", 1.5, 5),
    ("S70", "Inference Is Evidence, Not Certainty", 0.5, 5),
]
BLOCK_MIN = {1: 15, 2: 17, 3: 18, 4: 18.5, 5: 11.5}
TECH_SEQ = ["S01", "S02", "S06", "S07", "S08", "S09", "S11", "S12", "S14", "S15", "S16", "S21", "S18", "S19", "S20"]


def clean(t):
    t = re.sub(r"<br\s*/?>", " ", t)
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&amp;", "&"), ("&rsquo;", "’"), ("&nbsp;", " "), ("&#39;", "'")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def structure():
    main = open(MAIN, encoding="utf-8").read()
    note = open(NOTE, encoding="utf-8").read()
    tech = open(TECH, encoding="utf-8").read()
    chunks = re.split(r'(?=<div class="slide[ "])', main)[1:]
    mids, mtitles = [], {}
    for c in chunks:
        m = re.match(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', c)
        check(m is not None, "every main slide needs a data-slide-id")
        if not m:
            continue
        h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", c, re.S)
        mids.append(m.group(1))
        mtitles[m.group(1)] = clean(h.group(1)) if h else ""
    arts = re.findall(r'<article data-slide-id="([^"]+)">\s*<h2>(.*?)</h2>(.*?)</article>', note, re.S)
    nids = [a[0] for a in arts]
    want = [s[0] for s in MAIN_SEQ]
    check(mids == want, f"main ID order differs from plan: {mids}")
    check(nids == want, f"note ID order differs from plan: {nids}")
    check(len(set(mids)) == len(mids), "duplicate main IDs")
    check(f'id="slideNum">1 / {len(want)}<' in main, "main slide-num total")
    check(main.count('class="slide title-slide active"') == 1 and main.count(" active\"") == 1, "only the first main slide active")
    total = 0.0
    blocks = {b: 0.0 for b in BLOCK_MIN}
    for (sid, title, mins, blk), (nid, ntitle, body) in zip(MAIN_SEQ, arts):
        check(mtitles.get(sid, "").replace("<br>", " ") == title or clean(mtitles.get(sid, "")) == title,
              f"{sid} main title '{mtitles.get(sid)}' != plan '{title}'")
        check(clean(ntitle) == title, f"{sid} note title '{clean(ntitle)}' != plan '{title}'")
        mm = re.search(r"Message:</span>\s*\((\d+(?:\.\d+)?) min\)", body)
        check(mm is not None and float(mm.group(1)) == mins, f"{sid} note minutes")
        if mm:
            total += float(mm.group(1))
            blocks[blk] += float(mm.group(1))
        check("<strong>Explanation.</strong>" in body and "Details and sources" in body, f"{sid} note layers")
    check(abs(total - 80.0) < 1e-9, f"total minutes {total}")
    check(all(abs(blocks[b] - BLOCK_MIN[b]) < 1e-9 for b in blocks), f"block minutes {blocks}")
    for gid, sid in G_SLIDE.items():
        c = next((c for c in chunks if f'data-slide-id="{sid}"' in c[:80]), "")
        check(f"<!-- {gid}:begin -->" in c, f"{gid} block must sit on slide {sid}")
    blocks_found = {m.group(2): m.group(3) for m in BLOCK.finditer(main)}
    for gid, fn in GEN.items():
        got = blocks_found.get(gid)
        check(got is not None and [ln.strip() for ln in got.strip().split("\n")] == [ln.strip() for ln in fn().strip().split("\n")], f"{gid} SVG in deck differs from regenerated markup (run --write)")
    tids = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', tech)
    check(tids == TECH_SEQ, f"tech ID order {tids}")
    check(f'id="slideNum">1 / {len(TECH_SEQ)}<' in tech, "tech slide-num total")
    return len(mids), len(nids), len(tids), total, blocks


def write_blocks():
    main = open(MAIN, encoding="utf-8").read()
    def rep(m):
        indent = re.match(r"\n(\s*)", m.group(4)).group(1)
        body = "\n".join(indent + ln for ln in GEN[m.group(2)]().split("\n"))
        return m.group(1) + body + m.group(4)
    new = BLOCK.sub(rep, main)
    open(MAIN, "w", encoding="utf-8").write(new)
    print(f"rewrote {len(BLOCK.findall(main))} blocks in {MAIN}")


def main():
    if "--emit" in sys.argv:
        print(GEN[sys.argv[sys.argv.index("--emit") + 1]]())
        return 0
    if "--write" in sys.argv:
        write_blocks()
    arithmetic()
    geometry()
    tech_curves()
    res = structure()
    if failures:
        print("FAIL")
        for f in failures:
            print("  -", f)
        return 1
    nm, nn, nt, total, blocks = res
    print(f"OK: arithmetic (E07, E18-E23), geometry G01-G15, tech S12 curves, {nm} main / {nn} note / {nt} tech frames, "
          f"total {total:.1f} min, blocks " + " · ".join(f"{blocks[b]:g}" for b in sorted(blocks)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
