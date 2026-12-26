# Audit & Run Log (`docs/run-log.md`)

| Timestamp (UTC) | Commit / Tag | Scope | Result |
| :--- | :--- | :--- | :--- |
| 2026-12-16T09:50Z | `v1.0.0` (`a42658d`) | Initial dual Python verifiers (`12/12`), Lean 4.35.0 6-kernel audit + tamper test, clean-room Tectonic PDF (10p, 0 warnings), Ubuntu CI `49818297958`, SWHID `c105d8f3` | **PASS** |
| 2026-12-16T14:28Z | `v1.0.1` (`7fce896`) | Aligned Table 2 prose cells (`k=45`: `19.429800`, `k=49`: `18.286901`) with Lean kernel; Ubuntu CI `49820059216`, SWHID `b7143b40` | **PASS** |
| 2026-12-16T15:11Z | `fd17200` | Honest asymptotic framing (`ZachL111` polylog note), standing/CI caveats, updated `VERIFICATION_RECEIPT.txt`, Ubuntu CI `49829280349` | **PASS** |
| 2026-12-16T16:50Z | `v1.0.2` (`e56ee3c`) | Full Build Standard v1.2.0 hardening (`repo.yaml`, `AGENTS`/`CLAUDE`/`GEMINI`/`llms`, `justfile`, `docs/`, `tests/test_suite.py`, cross-OS CI, SLSA release workflow) | **PASS** |
| 2026-12-20 | Working revision after `e56ee3c` | Repeated-root checks, paper, archive and dependency audit. See [receipt](../VERIFICATION_RECEIPT.txt). | Local replay |
| 2026-12-20 | Working revision after `7d585ac` | Python 3.12, both verifiers, Tier-6 ceilings, Ruff and mypy. See [receipt](../VERIFICATION_RECEIPT.txt). | Local replay |
| 2026-12-20 | `258b945` | Hosted Linux Ruff found two EXE001 errors. Removed the interpreter directives and compared Python syntax trees. | Local replay after correction |
| 2026-12-26 | `v1.0.3` | Cut formal release `v1.0.3` bundling 20 December corrections, fresh 6-kernel Lean 4.35.0 audit (`MULTI_KERNEL_AUDIT.json`, 42 ordered reports, Rust `nanoda_bin` 2,382 decls, live `sorry` tamper rejected), and full `CHECKSUMS.sha256` manifest. | Partial (`.hypothesis/` staged) |
| 2026-12-26 | `v1.0.4` | Added `.hypothesis/`, `.mypy_cache/`, `.ruff_cache/` to `.gitignore`, untracked `.hypothesis/constants/*`, regenerated 83-file `CHECKSUMS.sha256`, and verified all CI jobs green. | **PASS** |
