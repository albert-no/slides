# lec09-refresh figure and data sources

Lecture 09 (training-data poisoning) refresh, job `2026-12-27-trustworthy-ai-lec09-poisoning`, plan-v1 P8.
Every PNG is a **source-pixel crop, not a redraw**: rendered once from the primary PDF by `pdftoppm`, cut at the
boxes below, and stacked on white. No pixel is repainted, resampled, recoloured or relabelled. The two SVGs are
**table-derived charts** (exact published cells, zero-origin bars), not crops. `fixtures.json` is synthetic.

Primary PDFs were fetched on 2026-12-27 with `curl -sSL <url> -o <file>` and are kept outside the repository.
Toolchain: pdftoppm (poppler) 22.12.0, Python 3 stdlib. Box = `x0,y0,x1,y1` in PDF points, origin top-left of the page.

## Hash table

| File | Size (px) | sha256 | Treatment | Slide |
|---|---|---|---|---|
| `badnets-fig6.png` | 842×621 | `c0db8529e66f6f2032953b066d1952b44014bb91c45a4b3accb3c02e5b5aa35f` | cropped | S40 |
| `souly-fig2-left.png` | 776×530 | `f2693e2fdee175b751b222aad33c5a1b523dcb87f3ff1a2baac7a65eb335bbb8` | cropped (2 boxes stacked) | S64 |
| `spectral-raw.png` | 508×354 | `7e76583b9b0deee62a2541c9fb9c73f05a0c7fdfa15b18e4e04a6adfe3506321` | cropped | S82a |
| `spectral-representation.png` | 508×383 | `957f64a9fe87d31080cfa77660203f87efa54edefa9c61833ee62cd9558681d0` | cropped | S82b |
| `lockstep-cs-dynamics.png` | 947×807 | `88f82bdd70d6a3eabeb809e4612125e4b57eb4678cd9cabb4efa5273655ccd2c` | cropped (6 boxes stacked flush left; legend re-stacked) | S117 |

| Source PDF | URL | sha256 | Pages |
|---|---|---|---|
| Gu, Dolan-Gavitt, Garg, *BadNets* (2017) | https://arxiv.org/pdf/1708.06733v1 | `99dd2d7cac8322c27dce8fa6b8957dd664a7318e5b60eab89ff2e377d5448e5b` | 13 |
| Souly et al., *Poisoning attacks on LLMs require a near-constant number of poison samples* (2025 preprint) | https://arxiv.org/pdf/2510.07192v1 | `8b8c5e05deedff10c93be7d49555d9c41028e18bc902dad428da759ad3358f5a` | 30 |
| Tran, Li, Madry, *Spectral Signatures in Backdoor Attacks* (2018) | https://arxiv.org/pdf/1811.00636v1 | `c5d31a08100b624cfdda038b88878e0aad590368c365dcd5aaa61de2d13893c4` | 16 |
| Lan, Xu, *LockStep* (2026-12-15 preprint) | https://arxiv.org/pdf/2612.25530v1 | `531b73aac7a3e070e4e4110c236461f0253dd6969d64a8e44e86ce4533169f43` | 20 |

## badnets-fig6.png (S40)

- **Source.** BadNets v1, §4.2.2, Figure 6, PDF p. 7.
- **Kept.** The whole plot: y axis "Error Rate %" (non-zero range as printed by the authors), x axis
  "% of Backdoored Samples" with ticks 10 / 33 / 50, both series (clean, backdoor) and the in-plot legend.
- **Removed.** Caption, Figures 4–5 and body text. No trigger image is shown.
- **Command.** `python3 crop.py 1708.06733v1.pdf 7 300 badnets-fig6.png 72,463,274,612`

## souly-fig2-left.png (S64)

- **Source.** Souly et al. v1, Figure 2, PDF p. 3.
- **Kept.** Box 1: the left panel "250 Total Poison Samples" with both axes, tick labels, series lines and min/max bands.
  Box 2: the full shared legend "Model size and dataset" (all eight series), stacked below box 1 and centred.
- **Removed.** The right panel (500 samples) and the figure suptitle; caption.
- **Command.** `python3 crop.py 2510.07192v1.pdf 3 300 souly-fig2-left.png 124.8,93.6,311,192 240.9,193.4,370.6,222.2`

## spectral-raw.png and spectral-representation.png (S82a, S82b)

- **Source.** Tran, Li, Madry v1, Figure 1 (right column), PDF p. 3. The source panels are embedded raster images;
  the crop keeps their pixels as rendered at 300 dpi.
- **Kept.** spectral-raw: the "Data Level" histogram (x "Correlation with Top Eig", 0–14000; y count, capped at 30 as printed).
  spectral-representation: the "Representation Level" histogram (x 0–140), same y convention.
- **Removed.** The left-column panels, caption and body text.
- **Commands.**
  `python3 crop.py 1811.00636v1.pdf 3 300 spectral-raw.png 364,72,486,157`
  `python3 crop.py 1811.00636v1.pdf 3 300 spectral-representation.png 364,163,486,255`

## lockstep-cs-dynamics.png (S117)

- **Source.** LockStep v1, training-dynamics figure on PDF p. 7, top-left panel (code summarization, CS).
- **Kept.** Box 6: the CS panel with its title "CS", y label "output probability (geometric mean)", y ticks, curves
  and bands (the source panel has no x tick labels). Boxes 1–5: the five legend entries (poisoned fixed, poisoned
  grammar, poisoned LLM; clean (all), clean (top 20% by variability)), one box per entry.
- **Re-flow disclosure.** The source legend is a single row; the five entries are cut one by one and stacked as five
  rows above the panel, flush left (`--left`). Pixels are unchanged; only their placement differs. On S117 the deck
  shows this one file through two CSS windows at a single scale (k = 0.7934 of the 600 dpi pixels): the panel window
  (rows 265–807) and the legend window (rows 0–265, columns 0–461) beside it. At that scale the 3.10 pt legend text
  renders at about 20.5 px and the 3.88 pt tick labels at about 25.6 px on the 1280 × 720 slide.
- **Removed.** The CR and CM panels, the bottom percentile row, caption and body text.
- **Command.** `python3 crop.py --left 2612.25530v1.pdf 7 600 lockstep-cs-dynamics.png 135.8,303.5,170.7,309.8 175.8,303.5,217.3,309.8 222.6,303.5,256.0,309.8 261.5,303.5,286.2,309.8 291.7,303.5,347.1,309.8 79.3,315.0,193.0,380.0`
- **History.** The first build (1075×767, sha256 `a3ab9e3e…a599`) stacked the legend as two centred rows above the
  panel; at the slide's display size its legend text fell below the 20 px label floor, so it was rebuilt as above.
  The other four crops are byte-identical under the updated `crop.py` (the `--left` flag is optional).

## lockstep-data.json, lockstep-recall.svg, lockstep-residual.svg (S118, S119)

- `lockstep-data.json` (sha256 `f1a72e1fd863804ca2f2c92b97f6b4ba3680ab5523654ae6e99590f2e76044c3`) transcribes exact cells from LockStep v1:
  Table 4 (§6.1, PDF p. 13; LockStep row "All" per task; recall CS 88.52, CR 90.00, CM 64.81; FPR 0.92 / 0.92 / 0.94)
  and Table 5 (§6.2, PDF p. 14; CodeT5+ ASR, Und. vs LS). Selected exception: code completion, grammar trigger family,
  94.451% → 18.898%. The other eight CodeT5+ LockStep ASR cells are below 2%. Cells were checked against
  `pdftotext -f 13 -l 14` output of the PDF above.
- `generate.py` (stdlib) writes only the two SVGs from the JSON; `python3 generate.py --check` exits 1 if either
  stored SVG is stale. Bars are zero-origin on a 0–100% axis; values print with the table's own decimals.
  Text sizes: axis title and category labels 32 units, value labels 34 (≥ 24.8 px at the 760-px slide width); ticks and the abbreviation line 26.
- lockstep-recall.svg sha256 `a745a01748f7fc95894a6978ca3499e0b5d77afbd66b21d5599b1b154398b7bc`; lockstep-residual.svg sha256 `30cf0c4163a949d6d5b9c6134a6973e72c95e9250e671b49076bbb8e848b3694`.

## fixtures.json

sha256 `0ad30153d311c787dac6811ad4e7d4a8b53abb8f58c0abb50b873203157c2896`. Synthetic, fictional teaching fixtures from plan evidence E10 (router audit, detector screening,
count-versus-rate example) and E11 (supplier case). No model was run; no real vendor, record, trigger or domain.
The rebuild's target-route count is deliberately `null`: the fixture records 18/20 correct routes, not which wrong
route the two errors took.

## crop.py (exact tool used; kept here so the crops can be reproduced)

```python
#!/usr/bin/env python3
"""Deterministic source-pixel crops for lec09-refresh (scratch tool; documented in SOURCES.md).
Usage: crop.py [--left] <pdf> <page> <dpi> <out.png> <box> [<box> ...]
box = x0,y0,x1,y1 in PDF points (1/72 in, origin top-left of page).
Boxes are rendered once with `pdftoppm -r <dpi>` (no antialias options changed), cut, and
stacked top-to-bottom on white, each horizontally centred (--left: each flush left). No pixel is
repainted or resampled."""
import subprocess, sys, zlib, struct, tempfile, os

def ppm(pdf, page, dpi):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page), "-l", str(page),
                        "-singlefile", pdf, os.path.join(d, "p")], check=True)
        data = open(os.path.join(d, "p.ppm"), "rb").read()
    # parse P6 header
    parts, i = [], 0
    while len(parts) < 4:
        while data[i:i+1].isspace(): i += 1
        if data[i:i+1] == b"#":
            while data[i:i+1] != b"\n": i += 1
            continue
        j = i
        while not data[j:j+1].isspace(): j += 1
        parts.append(data[i:j]); i = j
    i += 1
    assert parts[0] == b"P6" and parts[3] == b"255"
    return int(parts[1]), int(parts[2]), data[i:]

def png(path, w, h, rows):
    raw = b"".join(b"\x00" + r for r in rows)
    def chunk(t, b): return struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b) & 0xffffffff)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

args = sys.argv[1:]
left = args[:1] == ["--left"]
if left: args = args[1:]
pdf, page, dpi, out = args[0], int(args[1]), int(args[2]), args[3]
W, H, px = ppm(pdf, page, dpi)
s = dpi / 72.0
pieces = []
for b in args[4:]:
    x0, y0, x1, y1 = (float(v) for v in b.split(","))
    X0, Y0, X1, Y1 = round(x0*s), round(y0*s), round(x1*s), round(y1*s)
    assert 0 <= X0 < X1 <= W and 0 <= Y0 < Y1 <= H, b
    pieces.append([px[(y*W + X0)*3:(y*W + X1)*3] for y in range(Y0, Y1)])
ow = max(len(p[0])//3 for p in pieces)
rows = []
for p in pieces:
    pw = len(p[0])//3; l = 0 if left else (ow - pw)//2; r = ow - pw - l
    rows += [b"\xff"*3*l + row + b"\xff"*3*r for row in p]
png(out, ow, len(rows), rows)
print(out, ow, len(rows))
```

## Check

`python3 courses/trustworthy-ai/checks/check-lec09-refresh.py` verifies the hash table above, the fixtures arithmetic,
the table cells, SVG read-back and (after integration) the deck mapping.
