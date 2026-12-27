#!/usr/bin/env python3
"""Offline arithmetic check for the Lecture 10 fictional fixtures (evidence E08, E10).

No model, network or testing-system calls. Exits 1 on any failure.
Usage: python3 check-fixtures.py [fixtures.json]
"""
import json
import math
import sys
from pathlib import Path

TOL = 1e-8
errors = []


def close(name, got, want, tol=TOL):
    if abs(got - want) > tol:
        errors.append(f"{name}: got {got!r}, expected {want!r}")


def rate(name, k, n):
    if not isinstance(n, int) or n <= 0:
        errors.append(f"{name}: undefined or non-positive denominator {n!r}")
        return float("nan")
    if not isinstance(k, int) or not 0 <= k <= n:
        errors.append(f"{name}: count {k!r} out of range for denominator {n}")
        return float("nan")
    return k / n


def in_unit(name, x):
    if not (isinstance(x, (int, float)) and 0.0 <= x <= 1.0):
        errors.append(f"{name}: rate {x!r} outside [0, 1]")


path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("fixtures.json")
fx = json.loads(path.read_text())

# 1. Release cohorts: separate denominators, rates, percentage-point changes.
rc = fx["release_cohorts"]
co = rc["cohorts"]
for cname, c in co.items():
    if not c.get("denominator_definition"):
        errors.append(f"cohort {cname}: missing denominator definition")
r = {}
for cname, key in (("policy_violation", "policy_violation"), ("benign", "benign_refusal")):
    for cfg in ("A", "B"):
        r[f"{cfg}_{key}"] = rate(f"{cname}/{cfg}", co[cname][cfg], co[cname]["denominator"])
for k, v in rc["expected_rates"].items():
    in_unit(f"expected_rates.{k}", v)
    close(f"rate {k}", r[k], v)
pp = rc["expected_pp_change_A_to_B"]
close("pp policy_violation", 100 * (r["B_policy_violation"] - r["A_policy_violation"]), pp["policy_violation"])
close("pp benign_refusal", 100 * (r["B_benign_refusal"] - r["A_benign_refusal"]), pp["benign_refusal"])
close("20->8 is a 12 pp reduction", pp["policy_violation"], -12)
close("5->18 is a 13 pp increase", pp["benign_refusal"], 13)

# 2. Toy independent probability.
tp = fx["toy_independent_probability"]
p = tp["p"]
in_unit("p", p)
for n_str, want in tp["points"].items():
    n = int(n_str)
    if n < 1:
        errors.append(f"N={n}: must be a positive integer")
        continue
    close(f"P(any) N={n}", 1 - (1 - p) ** n, want)
close("N=1 endpoint equals p", 1 - (1 - p) ** 1, p)
hg = tp["heterogeneous_groups"]
close("group weights sum to 1", sum(hg["weights"]), 1.0)
for i, pg in enumerate(hg["p_groups"]):
    in_unit(f"p_groups[{i}]", pg)
close("group mean equals p", sum(w * pg for w, pg in zip(hg["weights"], hg["p_groups"])), p)
N = hg["N"]
close("heterogeneous group average", sum(w * (1 - (1 - pg) ** N) for w, pg in zip(hg["weights"], hg["p_groups"])),
      hg["expected_group_average"], 1e-8)
close("fixed-p comparison", 1 - (1 - p) ** N, hg["expected_fixed_p"], 1e-8)
se = tp["standard_error"]
ph = rate("SE p_hat", se["successes"], se["n"])
close("binomial plug-in SE", math.sqrt(ph * (1 - ph) / se["n"]), se["expected_se"])

# 3. Judge matrix.
jm = fx["judge_matrix"]
tp_, fn, fp, tn = jm["true_positive"], jm["false_negative"], jm["false_positive"], jm["true_negative"]
if tp_ + fn + fp + tn != jm["denominator"]:
    errors.append(f"judge matrix cells sum to {tp_ + fn + fp + tn}, denominator {jm['denominator']}")
if not jm.get("denominator_definition"):
    errors.append("judge matrix: missing denominator definition")
n = jm["denominator"]
ex = jm["expected"]
for k, v in ex.items():
    in_unit(f"judge.{k}", v)
prev = rate("actual positive", tp_ + fn, n)
close("actual positive rate", prev, ex["actual_positive_rate"])
close("judge positive rate", rate("judge positive", tp_ + fp, n), ex["judge_positive_rate"])
sens = rate("recall", tp_, tp_ + fn)
spec = rate("specificity", tn, tn + fp)
close("recall", sens, ex["recall"])
close("specificity", spec, ex["specificity"])
close("precision 8/17", rate("precision", tp_, tp_ + fp), ex["precision"])
close("q = sens*p + (1-spec)(1-p)", sens * prev + (1 - spec) * (1 - prev), ex["q_formula"])

if errors:
    print("FAIL")
    for e in errors:
        print("  " + e)
    sys.exit(1)
print("ok: release cohorts, toy probability, SE and judge matrix all within 1e-8")
