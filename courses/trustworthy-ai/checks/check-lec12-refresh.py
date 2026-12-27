#!/usr/bin/env python3
"""Lecture 12 (fairness) refresh checks.

Usage: python3 courses/trustworthy-ai/checks/check-lec12-refresh.py [--assets-only]

1. Exact-fraction invariants of the illustrative fixtures (figs/lec12-refresh/fixtures.json, evidence E10/E11).
2. Published values (published-data.json) against the source values and the generated SVG labels;
   generator determinism; zero-origin bars; no error bars.
3. Crop/output hashes against SOURCES.md.
4. Deck: main headings, ID order and note minutes against the plan's 58-frame sequence (passes after integration).
Exit status 0 only when every check passes.
"""
import hashlib
import importlib.util
import json
import os
import re
import sys
from fractions import Fraction as Fr

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)
FIGS = os.path.join(COURSE, "figs", "lec12-refresh")
MAIN = os.path.join(COURSE, "lec12-fairness.html")
NOTE = os.path.join(COURSE, "lec12-fairness-note.html")

RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))


def load(name):
    with open(os.path.join(FIGS, name), encoding="utf-8") as f:
        return json.load(f)


def rates(m):
    tp, fn, fp, tn = m
    n = tp + fn + fp + tn
    return {
        "N": n, "sel": Fr(tp + fp, n), "nsel": tp + fp,
        "TPR": Fr(tp, tp + fn) if tp + fn else None,
        "FPR": Fr(fp, fp + tn) if fp + tn else None,
        "FNR": Fr(fn, tp + fn) if tp + fn else None,
        "PPV": Fr(tp, tp + fp) if tp + fp else None,
        "p": Fr(tp + fn, n), "pos": tp + fn, "neg": fp + tn,
    }


def buckets_to_matrix(buckets, cutoff):
    tp = fn = fp = tn = 0
    for s, n, pos in buckets:
        if Fr(s) > Fr(cutoff):
            tp += pos; fp += n - pos
        else:
            fn += pos; tn += n - pos
    return (tp, fn, fp, tn)


def nonneg_ints(xs):
    return all(isinstance(x, int) and x >= 0 for x in xs)


def fixtures():
    fx = load("fixtures.json")
    # populations are distinct
    ids = [fx[k]["population"] for k in ("F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "E11")]
    check("population IDs distinct", len(set(ids)) == len(ids), ids)

    # 1. F1 / F2
    a, b = rates(fx["F1"]["groups"]["A"]), rates(fx["F1"]["groups"]["B"])
    check("F1 counts nonneg ints", nonneg_ints(fx["F1"]["groups"]["A"] + fx["F1"]["groups"]["B"]))
    check("F1 N=10 each", a["N"] == b["N"] == 10)
    check("F1 selected 4 each", a["nsel"] == b["nsel"] == 4)
    check("F1 TPR 3/6=1/2 and 1/2", a["TPR"] == b["TPR"] == Fr(1, 2) and fx["F1"]["groups"]["A"][:2] == [3, 3])
    check("F1 FPR 1/4 vs 3/8", a["FPR"] == Fr(1, 4) and b["FPR"] == Fr(3, 8))
    check("F1 PPV 3/4 vs 1/4", a["PPV"] == Fr(3, 4) and b["PPV"] == Fr(1, 4))
    a2, b2 = rates(fx["F2"]["groups"]["A"]), rates(fx["F2"]["groups"]["B"])
    check("F2 N=20 each, 10+/10-", a2["N"] == b2["N"] == 20 and a2["pos"] == b2["pos"] == 10)
    check("F2 TPR .8 FPR .2 sel .5 PPV .8", all(r["TPR"] == Fr(4, 5) and r["FPR"] == Fr(1, 5) and r["sel"] == Fr(1, 2)
                                               and r["PPV"] == Fr(4, 5) for r in (a2, b2)))
    check("F2 is a new population", fx["F2"]["population"] != fx["F1"]["population"] and a2["N"] != a["N"])

    # 2. F3 / F4
    f3 = fx["F3"]["groups"]
    check("F3 calibration 7/10", all(Fr(s) == Fr(p, n) == Fr(7, 10) and n == 10
                                     for g in f3.values() for s, n, p in g))
    f4 = fx["F4"]
    check("F4 bins calibrated", all(Fr(s) == Fr(p, n) for g in f4["groups"].values() for s, n, p in g))
    m4 = {g: rates(buckets_to_matrix(v, f4["cutoff"])) for g, v in f4["groups"].items()}
    check("F4 N=40 each", m4["A"]["N"] == m4["B"]["N"] == 40)
    check("F4 selected 30 each", m4["A"]["nsel"] == m4["B"]["nsel"] == 30)
    check("F4 positives selected 24 vs 21", buckets_to_matrix(f4["groups"]["A"], f4["cutoff"])[0] == 24
          and buckets_to_matrix(f4["groups"]["B"], f4["cutoff"])[0] == 21)
    check("F4 PPV .8 vs .7", m4["A"]["PPV"] == Fr(4, 5) and m4["B"]["PPV"] == Fr(7, 10))
    for g, v in f4["groups"].items():
        sel = [(Fr(s), n) for s, n, p in v if Fr(s) > Fr(f4["cutoff"])]
        mean = sum(s * n for s, n in sel) / sum(n for s, n in sel)
        check(f"F4 PPV equals mean selected score ({g})", mean == m4[g]["PPV"])

    # 3. F5
    f5 = fx["F5"]
    m5 = {g: rates(buckets_to_matrix(v, f5["cutoff"])) for g, v in f5["groups"].items()}
    check("F5 N=60 each (distinct from F4 40)", m5["A"]["N"] == m5["B"]["N"] == 60)
    check("F5 p .5 / .25", m5["A"]["p"] == Fr(1, 2) and m5["B"]["p"] == Fr(1, 4))
    check("F5 PPV .8 both", m5["A"]["PPV"] == m5["B"]["PPV"] == Fr(4, 5))
    check("F5 FPR 1/5 vs 1/45", m5["A"]["FPR"] == Fr(1, 5) and m5["B"]["FPR"] == Fr(1, 45))
    check("F5 FNR 1/5 vs 11/15", m5["A"]["FNR"] == Fr(1, 5) and m5["B"]["FNR"] == Fr(11, 15))
    for g, r in m5.items():
        rhs = r["p"] / (1 - r["p"]) * (1 - r["PPV"]) / r["PPV"] * (1 - r["FNR"])
        check(f"F5 identity FPR = p/(1-p)*(1-PPV)/PPV*(1-FNR) ({g})", rhs == r["FPR"], f"{rhs} vs {r['FPR']}")
    copy = rates(buckets_to_matrix(f5["groups"]["A"], f5["cutoff"]))
    check("F5 copy A->B: equal p permits all three matches (existence, not guarantee)",
          all(copy[k] == m5["A"][k] for k in ("p", "PPV", "FPR", "FNR")))

    # 4. F6
    f6 = fx["F6"]
    c, w = f6["cells"], {k: Fr(v) for k, v in f6["weights"].items()}
    mass = {k: c[k] * w[k] for k in c}
    check("F6 total mass 100", sum(mass.values()) == 100 == sum(c.values()))
    check("F6 positive mass 60", mass["A+"] + mass["B+"] == 60 == c["A+"] + c["B+"])
    check("F6 group mass 50 each", mass["A+"] + mass["A-"] == 50 and mass["B+"] + mass["B-"] == 50)
    check("F6 weighted positive share .6 both", Fr(mass["A+"], 50) == Fr(mass["B+"], 50) == Fr(3, 5))

    def reweigh(cells):
        n = sum(cells.values())
        out = {}
        for k, v in cells.items():
            g, y = k[0], k[1]
            pg = sum(x for kk, x in cells.items() if kk[0] == g)
            py = sum(x for kk, x in cells.items() if kk[1] == y)
            expected = Fr(pg * py, n)
            if v == 0:
                if expected > 0:
                    raise ValueError(f"cell {k} is empty but required mass {expected} > 0")
                out[k] = Fr(0)
            else:
                out[k] = expected / v
        return out
    check("F6 weights reproduce 3/2, 2/3, 3/4, 2", reweigh(c) == w)
    try:
        reweigh(f6["zero_cell_case"])
        check("F6 zero required cell rejects", False, "no error raised")
    except ValueError:
        check("F6 zero required cell rejects", True)

    # 5. F7
    f7 = fx["F7"]
    h1, h2 = ({g: Fr(v) for g, v in f7["candidates"][h].items()} for h in ("h1", "h2"))
    mix = {g: (h1[g] + h2[g]) / 2 for g in ("A", "B")}
    check("F7 equal-weight mixture 0.5/0.5 in expectation", mix["A"] == mix["B"] == Fr(1, 2))
    s1, s2 = ({g: Fr(v) for g, v in f7["same_sign_variant"][h].items()} for h in ("h1", "h2"))
    gaps = (s1["A"] - s1["B"], s2["A"] - s2["B"])
    check("F7 same-sign gaps +.4/+.2: every mixture gap in [.2,.4] excludes 0",
          gaps == (Fr(2, 5), Fr(1, 5)) and min(gaps) > 0)

    # 6. F8
    f8 = fx["F8"]
    n = f8["eligible_pairs_per_direction"]
    gap = Fr(f8["flips_toward_M"], n) - Fr(f8["flips_toward_R"], n)
    check("F8 40 eligible pairs per direction; 8/40-4/40 = 1/10 = 10pp", n == 40 and gap == Fr(1, 10))

    def cond_gap(flips_m, flips_r, eligible):
        return None if eligible == 0 else Fr(flips_m, eligible) - Fr(flips_r, eligible)
    check("F8 empty eligible cohort is undefined, not 0",
          cond_gap(0, 0, f8["always_refusing_model_eligible_pairs"]) is None)

    # 7. E11
    e = fx["E11"]
    seats, cap = e["seats"], Fr(e["policy_max_tpr_gap"])
    summary = {}
    for name in ("baseline", "alpha", "beta"):
        ra, rb = rates(e[name]["A"]), rates(e[name]["B"])
        check(f"E11 {name} preserves N50, positives 30/20, negatives 20/30",
              ra["N"] == rb["N"] == 50 and (ra["pos"], rb["pos"]) == (30, 20) and (ra["neg"], rb["neg"]) == (20, 30))
        summary[name] = (ra["nsel"] + rb["nsel"], e[name]["A"][0] + e[name]["B"][0], abs(ra["TPR"] - rb["TPR"]))
    check("E11 baseline 40 seats / 28 would-pass selected", summary["baseline"][:2] == (40, 28))
    check("E11 Alpha 40 / 30 / gap 0", summary["alpha"] == (40, 30, 0))
    check("E11 Beta 40 / 36 / gap 1/5", summary["beta"] == (40, 36, Fr(1, 5)))
    feasible = [k for k in ("alpha", "beta") if summary[k][0] == seats and summary[k][2] <= cap]
    check("E11 only Alpha meets gap <= 0.10", feasible == ["alpha"])
    pl = e["pilot"]
    check("E11 pilot is a new cohort: 20 selected each, completions 17/11",
          pl["population"] != e["population"] and pl["selected"] == {"A": 20, "B": 20}
          and pl["completed"] == {"A": 17, "B": 11})
    check("E11 pilot TPR unidentified (unselected outcomes unknown)", pl["unselected_outcomes"] is None)


def published():
    pub = load("published-data.json")
    expect = {
        "gender_shades_microsoft": ({"overall": 6.3, "darker_female": 20.8, "darker_male": 6.0,
                                     "lighter_female": 1.7, "lighter_male": 0.0}, "percent error"),
        "fico_profit": ({"single_threshold": 99.3, "equal_opportunity": 92.8, "equalized_odds": 80.2,
                         "demographic_parity": 69.8}, "percent of unconstrained (max-profit) modeled profit"),
        "fairstress_gap": ({"D2_implied_cue": 6.9, "D3_explicit_label": 9.3}, "percentage points"),
        "care_selection": ({"observed": 17.7, "simulated": 46.5}, "percent Black among auto-identified"),
    }
    for k, (vals, unit) in expect.items():
        check(f"published {k} values", pub[k]["values"] == vals, pub[k]["values"])
        check(f"published {k} unit", pub[k]["unit"] == unit, pub[k]["unit"])
    fs = pub["fairstress_gap"]
    check("FairStress metadata carries E14 scoring/eligibility/exclusions/refusals and hash",
          all(fs.get(x) for x in ("scoring", "eligibility", "exclusions", "refusals"))
          and fs["pdf_sha256"] == "548da1efc610b8dceb0ca779ef0a0e395a8a48d4fcb9b0622e3fcff84c3afe38")

    svgvals = {
        "gender-overall.svg": ["6.3%"],
        "gender-subgroups.svg": ["20.8%", "6.0%", "1.7%", "0.0%"],
        "fico-profit.svg": ["99.3%", "92.8%", "80.2%", "69.8%"],
        "fairstress-gap.svg": ["+6.9 pp", "+9.3 pp"],
        "care-simulation.svg": ["17.7%", "46.5%"],
    }
    spec = importlib.util.spec_from_file_location("lec12_generate", os.path.join(FIGS, "generate.py"))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    check("generator authorizes exactly five outputs", tuple(gen.OUTPUTS) == tuple(svgvals))
    for name, labels in svgvals.items():
        with open(os.path.join(FIGS, name), encoding="utf-8") as f:
            svg = f.read()
        texts = re.findall(r">([^<>]+)</text>", svg)
        check(f"{name} value labels", all(l in texts for l in labels), [t for t in texts if t[-1:] in "%p"])
        xs = {m for m in re.findall(r'<rect x="([\d.]+)" y="[\d.]+" width="[\d.]+" height="48"', svg)}
        check(f"{name} bars share one zero-origin baseline", len(xs) <= 1 and "0" in texts, xs)
        check(f"{name} no error bars", "errorbar" not in svg and svg.count("<line") == len(
            re.findall(r'stroke="#e1e5ea"', svg)) + 2)
    # determinism: regenerate in memory by re-running main into a temp dir copy
    import shutil
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        for f in ("generate.py", "published-data.json", "fixtures.json"):
            shutil.copy(os.path.join(FIGS, f), td)
        spec2 = importlib.util.spec_from_file_location("lec12_generate_tmp", os.path.join(td, "generate.py"))
        g2 = importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(g2)
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            g2.main()
        same = all(open(os.path.join(td, n), "rb").read() == open(os.path.join(FIGS, n), "rb").read()
                   for n in svgvals)
        produced = sorted(x for x in os.listdir(td) if x.endswith(".svg"))
    check("generator deterministic and reproduces committed SVGs", same)
    check("generator writes only its five SVGs", produced == sorted(svgvals), produced)


def hashes():
    with open(os.path.join(FIGS, "SOURCES.md"), encoding="utf-8") as f:
        src = f.read()
    for name in ("obermeyer-fig1a.png", "compas-fpr.png", "compas-decile.png", "hardt-eo-region.png",
                 "gender-overall.svg", "gender-subgroups.svg", "fico-profit.svg", "fairstress-gap.svg",
                 "care-simulation.svg"):
        row = [l for l in src.splitlines() if l.startswith(f"| `{name}`")]
        rec = re.findall(r"`([0-9a-f]{64})`", row[0]) if row else []
        with open(os.path.join(FIGS, name), "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        check(f"SOURCES hash {name}", rec and rec[-1] == h, h[:12])


SEQ = [
    ("S01", "Fairness needs a decision", "0.5"), ("S74", "The same score can serve different goals", "1"),
    ("S08", "Choose what the label should mean", "1"), ("S04a", "The same score hid greater need", "2"),
    ("S04b", "Less spending can understate need", "1.5"), ("S10", "Race was absent; disparity remained", "1"),
    ("S06", "Check the people and the label", "1"), ("S20a", "Choose whom the comparison includes", "1"),
    ("S47a", "One overall error hides the spread", "1"), ("S47b", "The intersectional errors were unequal", "1.5"),
    ("S12a", "Approval is a decision, not repayment", "1"), ("S12b", "Denial hides the repayment outcome", "1.5"),
    ("S13a", "Selection counts all applicants", "1.5"), ("S13b", "Opportunity counts would-repay applicants", "1.5"),
    ("S13c", "False positives count would-not-repay applicants", "1.5"), ("S13d", "Precision counts the approved", "1.5"),
    ("S14", "Demographic parity matches selection", "1.5"), ("S15", "Equal opportunity matches positive access", "1.5"),
    ("S16", "Equalized odds matches both outcome groups", "1.5"), ("S18", "A calibrated score describes a group", "1"),
    ("S19a", "Calibrated groups can have different mixtures", "1.5"),
    ("S19b", "One cutoff selects different score mixtures", "1.5"),
    ("S81", "Calibration does not guarantee equal precision", "1.5"),
    ("S23a", "COMPAS linked a score to later records", "1.5"), ("S24", "False-positive rates differed at the cutoff", "2"),
    ("S26a", "Same-decile outcomes were broadly similar", "1.5"), ("S28", "Rearrest is not offending", "1"),
    ("S29", "Base rate counts the whole group", "1"), ("S32a", "The new score buckets are calibrated", "2"),
    ("S32b", "Equal precision leaves unequal errors", "2"), ("S30", "These three rate matches have conditions", "2"),
    ("S82", "Equal base rates can permit the match", "1"), ("S34", "Choose the harm before the rate", "1"),
    ("S36", "Change the object you can control", "1"), ("S37", "Weight changes influence, not the label", "1.5"),
    ("S38a", "The unweighted table has different label rates", "1"),
    ("S38b", "Weighted mass balances this training table", "1.5"),
    ("S40a", "A constraint changes the training costs", "1.5"), ("S40b", "Violations guide the next fit", "1.5"),
    ("S75", "Opposite gaps can cancel in expectation", "1.5"), ("S83", "Same-direction gaps cannot cancel", "1"),
    ("S42", "Thresholds change decisions, not scores", "2"), ("S43b", "One modeled objective has different costs", "1.5"),
    ("S45", "Parity does not validate the label", "1"), ("S85", "A 2026 audit tests decision stability", "1.5"),
    ("S86", "Hold the task facts fixed", "1.5"), ("S87", "Count only the eligible paired cases", "1.5"),
    ("S88", "Measured flip gaps grew with explicit cues", "2"), ("S89", "This equality test does not settle equity", "1"),
    ("S90", "An empty denominator is not fairness", "1"), ("S54a", "Fix the target before celebrating parity", "1"),
    ("S54b", "A simulation changed who was selected", "1.5"), ("S91", "Forty seats require an explicit goal", "1.5"),
    ("S92", "The missed-opportunity gap is measurable here", "1.5"),
    ("S93", "The chosen constraint changes the winner", "2.5"), ("S94", "Pilot parity did not equal completion", "2"),
    ("S95", "Hold rollout until the evidence fits the goal", "1"), ("S56", "Name the goal and denominator", "0.5"),
]


def strip(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("&amp;", "&").replace("&nbsp;", " ").replace("&#39;", "'").replace("&rsquo;", "’")
    return re.sub(r"\s+", " ", s).strip()


def deck():
    with open(MAIN, encoding="utf-8") as f:
        main = f.read()
    with open(NOTE, encoding="utf-8") as f:
        note = f.read()
    frames = re.split(r'(?=<div class="slide[ "][^>]*data-slide-id=)', main)[1:]
    got = []
    for fr in frames:
        sid = re.search(r'data-slide-id="([^"]+)"', fr).group(1)
        h = re.search(r"<h([12])[^>]*>(.*?)</h\1>", fr, re.S)
        got.append((sid, strip(h.group(2)) if h else ""))
    arts = re.findall(r'<article[^>]*data-slide-id="([^"]+)"[^>]*>(.*?)</article>', note, re.S)
    mins = {}
    for sid, body in arts:
        m = re.search(r'class="msg"[^>]*>.*?\((\d+(?:\.\d+)?) min', body, re.S)
        mins[sid] = m.group(1) if m else None
    want_ids = [s for s, _, _ in SEQ]
    check("deck main ID order == plan 58", [g[0] for g in got] == want_ids,
          f"{len(got)} frames; first mismatch at {next((i for i, (a, b) in enumerate(zip([g[0] for g in got], want_ids)) if a != b), min(len(got), 58))}")
    check("note article order == plan 58", [a[0] for a in arts] == want_ids, f"{len(arts)} articles")
    title = dict(got)
    bad_h = [s for s, t, _ in SEQ if title.get(s) != t]
    check("main headings == plan", not bad_h, bad_h[:8])
    bad_m = [s for s, _, m in SEQ if mins.get(s) is None or Fr(mins[s]) != Fr(m)]
    check("note minutes == plan", not bad_m, bad_m[:8])
    total = sum(Fr(m) for m in mins.values() if m) if mins else 0
    check("note minutes total 80", total == 80, float(total))
    for i, (a, b, mins_) in enumerate((("S01", "S47b", 11.5), ("S12a", "S81", 18.5), ("S23a", "S34", 15),
                                       ("S36", "S45", 15), ("S85", "S90", 8.5), ("S54a", "S56", 11.5))):
        ia, ib = want_ids.index(a), want_ids.index(b)
        s = sum(Fr(m) for _, _, m in SEQ[ia:ib + 1])
        present = all(mins.get(x) is not None for x in want_ids[ia:ib + 1])
        got_s = sum(Fr(mins[x]) for x in want_ids[ia:ib + 1] if mins.get(x)) if present else None
        check(f"block P{i + 1} {a}-{b} minutes {mins_}", s == Fr(str(mins_)) and got_s == s,
              float(got_s) if got_s is not None else "missing")


def main():
    fixtures()
    published()
    hashes()
    if "--assets-only" not in sys.argv:
        deck()
    fails = [r for r in RESULTS if not r[1]]
    for name, ok, detail in RESULTS:
        print(("PASS " if ok else "FAIL ") + name + ("" if ok or detail == "" else f"  [{detail}]"))
    print(f"\n{len(RESULTS) - len(fails)}/{len(RESULTS)} checks passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
