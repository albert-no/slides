# Figure provenance — 06-vae-diffusion, Lecture 13 (package P1)

## lecture13-kingma2014-fig1.png (lecture13 S05a, p6)
- Source: D. P. Kingma and M. Welling, "Auto-Encoding Variational Bayes", arXiv 1312.6114v11,
  Figure 1 (PDF page 2). Source PDF sha256
  `bdcb63b79ed88f64f8ee2d43a721930d01dde5441a4dba20ecaa2342b34e017c`.
- Capture (300 dpi raster crop of the figure only; caption excluded):
  `pdftoppm -png -r 300 -f 2 -l 2 -x 1080 -y 328 -W 390 -H 392 -singlefile vae.pdf lecture13-kingma2014-fig1`
  Output 390×392 px, sha256 `3e64abea5e8deddb096f8ff954f0d56ff5b65f18961d355230e69959ed6c4313`
  (re-run on 2026-12-22 reproduces it byte for byte).
- Unedited: no pixel, label or arrow is changed. The caption's meaning (solid = generative model
  p_θ(z)p_θ(x|z), dashed = variational approximation q_φ(z|x), φ learned jointly with θ) is given as an
  external key on the slide.
- Specialization stated on the slide, not drawn into the figure: the paper writes the prior as p_θ(z);
  the lecture uses a fixed prior p(z), as in the paper's §3 example (N(0, I), "the prior lacks parameters", PDF p. 5).
- Slide cite: "Kingma & Welling, arXiv 1312.6114v11, Fig. 1 (unedited)".
