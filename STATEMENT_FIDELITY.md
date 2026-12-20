# Reading the Lean statements

Use [Challenge](lean/Challenge.lean), [Solution](lean/Solution.lean) and the [claim table](CLAIMS.md) together. Historical theorem names are preserved for downstream imports.

* **T1** requires $D\ge2$. At $D=0$ the proposed inequality would read $1\le0$. The function `repeatedRootK` is a formula. When $D=2$ and $b=0$, the paper's exact frequency count is $2D+1$, below that formula. The three new lemmas in [VandermondeCyclotomic](lean/VandermondeATG/VandermondeCyclotomic.lean) are additional results outside the original T1 wrapper.
* **T2** assumes $B,M>0$, balanced weights of positive mass below $M$ and all entries in $[0,B)$. The finite polynomial checks are conjunctions with that implication.
* **T3** compares particular sixth powers to rational expressions. At $k=64,33$ the challenge values $16.139,21.090$ fail for the selected profiles. Those three-decimal tests give no lower bound on the optimal coefficients across all constructions.
* **T4** assumes $D+2\le k$ for the cut symmetry. The matching conclusion is strict excess over $D_1$ under $M_1+M_2+M_3=3D_1+D_2$ and $D_2>0$. Geometric realizability and a quantitative excess of $D_2/3$ require separate arguments.
* **T5** establishes a telescope for arbitrary $n$ adjacent pairs. The rank conclusion assumes $27\,s^2q^6\ge p^6d$, $p>0$ and $d>0$.
* **T6** rules out simultaneous vanishing for integers already satisfying the Bézout equation. The existence of suitable polynomials for arbitrary sets is separate.

[NonVacuity](lean/NonVacuity.lean) gives example inputs. [The regression tests](tests/test_revision.py) independently expand the four polynomial rows, compare the archive to its sources and inject missing, reordered, duplicated and unexpected dependency reports.
