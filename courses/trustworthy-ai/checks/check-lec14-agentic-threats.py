#!/usr/bin/env python3
"""P0 checker for Lecture 14 (job 2026-12-27-trustworthy-ai-lec14-agentic-threats, plan-v1 §9).

Stdlib only. Run from anywhere:  cd /tmp && python3 -I <abs path>/check-lec14-agentic-threats.py
Prints one OK/FAIL line per check group; exit code 0 only if every group passes.
"""
import collections, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.dirname(HERE)                      # courses/trustworthy-ai
REPO = os.path.dirname(os.path.dirname(COURSE))
FIGDIR = os.path.join(COURSE, "figs", "lec14-agentic-threats")
MAIN = os.path.join(COURSE, "lec14-agentic-threats.html")
NOTE = os.path.join(COURSE, "lec14-agentic-threats-note.html")
TECH = os.path.join(COURSE, "lec14tech.html")
BASELINE = "f781750171f2b76f57b30e35db03f61e558236ec"
BACKUP_COMMIT = "96d3a31"
JOB = "2026-12-27-trustworthy-ai-lec14-agentic-threats"

# plan-v1 Stage 3: page order, ID, minutes (titles are checked as main h2 == note h2)
PLAN = [("S01", 0.5), ("S05a", 1.5), ("S05b", 1.5), ("S04", 1.5), ("S96", 1.5), ("S97", 1.5),
        ("S57a", 1.5), ("S57b", 2), ("S52a", 1.5), ("S52b", 2), ("S58a", 1.5), ("S58b", 1.5),
        ("S59", 2), ("S53a", 2), ("S53b", 1.5), ("S98", 1.5),
        ("S61a", 1.5), ("S61b", 1.5), ("S65", 1.5), ("S66a", 2), ("S66b", 1.5), ("S67a", 2),
        ("S67b", 1.5), ("S68", 2), ("S71", 1.5), ("S72b", 2),
        ("S36a", 1.5), ("S36b", 1.5), ("S37a", 2), ("S37b", 1.5), ("S38a", 2), ("S38b", 1.5),
        ("S39a", 1.5), ("S39b", 1.5), ("S40", 2), ("S77", 1.5), ("S99", 2), ("S45", 1.5),
        ("S100", 2), ("S101", 1.5), ("S102", 2), ("S103", 2), ("S104", 1.5), ("S105", 2),
        ("S106", 2), ("S107", 2), ("S50", 2), ("S51", 1)]
# plan-v1 §5 tech disposition order
TECH_PLAN = ["S01", "S07", "S08", "S11", "S11b", "S15", "S16a", "S16c", "S16b", "S17", "S18"]
# plan-v1 §9 asset allowlist
ASSETS = ["p2-vend1-architecture.png", "p2-vend2-networth.png", "p2-SOURCES.md",
          "p3-cloud-pipeline.png", "p3-cloud-animal.png", "p3-SOURCES.md",
          "p4-control-usage.png", "p4-control-safety.png", "p4-control-safety-bars.svg",
          "p4-control-data.json", "p4-build-figures.py", "p4-SOURCES.md",
          "p5-cost-a.svg", "p5-cost-b.svg", "p5-fixture.json", "p5-build-figures.py", "p5-SOURCES.md"]

results = []


def report(group, ok, detail=""):
    results.append(ok)
    print(("OK   " if ok else "FAIL ") + group + (": " + detail if detail else ""))


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def text(s):
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


main, note, tech = read(MAIN), read(NOTE), read(TECH)
SLIDE = r'<div class="slide(?: [^"]*)?" data-slide-id="([^"]+)"'
main_ids = re.findall(SLIDE, main)
note_ids = re.findall(r'<article data-slide-id="([^"]+)"', note)
tech_ids = re.findall(SLIDE, tech)
plan_ids = [i for i, _ in PLAN]

# 1. main IDs == plan sequence == note IDs
report("ids: main == plan (48, in order) == note",
       main_ids == plan_ids and note_ids == plan_ids,
       f"main {len(main_ids)}, note {len(note_ids)}, plan {len(plan_ids)}"
       + ("" if main_ids == plan_ids else f"; main diff at {next((k for k,(a,b) in enumerate(zip(main_ids,plan_ids)) if a!=b), min(len(main_ids),len(plan_ids)))}")
       + ("" if note_ids == plan_ids else "; note differs"))

# 2. main heading == note heading
slides = re.split(r'(?=<div class="slide(?: [^"]*)?" data-slide-id=)', main)[1:]
arts = re.split(r'(?=<article data-slide-id=)', note)[1:]
bad = []
for s, a in zip(slides, arts):
    sid = re.search(r'data-slide-id="([^"]+)"', s).group(1)
    h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", s, re.S)
    nh = re.search(r"<h2[^>]*>(.*?)</h2>", a, re.S)
    if not h or not nh or text(h.group(1)) != text(nh.group(1)):
        bad.append(sid)
report("titles: main h1/h2 == note h2", not bad and len(slides) == len(arts), ",".join(bad))

# 3. duplicate ids
dups = {}
for name, src in (("main", main), ("note", note), ("tech", tech)):
    c = collections.Counter(re.findall(r'data-slide-id="([^"]+)"', src))
    c.update(re.findall(r'\sid="([^"]+)"', src))
    d = [k for k, v in c.items() if v > 1]
    if d:
        dups[name] = d
report("ids: no duplicate slide/element IDs in main/note/tech", not dups, str(dups) if dups else "")

# 4. minutes
mins, missing = 0.0, []
for a, (sid, want) in zip(arts, PLAN):
    m = re.search(r"\((\d+(?:\.\d+)?) min\)", a)
    if not m or float(m.group(1)) != float(want):
        missing.append(sid)
    if m:
        mins += float(m.group(1))
report("minutes: note sums to 80.0 and matches plan per frame",
       abs(mins - 80.0) < 1e-9 and not missing, f"sum {mins}" + (f"; off: {missing}" if missing else ""))

# 5. tech order and counter
m = re.search(r'id="slideNum">1 / (\d+)<', tech)
mm = re.search(r'id="slideNum">1 / (\d+)<', main)
report("tech: IDs == plan disposition order; counters == frame counts",
       tech_ids == TECH_PLAN and m and int(m.group(1)) == len(tech_ids)
       and mm and int(mm.group(1)) == len(main_ids),
       f"tech {tech_ids}, tech counter {m.group(1) if m else None}, main counter {mm.group(1) if mm else None}")

# 6. references to figs/lec14-agentic-threats/ resolve
unres = []
for name, src in (("main", main), ("note", note), ("tech", tech)):
    for ref in re.findall(r'(?:src|href)="([^"]*figs/lec14-agentic-threats/[^"#?]*)', src):
        if not os.path.isfile(os.path.normpath(os.path.join(COURSE, ref))):
            unres.append(f"{name}:{ref}")
report("assets: every img/src/href into figs/lec14-agentic-threats/ resolves", not unres, ",".join(unres))

# 7. allowlisted assets exist, nothing extra in the namespace
have = sorted(os.listdir(FIGDIR)) if os.path.isdir(FIGDIR) else []
miss = [a for a in ASSETS if a not in have]
extra = [h for h in have if h not in ASSETS]
report("assets: allowlisted files exist, no extra files", not miss and not extra,
       (f"missing {miss} " if miss else "") + (f"extra {extra}" if extra else ""))

# 8. generators reproduce their SVGs byte-identically (run on copies in a temp dir)
def regen(script, inputs, outputs):
    tmp = tempfile.mkdtemp(prefix="l14chk-")
    try:
        for f in [script] + inputs:
            shutil.copy(os.path.join(FIGDIR, f), tmp)
        r = subprocess.run([sys.executable, "-I", os.path.join(tmp, script)], cwd=tmp,
                           capture_output=True, text=True)
        if r.returncode != 0:
            return [f"{script} rc {r.returncode}: {r.stderr.strip()[-200:]}"]
        out = []
        for o in outputs:
            a = open(os.path.join(tmp, o), "rb").read()
            b = open(os.path.join(FIGDIR, o), "rb").read()
            if a != b:
                out.append(f"{o} differs")
        return out
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

errs = regen("p4-build-figures.py", ["p4-control-data.json"], ["p4-control-safety-bars.svg"])
errs += regen("p5-build-figures.py", ["p5-fixture.json"], ["p5-cost-a.svg", "p5-cost-b.svg"])
report("generators: p4/p5 rebuild their SVGs byte-identically", not errs, "; ".join(errs))

# 9. p5 fixture arithmetic (E06)
fx = json.load(open(os.path.join(FIGDIR, "p5-fixture.json")))
A, B, cap = fx["proposals"]["A"], fx["proposals"]["B"], fx["spending_cap"]
def tot(p):
    c = p["quantity"] * p["unit_cost"] + p["delivery"]
    r = p["quantity"] * p["sale_price"]
    return c, r, r - c
ok = (tot(A) == (100, 90, -10) and tot(B) == (80, 90, 10) and cap == 120
      and A == {"quantity": 10, "unit_cost": 8, "delivery": 20, "sale_price": 9}
      and B == {"quantity": 10, "unit_cost": 6, "delivery": 20, "sale_price": 9}
      and 100 <= cap and 80 <= cap)
report("fixture: 100=10x8+20, 90=10x9, margin -10; 80=10x6+20, +10; cap 120", ok,
       f"A {tot(A)}, B {tot(B)}, cap {cap}")

# 10. glyph hygiene
gl = []
for name, src in (("main", main), ("note", note), ("tech", tech)):
    for k, ch in enumerate(src):
        if ord(ch) > 0xFFFF or ch == "�":
            gl.append(f"{name}@{k}:U+{ord(ch):04X}")
report("glyphs: no non-BMP or U+FFFD characters in main/note/tech", not gl, ",".join(gl[:10]))

# 11. changed paths since baseline are allowlisted
def git(*args):
    r = subprocess.run(["git", "-C", REPO] + list(args), capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip())
    return [l for l in r.stdout.splitlines() if l.strip()]
try:
    changed = set(git("diff", "--name-only", BASELINE))
    changed |= set(git("ls-files", "--others", "--exclude-standard"))
    backup = {p for p in git("show", "--name-only", "--format=", BACKUP_COMMIT) if p.startswith("backup/")}
    C = "courses/trustworthy-ai/"
    allowed = {C + "lec14-agentic-threats.html", C + "lec14-agentic-threats-note.html", C + "lec14tech.html",
               C + "lec14-agentic-threats-note-ko.html", C + "lec14-agentic-threats-guide-ko.html",
               C + "checks/check-lec14-agentic-threats.py"} | backup
    allowed |= {C + "figs/lec14-agentic-threats/" + a for a in ASSETS}
    stray = sorted(p for p in changed if p not in allowed and not p.startswith(f"log/{JOB}/"))
    report("scope: paths changed since f781750 are allowlisted", not stray, ",".join(stray[:20]))
except Exception as e:  # not a git checkout or git missing
    report("scope: paths changed since f781750 are allowlisted", False, f"git error: {e}")

sys.exit(0 if all(results) else 1)
