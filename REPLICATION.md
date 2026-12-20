# Reproduce the working edition

Start from a clean checkout. Save `git rev-parse HEAD` and compare it to a trusted revision. The branch may move. The package metadata retains the 1.0.2 release line. Use [the historical tree](https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers/tree/e56ee3cfc190b6de0285f91f9fd31d302dd84fb4) to reproduce the earlier edition.

With Python 3.12, pytest, Hypothesis, elan and GNU coreutils available, run the following at the root.

~~~sh
sha256sum --check --strict CHECKSUMS.sha256
python3 verify.py --controls
python3 verify_independent.py --controls
(cd lean && lake build)
python3 audit_lean.py
python3 -m pytest -q tests/
~~~

Both verifiers must reject six corruptions apiece. Inspect the audit for 42 reports. The build uses the pinned Lean 4.35.0 toolchain. The [historical checker suite](lean/MULTI_KERNEL_AUDIT.json) has separate binary dependencies and predates the working edition.

### Python checks in continuous integration

Use an isolated Python 3.12 environment outside the checkout. The following versions match the workflow. Only the tests and developer checks need these packages. Both numerical verifiers run with the standard library.

~~~sh
python3 -m pip install pytest==9.2.0 hypothesis==6.177.1 ruff==0.17.8 mypy==2.5.0
python3 -m pytest -q tests/
python3 -m ruff check --isolated verify.py verify_independent.py audit_lean.py tests/
python3 -m mypy --check-untyped-defs verify.py verify_independent.py audit_lean.py tests/
~~~

The tests run on Linux, Windows and macOS. The Linux job also requires Ruff and mypy to exit successfully. The separate Gitleaks job issues a warning if the scan fails. Inspect its scan step to determine the outcome.

The Tier-6 regression test checks the integer ceiling for all 459 pairs with `37 <= k <= 63` and `1 <= t < k - 32`. It verifies the defining inequalities for the least integer `m` directly. An additional case above the exact integer range of binary64 guards against reintroducing floating-point division.

### Paper

For a clean paper rebuild, run these commands from the root on a system with Tectonic.

~~~sh
out=$(mktemp -d)
tar -xzf dist/arxiv_submission.tar.gz -C "$out"
(cd "$out" && tectonic --untrusted --keep-logs main.tex)
~~~

Check the table of multiplicities on page 2 and look for broken citations, missing graphics or overflow in the rebuild log. PDF metadata may vary. [The archive test](tests/test_revision.py) compares each source byte against the repository. To regenerate the figures in a disposable copy, install matplotlib and NumPy and run `python3 paper/make_figures.py`. Library and font differences may change PNG hashes.

[Run history](docs/run-log.md) · [Verification receipt](VERIFICATION_RECEIPT.txt) · [Scope](LIMITATIONS.md)
