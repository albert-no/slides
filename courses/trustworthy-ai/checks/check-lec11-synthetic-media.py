#!/usr/bin/env python3
"""Lecture 11 (synthetic media): independent structure, data and figure checker.

Stdlib only, no network, no model, no detector or watermarking code.

  python3 check-lec11-synthetic-media.py                 # check the course folder this file lives in
  python3 check-lec11-synthetic-media.py --course DIR    # check another copy (e.g. a scratch mutation)

Checks, each reported PASS/FAIL (exit 1 on any FAIL):
  structure   unique IDs; main order == plan-v1 Stage 3 with the r2 S52b split (49 IDs); note order == main; one active frame
              (the first); .slide-num totals (main 49, tech 8); tech ID order == plan tech contract
  titles      main h1/h2 text == paired note h2 text, for every ID
  time        Message minutes per ID == plan; block sums P1..P5 == 12/14/24/20/10; total 80.0
  fixtures    E08 arithmetic: category sums, rates, flags, precision; threshold toy counts under rule >=,
              including the ties at 0.5 and 0.7 (a strict > rule must give different counts)
  provenance  E05/E10/E11: published RAID section keeps its class, URL, version, Table 15 / PDF p. 27,
              cohort, 5% human-FPR condition, corrected F.2 locator and four exact cells on a 0-100 scale;
              only the E08 section is labelled fictional; the two classes are not pooled
  figures     each generated SVG equals a fresh build from source-data.json and shows its exact values
  links       every local src/href in main, note and tech resolves to an existing file
  usage       each generated figure is referenced by the main deck
  retired     no active retired cryptographic / attack-construction / legal-assertion vocabulary
"""
import argparse
import html
import importlib.util
import json
import os
import re
import sys
sys.dont_write_bytecode = True  # importing generate-figures.py must not leave __pycache__ in the repo
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))

# plan-v1 Stage 3: (ID, title, minutes, package). Titles are the plan's preferred titles (informational).
PLAN = [
    ("S01", 0.5, "P1"), ("S04", 1.5, "P1"), ("S06", 1.5, "P1"), ("S11", 2, "P1"), ("S10", 2, "P1"),
    ("S13", 1.5, "P1"), ("S75", 1.5, "P1"), ("S76", 1.5, "P1"),
    ("S08", 1.5, "P2"), ("S09", 2, "P2"), ("S15", 1.5, "P2"), ("S18", 2, "P2"), ("S20", 2, "P2"),
    ("S21", 1.5, "P2"), ("S39", 1.5, "P2"), ("S44", 2, "P2"),
    ("S49", 1.5, "P3"), ("S77", 1.5, "P3"), ("S50a", 2, "P3"), ("S50b", 1.5, "P3"), ("S50c", 2, "P3"),
    ("S51", 2, "P3"), ("S78", 2, "P3"), ("S79", 1.5, "P3"), ("S52a", 2, "P3"), ("S52b1", 1, "P3"), ("S52b2", 1, "P3"),
    ("S80", 1.5, "P3"), ("S81", 2, "P3"), ("S58", 1, "P3"), ("S82", 1.5, "P3"),
    ("S60", 1.5, "P4"), ("S61a", 2, "P4"), ("S61b", 1.5, "P4"), ("S62", 2, "P4"), ("S63a", 1.5, "P4"),
    ("S63b", 1.5, "P4"), ("S64", 1.5, "P4"), ("S47", 1.5, "P4"), ("S83", 2, "P4"), ("S66", 1.5, "P4"),
    ("S84", 1.5, "P4"), ("S71", 2, "P4"),
    ("S85", 2, "P5"), ("S86", 1.5, "P5"), ("S87", 1.5, "P5"), ("S88", 2, "P5"), ("S89", 2, "P5"),
    ("S73", 1, "P5"),
]
BLOCKS = {"P1": 12, "P2": 14, "P3": 24, "P4": 20, "P5": 10}
TECH_IDS = ["S01", "S02", "S15", "S16", "S10a", "S10b", "S17", "S14"]

RAID_URL = "https://aclanthology.org/2024.acl-long.674.pdf"
RAID_CELLS = [("Mistral", "base", 28.9), ("Mistral", "chat", 95.6), ("MPT", "base", 24.8), ("MPT", "chat", 85.9)]
THRESH_HUMAN = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7]
THRESH_GEN = [0.35, 0.45, 0.55, 0.65, 0.75, 0.8, 0.85, 0.9]
THRESH_EXPECT = {0.5: (4, 12, 6, 8), 0.7: (1, 12, 4, 8)}      # FP, humans, TP, generated
FIXTURES = {   # E08: total, generated, human, sens, fpr, TP, FN, FP, TN, flags, precision % (1 dp)
    "base_rate_a": (10000, 100, 9900, F(8, 10), F(1, 100), 80, 20, 99, 9801, 179, "44.7"),
    "base_rate_b": (10000, 2000, 8000, F(8, 10), F(1, 100), 1600, 400, 80, 7920, 1680, "95.2"),
}

# Retired active surfaces (plan Stage 1 safety exclusion, E09). Case-insensitive, searched in the
# visible text and attributes of main, note and tech.
RETIRED = [
    r"green[- ]list", r"green (?:word|token)s?", r"red list", r"z[- ](?:statistic|score)",
    r"total[- ]variation", r"\bTV (?:bound|distance)", r"undetectab", r"indistinguishab",
    r"pseudorandom", r"tournament sampling", r"\bg-score", r"paraphras\w* attack", r"watermark (?:removal|stealing|spoofing)",
    r"scrubb", r"spoofing", r"EU AI Act", r"Article 50", r"executive order", r"\bSB[- ]?942\b",
    r"constitution",
]

results = []


def report(group, ok, msgs):
    results.append((group, ok, msgs))


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def text(s):
    s = re.sub(r"<br\s*/?>", " ", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", " ", s).replace("’", "'").strip()


def frames(doc):
    parts = re.split(r'(?=<div class="slide[^"]*" data-slide-id=)', doc)[1:]
    out = []
    for p in parts:
        m = re.match(r'<div class="(slide[^"]*)" data-slide-id="([^"]+)"', p)
        h = re.search(r"<h([12])[^>]*>(.*?)</h\1>", p, re.S)
        out.append((m.group(2), m.group(1), text(h.group(2)) if h else None, p))
    return out


def articles(doc):
    parts = re.split(r"(?=<article data-slide-id=)", doc)[1:]
    out = []
    for p in parts:
        i = re.match(r'<article data-slide-id="([^"]+)"', p).group(1)
        h = re.search(r"<h2>(.*?)</h2>", p, re.S)
        mn = re.search(r"Message:</span>\s*\((\d+(?:\.\d+)?) min\)", p)
        out.append((i, text(h.group(1)) if h else None, float(mn.group(1)) if mn else None, p))
    return out


def slide_num(doc):
    m = re.search(r'class="slide-num"[^>]*>\s*1\s*/\s*(\d+)\s*<', doc)
    return int(m.group(1)) if m else None


# ------------------------------------------------------------------ groups
def check_structure(main, note, tech):
    msgs = []
    fr, ar, tf = frames(main), articles(note), frames(tech)
    mids, nids, tids = [f[0] for f in fr], [a[0] for a in ar], [f[0] for f in tf]
    plan_ids = [p[0] for p in PLAN]
    for name, ids in (("main", mids), ("note", nids), ("tech", tids)):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        if dup:
            msgs.append(f"{name}: duplicate IDs {dup}")
    if mids != plan_ids:
        extra = [i for i in mids if i not in plan_ids]
        missing = [i for i in plan_ids if i not in mids]
        first = next((k for k, (a, b) in enumerate(zip(mids, plan_ids)) if a != b), min(len(mids), len(plan_ids)))
        msgs.append(f"main order != plan Stage 3 ({len(mids)} frames vs 49): first difference at page {first + 1}; "
                    f"not in plan {extra[:12]}{' ...' if len(extra) > 12 else ''}; missing {missing}")
    if nids != mids:
        msgs.append(f"note order != main order ({len(nids)} articles vs {len(mids)} frames)")
    act = [f[0] for f in fr if re.search(r"\bactive\b", f[1])]
    if act != (mids[:1] if mids else []):
        msgs.append(f"active frames {act}; expected only the first frame")
    if slide_num(main) != 49 or len(mids) != 49:
        msgs.append(f"main .slide-num total {slide_num(main)}, frames {len(mids)}; expected 49 / 49")
    if tids != TECH_IDS:
        msgs.append(f"tech IDs {tids} != plan {TECH_IDS}")
    if slide_num(tech) != len(TECH_IDS):
        msgs.append(f"tech .slide-num total {slide_num(tech)}; expected {len(TECH_IDS)}")
    report("structure", not msgs, msgs)


def check_titles(main, note):
    msgs = []
    nt = {a[0]: a[1] for a in articles(note)}
    for i, cls, t, _ in frames(main):
        if i not in nt:
            msgs.append(f"{i}: no paired note article")
        elif t is None:
            msgs.append(f"{i}: main frame has no h1/h2")
        elif nt[i] != t:
            msgs.append(f"{i}: main title {t!r} != note h2 {nt[i]!r}")
    report("titles", not msgs, msgs)


def check_time(note):
    msgs = []
    mins = {a[0]: a[2] for a in articles(note)}
    sums = {b: 0.0 for b in BLOCKS}
    for i, m, b in PLAN:
        got = mins.get(i)
        if got is None:
            msgs.append(f"{i}: no Message minutes found")
            continue
        if abs(got - m) > 1e-9:
            msgs.append(f"{i}: {got} min != plan {m}")
        sums[b] += got
    for b, want in BLOCKS.items():
        if abs(sums[b] - want) > 1e-9:
            msgs.append(f"block {b}: {sums[b]} min != {want}")
    tot = sum(v for v in mins.values() if v is not None)
    if abs(tot - 80.0) > 1e-9:
        msgs.append(f"note total {tot} min != 80.0")
    report("time", not msgs, msgs)


def check_fixtures(data):
    msgs = []
    fx = data["illustrative_fixtures"]
    for key, (tot, g, hu, sens, fpr, tp, fn, fp, tn, flags, prec) in FIXTURES.items():
        d = fx[key]
        got = (d["total"], d["generated"], d["human"], F(str(d["assumed_sensitivity"])), F(str(d["assumed_fpr"])),
               d["true_positives"], d["false_negatives"], d["false_positives"], d["true_negatives"], d["flags"])
        if got != (tot, g, hu, sens, fpr, tp, fn, fp, tn, flags):
            msgs.append(f"{key}: cells {got[:3] + got[5:]} != E08 {(tot, g, hu, tp, fn, fp, tn, flags)}")
        if d["generated"] + d["human"] != d["total"]:
            msgs.append(f"{key}: generated + human != total")
        if d["true_positives"] + d["false_negatives"] != d["generated"]:
            msgs.append(f"{key}: TP + FN != generated (sensitivity denominator)")
        if d["false_positives"] + d["true_negatives"] != d["human"]:
            msgs.append(f"{key}: FP + TN != human (false-positive denominator)")
        if F(d["true_positives"], d["generated"]) != F(str(d["assumed_sensitivity"])):
            msgs.append(f"{key}: TP / generated != assumed sensitivity")
        if F(d["false_positives"], d["human"]) != F(str(d["assumed_fpr"])):
            msgs.append(f"{key}: FP / human != assumed FPR")
        if d["true_positives"] + d["false_positives"] != d["flags"]:
            msgs.append(f"{key}: TP + FP != flags")
        p = f"{100 * d['true_positives'] / d['flags']:.1f}"
        if p != prec:
            msgs.append(f"{key}: precision {p}% != E08 {prec}%")
    a = fx["base_rate_a"]
    if f"{100 * a['false_positives'] / a['flags']:.1f}" != "55.3":
        msgs.append("base_rate_a: human share of flags != 55.3%")
    if F(a["false_positives"], a["flags"]) == F(str(a["assumed_fpr"])):
        msgs.append("base_rate_a: FPR denominator confused with the flag count")
    if {k: fx["base_rate_b"][k] for k in ("total", "assumed_sensitivity", "assumed_fpr")} != \
       {k: a[k] for k in ("total", "assumed_sensitivity", "assumed_fpr")}:
        msgs.append("fixture B must change only prevalence (same total and assumed rates)")
    t = fx["threshold_toy"]
    if t["human_scores"] != THRESH_HUMAN or t["generated_scores"] != THRESH_GEN:
        msgs.append("threshold toy scores != E08")
    if t.get("rule") != ">=":
        msgs.append(f"threshold toy rule {t.get('rule')!r} != '>='")
    for c, (efp, eh, etp, eg) in THRESH_EXPECT.items():
        fp = sum(1 for s in t["human_scores"] if s >= c)
        tp = sum(1 for s in t["generated_scores"] if s >= c)
        if (fp, len(t["human_scores"]), tp, len(t["generated_scores"])) != (efp, eh, etp, eg):
            msgs.append(f"cutoff {c}: FP {fp}/{len(t['human_scores'])}, TP {tp}/{len(t['generated_scores'])} != E08")
        strict = sum(1 for s in t["human_scores"] if s > c)
        if strict == fp:
            msgs.append(f"cutoff {c}: no tie at the cutoff, so the >= rule is untested")
        e = t["expected"][str(c)]
        if (e["false_positives"], e["humans"], e["true_positives"], e["generated"]) != (efp, eh, etp, eg):
            msgs.append(f"cutoff {c}: source-data expected block != E08")
    if not re.search(r"fictional", fx.get("label", ""), re.I) or fx.get("provenance_class") != "illustrative fixture":
        msgs.append("illustrative_fixtures section lacks its fictional label / provenance class")
    report("fixtures", not msgs, msgs)


def check_provenance(data):
    msgs = []
    if re.search(r"fictional", data.get("about", ""), re.I) and "Only the illustrative section" not in data.get("about", ""):
        msgs.append("file-wide fictional label")
    r = data["published_measurements"]["raid_gptzero_generators"]
    want = {"provenance_class": "published measurement", "url": RAID_URL, "table": "Table 15", "pdf_page": 27,
            "printed_page": 12489, "detector": "GPTZero"}
    for k, v in want.items():
        if r.get(k) != v:
            msgs.append(f"RAID {k} = {r.get(k)!r}, expected {v!r}")
    if re.search(r"fictional|illustrative", r.get("label", "") + r.get("provenance_class", ""), re.I):
        msgs.append("RAID published section carries a fictional/illustrative label")
    if "Final ACL 2024" not in r.get("version", ""):
        msgs.append("RAID version is not the final ACL 2024 PDF")
    if not re.search(r"non-adversarial", r.get("cohort", ""), re.I):
        msgs.append("RAID cohort must state non-adversarial generated outputs")
    if not re.search(r"5% false-positive rate on human", r.get("threshold_condition", "")):
        msgs.append("RAID threshold condition must state the target 5% human false-positive rate")
    loc = json.dumps(r.get("threshold_locators", {}))
    if "F.2" not in loc or "F.11" in loc or "Table 13" not in loc or "Appendix C" not in loc:
        msgs.append("RAID threshold locators must cite F.2, Appendix C and Table 13 (not F.11)")
    cells = [(c["generator"], c["variant"], c["value"]) for c in r.get("cells", [])]
    if cells != RAID_CELLS:
        msgs.append(f"RAID cells {cells} != Table 15 {RAID_CELLS}")
    if r.get("scale") != {"min": 0, "max": 100, "unit": "%"}:
        msgs.append(f"RAID scale {r.get('scale')} != 0-100 %")
    fx = data["illustrative_fixtures"]
    if any(k in fx for k in ("raid_gptzero_generators", "cells")) or \
       any(k in data["published_measurements"] for k in ("threshold_toy", "base_rate_a", "base_rate_b")):
        msgs.append("published and illustrative sections are pooled")
    report("provenance", not msgs, msgs)


def check_figures(course, data):
    msgs = []
    figdir = os.path.join(course, "figs", "lec11-synthetic-media")
    gen = os.path.join(figdir, "generate-figures.py")
    spec = importlib.util.spec_from_file_location("l11gen", gen)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fresh = mod.build_all(data)
    for name, svg in fresh.items():
        p = os.path.join(figdir, name)
        if not os.path.exists(p):
            msgs.append(f"{name}: missing")
        elif read(p) != svg:
            msgs.append(f"{name}: differs from a fresh build of source-data.json (stale or hand-edited)")
    toy = read(os.path.join(figdir, "p3-threshold-toy.svg"))
    for s in ("4 / 12 false alarms", "6 / 8 detected", "1 / 12 false alarms", "4 / 8 detected", "fictional"):
        if s not in toy:
            msgs.append(f"threshold toy lacks {s!r}")
    for key, name, vals in (("base_rate_a", "p3-base-rate-a.svg", ("100", "9,900", "80", "99", "179", "80% of 100", "1% of 9,900")),
                            ("base_rate_b", "p3-base-rate-b.svg", ("2,000", "8,000", "1,600", "80", "1,680", "80% of 2,000", "1% of 8,000"))):
        svg = read(os.path.join(figdir, name))
        for v in vals:
            if f">{v}<" not in svg and v not in svg:
                msgs.append(f"{name} lacks {v!r}")
        if "fictional" not in svg.lower():
            msgs.append(f"{name} lacks its fictional label")
    raid = read(os.path.join(figdir, "p3-raid-generator-bars.svg"))
    for g, v, x in RAID_CELLS:
        if f"{x:.1f}%" not in raid:
            msgs.append(f"RAID bars lack {g} {v} {x}%")
    for t in ("0", "25", "50", "75", "100"):
        if f">{t}</text>" not in raid:
            msgs.append(f"RAID axis lacks tick {t}")
    if "fictional" in raid.lower():
        msgs.append("RAID figure labelled fictional")
    report("figures", not msgs, msgs)


def check_links(course, docs):
    msgs = []
    for name, doc in docs.items():
        for m in re.finditer(r'(?:src|href)="([^"#?]+)', doc):
            u = m.group(1)
            if re.match(r"[a-z]+:", u) or u.startswith("//"):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(course, u))):
                msgs.append(f"{name}: broken local link {u}")
    report("links", not msgs, msgs)


def check_usage(main):
    msgs = [f"main deck does not reference {n}" for n in
            ("p3-threshold-toy.svg", "p3-base-rate-a.svg", "p3-base-rate-b.svg", "p3-raid-generator-bars.svg")
            if f"figs/lec11-synthetic-media/{n}" not in main]
    report("usage", not msgs, msgs)


def check_retired(docs):
    msgs = []
    for name, doc in docs.items():
        body = doc.split("<body", 1)[-1]
        body = re.sub(r"<style.*?</style>|<script.*?</script>", " ", body, flags=re.S)
        attrs = " ".join(re.findall(r'(?:alt|aria-label|title)="([^"]*)"', body))
        visible = text(body) + " " + html.unescape(attrs)
        for pat in RETIRED:
            for m in re.finditer(pat, visible, re.I):
                ctx = visible[max(0, m.start() - 40): m.end() + 40]
                msgs.append(f"{name}: retired term /{pat}/ in ...{ctx}...")
    report("retired", not msgs, msgs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--course", default=os.path.dirname(HERE), help="course folder (default: parent of checks/)")
    a = ap.parse_args()
    c = os.path.abspath(a.course)
    paths = {"main": "lec11-synthetic-media.html", "note": "lec11-synthetic-media-note.html", "tech": "lec11tech.html"}
    docs = {k: read(os.path.join(c, v)) for k, v in paths.items()}
    data = json.load(open(os.path.join(c, "figs", "lec11-synthetic-media", "source-data.json")))
    check_structure(docs["main"], docs["note"], docs["tech"])
    check_titles(docs["main"], docs["note"])
    check_time(docs["note"])
    check_fixtures(data)
    check_provenance(data)
    check_figures(c, data)
    check_links(c, docs)
    check_usage(docs["main"])
    check_retired(docs)
    bad = 0
    for g, ok, msgs in results:
        print(f"{'PASS' if ok else 'FAIL'}  {g}")
        for m in msgs[:25]:
            print(f"      - {m}")
        if len(msgs) > 25:
            print(f"      - ... {len(msgs) - 25} more")
        bad += not ok
    print(f"{len(results) - bad}/{len(results)} groups pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
