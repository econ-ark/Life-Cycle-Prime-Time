# Illustrated guide to the paper

`prime-time-guide.html` is a one-page illustrated guide to *Life Cycle Modeling Is
Ready for Prime Time*, published as a Claude artifact:
<https://claude.ai/artifact/2Q3KzKZbLmEC5BN4Pqh8RS> (private until shared from the
page's Share menu). This file is its source: publishing wraps it in an HTML skeleton,
so it has no `<html>`, `<head>` or `<body>` tags of its own.

## Where its numbers come from

- **Estimates** (the parameter table): `docs/parameters.tex`, with the TRP / WIUF
  criterion as 0.304, the value its run recorded (the table printed 0.306 until
  2026-11-12).
- **Curves** in every figure: `guide_data.json`, written by `guide_data.py`. That
  script repeats the computations of `src/notebooks/Model_Comparisons.ipynb` (the
  notebook that draws the paper's figures), minus the plotting, at the estimates in
  `src/estimark/docs/tables/min/*G*_estimate_results.csv`. It was run on 2026-11-12
  in the REMARK container (linux/arm64) built from the `make-remark-compliant`
  branch, where estimagic resolves to optimagic's copy. The curves match the
  paper's figures in `docs/figures/`.
- **Survey shares** ("most important reason for saving") and **calibration**: the
  paper's text and `src/estimark/parameters.py`.

The page embeds a rounded copy of `guide_data.json`; regenerate both together.

```bash
# from the repository root, in an environment set up by reproduce.sh
uv run python docs/illustrated-guide/guide_data.py docs/illustrated-guide/guide_data.json
```
