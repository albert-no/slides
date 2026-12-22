"""P1 raster crops (Pillow). Run: <venv>/bin/python -I figs/src/p1-crops.py SRC_DIR FIGS_DIR
Inputs (see figs/PROVENANCE-P1.md for how each source file was obtained):
  openai-mid-fig1.png  OpenAI midtraining report, Figure 1 (2252x732)
  zhao-b-02.png        pdftoppm -png -r 300 -f 2 -l 2 -x 1230 -y 330 -W 1080 -H 680 zhao-2610.26809v1.pdf zhao-b
  qi-raw-000.png       pdfimages -png -f 4 -l 4 qi-iclr25.pdf raw  (embedded 640x480 raster = Figure 1)
"""
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
# OpenAI Fig. 1: drop panel titles (y<106) and legend (y>632); keep all three panels; resize to 1200 px wide.
im = Image.open(f"{src}/openai-mid-fig1.png").convert("RGB").crop((0, 106, 2252, 632))
im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
im.save(f"{out}/p1-openai-midtrain-fig1.png", optimize=True)
# Zhao Fig. 1(b): drop the legend rows (y>=572); keep axes, ticks and both axis titles.
Image.open(f"{src}/zhao-b-02.png").convert("RGB").crop((0, 0, 1080, 572)).save(f"{out}/p1-zhao-fig1b.png", optimize=True)
# Qi Fig. 1: native embedded raster, unmodified pixels (RGB).
Image.open(f"{src}/qi-raw-000.png").convert("RGB").save(f"{out}/p1-qi-fig1.png", optimize=True)
