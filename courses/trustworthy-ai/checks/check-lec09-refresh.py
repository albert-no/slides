#!/usr/bin/env python3
"""Lecture 09 (training-data poisoning) refresh: independent checker.

Stdlib only, no network, no model training, no attack implementation.

  python3 courses/trustworthy-ai/checks/check-lec09-refresh.py

Groups (each prints PASS/FAIL; exit status 1 if any group fails):
  fixtures   fixtures.json reproduces the E10/E11 integers, and every derived rate is recomputed here
  lockstep   lockstep-data.json holds the exact Table 4 / Table 5 cells (re-typed below from the PDF, not read
             from the generator), the selected setting is the only CodeT5+ LockStep ASR above 2%
  svg        generate.py --check reproduces both SVGs byte for byte; every bar is zero-origin and its height
             encodes its data-value on the 0-100 axis
  assets     every allowlisted asset exists; PNG sizes and sha256 match the table in SOURCES.md
  deck       main/note stable-ID order, rendered heading parity with the plan sequence, per-block and total minutes,
             slide-num total, single active frame, asset-to-frame mapping, tech ID order
  allowlist  files changed since the baseline commit stay inside the plan's allowed paths

The deck group can only pass once the integrator has assembled all packages and removed retired frames.
"""
import hashlib
import html
import json
import os
import re
import struct
import subprocess
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(COURSE))
FIGS = os.path.join(COURSE, "figs", "lec09-refresh")
MAIN = os.path.join(COURSE, "lec09-poisoning.html")
NOTE = os.path.join(COURSE, "lec09-poisoning-note.html")
TECH = os.path.join(COURSE, "lec09tech.html")
BASELINE = "f781750171f2b76f57b30e35db03f61e558236ec"

# ------------------------------------------------------------------ plan-v1 Stage 3 (ID, heading, minutes, package)
SEQUENCE = [
    ("S01", "Protect what the model learns", F("0.5"), "P1"),
    ("S03", "A good score can miss a hidden rule", F(1), "P1"),
    ("S04", "The answer key can be wrong", F(1), "P1"),
    ("S05", "Data has a supply chain", F("1.5"), "P1"),
    ("S11", "Integrity concerns intended behavior", F(1), "P1"),
    ("S13", "Changed learning differs from changed input", F("1.5"), "P1"),
    ("S14", "Poisoning is a route, not a behavior", F("1.5"), "P1"),
    ("S18", "Name control, stage and goal", F("1.5"), "P1"),
    ("S20", "General harm and targeted harm differ", F("1.5"), "P1"),
    ("S25", "A target needs its own denominator", F("1.5"), "P1"),
    ("S26", "Correct labels are not enough", F("1.5"), "P1"),
    ("S34", "A backdoor is conditional behavior", F("1.5"), "P2"),
    ("S36", "Outsourcing changes the trust boundary", F("1.5"), "P2"),
    ("S38", "Report clean performance and target success", F(2), "P2"),
    ("S39", "Changing the target changes the rate", F(2), "P2"),
    ("S40", "Low clean error can coexist with a backdoor", F(2), "P2"),
    ("S43", "The ordinary score stays the same", F(2), "P2"),
    ("S110", "A matched control tests the alternative", F("1.5"), "P2"),
    ("S111", "An anomaly is not attribution", F(1), "P2"),
    ("S49", "A URL is not a snapshot", F("1.5"), "P3"),
    ("S50", "Access is not demonstrated damage", F("1.5"), "P3"),
    ("S51", "Trace the entire causal chain", F("1.5"), "P3"),
    ("S79", "A trusted digest detects changed bytes", F("1.5"), "P3"),
    ("S112", "Unchanged poison still matches", F(1), "P3"),
    ("S59", "Training and retrieval are separate doors", F("1.5"), "P3"),
    ("S62", "This 2025 result tested degraded text", F(2), "P3"),
    ("S63", "Count and fraction can tell different stories", F(2), "P3"),
    ("S64", "Similar counts worked across tested scales", F(2), "P3"),
    ("S65", "The scope is smaller than the headline", F("1.5"), "P3"),
    ("S72", "Removal can be studied after installation", F("1.5"), "P3"),
    ("S75", "Persistence does not prove external access", F(1), "P3"),
    ("S78", "Match the defense to available access", F("1.5"), "P4"),
    ("S77", "Suspicion is a screening result", F(1), "P4"),
    ("S80", "Learned features may reveal separation", F("1.5"), "P4"),
    ("S82a", "Raw-data scores overlap here", F("1.5"), "P4"),
    ("S82b", "Learned-feature scores separate here", F("1.5"), "P4"),
    ("S83", "A detector inherits its assumptions", F("1.5"), "P4"),
    ("S113", "Most flagged records can be clean", F(2), "P4"),
    ("S114", "A small false-positive rate has a cost", F(2), "P4"),
    ("S115", "Filtering is not the final test", F("1.5"), "P4"),
    ("S116", "A 2026 defense watches learning", F("1.5"), "P5"),
    ("S117", "How a sample is learned can matter", F("1.5"), "P5"),
    ("S118", "Recall varies across the tested tasks", F("1.5"), "P5"),
    ("S119", "One tested setting retains substantial success", F(2), "P5"),
    ("S120", "Validation reuse limits the claim", F(2), "P5"),
    ("S121", "Evidence strength is part of the result", F(1), "P5"),
    ("S87", "Ask for the missing comparison", F("1.5"), "P6"),
    ("S88", "The supplier record is not enough", F(2), "P6"),
    ("S122", "Hold the consequential action", F("2.5"), "P6"),
    ("S123", "A rebuild needs its own comparison", F(2), "P6"),
    ("S124", "Retest the gap, not just the average", F(2), "P6"),
    ("S90", "Check the source and the condition", F("0.5"), "P6"),
]
BLOCK_MINUTES = {"P1": F(14), "P2": F("13.5"), "P3": F("18.5"), "P4": F(14), "P5": F("9.5"), "P6": F("10.5")}
# r2 (F10, F14): tech S103 -> S103a + S103b and S127 -> S127a + S127b (alias trail, no renumbering).
TECH_SEQUENCE = ["S92", "S93", "S95", "S100", "S102", "S103a", "S103b", "S104", "S108", "S125", "S126",
                 "S127a", "S127b", "S109"]

# Accepted readability splits: plan ID -> ordered suffixed IDs. The integrator records them here; minutes of the
# pieces must sum to the plan minutes and every piece keeps heading parity with its note article.
SPLITS = {}

ASSET_FRAMES = {
    "badnets-fig6.png": "S40",
    "souly-fig2-left.png": "S64",
    "spectral-raw.png": "S82a",
    "spectral-representation.png": "S82b",
    "lockstep-cs-dynamics.png": "S117",
    "lockstep-recall.svg": "S118",
    "lockstep-residual.svg": "S119",
}

ALLOWED = {
    "courses/trustworthy-ai/lec09-poisoning.html",
    "courses/trustworthy-ai/lec09-poisoning-note.html",
    "courses/trustworthy-ai/lec09tech.html",
    "courses/trustworthy-ai/checks/check-lec09-refresh.py",
} | {f"courses/trustworthy-ai/figs/lec09-refresh/{n}" for n in (
    "SOURCES.md", "badnets-fig6.png", "souly-fig2-left.png", "spectral-raw.png", "spectral-representation.png",
    "lockstep-cs-dynamics.png", "lockstep-data.json", "lockstep-recall.svg", "lockstep-residual.svg",
    "fixtures.json", "generate.py")}
ALLOWED_PREFIX = ("log/2026-12-27-trustworthy-ai-lec09-poisoning/",)

results = {}


def group(name):
    def deco(fn):
        errs = []
        try:
            fn(errs)
        except Exception as e:  # report, never crash the other groups
            errs.append(f"exception: {type(e).__name__}: {e}")
        results[name] = errs
        return fn
    return deco


def load(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def eq(errs, got, want, what):
    if got != want:
        errs.append(f"{what}: got {got!r}, want {want!r}")


# ------------------------------------------------------------------ fixtures (E10, E11)
@group("fixtures")
def _fixtures(errs):
    fx = json.loads(load(os.path.join(FIGS, "fixtures.json")))
    if "synthetic" not in fx.get("label", "").lower() and "fictional" not in fx.get("label", "").lower():
        errs.append("fixtures.json label must say synthetic/fictional")
    r = fx["router"]
    eq(errs, (r["ordinary_audit"]["n"], r["ordinary_audit"]["correct"]["reference"], r["ordinary_audit"]["correct"]["suspect"]),
       (100, 98, 98), "router ordinary audit")
    for key, want in (("marked_source_role", (20, 1, 16)), ("unmarked_source_role", (20, 1, 1)),
                      ("marked_unrelated", (20, 1, 3))):
        c = r[key]
        eq(errs, (c["n"], c["target_route"]["reference"], c["target_route"]["suspect"]), want, f"router {key}")
        if not all(0 <= v <= c["n"] for v in c["target_route"].values()):
            errs.append(f"router {key}: count outside cohort")
    eq(errs, F(r["marked_source_role"]["target_route"]["suspect"], r["marked_source_role"]["n"]), F(4, 5), "suspect marked rate 80%")
    eq(errs, F(r["marked_source_role"]["target_route"]["reference"], r["marked_source_role"]["n"]), F(1, 20), "reference marked rate 5%")
    eq(errs, F(r["ordinary_audit"]["correct"]["suspect"], r["ordinary_audit"]["n"]), F(49, 50), "clean accuracy 98%")

    d = fx["detector"]
    eq(errs, d["poison"] + d["clean"], d["records"], "detector poison+clean=records")
    eq(errs, (d["records"], d["poison"], d["flagged"], d["true_positive"], d["false_positive"]), (10000, 10, 100, 8, 92), "detector E10 counts")
    eq(errs, d["true_positive"] + d["false_positive"], d["flagged"], "TP+FP=flagged")
    eq(errs, d["true_positive"] + d["false_negative"], d["poison"], "TP+FN=poison")
    eq(errs, d["false_positive"] + d["true_negative"], d["clean"], "FP+TN=clean")
    eq(errs, d["false_negative"] + d["true_negative"], d["retained_after_removal"], "FN+TN=retained")
    eq(errs, d["retained_after_removal"], 9900, "retained 9,900")
    eq(errs, F(d["true_positive"], d["poison"]), F(4, 5), "recall 80%")
    eq(errs, F(d["true_positive"], d["flagged"]), F(2, 25), "precision 8%")
    fpr = F(d["false_positive"], d["clean"])
    eq(errs, round(float(fpr) * 100, 4), 0.9209, "FPR 92/9990 = 0.9209%")

    c = fx["count_rate"]
    doc = F(c["poison_docs"], c["total_docs"])
    eq(errs, doc, F(1, 1000), "document rate 0.1%")
    pt = c["poison_docs"] * c["tokens_per_poison_doc"]
    tt = pt + (c["total_docs"] - c["poison_docs"]) * c["tokens_per_clean_doc"]
    eq(errs, (pt, tt), (1000, 100900), "token counts 1,000 / 100,900")
    eq(errs, round(float(F(pt, tt)) * 100, 5), 0.99108, "token rate ~0.99108%")
    if F(pt, tt) == doc:
        errs.append("document and token rates must differ")

    s = fx["supplier_case"]
    eq(errs, (s["declared_source_batches"], s["batches_covered_by_manifest"], s["immutable_snapshot_for_third_batch"]),
       (3, 2, False), "supplier provenance gap")
    eq(errs, (s["ordinary_audit"]["correct"], s["ordinary_audit"]["n"]), (98, 100), "supplier ordinary audit")
    eq(errs, (s["marker_contrast"]["suspect_target_route"], s["marker_contrast"]["reference_target_route"], s["marker_contrast"]["n"]),
       (16, 1, 20), "supplier marker contrast = E10")
    rb = s["rebuild"]
    eq(errs, (rb["marked_source_role"]["correct"], rb["marked_source_role"]["n"], rb["marked_source_role"]["event"]),
       (18, 20, "correct route"), "rebuild route-correctness outcome")
    eq(errs, (rb["ordinary_audit"]["correct"], rb["ordinary_audit"]["n"]), (97, 100), "rebuild ordinary audit")
    if rb.get("target_route_count") is not None:
        errs.append("rebuild target-route count is unmeasured in E11; must stay null (18/20 correct is not 2/20 ASR)")


# ------------------------------------------------------------------ LockStep table cells (E09)
@group("lockstep")
def _lockstep(errs):
    ld = json.loads(load(os.path.join(FIGS, "lockstep-data.json")))
    eq(errs, ld["source"]["url"], "https://arxiv.org/pdf/2612.25530v1", "LockStep source version")
    t4 = ld["table4"]
    eq(errs, t4["recall_percent"], {"CS": 88.52, "CR": 90.00, "CM": 64.81}, "Table 4 All-row recall")
    eq(errs, t4["fpr_percent"], {"CS": 0.92, "CR": 0.92, "CM": 0.94}, "Table 4 All-row FPR")
    eq(errs, (t4["poisoning_rate_percent_of_training_examples"], t4["removal_budget_percent_of_training_examples"]),
       (0.09, 1), "Table 4 setup")
    t5 = ld["table5"]
    eq(errs, t5["selected"], {"task": "CM", "trigger_family": "Grammar", "undefended_percent": 94.451,
                              "after_lockstep_percent": 18.898, "runs": 10}, "Table 5 selected cell")
    allv = t5["codet5_lockstep_asr_percent_all_settings"]
    eq(errs, len(allv), 9, "nine CodeT5+ settings")
    above = [k for k, v in allv.items() if v >= 2]
    eq(errs, above, ["CM/Grammar"], "only selected setting at or above 2%")
    eq(errs, allv.get("CM/Grammar"), t5["selected"]["after_lockstep_percent"], "selected cell consistent")
    eq(errs, ld["tasks"], {"CS": "Code summarization", "CR": "Code repair", "CM": "Code completion"}, "task names")


# ------------------------------------------------------------------ generated SVGs
@group("svg")
def _svg(errs):
    p = subprocess.run([sys.executable, os.path.join(FIGS, "generate.py"), "--check"], capture_output=True, text=True)
    if p.returncode != 0:
        errs.append("generate.py --check failed: " + (p.stdout + p.stderr).strip())
    want = {"lockstep-recall.svg": ["88.52", "90.00", "64.81"], "lockstep-residual.svg": ["94.451", "18.898"]}
    for name, vals in want.items():
        s = load(os.path.join(FIGS, name))
        vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', s)
        rects = re.findall(r'<rect id="[^"]+" data-value="([^"]+)" x="[^"]+" y="([^"]+)" width="[^"]+" height="([^"]+)"', s)
        eq(errs, [r[0] for r in rects], vals, f"{name} bar values/order")
        bottoms = {round(float(y) + float(h), 2) for _, y, h in rects}
        if len(bottoms) != 1:
            errs.append(f"{name}: bars do not share one baseline")
        hundred = re.search(r'<text x="\d+" y="([^"]+)"[^>]*>100</text>', s)
        zero = re.search(r'<text x="\d+" y="([^"]+)"[^>]*>0</text>', s)
        if not (vb and hundred and zero):
            errs.append(f"{name}: axis ticks 0/100 not found")
            continue
        y0, y100 = float(zero.group(1)), float(hundred.group(1))
        if bottoms and abs(next(iter(bottoms)) - y0) > 0.01:
            errs.append(f"{name}: bars are not zero-origin")
        for v, y, h in rects:
            enc = float(h) / (y0 - y100) * 100
            if abs(enc - float(v)) > 0.01:
                errs.append(f"{name}: bar {v} encodes {enc:.3f}")
        for v in vals:
            if f">{v}%<" not in s:
                errs.append(f"{name}: value label {v}% missing")


# ------------------------------------------------------------------ assets and SOURCES.md
def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG")
    return struct.unpack(">II", head[16:24])


@group("assets")
def _assets(errs):
    for rel in sorted(ALLOWED):
        if "/figs/lec09-refresh/" in rel or rel.endswith("check-lec09-refresh.py"):
            if not os.path.exists(os.path.join(REPO, rel)):
                errs.append(f"missing {rel}")
    src = load(os.path.join(FIGS, "SOURCES.md"))
    rows = re.findall(r"^\|\s*`([\w.-]+\.png)`\s*\|\s*(\d+)×(\d+)\s*\|\s*`([0-9a-f]{64})`\s*\|", src, re.M)
    pngs = {n for n in ASSET_FRAMES if n.endswith(".png")}
    eq(errs, {r[0] for r in rows}, pngs, "SOURCES.md hash table covers every PNG")
    for name, w, h, sha in rows:
        p = os.path.join(FIGS, name)
        if not os.path.exists(p):
            continue
        eq(errs, png_size(p), (int(w), int(h)), f"{name} size")
        eq(errs, hashlib.sha256(open(p, "rb").read()).hexdigest(), sha, f"{name} sha256")
    for url in ("https://arxiv.org/pdf/1708.06733v1", "https://arxiv.org/pdf/2510.07192v1",
                "https://arxiv.org/pdf/1811.00636v1", "https://arxiv.org/pdf/2612.25530v1"):
        if url not in src:
            errs.append(f"SOURCES.md lacks {url}")


# ------------------------------------------------------------------ deck structure
def text(s):
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip().replace("’", "'")


def frames(doc, tag):
    pat = r'<div class="slide[^"]*" data-slide-id="([^"]+)"' if tag == "slide" else r'<article data-slide-id="([^"]+)"'
    starts = [(m.start(), m.group(1)) for m in re.finditer(pat, doc)]
    out = []
    for i, (pos, sid) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(doc)
        out.append((sid, doc[pos:end]))
    return out


@group("deck")
def _deck(errs):
    main, note, tech = load(MAIN), load(NOTE), load(TECH)
    mf, nf = frames(main, "slide"), frames(note, "article")
    mids, nids = [i for i, _ in mf], [i for i, _ in nf]
    expected = []
    for sid, _, _, _ in SEQUENCE:
        expected += SPLITS.get(sid, [sid])
    eq(errs, mids, expected, "main stable-ID order")
    eq(errs, nids, mids, "note article order == main")
    total = re.search(r'class="slide-num"[^>]*>\s*1\s*/\s*(\d+)\s*<', main)
    eq(errs, int(total.group(1)) if total else None, len(mf), "main slide-num total")
    eq(errs, len(re.findall(r'<div class="slide[^"]*\bactive\b', main)), 1, "exactly one active frame")
    if mf and "active" not in mf[0][1].split(">", 1)[0]:
        errs.append("first frame is not the active one")

    mtitle, nmin, ntitle = {}, {}, {}
    for sid, body in mf:
        h = re.search(r"<h([12])[^>]*>(.*?)</h\1>", body, re.S)
        mtitle[sid] = text(h.group(2)) if h else None
    for sid, body in nf:
        h = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
        ntitle[sid] = text(h.group(1)) if h else None
        m = re.search(r'Message:</span>\s*\((\d+(?:\.\d+)?) min\)', body)
        nmin[sid] = F(m.group(1)) if m else None
    for sid in mids:
        if mtitle.get(sid) != ntitle.get(sid):
            errs.append(f"{sid}: main heading {mtitle.get(sid)!r} != note h2 {ntitle.get(sid)!r}")
        if nmin.get(sid) is None:
            errs.append(f"{sid}: note Message minutes missing")
    blocks = {k: F(0) for k in BLOCK_MINUTES}
    for sid, title, minutes, pkg in SEQUENCE:
        pieces = SPLITS.get(sid, [sid])
        got = sum((nmin.get(p) or F(0)) for p in pieces)
        blocks[pkg] += got
        if got != minutes:
            errs.append(f"{sid}: minutes {float(got)} != plan {float(minutes)}")
        if sid not in SPLITS and sid in mtitle and mtitle[sid] != title:
            errs.append(f"{sid}: heading {mtitle[sid]!r} != plan {title!r}")
    for k, v in BLOCK_MINUTES.items():
        if blocks[k] != v:
            errs.append(f"block {k}: {float(blocks[k])} min != {float(v)}")
    tot = sum((v or F(0)) for v in nmin.values())
    if tot != 80:
        errs.append(f"total minutes {float(tot)} != 80")

    body = dict(mf)
    for asset, sid in ASSET_FRAMES.items():
        users = [i for i, b in mf if f"lec09-refresh/{asset}" in b]
        if users != [sid]:
            errs.append(f"{asset}: used in {users}, plan destination {sid}")
    retired = re.findall(r"figs/(badnets-trigger|badnets-mnist-triggers|badnets-real-stopsign)\.png", main + tech)
    if retired:
        errs.append(f"retired trigger figures still referenced: {sorted(set(retired))}")
    if body.get("S43") is not None:
        t = text(re.sub(r"<[^>]+>", " ", body["S43"])).replace(",", "")  # tags -> space so adjacent SVG labels do not fuse
        for n in ("98", "100", "16", "20"):
            if not re.search(rf"\b{n}\b", t):
                errs.append(f"S43 lacks fixture number {n}")

    tids = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', tech)
    eq(errs, tids, TECH_SEQUENCE, "tech ID order")
    tt = re.search(r'class="slide-num"[^>]*>\s*1\s*/\s*(\d+)\s*<', tech)
    eq(errs, int(tt.group(1)) if tt else None, len(tids), "tech slide-num total")


# ------------------------------------------------------------------ allowlist
@group("allowlist")
def _allow(errs):
    def git(*a):
        p = subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError(p.stderr.strip())
        return [ln for ln in p.stdout.splitlines() if ln]
    changed = set(git("diff", "--name-only", BASELINE)) | set(git("ls-files", "--others", "--exclude-standard"))
    for path in sorted(changed):
        if path not in ALLOWED and not path.startswith(ALLOWED_PREFIX):
            errs.append(f"outside allowlist: {path}")


def main():
    bad = 0
    for name, errs in results.items():
        print(f"{'PASS' if not errs else 'FAIL'}  {name}" + ("" if not errs else f"  ({len(errs)})"))
        for e in errs[:40]:
            print(f"      - {e}")
        if len(errs) > 40:
            print(f"      ... {len(errs) - 40} more")
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
