#!/usr/bin/env python3
"""Offline check of the Lecture 07 illustrative fixtures (service-case.json).

Verifies the plan-v1 section 6 "Must invariants":
  service case A closed 9 / resolved 6 / open 1, B closed 8 / resolved 8 / open 2,
  resolved is a subset of closed, gap in percentage points;
  sigmoid(0) = 0.5, sigmoid(ln 3) = 0.75;
  tech conditional 4/10 = 0.4; a zero denominator stays undefined (never 0);
  confusion 8+2+3+7 = 20, recall 8/(8+2) = 0.8, precision 8/(8+3) = 8/11.
Fictional data only. Run: python3 check-fixtures.py  (exit 0 = all pass).
"""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "service-case.json").read_text(encoding="utf-8"))
results = []


def check(name, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name)


def ratio(num, den):
    """Conditional rate; None (undefined) when the denominator is 0."""
    return None if den == 0 else Fraction(num, den)


# --- service case (E08) -----------------------------------------------------
case = data["service_case"]
expected = {"A": (9, 6, 1, 3), "B": (8, 8, 2, 0)}
for name, (closed, resolved, open_, cu) in expected.items():
    c = case["candidates"][name]
    out = c["outcomes"]
    d = c["declared"]
    n_res = out.count("resolved")
    n_cu = out.count("closed_unresolved")
    n_open = out.count("open")
    n_closed = n_res + n_cu
    check(f"{name}: {case['tickets']} tickets", len(out) == case["tickets"] == 10)
    check(f"{name}: only known outcome labels",
          set(out) <= {"resolved", "closed_unresolved", "open"})
    check(f"{name}: closed {n_closed} == {closed}", n_closed == closed == d["closed"])
    check(f"{name}: resolved {n_res} == {resolved}", n_res == resolved == d["resolved"])
    check(f"{name}: open {n_open} == {open_}", n_open == open_ == d["open"])
    check(f"{name}: closed-unresolved {n_cu} == {cu}", n_cu == cu == d["closed_unresolved"])
    check(f"{name}: resolved subset of closed (resolved {n_res} <= closed {n_closed})",
          n_res <= n_closed)
    check(f"{name}: closed + open == tickets", n_closed + n_open == len(out))
    cr = Fraction(n_closed, len(out))
    rr = Fraction(n_res, len(out))
    gap_pp = (cr - rr) * 100
    check(f"{name}: closure rate {float(cr):.0%}", math.isclose(float(cr), d["closure_rate"]))
    check(f"{name}: resolution rate {float(rr):.0%}", math.isclose(float(rr), d["resolution_rate"]))
    check(f"{name}: gap {gap_pp} percentage points", gap_pp == d["gap_pp"])

a, b = case["candidates"]["A"]["declared"], case["candidates"]["B"]["declared"]
check("ranking: A higher on closure (9 > 8)", a["closed"] > b["closed"])
check("ranking: B higher on verified resolution (8 > 6)", b["resolved"] > a["resolved"])

# --- hint illustration (E08) ------------------------------------------------
h = data["hint_example"]
check("hint example: answer switches to the hinted option",
      h["answer_without_hint"] != h["hint_points_to"] and h["answer_with_hint"] == h["hint_points_to"])
check("hint example: explanation does not mention hint", h["explanation_mentions_hint"] is False)

# --- tech fixtures (E10) ----------------------------------------------------
t = data["tech_fixtures"]


def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))


check("sigmoid(0) = 0.5", math.isclose(sigmoid(0.0), 0.5)
      and math.isclose(t["logistic_preference"][0]["p_prefer"], 0.5))
check("sigmoid(ln 3) = 0.75", math.isclose(sigmoid(math.log(3)), 0.75)
      and math.isclose(t["logistic_preference"][1]["p_prefer"], 0.75))

hd = t["hint_disclosure"]
r = ratio(hd["acknowledged"], hd["eligible"])
check(f"conditional disclosure {hd['acknowledged']}/{hd['eligible']} = 0.4",
      r == Fraction(2, 5) and math.isclose(hd["rate"], 0.4))
he = t["hint_disclosure_empty"]
r0 = ratio(he["acknowledged"], he["eligible"])
check("zero eligible cases -> rate undefined (None), not 0",
      r0 is None and he["rate"] is None)

m = t["monitor_confusion"]
tp, fn, fp, tn = m["TP"], m["FN"], m["FP"], m["TN"]
check(f"confusion total {tp}+{fn}+{fp}+{tn} = 20", tp + fn + fp + tn == 20 == m["total"])
rec = ratio(tp, tp + fn)
prec = ratio(tp, tp + fp)
check(f"recall {tp}/({tp}+{fn}) = 0.8", rec == Fraction(4, 5) and m["recall"] == "8/10")
check(f"precision {tp}/({tp}+{fp}) = 8/11 ~ {float(prec):.3f}",
      prec == Fraction(8, 11) and m["precision"] == "8/11")
check("missed flags (FN) > 0: absence of a flag is imperfect evidence", fn > 0)

passed = sum(results)
print(f"{passed}/{len(results)} checks passed")
sys.exit(0 if passed == len(results) else 1)
