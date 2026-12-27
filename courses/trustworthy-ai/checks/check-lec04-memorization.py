#!/usr/bin/env python3
"""Consistency checks for Trustworthy AI Lecture 4 (memorization).

Run: python3 courses/trustworthy-ai/checks/check-lec04-memorization.py
Stdlib only. Exits 1 on any failure.

Checks:
  1. chart-data.json source constants: values, ordering, bounds, percent conversions.
  2. Toy fixtures (illustrative): normalization, canary rank and exposure.
  3. Subset-bound fixture: token Levenshtein distances, nested events, lower bounds.
  4. Main deck / speaker note: frame count, ID and title parity, 80-minute total and block totals.
  5. Required distinction strings in the main deck, note and tech supplement.
"""
import html
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)
DATA = os.path.join(COURSE, "figs", "lec04-memorization", "chart-data.json")
MAIN = os.path.join(COURSE, "lec04-memorization.html")
NOTE = os.path.join(COURSE, "lec04-memorization-note.html")
TECH = os.path.join(COURSE, "lec04tech.html")

FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def lev(a, b):
    """Token Levenshtein distance (unit-cost insert, delete, substitute)."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


# 1. Source constants ---------------------------------------------------------
d = json.loads(read(DATA))

lee = d["E07_lee2022_table4"]
check(lee["variants"] == ["Original", "NearDup", "ExactSubstr"], "Lee variant order")
check(lee["values_percent"] == [1.926, 0.189, 0.138], "Lee Table 4 one-epoch values")
v = lee["values_percent"]
check(v[0] > v[1] > v[2] > 0, "Lee values must decrease Original > NearDup > ExactSubstr > 0")
check(all(0 <= x <= 2.0 for x in v), "Lee values must fit the 0-2.0% chart axis")
check(lee["setting"] == {"epochs": 1, "prompting": "unprompted", "sequences": 100000,
                         "max_tokens_per_sequence": 512, "match_criterion_tokens": 50}, "Lee setting")

nv = d["E09_near_verbatim"]
for k, want in [("n_sequences", 10000), ("prefix_tokens", 50), ("suffix_tokens", 50), ("edits_exact", 0),
                ("edits_max", 5), ("risk_threshold", 0.001), ("beam_width", 20), ("decoder_top_k", 40),
                ("rate_exact_percent", 1.42), ("rate_5edits_percent", 2.57)]:
    check(nv[k] == want, f"near-verbatim {k}")
check(nv["rate_exact_percent"] < nv["rate_5edits_percent"], "near-verbatim: wider rule must not lower the rate")

fp = d["E10_first_principles"]
n = fp["n_per_group"]
check(n == 5000, "matched controls n per group")
ar = fp["our_arithmetic"]
for cnt, rate in [("member_count_10tok", "observed_member_rate_10tok_percent"),
                  ("control_count_10tok", "observed_control_rate_10tok_percent"),
                  ("member_count_50tok", "observed_member_rate_50tok_percent"),
                  ("control_count_50tok", "observed_control_rate_50tok_percent")]:
    check(close(100 * ar[cnt] / n, fp[rate]), f"count conversion {cnt}/{n} != {fp[rate]}%")
check((ar["member_count_10tok"], ar["control_count_10tok"], ar["member_count_50tok"], ar["control_count_50tok"])
      == (377, 91, 37, 1), "matched-control counts")
# Observed control rates and certified levels are different kinds of number; keep both, never equal.
check(fp["certified_fpr_10tok_percent"] == 1.84 and fp["certified_fpr_50tok_percent"] == 0.04, "certified levels")
check(fp["observed_control_rate_10tok_percent"] != fp["certified_fpr_10tok_percent"], "observed vs certified (10)")
check(fp["observed_control_rate_50tok_percent"] != fp["certified_fpr_50tok_percent"], "observed vs certified (50)")

g2 = d["E04_gpt2"]
check((g2["confirmed"], g2["selected_candidates"]) == (604, 1800), "GPT-2 604 of 1,800")
check(close(round(100 * g2["confirmed"] / g2["selected_candidates"], 1),
            g2["our_arithmetic"]["confirmed_share_of_selected_percent"]), "GPT-2 share arithmetic")

sd = d["E06_diffusion"]
check((sd["generations"], sd["met_criterion"], sd["additional_manual"]) == (175000000, 94, 13), "diffusion counts")

bk = d["E11_books"]
check((bk["nv_recall_percent"], bk["best_of_n"], bk["control_book_published"]) == (95.8, 258, "2025-07-31"),
      "books study constants")

# 2. Toy fixtures (illustrative) ----------------------------------------------
toy = d["E18_toys"]
qa, qb = toy["Q_A"], toy["Q_B"]
for name, q in [("Q_A", qa), ("Q_B", qb)]:
    check(all(x >= 0 for x in q) and close(sum(q), 1.0), f"{name} must be a normalized law")


def rank(q_in_r, target=0):
    """Rank of the target among the candidates in R: count at least as likely, ties included."""
    return sum(1 for x in q_in_r if x >= q_in_r[target])


N = toy["canary"]["N"]
for name, q in [("Q_A", qa), ("Q_B", qb)]:
    r = rank(q[:N])
    check(r == toy["canary"]["rank"], f"{name}: planted candidate must rank first")
    check(close(math.log2(N) - math.log2(r), toy["canary"]["exposure_bits"]), f"{name}: exposure 2 bits")
check(close(qa[0], 0.04) and close(qb[0], 0.40), "one-draw probabilities .04 vs .40")
check(rank([0.2, 0.2, 0.1, 0.1]) == 2, "rank counts ties")

# 3. Subset-bound fixture ------------------------------------------------------
fx = d["E20_fixture"]
target = fx["target"].split()
outs = fx["outputs"]
check(len(set(outs)) == len(outs) and all(len(u.split()) == 4 for u in outs), "fixture outputs distinct, length 4")
check(close(sum(outs.values()), 1.0) and all(x >= 0 for x in outs.values()), "fixture masses normalized")
for u, dist in fx["distances"].items():
    check(lev(u.split(), target) == dist, f"Levenshtein({u}) == {dist}")
check(lev("A X C D".split(), target) == 1, "toy A X C D is one edit from A B C D")
subset = set(fx["subset"])
check(subset <= set(outs), "subset inside output space")
prev_full = -1.0
for b in (0, 1, 2):
    full = sum(p for u, p in outs.items() if lev(u.split(), target) <= b)
    part = sum(p for u, p in outs.items() if u in subset and lev(u.split(), target) <= b)
    check(close(full, fx["full_sums"][str(b)]), f"full event mass b={b}")
    check(close(part, fx["subset_sums"][str(b)]), f"subset sum b={b}")
    check(part <= full + 1e-12, f"subset bound b={b}")
    check(full >= prev_full, f"nested events nondecreasing at b={b}")
    prev_full = full

# 4. Main deck and note parity --------------------------------------------------
main, note, tech = read(MAIN), read(NOTE), read(TECH)


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


main_slides = re.findall(r'<div class="slide[^"]*" data-slide-id="([^"]+)">\s*(?:<img[^>]*>\s*)?(?:<div class="pill[^>]*>.*?</div>\s*)?<h[12][^>]*>(.*?)</h[12]>', main, re.S)
check(len(re.findall(r'<div class="slide[ "]', main)) == 56, "main deck must have 56 frames")
check(len(main_slides) == 56, f"main: parsed {len(main_slides)} titled frames, want 56")
check("1 / 56" in main, "main slide-num 1 / 56")
check(main.count(" active\"") + main.count(" active ") == 1, "main: exactly one active frame")
note_arts = re.findall(r'<article data-slide-id="([^"]+)">\s*<h2>(.*?)</h2>', note, re.S)
check([i for i, _ in main_slides] == [i for i, _ in note_arts], "main and note IDs must match in order")
for (i, t), (j, h) in zip(main_slides, note_arts):
    check(strip(t) == strip(h), f"{i}: note h2 '{strip(h)}' != slide title '{strip(t)}'")
mins = [float(m) for m in re.findall(r'Message:</span> \(([\d.]+) min\)', note)]
check(len(mins) == 56 and close(sum(mins), 80.0), f"note minutes must sum to 80 (got {sum(mins)})")
ids = [i for i, _ in note_arts]
blocks = [("A", "S01", "S16", 11), ("B", "S08a", "S67", 14), ("C", "S10", "S34b", 13),
          ("D", "S29a", "S68", 15), ("E", "S19a", "S40b", 14), ("F", "S49", "S65", 13)]
if len(mins) == len(ids):
    for name, a, b, want in blocks:
        if a in ids and b in ids:
            got = sum(mins[ids.index(a):ids.index(b) + 1])
            check(close(got, want), f"block {name} minutes {got} != {want}")
        else:
            check(False, f"block {name} boundary IDs missing")
retired = ["S02", "S03", "S04", "S11", "S17", "S18", "S20", "S21", "S22", "S24", "S25", "S27", "S28",
           "S35", "S36", "S37", "S38", "S39", "S41", "S42", "S43", "S44", "S45", "S46", "S47", "S48",
           "S56", "S60", "S61", "S62", "S63", "S64"]
check(not set(retired) & set(ids), "retired main IDs reused")
tech_ids = re.findall(r'data-slide-id="([^"]+)"', tech)
check(tech_ids == ["S01", "S02", "S03", "S05", "S06", "S16", "S17", "S11a", "S11b", "S12", "S12b", "S12c", "S13a", "S13b",
                   "S14", "S15"], "tech ID sequence")
check("1 / 16" in tech, "tech slide-num 1 / 16")

# 5. Required distinctions ---------------------------------------------------------
for label, text, needles in [
    ("main", main, ["Rank Is Not Leak Probability", "not a per-query chance", "1.42%", "2.57%",
                    "604", "1,800", "not a legal verdict", "not a zero-risk certificate"]),
    ("note", note, ["not 258 complete-book trials", "31 July 2025", "lower bounds", "0.61%",
                    "does not identify which individual member", "377/5000 = 7.54%", "one epoch"]),
    ("tech", tech, ["our arithmetic", "not the certified 1.84% level", "is no upper bound",
                    "not the probability of being generated", "Toy laws, not trained-model data"]),
]:
    plain = html.unescape(re.sub(r"<[^>]+>", " ", text))
    plain = re.sub(r"\s+", " ", plain)
    for s in needles:
        check(s in plain, f"{label}: missing required phrase '{s}'")
for label, text in [("main", main), ("tech", tech)]:
    for m in re.findall(r"\$[^$]*\$", text):
        check("<" not in m, f"{label}: raw '<' inside math: {m[:40]}")

if FAILS:
    print(f"FAIL ({len(FAILS)})")
    for f in FAILS:
        print("  -", f)
    sys.exit(1)
print("OK: lec04 data, toy fixtures, subset bound, main/note parity (56 frames, 80.0 min), tech IDs, distinctions")
