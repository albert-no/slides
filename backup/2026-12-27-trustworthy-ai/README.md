# Trustworthy AI — frozen pre-refresh archive (2026-12-27)

**Historical copy. Not maintained, not freshly fact-checked.** These are the Trustworthy AI
lecture files as they stood before the 2026-12-27 course refresh, kept so the old versions stay
readable after the live decks in `courses/trustworthy-ai/` are rebuilt. Facts, dates, links and
statuses are as of the baseline; external links were not re-checked when the archive was made.
Use the live course folder for teaching.

- **Source:** `courses/trustworthy-ai/` at commit `cb0133b7946147170060e7d581e9c3068ce5b5b5`
  (merge of PR #87, 2026-12-25 00:55 +0900) — the baseline of job `2026-12-27-trustworthy-ai-refresh`.
- **Archived:** 2026-12-27, job `2026-12-27-trustworthy-ai-lec01-overview` (package P6).
- **Contents:** 283 files, byte-identical to the baseline blobs —
  42 core HTML files (lectures 1–14: main deck, speaker note, technical supplement),
  1 demo page and 240 figure files they use. Paths below this folder mirror
  `courses/trustworthy-ai/` (e.g. `courses/trustworthy-ai/figs/x.png` → `figs/x.png`).
- **Not copied:** `reference/` (the archived pages link the live `../../reference/` CSS, JS, KaTeX,
  fonts and logo, exactly as before), Korean translations, `backup-*` files, OUTLINE files.
- **Rendering:** open any file below in Chrome from inside the repo. Later edits to `reference/`
  can change how these pages look; the HTML itself does not change.

## Entry points

| L | Title | Main deck | Speaker note | Tech supplement |
|---|---|---|---|---|
| 1 | Can We Trust It? — Trustworthy AI Lecture 1 | [lec01-introduction.html](lec01-introduction.html) | [lec01-introduction-note.html](lec01-introduction-note.html) | [lec01tech.html](lec01tech.html) |
| 2 | Privacy & Differential Privacy — Trustworthy AI Lecture 2 | [lec02-privacy-dp.html](lec02-privacy-dp.html) | [lec02-privacy-dp-note.html](lec02-privacy-dp-note.html) | [lec02tech.html](lec02tech.html) |
| 3 | Membership Inference Attacks — Trustworthy AI Lecture 3 | [lec03-mia.html](lec03-mia.html) | [lec03-mia-note.html](lec03-mia-note.html) | [lec03tech.html](lec03tech.html) |
| 4 | Memorization & Training-Data Extraction — Trustworthy AI Lecture 4 | [lec04-memorization.html](lec04-memorization.html) | [lec04-memorization-note.html](lec04-memorization-note.html) | [lec04tech.html](lec04tech.html) |
| 5 | Machine Unlearning — Trustworthy AI Lecture 5 | [lec05-unlearning.html](lec05-unlearning.html) | [lec05-unlearning-note.html](lec05-unlearning-note.html) | [lec05tech.html](lec05tech.html) |
| 6 | Hallucination, Calibration & Reliability — Trustworthy AI Lecture 6 | [lec06-hallucination.html](lec06-hallucination.html) | [lec06-hallucination-note.html](lec06-hallucination-note.html) | [lec06tech.html](lec06tech.html) |
| 7 | Alignment Failures — Trustworthy AI Lecture 7 | [lec07-alignment-failures.html](lec07-alignment-failures.html) | [lec07-alignment-failures-note.html](lec07-alignment-failures-note.html) | [lec07tech.html](lec07tech.html) |
| 8 | Adversarial Robustness — Trustworthy AI Lecture 8 | [lec08-adversarial.html](lec08-adversarial.html) | [lec08-adversarial-note.html](lec08-adversarial-note.html) | [lec08tech.html](lec08tech.html) |
| 9 | Poisoning and Backdoors — Trustworthy AI Lecture 9 | [lec09-poisoning.html](lec09-poisoning.html) | [lec09-poisoning-note.html](lec09-poisoning-note.html) | [lec09tech.html](lec09tech.html) |
| 10 | Jailbreaks — Trustworthy AI Lecture 10 | [lec10-jailbreak.html](lec10-jailbreak.html) | [lec10-jailbreak-note.html](lec10-jailbreak-note.html) | [lec10tech.html](lec10tech.html) |
| 11 | Synthetic Media — Trustworthy AI Lecture 11 | [lec11-synthetic-media.html](lec11-synthetic-media.html) | [lec11-synthetic-media-note.html](lec11-synthetic-media-note.html) | [lec11tech.html](lec11tech.html) |
| 12 | Fairness — Trustworthy AI Lecture 12 | [lec12-fairness.html](lec12-fairness.html) | [lec12-fairness-note.html](lec12-fairness-note.html) | [lec12tech.html](lec12tech.html) |
| 13 | Prompt Injection — Trustworthy AI Lecture 13 | [lec13-prompt-injection.html](lec13-prompt-injection.html) | [lec13-prompt-injection-note.html](lec13-prompt-injection-note.html) | [lec13tech.html](lec13tech.html) |
| 14 | Trust Beyond Capability — Trustworthy AI Lecture 14 | [lec14-agentic-threats.html](lec14-agentic-threats.html) | [lec14-agentic-threats-note.html](lec14-agentic-threats-note.html) | [lec14tech.html](lec14tech.html) |

## Inventory and verification

`INVENTORY.tsv` lists every file: baseline path, archive path, SHA-256. To check that each file
still matches its baseline blob:

```bash
tail -n +2 backup/2026-12-27-trustworthy-ai/INVENTORY.tsv | while IFS=$'\t' read src dst sha; do
  [ "$(git rev-parse cb0133b:$src)" = "$(git hash-object $dst)" ] || echo "MISMATCH $dst"
done
```

No output means all 283 files are identical to `cb0133b`.
