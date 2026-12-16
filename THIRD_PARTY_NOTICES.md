# Third-Party Notices

This repository depends on **zero** external Lean packages (no Mathlib) and **zero** third-party Python packages for verification (`verify.py` and `verify_independent.py` use Python's standard library only).

External toolchains used during development and audit:
- **Lean 4.35.0** (`leanprover/lean4:v4.35.0`) — Apache-2.0.
- **Independent Lean Checkers** (local multi-kernel audit): `leanchecker`, `leanexport`, `con-leche`, `con-ron`, and `nanoda_bin` (Rust) — used under their respective open-source licenses.
- **Tectonic** & **AMS-LaTeX** (`amsart`) — used for preprint compilation.
- **NumPy** & **Matplotlib** — optional dependencies used solely by `paper/make_figures.py` to generate the 300-DPI figures.
