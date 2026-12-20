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

For a clean paper rebuild, run these commands from the root on a system with Tectonic.

~~~sh
out=$(mktemp -d)
tar -xzf dist/arxiv_submission.tar.gz -C "$out"
(cd "$out" && tectonic --untrusted --keep-logs main.tex)
~~~

Check the table of multiplicities on page 2 and look for broken citations, missing graphics or overflow in the rebuild log. PDF metadata may vary. [The archive test](tests/test_revision.py) compares each source byte against the repository. To regenerate the figures in a disposable copy, install matplotlib and NumPy and run `python3 paper/make_figures.py`. Library and font differences may change PNG hashes.

[Run history](docs/run-log.md) · [Verification receipt](VERIFICATION_RECEIPT.txt) · [Scope](LIMITATIONS.md)
