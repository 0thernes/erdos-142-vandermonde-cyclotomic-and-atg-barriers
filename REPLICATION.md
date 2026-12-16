# Replication Guide

**Project:** `erdos-142-vandermonde-cyclotomic-and-atg-barriers` (`v1.0.0`, 2026-12-16)  
**Author:** Alexander Stephen Donahue (`ORCID: 0009-0006-8168-9648`)

Every computational, formal, and typesetting result in this repository can be reproduced from scratch on Linux, macOS, or Windows without proprietary software or external Lean packages (zero Mathlib).

---

## 1. Prerequisites

- **Python 3.10+** (pure standard library only for `verify.py` and `verify_independent.py`; optional `numpy`/`matplotlib` only if regenerating the 3 PNG figures via `paper/make_figures.py`).
- **Lean 4.35.0** via [`elan`](https://github.com/leanprover/elan) (`lean/lean-toolchain` pins `leanprover/lean4:v4.35.0`).
- **Tectonic** (or any TeX Live 2023+ installation with `amsart` and `hyperref`) only if recompiling `paper/main.tex`.

---

## 2. Step-by-Step Exact Replication

### Step A — Verify Cryptographic Checksums
```bash
sha256sum -c CHECKSUMS.sha256
```

### Step B — Run Both Independent Zero-Float Python Verifiers (12/12 Controls)
```bash
python3 verify.py --controls
python3 verify_independent.py --controls
```
Expected runtime: `< 2s` total. Both scripts must exit `0` and report `All 6/6 ... controls PASSED!`.

### Step C — Build Zero-Mathlib Lean 4.35.0 & Run Strict Axiom Audit
```bash
cd lean
lake build
lake env lean -DwarningAsError=true VerifyAxioms.lean
```
Expected result:
- `lake build` compiles all 19 jobs with `0` warnings and `0` errors (`autoImplicit = false`).
- `VerifyAxioms.lean` prints exact axiom dependencies for all 39 audited declarations, strictly inside `{propext, Classical.choice, Quot.sound}` (with `target_first_complete_tier6_world_records`, `repeated_root_z1_norms_exact`, `vandermonde_Fm_exact_and_hadamard`, `two_phase_detour_exact`, `sac_scale_window_I28_enclosed`, and the tightness refutations depending on `[]` — zero axioms).

### Step D — Optional Multi-Kernel Audit (Local Checker Suite)
If `leanchecker`, `leanexport`, `con-leche`, `con-ron`, and `nanoda_bin` are installed on your host:
```bash
cd lean
python3 run_multi_kernel_audit.py
```
This reproduces `lean/MULTI_KERNEL_AUDIT.json`, including the live `sorry`-tamper rejection test.

### Step E — Clean-Room LaTeX Rebuild from arXiv Tarball
```bash
mkdir -p /tmp/arxiv_rebuild && tar -xzf dist/arxiv_submission.tar.gz -C /tmp/arxiv_rebuild
cd /tmp/arxiv_rebuild
tectonic -X compile main.tex
```
Expected result: 10-page PDF with `0` LaTeX warnings, `0` overfull/underfull boxes, and `0` undefined references.

---

## 3. Replication Log

| Date | Environment | Scope & Checks Executed | Result |
| :--- | :--- | :--- | :--- |
| 2026-12-16 | Windows 11 + Python 3.13 + Lean 4.35.0 + local 6-kernel suite | `verify.py --controls` (6/6), `verify_independent.py --controls` (6/6), `lake build`, `VerifyAxioms.lean -DwarningAsError=true`, `leanchecker`, `leanchecker-paranoid`, `con-leche`, `con-ron`, Rust `nanoda_bin` (2,382 decls), live `sorry`-tamper rejection | **PASS** |
| 2026-12-16 | GitHub Actions `ubuntu-latest` (`49820059216`, `49829280349`) | `verify.py --controls`, `verify_independent.py --controls`, `lake build`, `VerifyAxioms.lean -DwarningAsError=true`, forbidden-token scan, `sha256sum -c CHECKSUMS.sha256` | **PASS** |
