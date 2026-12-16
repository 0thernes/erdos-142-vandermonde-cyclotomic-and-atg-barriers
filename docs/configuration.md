# Configuration (`docs/configuration.md`)

This repository requires **no `.env` file, no API keys, no network access, and no external Python dependencies** for core verification.

- **Lean Toolchain:** Pinned in `lean/lean-toolchain` (`leanprover/lean4:v4.35.0`) and `lean/lakefile.toml` (`autoImplicit = false`, `relaxedAutoImplicit = false`, zero Mathlib dependencies).
- **Python Environment:** `verify.py` and `verify_independent.py` run on pure Python 3.10+ stdlib (`json`, `fractions`, `math`). Running `pytest` (`tests/test_suite.py`) uses `pytest` and `hypothesis` (optional figure regeneration uses `numpy` and `matplotlib`).
- **Line Endings:** Enforced via `.gitattributes` and `.editorconfig` (LF across code, Lean, Markdown, LaTeX, and `CHECKSUMS.sha256` so cross-OS SHA-256 checks match byte-for-byte).
