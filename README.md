# Repeated-root polynomials and progression-free sets

[Paper](dist/Donahue_2026_Vandermonde_Cyclotomic_ATG_Barriers.pdf) · [LaTeX](paper/main.tex) · [Lean statements](lean/Challenge.lean) · [Evidence by claim](CLAIMS.md) · [Replay](REPLICATION.md)

Alexander Stephen Donahue · [ORCID 0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648) · Unrefereed preprint (`v1.0.3`, 26 December 2026; incorporating 20 December 2026 revisions)

Let $r_k(N)$ be the largest size of a subset of $\{0,\ldots,N-1\}$ without a nonconstant $k$-term arithmetic progression. The paper studies constructive lower bounds and limitations of a tensor method. Erdős problem 142 asks for an asymptotic formula. These results leave that question open.

## How much does multiplicity change the finite bound?

For $P=(z-1)^{D+1}(z+1)^b$ write $L$ for half the sum of absolute coefficients. The general argument takes $b=\lfloor D/3\rfloor$. For positive $b\le D+1$ the threshold is $K=3D+b+1$. At the two degrees below, one more factor of $z+1$ lowers $L$ at the cost of one extra site. Gains are $2^D/L$ rounded to three decimals.

| $D$ | Choice | $b$ | $L$ | $K$ | Gain |
|---:|---|---:|---:|---:|---:|
| 16 | Floor | 5 | 7,006 | 54 | 9.354 |
| 16 | Next | 6 | 6,946 | 55 | 9.435 |
| 32 | Floor | 10 | 46,439,762 | 107 | 92.485 |
| 32 | Next | 11 | 43,823,002 | 108 | 98.007 |

[Lean](lean/VandermondeATG/VandermondeCyclotomic.lean) checks the four pairs of coefficient masses and the four thresholds in `floor_and_adjacent_norms`. [Independent binomial expansions](tests/test_revision.py) check the paper table. For the floor choice the paper proves $L\le\sqrt{D+2+b}\,3^{(D+1)/2}$. Lean verifies the underlying integer identity and remainder estimate. The passage to the unit circle uses the written proof.

## Which conclusions need other evidence?

* The Vandermonde construction gives a written argument for $C_k=O(k^{2/5}\log^2 k)$ in the paper's Rankin bound. The Lean comparison $2/5<1/2$ checks only the exponent arithmetic. The manuscript discusses a stronger polylogarithmic claim by Lewis separately.
* At $33\le k\le64$, the supplied parameters yield 32 rational comparisons with O'Bryant's $6\cdot2^{5/2}$ baseline. The endpoint bounds are $C_{33}<21.090997$ and $C_{64}<16.139458$. Two Python implementations check 189,847 rays for $k=37,38,39,40$. The analytic transfer to $r_k(N)$ is separate.
* The tensor results include an identity on integer lists and conditional inequalities. See [the statement comparison](STATEMENT_FIDELITY.md) for their hypotheses and [limitations](LIMITATIONS.md) for the scope of the record comparisons.

## Replay from the repository root

Use Python 3.12, elan with the pinned Lean 4.35.0 toolchain, and GNU sha256sum. The two verifiers use the Python standard library. The tests require pytest and Hypothesis.

~~~sh
sha256sum --check --strict CHECKSUMS.sha256
python3 verify.py --controls
python3 verify_independent.py --controls
(cd lean && lake build)
python3 audit_lean.py
python3 -m pytest -q tests/
~~~

[The audit](audit_lean.py) requires 42 distinct named dependency reports in order. It permits only `propext`, `Classical.choice` and `Quot.sound`. The [multi-checker log](lean/MULTI_KERNEL_AUDIT.json) was replayed on the 42-report `v1.0.3` Lean sources across `lean`, `leanchecker --fresh`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, Rust `nanoda_bin` (2,382 declarations), and live `sorry`-tamper rejection (`lean4lean` skipped). The [source tarball](dist/arxiv_submission.tar.gz) includes the exact paper and three figures. Rebuilding with `tectonic --untrusted paper/main.tex` may change PDF metadata.

## Citation and provenance

Cite release `v1.0.3` (26 December 2026) or the exact Git commit SHA. [Version 1.0.2](https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers/tree/e56ee3cfc190b6de0285f91f9fd31d302dd84fb4) predates the 20 December corrections. No external peer review or priority claim follows from these checks. AI tools assisted with the derivations, code and writing.

[Apache-2.0 code license](LICENSE) · [CC BY 4.0 manuscript and figure license](LICENSE-DOCS) · [Citation](CITATION.cff) · [Change history](CHANGELOG.md)
