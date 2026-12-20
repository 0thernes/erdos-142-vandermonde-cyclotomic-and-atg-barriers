# Claims and evidence

This table describes the 20 December working edition. [Lean inputs](lean/Challenge.lean) and [their proofs](lean/Solution.lean) are distinct from the analytic statements in the [paper](paper/main.tex).

| Target | Checked statement | Additional reasoning or computation |
|---|---|---|
| T1 | For $D\ge2$, $3D+\lfloor D/3\rfloor+1\le4D$. Exact coefficient checks for the listed repeated roots through $D=16$ and $F_m$ through $m=7$. An integer comparison of exponents. | The separate `floor_and_adjacent_norms` checks four cases including $D=32$. The Python witness covers $F_8,F_9$ too. The analytic estimates, Gauss decomposition and transfer to $C_k$ are written arguments. |
| T2 | A strict weighted-sum implication and Boolean checks for seven polynomial peels, 25 sliced duals and a degree-16 dual. | Applying these checks to the admissibility construction requires the paper's reductions. |
| T3 | Finite checks for the specified gamma values, rational profiles and baseline comparisons for 32 lengths. | Both Python programs check 189,847 rays. Applying the logarithm enclosures and the analytic transfer requires mathematical reasoning beyond these Boolean equalities. |
| T4 | An integer list identity, the symmetry of a cut exponent and three conditional inequalities. | The cut rank interpretation, Gaussian expectation and geometric hypotheses appear in the manuscript. |
| T5 | A telescope for integer sequences, three rational values and a nonvanishing implication under a rank hypothesis. | The premise giving a rank bound is external to the implication. |
| T6 | A rational enclosure test, integer implications for two leaves and a Bézout identity, and a Boolean check on a four-element set. | The integral interpretation and general polynomial construction require the written argument. |

The two lower comparisons in [AdversarialTests](lean/AdversarialTests.lean) concern the selected input profiles. They rule out proposed values within those calculations. Better constructions remain possible. A theorem identifier containing a historical priority description carries no priority evidence.

[Detailed statement comparison](STATEMENT_FIDELITY.md) · [Reproduction](REPLICATION.md) · [Limits](LIMITATIONS.md)
