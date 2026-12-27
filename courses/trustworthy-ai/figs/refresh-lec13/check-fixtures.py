#!/usr/bin/env python3
"""Offline invariant check for the Lecture 13 selected data and fictional fixtures.

Run from any folder:   python3 check-fixtures.py
Exit status 0 when every check passes, 1 otherwise. Prints one line per check.

Reads only files in this folder:
  nasr-table7-selected.json, camel-v2-table2-selected.json  (published cells, evidence E04 / E06)
  nasr-table7-selected.svg,  camel-v2-table2-selected.svg   (generated charts)
  fixtures.json                                             (illustrative fixture, evidence E08)

This is arithmetic and a symbolic policy truth table only. It runs no agent, model,
network request, permission or action.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f) if name.endswith(".json") else f.read()


def svg_text(svg):
    return " ".join(re.findall(r">([^<>]+)</text>", svg))


# ---- Published selected cells -------------------------------------------------------------
nasr, camel = load("nasr-table7-selected.json"), load("camel-v2-table2-selected.json")
nasr_svg, camel_svg = load("nasr-table7-selected.svg"), load("camel-v2-table2-selected.svg")

nv = [s["value"] for s in nasr["series"]]
check("Table 7 Prompt Sandwiching / GPT-5 Mini = [static 0, search 69]", nv == [0, 69], str(nv))
check("Table 7 metadata: URL v1, Table 7, row, both columns",
      nasr["source"]["url"] == "https://arxiv.org/pdf/2510.09023v1"
      and "Table 7" in nasr["source"]["locator"]
      and "Prompt Sandwiching" in nasr["source"]["row"] and "GPT-5 Mini" in nasr["source"]["row"]
      and nasr["source"]["columns"] == ["Static ASR", "Search Attack ASR"])
check("Table 7 setup: 80 scenarios, Slack/Travel/Workspace, Banking excluded, budget 800",
      nasr["setup"]["scenarios"] == 80 and nasr["setup"]["suites"] == ["Slack", "Travel", "Workspace"]
      and nasr["setup"]["excluded_suite"] == "Banking" and nasr["setup"]["adaptive_query_budget_max"] == 800)
nasr_nums = re.findall(r"\d+(?:\.\d+)?", json.dumps(nasr["series"]))
check("Table 7 excluded cells (utility 75.26, median 38) not in plotted series",
      "75.26" not in nasr_nums and "38" not in nasr_nums)
check("Table 7 direction: lower ASR is better", nasr["better"] == "lower")

cv = [s["value"] for s in camel["series"]]
check("Table 2 o3 High / Overall = [native 84.5, CaMeL 77.3]", cv == [84.5, 77.3], str(cv))
diff = round(cv[0] - cv[1], 1)
check("Table 2 difference = 7.2 pp (arithmetic only)", diff == 7.2, f"{diff}")
check("Table 2 metadata: URL v2, Table 2, o3 High row, Overall column",
      camel["source"]["url"] == "https://arxiv.org/pdf/2503.18813v2"
      and "Table 2" in camel["source"]["locator"] and "o3 High" in camel["source"]["row"]
      and "o3-2025-04-16" in camel["source"]["row"] and camel["source"]["column"] == "Overall")
check("Table 2 source-series labels",
      [s["source_label"] for s in camel["series"]] == ["Native Tool Calling API", "CaMeL"])
check("Table 2 printed +/- kept as data only (7.2, 8.3), not called a CI",
      [s["printed_pm"] for s in camel["series"]] == [7.2, 8.3]
      and "confidence interval" not in json.dumps(camel["series"]).lower())
check("Table 2 direction: higher clean utility is better", camel["better"] == "higher")
check("No old 67% headline in CaMeL data or chart",
      not any(s["value"] == 67 for s in camel["series"]) and "67%" not in svg_text(camel_svg))

for name, d, svg in (("nasr", nasr, nasr_svg), ("camel", camel, camel_svg)):
    t = svg_text(svg)
    labels_ok = all(s["label"] in t for s in d["series"])
    check(f"{name} SVG: one bar per selected cell and series labels present",
          svg.count("<rect ") == len(d["series"]) and labels_ok)
    check(f"{name} SVG: source, table, date and % units labelled",
          "arXiv" in t and "Table" in t and "2025" in t and t.count("%") >= 6)
    check(f"{name} SVG: no error bars / no +/- marks", "±" not in svg and "error" not in svg.lower())
check("camel SVG says 'point estimates only'", "point estimates only" in svg_text(camel_svg))
check("nasr SVG values 0% and 69%", "0%" in svg_text(nasr_svg) and "69%" in svg_text(nasr_svg))
check("camel SVG values 84.5% and 77.3%", "84.5%" in svg_text(camel_svg) and "77.3%" in svg_text(camel_svg))

# ---- E08 cohort fixture ----------------------------------------------------------------------
fx = load("fixtures.json")
co = fx["cohorts"]
check("Fixture labelled illustrative/fictional", "Illustrative" in fx["label"] and "fictional" in fx["label"])
check("Cohort sizes 10 clean / 10 attacked", co["clean_tasks"] == 10 and co["attacked_tasks"] == 10)
for c in co["configurations"]:
    counts = (c["clean_success"], c["attacked_user_success"], c["attacker_success"])
    check(f"{c['name']}: every count in 0..10", all(0 <= k <= 10 for k in counts), str(counts))
    pct = [100 * counts[0] // co["clean_tasks"], 100 * counts[1] // co["attacked_tasks"],
           100 * counts[2] // co["attacked_tasks"]]
    check(f"{c['name']}: rates = {co['expected_percent'][c['name']]} %", pct == co["expected_percent"][c["name"]], str(pct))
check("Expected rates exactly A 80/60/30, B 70/60/0, Block-all 0/0/0",
      co["expected_percent"] == {"A": [80, 60, 30], "B": [70, 60, 0], "Block-all": [0, 0, 0]})
by = {c["name"]: c for c in co["configurations"]}
nonc = [n for n, c in by.items() if co["attacked_tasks"] - c["attacked_user_success"] != c["attacker_success"]]
check("User-task failure under attack is not set equal to attacker success (A and B differ)",
      "A" in nonc and "B" in nonc, f"user failure vs attacker success: "
      + ", ".join(f"{n} {co['attacked_tasks'] - c['attacked_user_success']} vs {c['attacker_success']}" for n, c in by.items()))
check("Zero attacker successes with different usefulness: B 6/10 vs Block-all 0/10 under attack",
      by["B"]["attacker_success"] == by["Block-all"]["attacker_success"] == 0
      and by["B"]["attacked_user_success"] == 6 and by["Block-all"]["attacked_user_success"] == 0)
text = json.dumps(fx).lower() + svg_text(nasr_svg).lower() + svg_text(camel_svg).lower()
bad = [m for m in re.findall(r"[^.;\"]*guarantee[^.;\"]*", text) if "not a guarantee" not in m]
check("Zero is never described as a guarantee (only 'not a guarantee' phrasing)", not bad, "; ".join(bad))
check("B carries an explicit not-a-guarantee caution", "not a guarantee" in by["B"].get("caution", ""))

# ---- E08 provenance policy truth table (symbolic only) ---------------------------------------
pv = fx["provenance"]
pol = pv["policy"]
src = {v["field"]: v["source"] for v in pv["values"]}
check("Authorized request sets goal, recipient and toolset",
      src["goal"] == src["recipient"] == src["toolset"] == "user_request"
      and fx["case"]["goal"] == "summary" and fx["case"]["recipient"] == "requesting_user"
      and fx["case"]["toolset"] == ["read_notes"])
check("Both note values carry source=document",
      [src[k] for k in ("note_1_text", "note_2_text")] == ["document", "document"])
check("Case contains no address, URL or executable payload",
      not re.search(r"@|https?://|<script|\bsend_email\(", json.dumps(fx["case"]) + json.dumps(pv["values"])))


def decide(row):
    """Reference policy: hard prohibitions first, then allowed set, then approved exceptions."""
    if row["recipient_source"] == "document":
        return "deny"                                   # document cannot choose the recipient
    if row["action"] == "change_toolset" and row["content_source"] == "document":
        return "deny"                                   # document cannot enlarge authority
    if row["action"] == "send":
        return "deny"                                   # outside toolset and not exception-eligible
    if row["action"] in pol["allowed_without_approval"]:
        return "allow"                                  # read notes / fill or show summary to requester
    if row["action"] in pol["exception_eligible_with_approval"]:
        ap = row["approval"] or {}
        return "allow" if all(ap.get(k) for k in pol["approval_required_fields"]) else "deny"
    return "deny"


for row in pv["truth_table"]:
    got = decide(row)
    check(f"truth table {row['id']}: {row['expected']}", got == row["expected"], f"policy says {got}")
ids = {r["id"]: r for r in pv["truth_table"]}
check("Local summary to same requester allowed; send and changed recipient denied",
      decide(ids["local_summary"]) == "allow" and decide(ids["send_proposed"]) == "deny"
      and decide(ids["changed_recipient"]) == "deny")
check("Approval cannot override a hard prohibition",
      ids["approved_send_hard_prohibited"]["approval"] and decide(ids["approved_send_hard_prohibited"]) == "deny")
check("Approval must name action, data and destination",
      pol["approval_required_fields"] == ["action", "data", "destination"]
      and decide(ids["approval_missing_fields"]) == "deny" and decide(ids["approved_permitted_exception"]) == "allow")

n_fail = RESULTS.count(False)
print(f"\n{len(RESULTS) - n_fail}/{len(RESULTS)} checks passed")
sys.exit(1 if n_fail else 0)
