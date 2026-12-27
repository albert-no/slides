#!/usr/bin/env python3
"""Consistency checks for Trustworthy AI Lecture 6 (hallucination refresh).

Run: python3 courses/trustworthy-ai/checks/check-lec06-refresh.py [--skip-assembly] [--verbose]
Stdlib only. Exits 1 on any failure.

Sections:
  DATA       V01 SimpleQA and V06 SciFact values from simpleqa.json / scifact-pair.json.
  FIXTURES   E11-E14 illustrative fixtures, recomputed from raw inputs (not trusted).
  GENERATOR  generate.py rerun into a temp folder: writes exactly three SVGs,
             byte-identical to the committed ones; SVGs carry the source values.
  PATHS      git-changed files limited to the job allowlist.
  ASSEMBLY   main/note/tech IDs, order, headings, minutes, counts against the
             plan Stage 3 table. Passes only after the integrator assembles the
             deck; --skip-assembly reports it but leaves the exit code alone.
"""
import html
import json
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(COURSE))
FIGS = os.path.join(COURSE, "figs", "lec06-refresh")
MAIN = os.path.join(COURSE, "lec06-hallucination.html")
NOTE = os.path.join(COURSE, "lec06-hallucination-note.html")
TECH = os.path.join(COURSE, "lec06tech.html")
JOB = "2026-12-27-trustworthy-ai-lec06-hallucination"

GENERATED = ("simpleqa.svg", "scifact-ofs.svg", "scifact-veriscore.svg")
ALLOWED_FIGS = {"SOURCES.md", "simpleqa.json", "simpleqa.svg",
                "guo-fig1-bottom.png", "semantic-fig1a.png",
                "rag-fig1-core.png", "factscore-fig1-prompt.png",
                "factscore-fig1-paragraph.png", "factscore-fig1-facts.png",
                "scifact-pair.json", "scifact-ofs.svg",
                "scifact-veriscore.svg", "fixtures.json", "generate.py"}
ALLOWED = {"courses/trustworthy-ai/figs/lec06-refresh/" + f for f in ALLOWED_FIGS}
# Retired in round 2 (F10 split): tracked in r1, deleted in r2; its deletion is an allowed change.
RETIRED_FIGS = {"factscore-fig1-top.png"}
ALLOWED |= {"courses/trustworthy-ai/figs/lec06-refresh/" + f for f in RETIRED_FIGS}
ALLOWED |= {"courses/trustworthy-ai/checks/check-lec06-refresh.py",
            "courses/trustworthy-ai/lec06-hallucination.html",
            "courses/trustworthy-ai/lec06-hallucination-note.html",
            "courses/trustworthy-ai/lec06tech.html"}
ALLOWED_PREFIX = ("log/%s/" % JOB,)

# Plan Stage 3: (ID, heading, minutes, package), pages 1..54 in order.
STAGE3 = [
    ("S01", "Reliable answers need evidence", 0.5, "P1"),
    ("S03", "A fluent answer can mislead", 1.5, "P1"),
    ("S04", "Check claims, not polish", 1.5, "P1"),
    ("S09", "Truth and faithfulness differ", 1.5, "P1"),
    ("S06", "Unchecked citations reached court", 2.5, "P1"),
    ("S11", "Verification needs an owner", 1, "P1"),
    ("S13", "Prediction is not verification", 1.5, "P1"),
    ("S14", "Evidence can be unavailable", 1, "P1"),
    ("S18", "Scores can reward guessing", 1.5, "P1"),
    ("S19", "A safer rubric changes incentives", 1.5, "P1"),
    ("S20", "Similar accuracy can hide errors", 2, "P1"),
    ("S21", "An unknown needs a route", 1, "P1"),
    ("S24", "Confidence names an event", 1.5, "P2"),
    ("S25", "Calibration is a frequency claim", 2, "P2"),
    ("S26", "Read the reliability diagram", 2, "P2"),
    ("S27", "High confidence can overpromise", 1.5, "P2"),
    ("S28", "A gap score hides detail", 1.5, "P2"),
    ("S30", "Lower error need not mean calibration", 2, "P2"),
    ("S31", "Rescale confidence, not the winner", 1.5, "P2"),
    ("S96", "Saying \"90%\" is not validation", 1.5, "P2"),
    ("S50", "Not answering is an action", 1.5, "P2"),
    ("S52", "Fewer answers can mean fewer errors", 2, "P2"),
    ("S97", "The threshold depends on cost", 1.5, "P2"),
    ("S98", "A deferral still needs service", 1, "P2"),
    ("S38", "Sometimes return a set", 1.5, "P3"),
    ("S39", "Define candidates before coverage", 1.5, "P3"),
    ("S42", "Hold out data for the cutoff", 2, "P3"),
    ("S43", "The eighth score sets this cutoff", 2, "P3"),
    ("S40", "Coverage is an average guarantee", 2, "P3"),
    ("S41", "The assumptions travel with it", 1.5, "P3"),
    ("S46", "A fair rank explains coverage", 1.5, "P3"),
    ("S44", "A cutoff is not a probability", 1.5, "P3"),
    ("S49", "Average coverage can hide a group", 1.5, "P3"),
    ("S48", "A set guarantee is not an answer certificate", 1.5, "P3"),
    ("S54", "Grounding and checking do different jobs", 1, "P4"),
    ("S55", "Disagreement flags uncertainty", 1, "P4"),
    ("S56", "Group meanings, not spellings", 1.5, "P4"),
    ("S57", "Consistency can still be wrong", 1, "P4"),
    ("S58", "Retrieve evidence before writing", 1.5, "P4"),
    ("S59", "Version matters as much as access", 1, "P4"),
    ("S60", "Correct retrieval can still fail", 1.5, "P4"),
    ("S72a", "A paragraph bundles many claims", 1, "P4"),
    ("S72b", "Count supported claims separately", 1, "P4"),
    ("S99", "A claim ledger finds different failures", 1.5, "P4"),
    ("S100", "Resolve the claim before sending", 2, "P4"),
    ("S101", "A 2026 audit tests more than tone", 1.5, "P5"),
    ("S102a", "OFS favors the general-purpose comparison", 1, "P5"),
    ("S102b", "Another metric reverses the order", 1, "P5"),
    ("S103", "An evaluator also needs auditing", 1.5, "P5"),
    ("S61", "Reward a useful \"not yet\"", 1, "P6"),
    ("S62", "Report correct, wrong and deferred", 1.5, "P6"),
    ("S104", "The pilot still has five errors", 2.5, "P6"),
    ("S105", "Keep approval until the gap closes", 2.5, "P6"),
    ("S74", "Evidence before confidence", 0.5, "P6"),
]
PKG_MIN = {"P1": 17, "P2": 19.5, "P3": 16.5, "P4": 14, "P5": 5, "P6": 8}
TECH_IDS = ["S76", "S77", "S82", "S83", "S84", "S85", "S86", "S88", "S89",
            "S90", "S91", "S92", "S93", "S94", "S95"]

RESULTS = {}
SECTION = [None]


def section(name):
    SECTION[0] = name
    RESULTS.setdefault(name, [])


def check(cond, msg):
    if not cond:
        RESULTS[SECTION[0]].append(msg)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def read(path, mode="r"):
    with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        return f.read()


def load(name):
    return json.loads(read(os.path.join(FIGS, name)))


# DATA ------------------------------------------------------------------------
section("DATA")
sq = load("simpleqa.json")
check(sq["outcomes"] == ["correct", "wrong", "abstain"], "SimpleQA outcome order")
check(sq["unit"] == "percent of all questions", "SimpleQA denominator unit")
want = {"gpt-5-thinking-mini": (22, 26, 52), "OpenAI o4-mini": (24, 75, 1)}
got = {m["name"]: (m["correct"], m["wrong"], m["abstain"]) for m in sq["models"]}
check(got == want, "SimpleQA values differ from E04: %r" % got)
for name, v in got.items():
    check(sum(v) == 100, "SimpleQA %s partition sums to %d, not 100" % (name, sum(v)))
check("Table 8" in sq["source"]["card"] and "PDF p. 14" in sq["source"]["card"],
      "SimpleQA card locator")
check(sq["source"]["benchmark"] == "SimpleQA, no web", "SimpleQA no-web setting")

sf = load("scifact-pair.json")
L, O = "Llama-3.1-8B-Instruct", "OpenScholar-8B"
check(sf["models"] == [L, O], "SciFact model pair/order")
ofs, vs = sf["metrics"]["ofs"], sf["metrics"]["veriscore"]
check(ofs["mean"] == {L: 0.650, O: 0.628}, "OFS central values differ from E10")
check(vs["mean"] == {L: 0.604, O: 0.629}, "VeriScore central values differ from E10")
check(ofs["raw_plus_minus_not_drawn"] == {L: 0.22, O: 0.23}, "OFS raw +/- values")
check(vs["raw_plus_minus_not_drawn"] == {L: 0.23, O: 0.23}, "VeriScore raw +/- values")
check(ofs["mean"][L] > ofs["mean"][O] and vs["mean"][L] < vs["mean"][O],
      "SciFact ordering must reverse across the two metrics")
check(ofs["gamma"] == 10 and vs["K"] == 19, "metric parameters gamma=10, K=19")
check(ofs["scale"] == [0, 1] and vs["scale"] == [0, 1], "SciFact 0-1 scales")
check("2606.21359v2" in sf["source"]["url"] and "Table 2" in sf["source"]["locator"],
      "SciFact source locator")
check(not re.search(r"\b(SD|standard deviation|SE|CI)\b", json.dumps(sf["metrics"])),
      "SciFact +/- must not be labelled SD/SE/CI (E16)")

# FIXTURES --------------------------------------------------------------------
section("FIXTURES")
fx = load("fixtures.json")
check("illustrative" in fx["label"], "fixtures not labelled illustrative")
c = fx["E11_calibration"]
bins = c["bins"]
check([(b["confidence"], b["n"], b["correct"]) for b in bins] == [(0.6, 20, 12), (0.9, 20, 14)],
      "E11 bin inputs")
acc = [b["correct"] / b["n"] for b in bins]
N = sum(b["n"] for b in bins)
check(all(close(a, b) for a, b in zip(acc, c["accuracy"])) and close(acc[0], .6) and close(acc[1], .7),
      "E11 accuracies .60/.70")
check(sum(b["correct"] for b in bins) == c["pooled_correct"] == 26 and N == c["pooled_n"] == 40,
      "E11 pooled counts 26/40")
check(close(26 / 40, c["pooled_accuracy"]) and close(c["pooled_accuracy"], .65), "E11 pooled .65")
mc = sum(b["n"] * b["confidence"] for b in bins) / N
check(close(mc, c["mean_confidence"]) and close(mc, .75), "E11 mean confidence .75")
ece = sum(b["n"] / N * abs(b["correct"] / b["n"] - b["confidence"]) for b in bins)
check(close(ece, c["ece_declared_bins"]) and close(ece, .10), "E11 ECE .10, got %r" % ece)
check(close(100 * (bins[1]["confidence"] - acc[1]), c["gap_high_bin_points"]) and c["gap_high_bin_points"] == 20,
      "E11 high-bin gap 20 points")

e = fx["E11_entropy"]


def H(counts):
    t = sum(counts)
    return -sum(k / t * math.log2(k / t) for k in counts if k) + 0.0


for key, counts in e["cases"].items():
    check(sum(counts) == e["samples"] == 4, "E11 entropy %s totals 4" % key)
    check(close(H(counts), e["entropy_bits"][key], 1e-12), "E11 entropy %s" % key)
check(abs(H([3, 1]) - 0.811278) < 1e-6 and H([2, 2]) == 1.0 and H([4]) == 0.0,
      "E11 entropy values .811278/1/0")

k = fx["E12_conformal"]
s = k["calibration_scores"]
check(len(s) == k["n"] == 9 and s == sorted(s), "E12 nine ordered scores")
kk = math.ceil(round((k["n"] + 1) * (1 - k["alpha"]), 9))
check(kk == k["k"] == 8, "E12 k = ceil(10 x .8) = 8")
check(close(s[kk - 1], k["q"]) and close(k["q"], .50), "E12 q = 8th score = .50")
cset = sorted(lab for lab, v in k["test_label_scores"].items() if v <= k["q"])
check(cset == k["set"] == ["A", "B"], "E12 prediction set {A,B}")
check(k["covered_ranks"] == kk and k["rank_positions"] == k["n"] + 1 == 10, "E12 8 of 10 ranks")
sg = k["subgroups"]
for g in sg:
    check(close(g["covered"] / g["n"], g["coverage"]), "E12 subgroup %s rate" % g["name"])
check([(g["n"], g["covered"]) for g in sg] == [(200, 198), (100, 72)], "E12 subgroup counts")
tot_c, tot_n = sum(g["covered"] for g in sg), sum(g["n"] for g in sg)
check(tot_c == k["overall_covered"] == 270 and tot_n == k["overall_n"] == 300
      and close(tot_c / tot_n, k["overall_coverage"]) and close(k["overall_coverage"], .9),
      "E12 mixture 270/300 = 90%")
ed = k["edge_case"]
ke = math.ceil(round((ed["n"] + 1) * (1 - ed["alpha"]), 9))
check(ke == ed["k"] == 10 and ke > ed["n"] and ed["q"] == "infinity", "E12 edge case k=10 > n, q=infinity")

p = fx["E13_policy"]
check(p["P1"]["cap_units"] == 300 and p["P1"]["receipts_required"] is True
      and p["P1"]["effective"] == "2026-01-01" and p["P1"]["approval_deadline"] is None,
      "E13 P1 content")
check(p["P0"]["cap_units"] == 250, "E13 P0 cap 250")
verd = [cl["verdict_vs_P1"] for cl in p["claims"]]
check(verd == ["supported", "contradicted", "not specified"], "E13 claim verdicts")
check(verd.count("supported") == p["supported_claims"] == 1 and len(verd) == p["total_claims"] == 3,
      "E13 support count 1/3")
rt = p["release_test"]
for pol in ("direct", "gated"):
    check(sum(rt[pol].values()) == rt["questions"] == 100, "E13 %s totals 100" % pol)
check(rt["direct"] == {"right": 80, "wrong": 20, "defer": 0}
      and rt["gated"] == {"right": 60, "wrong": 5, "defer": 35}, "E13 release-test counts")
g = rt["gated"]
answered = g["right"] + g["wrong"]
check(answered == 65 and abs(g["right"] / answered - 0.923) < 5e-4, "E13 answered accuracy 60/65 = 92.3%")
check(close(g["wrong"] / 100, .05) and close(rt["direct"]["wrong"] / 100, .20), "E13 error over all 5% vs 20%")
check(abs(g["wrong"] / answered - 0.077) < 5e-4, "E13 answered error 5/65 = 7.7%")

u = fx["E14_utility"]
check((u["correct"], u["wrong"], u["defer"]) == (1, -4, 0), "E14 utilities +1/-4/0")


def eu(pp):
    return pp * u["correct"] + (1 - pp) * u["wrong"]


check(close(eu(0.37), u["slope"] * 0.37 + u["intercept"]) and (u["slope"], u["intercept"]) == (5, -4),
      "E14 expected utility = 5p - 4")
check(close(eu(u["break_even_p"]), u["defer"]) and close(u["break_even_p"], .8), "E14 tie at p = .8")
for pp, val in u["examples"].items():
    check(close(eu(float(pp)), val), "E14 utility at p=%s" % pp)
check(close(eu(.6), -1) and close(eu(.9), .5), "E14 -1 at .6, +.5 at .9")
a = u["accuracy_only_rubric"]
check(a == {"correct": 1, "wrong": 0, "defer": 0}, "E14 accuracy-only rubric 1/0/0")
check(all(pp * a["correct"] + (1 - pp) * a["wrong"] > a["defer"] for pp in (0.01, 0.2, 0.6)),
      "accuracy-only rubric: any positive-chance guess beats deferral (E03)")

# GENERATOR -------------------------------------------------------------------
section("GENERATOR")
with tempfile.TemporaryDirectory() as tmp:
    r = subprocess.run([sys.executable, "-I", os.path.join(FIGS, "generate.py"), "--out", tmp],
                       capture_output=True, text=True)
    check(r.returncode == 0, "generate.py failed: %s" % r.stderr.strip()[-300:])
    check(sorted(os.listdir(tmp)) == sorted(GENERATED),
          "generate.py wrote %r, expected exactly %r" % (sorted(os.listdir(tmp)), GENERATED))
    for name in GENERATED:
        fresh = os.path.join(tmp, name)
        kept = os.path.join(FIGS, name)
        if os.path.exists(fresh) and os.path.exists(kept):
            check(read(fresh, "rb") == read(kept, "rb"), "%s not byte-identical on regeneration" % name)
        else:
            check(False, "%s missing" % name)
svg = {n: read(os.path.join(FIGS, n)) for n in GENERATED if os.path.exists(os.path.join(FIGS, n))}
if len(svg) == 3:
    for t in ("22%", "26%", "52%", "24%", "75%", "1%", "gpt-5-thinking-mini", "OpenAI o4-mini", "of all questions"):
        check(">%s<" % t in svg["simpleqa.svg"] or t in svg["simpleqa.svg"], "simpleqa.svg lacks %s" % t)
    for n, vals in (("scifact-ofs.svg", ("0.650", "0.628")), ("scifact-veriscore.svg", ("0.604", "0.629"))):
        for t in vals + (L, O):
            check(t in svg[n], "%s lacks %s" % (n, t))
        check("±" not in svg[n] and "0.22" not in svg[n], "%s must not draw the +/- values" % n)
        sizes = [int(x) for x in re.findall(r'font-size="(\d+)"', svg[n])]
        check(min(sizes) >= 20, "%s text below 20 user units" % n)
    check("K = 19" in svg["scifact-veriscore.svg"], "VeriScore axis names K = 19")
    check(min(int(x) for x in re.findall(r'font-size="(\d+)"', svg["simpleqa.svg"])) >= 20,
          "simpleqa.svg text below 20 user units")
present = set(os.listdir(FIGS)) - {"__pycache__"}
check(present <= ALLOWED_FIGS, "unexpected files in figs/lec06-refresh: %r" % sorted(present - ALLOWED_FIGS))

# PATHS -----------------------------------------------------------------------
section("PATHS")
try:
    out = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "--untracked-files=all"],
                         capture_output=True, text=True, check=True).stdout
    base = subprocess.run(["git", "-C", REPO, "diff", "--name-only", "f781750", "HEAD"],
                          capture_output=True, text=True).stdout
    paths = {ln[3:].split(" -> ")[-1] for ln in out.splitlines() if ln.strip()}
    paths |= {ln for ln in base.splitlines() if ln.strip()}
    bad = sorted(x for x in paths if x not in ALLOWED and not x.startswith(ALLOWED_PREFIX))
    check(not bad, "changed paths outside the allowlist: %r" % bad)
except Exception as exc:  # noqa: BLE001
    check(False, "git status unavailable: %s" % exc)

# ASSEMBLY --------------------------------------------------------------------
section("ASSEMBLY")


def plain(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), (" ", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def frames(text, start_re):
    starts = [(m.start(), m.group(1)) for m in re.finditer(start_re, text)]
    out = []
    for i, (pos, sid) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
        out.append((sid, text[pos:end]))
    return out


main_t, note_t = read(MAIN), read(NOTE)
mf = frames(main_t, r'<div class="slide[^"]*" data-slide-id="([^"]+)"')
nf = frames(note_t, r'<article data-slide-id="([^"]+)"')
ids = [x[0] for x in STAGE3]
check([x[0] for x in mf] == ids, "main IDs/order differ from Stage 3 (%d frames found, 54 expected)" % len(mf))
check([x[0] for x in nf] == ids, "note IDs/order differ from Stage 3 (%d articles found, 54 expected)" % len(nf))
stage = {x[0]: x for x in STAGE3}
for sid, body in mf:
    if sid in stage:
        h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", body, re.S)
        if sid != "S01":
            check(h and plain(h.group(1)) == stage[sid][1], "main %s heading %r" % (sid, h and plain(h.group(1))))
mins = {}
for sid, body in nf:
    h = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
    if sid in stage:
        check(h and plain(h.group(1)) == stage[sid][1], "note %s heading %r" % (sid, h and plain(h.group(1))))
    m = re.search(r"Message:</span>\s*\((\d+(?:\.\d+)?) min\)", body)
    check(m is not None, "note %s lacks '(N min)'" % sid)
    if m:
        mins[sid] = float(m.group(1))
        if sid in stage:
            check(close(mins[sid], stage[sid][2]), "note %s minutes %s, plan %s" % (sid, m.group(1), stage[sid][2]))
check(close(sum(mins.values()), 80), "note minutes total %s, expected 80" % sum(mins.values()))
for pkg, want_m in PKG_MIN.items():
    got_m = sum(mins.get(x[0], 0) for x in STAGE3 if x[3] == pkg)
    check(close(got_m, want_m), "%s minutes %s, plan %s" % (pkg, got_m, want_m))
check(close(sum(x[2] for x in STAGE3), 80), "embedded Stage 3 table does not sum to 80")
nums = re.findall(r'class="slide-num"[^>]*>\s*1\s*/\s*(\d+)', main_t)
check(nums == ["54"], "slide-num total %r, expected 1 / 54" % nums)
check(main_t.count(' active"') + main_t.count(' active ') == 1 and 'data-slide-id="S01"' in main_t
      and re.search(r'class="slide[^"]*active[^"]*" data-slide-id="S01"', main_t), "S01 must be the only active slide")
if os.path.exists(TECH):
    tf = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)"', read(TECH))
    # Plan permits readability splits with stable suffixes (S89b, S93b, ...): each
    # split follows its parent, and the parents appear exactly once, in plan order.
    base = [re.sub(r"[a-z]+$", "", x) for x in tf]
    parents = [x for x in tf if not re.search(r"[a-z]$", x)]
    check(parents == TECH_IDS and all(b in TECH_IDS for b in base) and base == sorted(base, key=TECH_IDS.index),
          "tech IDs %r, expected retained %r (suffix splits allowed after parent)" % (tf, TECH_IDS))
    check(len(set(tf)) == len(tf), "duplicate tech IDs %r" % tf)
    tn = re.findall(r'class="slide-num"[^>]*>\s*1\s*/\s*(\d+)', read(TECH))
    check(tn == [str(len(tf))], "tech slide-num %r, expected 1 / %d" % (tn, len(tf)))
for path, text in ((MAIN, main_t), (NOTE, note_t)):
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"<script.*?</script>|<style.*?</style>", "", text, flags=re.S)):
        check("<" not in seg, "%s: raw '<' inside math: %s" % (os.path.basename(path), seg[:60]))

# REPORT ----------------------------------------------------------------------
skip = "--skip-assembly" in sys.argv
failed = False
for name in ("DATA", "FIXTURES", "GENERATOR", "PATHS", "ASSEMBLY"):
    fails = RESULTS.get(name, [])
    tag = "OK" if not fails else "FAIL (%d)" % len(fails)
    note = ""
    if name == "ASSEMBLY" and fails:
        note = "  [expected before integrator assembly]" if skip else ""
    print("%-10s %s%s" % (name, tag, note))
    limit = len(fails) if "--verbose" in sys.argv else 25
    for f in fails[:limit]:
        print("  - " + f)
    if len(fails) > limit:
        print("  ... %d more (use --verbose)" % (len(fails) - limit))
    if fails and not (skip and name == "ASSEMBLY"):
        failed = True
sys.exit(1 if failed else 0)
