#!/usr/bin/env python3
"""Lecture 08 (adversarial robustness): lecture-local checker.

Stdlib only, no network, no models.

  python3 -I check-lec08-adversarial.py             # check data, figures and deck structure
  python3 -I check-lec08-adversarial.py --selftest  # also prove the checker rejects three planted faults

Checks (plan-v1, packages/acceptance contract):
  * main and note stable IDs: unique, in Stage-3 order, every target present, nothing retired left;
    a split ID (S05 -> S05, S05b) counts toward its parent's minutes;
  * main <h2> == note <h2> for every paired ID; 50/50 target counts and the actual counts;
  * note "(N min)" messages: per-ID minutes match the plan, total 80;
  * fictional fixture arithmetic (100 / 90 / 80 / 72; 10 + 10 + 8 + 72 = 100; geometry 0.04 / 0.05);
  * published V2 (Burgert 2025 Table 3) and V5 (Cohen 2019 Table 1) cells and their "published" labels,
    the generated SVGs match the generator, and those slides do not call the published values fictional;
  * camera-A-only pilot and camera-B hold; the symbolic ledger (S24) carries no numeric values;
  * every local src/href in main, note and tech resolves; SOURCES.md names every asset and source URL.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)
MAIN = os.path.join(COURSE, "lec08-adversarial.html")
NOTE = os.path.join(COURSE, "lec08-adversarial-note.html")
TECH = os.path.join(COURSE, "lec08tech.html")
FIGS = os.path.join(COURSE, "figs", "lec08-adversarial")
DATA = os.path.join(FIGS, "source-data.json")
SOURCES = os.path.join(FIGS, "SOURCES.md")
GEN = os.path.join(FIGS, "generate-figures.py")

# Stage 3 sequence: (ID, title, minutes, package)
PLAN = [
    ("S01", "Adversarial Robustness", 0.5, "P1"),
    ("S04", "Small Changes, Real Decisions", 1.5, "P1"),
    ("S05", "Accuracy Describes Tested Inputs", 2, "P1"),
    ("S06", "Changed Inputs, Changed Question", 1.5, "P1"),
    ("S10", "Robustness Needs a Scope", 1.5, "P1"),
    ("S13", "A Label Can Change", 2, "P1"),
    ("S14", "Input, Rule, Outcome", 1.5, "P1"),
    ("S18", "Selection Changes the Test", 1.5, "P1"),
    ("S07", "Different Cues, Same Picture", 2, "P1"),
    ("S08", "These CNNs Favored Texture Choices", 2, "P1"),
    ("S102", "A Different Test Suppresses Cues", 2, "P1"),
    ("S103", "Local-Shape Suppression Hurt More Here", 2, "P1"),
    ("S20", "Training Leaves Gaps", 1.5, "P2"),
    ("S24", "Small Contributions Can Add", 1.5, "P2"),
    ("S29", "Useful Features Need Not Be Stable", 1.5, "P2"),
    ("S36", "One Failure, Several Explanations", 1.5, "P2"),
    ("S41", "Name the Test Conditions", 2, "P2"),
    ("S42", "A Budget Limits Change", 1.5, "P2"),
    ("S43", "Bound Every Coordinate", 1.5, "P2"),
    ("S44", "Bound Total Distance", 1.5, "P2"),
    ("S45", "Different Rulers, Different Claims", 1, "P2"),
    ("S46", "Access Shapes Evaluation", 1.5, "P2"),
    ("S52", "Define Failure Before Testing", 1, "P2"),
    ("S54", "Start With One Case", 1.5, "P3"),
    ("S55", "One Counterexample Refutes This Claim", 1.5, "P3"),
    ("S56", "A Search Can Miss Failures", 1.5, "P3"),
    ("S61", "Weak Tests Can Look Reassuring", 1.5, "P3"),
    ("S63", "The Desired Property Covers the Set", 1.5, "P3"),
    ("S64", "Train for Difficult Variants", 2, "P3"),
    ("S65", "Report Utility Beside Robustness", 1.5, "P3"),
    ("S70", "Validate the Evaluation", 1.5, "P3"),
    ("S71", "Standardization Helps Comparison", 1.5, "P3"),
    ("S73", "A Benchmark Is a Contract", 1.5, "P3"),
    ("S74", "Count Correct Tested Survivors", 1.5, "P3"),
    ("S75", "Seventy-Two Is a Test Result", 2, "P3"),
    ("S72", "Re-Evaluation Lowered Many Scores", 2, "P3"),
    ("S77", "Not Found Does Not Mean Absent", 1.5, "P3"),
    ("S79", "One Ruler Is Not Every Ruler", 1.5, "P3"),
    ("S80", "Tests and Certificates Differ", 1.5, "P4"),
    ("S81", "A Certificate Has a Boundary", 2, "P4"),
    ("S82", "Vote Over Noisy Inputs", 1.5, "P4"),
    ("S83", "Estimation Adds Uncertainty", 1.5, "P4"),
    ("S84", "Larger Certified Radii Cover Fewer Cases Here", 2, "P4"),
    ("S90", "Ordinary Shifts Need Their Own Tests", 1.5, "P4"),
    ("S97", "Language Changes Need Validity Checks", 1, "P4"),
    ("S104", "The Router Failed a Declared Test", 2, "P5"),
    ("S105", "Route Low-Contrast Cases for Review", 2, "P5"),
    ("S106", "A Changed Pipeline Needs Rechecking", 2, "P5"),
    ("S107", "Evidence Supports a Bounded Pilot", 2, "P5"),
    ("S100", "Trust the Stated Test, Not the Adjective", 1, "P5"),
]
PACKAGE_MINUTES = {"P1": 20.0, "P2": 16.0, "P3": 24.0, "P4": 11.0, "P5": 9.0}
TARGET_COUNT = 50
TOTAL_MINUTES = 80.0

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("&amp;", "&").replace("&nbsp;", " ").replace("&#8209;", "-")
    return re.sub(r"\s+", " ", s).strip()


def parent(sid):
    """S05b -> S05 (split pages count toward the planned parent)."""
    m = re.fullmatch(r"(S\d+)[a-z]?", sid)
    return m.group(1) if m else sid


# ---------------------------------------------------------------- deck parsing
def main_frames(html):
    """Ordered [(id, block)] for every main frame carrying data-slide-id."""
    starts = [(m.start(), m.group(1)) for m in
              re.finditer(r'<div class="slide[^"]*"[^>]*\bdata-slide-id="([^"]+)"', html)]
    out = []
    for i, (pos, sid) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(html)
        out.append((sid, html[pos:end]))
    return out


def note_articles(html):
    return [(m.group(1), m.group(2)) for m in
            re.finditer(r'<article[^>]*\bdata-slide-id="([^"]+)"[^>]*>(.*?)</article>', html, re.S)]


def h2_of(block):
    m = re.search(r"<h2[^>]*>(.*?)</h2>", block, re.S)
    return strip_tags(m.group(1)) if m else None


def minutes_of(block):
    m = re.search(r'<p class="msg">.*?\((\d+(?:\.\d+)?) min\)', block, re.S)
    return float(m.group(1)) if m else None


def check_structure(main_html, note_html):
    plan_ids = [p[0] for p in PLAN]
    plan_title = {p[0]: p[1] for p in PLAN}
    plan_min = {p[0]: p[2] for p in PLAN}
    frames, arts = main_frames(main_html), note_articles(note_html)
    for label, items in (("main", frames), ("note", arts)):
        ids = [sid for sid, _ in items]
        dup = sorted({s for s in ids if ids.count(s) > 1})
        check(not dup, f"{label}: duplicate IDs {dup}")
        retired = [s for s in ids if parent(s) not in plan_title]
        check(not retired, f"{label}: retired or unplanned IDs still present: {retired}")
        missing = [s for s in plan_ids if s not in {parent(i) for i in ids}]
        check(not missing, f"{label}: planned IDs missing: {missing}")
        seq = []
        for s in ids:
            p = parent(s)
            if p in plan_title and (not seq or seq[-1] != p):
                seq.append(p)
        check(seq == [s for s in plan_ids if s in seq], f"{label}: IDs out of Stage-3 order")
        check(len(seq) == len(set(seq)), f"{label}: a planned ID's pages are not contiguous")
    main_ids, note_ids = [s for s, _ in frames], [s for s, _ in arts]
    check(main_ids == note_ids, "main/note ID sequences differ")
    nh = dict((s, h2_of(b)) for s, b in arts)
    for sid, block in frames:
        h = h2_of(block)
        if sid == "S01":
            m = re.search(r"<h1[^>]*>(.*?)</h1>", block, re.S)
            h = strip_tags(m.group(1)) if m else h
        if sid in nh:
            check(h == nh[sid], f"{sid}: main heading {h!r} != note heading {nh[sid]!r}")
        if sid in plan_title:
            check(h == plan_title[sid], f"{sid}: main heading {h!r} != planned title {plan_title[sid]!r}")
    got = {}
    for sid, block in arts:
        m = minutes_of(block)
        check(m is not None, f"{sid}: note message lacks '(N min)'")
        got[parent(sid)] = got.get(parent(sid), 0) + (m or 0)
    for sid in plan_ids:
        if sid in got:
            check(abs(got[sid] - plan_min[sid]) < 1e-9, f"{sid}: note minutes {got[sid]} != plan {plan_min[sid]}")
    total = sum(got.values())
    check(abs(total - TOTAL_MINUTES) < 1e-9, f"note minutes total {total} != {TOTAL_MINUTES}")
    check(abs(sum(PACKAGE_MINUTES.values()) - TOTAL_MINUTES) < 1e-9, "package minute table != 80")
    for pk, want in PACKAGE_MINUTES.items():
        check(abs(sum(p[2] for p in PLAN if p[3] == pk) - want) < 1e-9, f"{pk}: plan rows != {want} min")
    m = re.search(r'class="slide-num"[^>]*>\s*\d+\s*/\s*(\d+)', main_html)
    shown = int(m.group(1)) if m else None
    check(shown == len(frames), f"slide-num total {shown} != actual main frames {len(frames)}")
    return len(frames), len(arts), total


# ---------------------------------------------------------------- data and fixtures
def check_data(data):
    pub, fic = data["published"], data["fictional"]
    v2, v5 = pub["V2_burgert2025_table3"], pub["V5_cohen2019_table1"]
    for name, rec in pub.items():
        check(rec.get("label") == "published", f"{name}: published E04/E06 record not labelled 'published'")
    for name, rec in fic.items():
        check(rec.get("label") == "fictional", f"{name}: fixture not labelled 'fictional'")
    cells = {(c["row"], c["column"]): c["original"] for c in v2["cells"]}
    check(cells == {("Humans", "Local Shape"): 0.763, ("Humans", "Texture"): 0.979,
                    ("ResNet50-standard", "Local Shape"): 0.276, ("ResNet50-standard", "Texture"): 0.795},
          "V2: Burgert Table 3 cells changed")
    check([(c["l2_radius"], c["sigma"], c["cert_acc_percent"], c["std_acc_percent"]) for c in v5["cells"]]
          == [(1.0, 0.5, 37, 57), (2.0, 0.5, 19, 57)], "V5: Cohen Table 1 cells changed")
    r = fic["E08_E10_router_counts"]
    p = r["partition"]
    check(r["total_cases"] == 100, "fixture denominator must be 100")
    check(sum(p.values()) == r["total_cases"], "fixture partition does not sum to the denominator")
    check(r["clean_correct"] == r["total_cases"] - p["clean_errors"] == 90, "clean-correct count != 90")
    check(r["survivors_after_A"] == r["clean_correct"] - p["new_failures_A"] == 80, "survivors after A != 80")
    check(r["survivors_after_A_and_B"] == r["survivors_after_A"] - p["new_failures_B"] == 72,
          "survivors after A+B != 72")
    check(p["no_failure_found"] == r["survivors_after_A_and_B"], "no-failure-found cell != final survivors")
    check("camera-A pilot" in r["decision"] and "camera B held" in r["decision"],
          "fixture decision must be a camera-A pilot with camera B held")
    g = fic["E08_geometry"]
    dx, dy = g["delta"]
    check(abs(max(abs(dx), abs(dy)) - g["max_coordinate_size"]) < 1e-12, "max-coordinate size mismatch")
    check(abs((dx * dx + dy * dy) ** 0.5 - g["euclidean_size"]) < 1e-12, "Euclidean size mismatch")
    check(g["inside_square"] == (g["max_coordinate_size"] <= g["budget"]), "inside_square inconsistent")
    check(g["inside_circle"] == (g["euclidean_size"] <= g["budget"]), "inside_circle inconsistent")
    led = fic["E10_symbolic_ledger"]
    check(led["numeric_values"] is None, "symbolic ledger must carry no numeric values")
    check(not re.search(r"\d", json.dumps([led["before"], led["after"]])), "symbolic ledger terms contain digits")


def frame(frames, sid):
    return "".join(b for s, b in frames if parent(s) == sid)


def check_deck_content(main_html, note_html, data):
    frames, arts = main_frames(main_html), note_articles(note_html)
    r = data["fictional"]["E08_E10_router_counts"]
    s05 = strip_tags(frame(frames, "S05"))
    if s05:
        check(str(r["total_cases"]) in s05 and str(r["clean_correct"]) in s05, "S05: 90 / 100 fixture not shown")
        check(re.search(r"fictional|illustrative", s05, re.I), "S05: fixture not labelled fictional")
    for sid in ("S43", "S44"):
        t = strip_tags(frame(frames, sid))
        if t:
            check("0.04" in t and "0.03" in t, f"{sid}: geometry fixture (0.03, 0.04) / budget 0.04 not shown")
    t = strip_tags(frame(frames, "S44"))
    if t:
        check("0.05" in t, "S44: Euclidean length 0.05 not shown")
    # published slides: values present, figure linked, never called fictional/illustrative
    for sid, asset, vals in (("S103", "p1-suppression-relative.svg", ["76.3", "97.9", "27.6", "79.5"]),
                             ("S84", "p4-certified-radius.svg", ["37", "19"])):
        blk = frame(frames, sid)
        if not blk:
            continue
        check(asset in blk, f"{sid}: {asset} not referenced")
        txt = strip_tags(blk) + " " + " ".join(re.findall(r'alt="([^"]*)"', blk))
        check(all(v in txt for v in vals), f"{sid}: published values {vals} not all stated (text or alt)")
        check(not re.search(r"fictional|illustrative|invented", txt, re.I),
              f"{sid}: published E04/E06 cells labelled fictional/illustrative")
    # camera-A-only pilot, camera-B hold
    whole = strip_tags(main_html)
    check(re.search(r"camera A[^.]{0,80}pilot|pilot[^.]{0,80}camera A", whole, re.I),
          "main: camera-A pilot not stated")
    check(re.search(r"camera B[^.]{0,60}(held|hold)|(held|hold)[^.]{0,60}camera B", whole, re.I),
          "main: camera-B hold not stated")
    check(not re.search(r"camera B[^.]{0,40}pilot|pilot[^.]{0,20}(on|for|with) camera B", whole, re.I),
          "main: a camera-B pilot is implied")
    # symbolic ledger: no numbers in S24 slide or note body (minutes in the message excepted)
    s24 = re.sub(r"<(script|style)\b.*?</\1>", "", frame(frames, "S24"), flags=re.S)
    s24 = strip_tags(re.sub(r'<div class="cite[^"]*">.*?</div>', "", s24, flags=re.S))  # citation years
    s24 = re.sub(r"\b\d+\s*/\s*\d+\b", "", s24)  # a slide counter, if inside the frame
    check(not re.search(r"\d", s24), "S24 slide: symbolic ledger contains numeric values")
    for sid, b in arts:
        if parent(sid) == "S24":
            body = re.sub(r"\(\d+(?:\.\d+)? min\)", "", b)
            body = re.sub(r"<div class=\"detail\">.*", "", body, flags=re.S)
            check(not re.search(r"\d", strip_tags(body)), "S24 note: symbolic ledger contains numeric values")


# ---------------------------------------------------------------- sources and paths
def check_paths(files):
    for path in files:
        if not os.path.exists(path):
            continue
        html = read(path)
        for ref in re.findall(r'(?:src|href)="([^"#?]+)', html):
            if re.match(r"(https?:|mailto:|data:|//)", ref):
                continue
            check(os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), ref))),
                  f"{os.path.basename(path)}: broken local path {ref}")


def check_sources(data):
    src = read(SOURCES)
    for f in sorted(os.listdir(FIGS)):
        if f.endswith((".png", ".jpg", ".svg")):
            check(f in src, f"SOURCES.md does not list {f}")
    for name, rec in data["published"].items():
        check(rec["url"] in src, f"SOURCES.md lacks the source URL of {name}")
        check(rec["pdf_sha256"] in src, f"SOURCES.md lacks the PDF sha256 of {name}")
    gen = subprocess.run([sys.executable, "-I", GEN, "--check"], capture_output=True, text=True)
    check(gen.returncode == 0, "generated SVGs differ from source-data.json: " + gen.stdout.strip())


# ---------------------------------------------------------------- run
def run(main_html, note_html, data):
    failures.clear()
    counts = check_structure(main_html, note_html)
    check_data(data)
    check_deck_content(main_html, note_html, data)
    return counts


def selftest(main_html, note_html, data):
    """Plant each contract fault in a scratch copy; the checker must reject every one."""
    import copy
    ok = True
    arts = note_articles(note_html)
    sid, blk = arts[0] if arts else (None, "")
    h = h2_of(blk) if blk else None
    bad_note = note_html.replace(f"<h2>{h}</h2>", f"<h2>{h} (scratch)</h2>", 1) if h else note_html + "x"
    d1 = copy.deepcopy(data)
    d1["fictional"]["E08_E10_router_counts"]["total_cases"] = 101
    d2 = copy.deepcopy(data)
    d2["published"]["V2_burgert2025_table3"]["label"] = "fictional"
    d3 = copy.deepcopy(data)
    d3["published"]["V5_cohen2019_table1"]["label"] = "fictional"
    d4 = copy.deepcopy(data)
    d4["fictional"]["E10_symbolic_ledger"]["numeric_values"] = [0.2, 0.3, 0.5]
    d5 = copy.deepcopy(data)
    d5["fictional"]["E08_E10_router_counts"]["decision"] = "pilot on camera A and camera B"
    cases = [("scratch note-heading mismatch", main_html, bad_note, data, "heading"),
             ("changed fixture denominator", main_html, note_html, d1, "denominator"),
             ("E04 cells mislabelled fictional", main_html, note_html, d2, "V2_burgert2025_table3"),
             ("E06 cells mislabelled fictional", main_html, note_html, d3, "V5_cohen2019_table1"),
             ("numbers in symbolic ledger", main_html, note_html, d4, "symbolic ledger"),
             ("camera-B hold dropped", main_html, note_html, d5, "camera B held")]
    run(main_html, note_html, data)
    baseline = set(failures)
    for label, m, n, d, needle in cases:
        run(m, n, d)
        hit = any(needle in f for f in failures if f not in baseline)
        print(f"  selftest {'rejects' if hit else 'MISSED'}: {label}")
        ok &= hit
    failures.clear()
    return ok


def main():
    main_html, note_html = read(MAIN), read(NOTE)
    data = json.loads(read(DATA))
    n_main, n_note, total = run(main_html, note_html, data)
    check_paths([MAIN, NOTE, TECH])
    check_sources(data)
    found = list(failures)
    print(f"main frames {n_main} / target {TARGET_COUNT}; note articles {n_note} / target {TARGET_COUNT}; "
          f"note minutes {total:g} / {TOTAL_MINUTES:g}")
    if "--selftest" in sys.argv:
        if not selftest(main_html, note_html, data):
            found.append("selftest: a planted fault was not rejected")
    if found:
        print(f"FAIL ({len(found)})")
        for f in found:
            print("  -", f)
        return 1
    print("OK: lec08 structure, fixtures, published cells, sources and paths")
    return 0


if __name__ == "__main__":
    sys.exit(main())
