# Real reduction and spectral exclusions for the six-dimensional KCBS problem

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) · 17 December 2026 UTC · Partial results for review

For orthogonal projections $P_i$ on $\mathbb C^6$ with $P_iP_{i+1}=0$ (indices modulo five), set
$$
 V=\lambda_{\max}\Big(\sum_i P_i\Big)-2,\quad
 M=\max_i\|[P_i,P_{i+2}]\|\,\|[P_{i+1},P_{i+3}]\|.
$$
Can $V>M$? This [question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2558) remains open in these notes. We show:

* **Real data suffice.** Existence of a strict violation is equivalent over the real and complex fields in dimension six. In particular a real witness can be sought without increasing the dimension.
* **Five rank-two sites.** Five scalar determinants have exact feasibility inequalities, determine the spectrum via a sextic, and reduce violation to a single strict polynomial sign at the crossing score. Outside the commuting boundary the second eigenvalue of the shifted sum is strictly below $M$.
* **One ray and four rank-two sites.** The edge opposite the ray must have one low and one high squared principal cosine as specified in (6) in the transverse parametrization. Two exclusions, one by qutrit comparison and one by polynomial arithmetic, leave this split case. There one can align phases at fixed outer spectra.

## Inputs and conventions

We use the [rank reduction and comparisons](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/boundary.md) and the [graph and inverse tests](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/six.md) from our proposal. These incorporate the two-ray argument of our [PC-90247 submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/2533). These inputs are supplied for review, not assumed to be accepted. In particular only the two rank profiles above can violate the inequality. We use chord order $P_0,P_2,P_4,P_1,P_3$ up to reversal and rotation; two-step products vanish, and edge scores are paired two steps apart. All maxima use operator norms.

Write the ambient space as $E\oplus L\oplus H$ with three two-spaces and use their inclusions for coordinates. In chord order use the ranges of
$$
 E,\qquad U=E-H A^*,\qquad W=L-H B^*,\qquad L,\qquad Z=(E A+L B+H)J,
$$
where $A^*A=g$, $B^*B=h$, and $J$ is the identity or a unit column $z$. We use the same symbols for subspaces and projections when unambiguous. Approximation by such frames with positive definite Grams suffices for strict violation. The two parts below use separate scalar notation.

## Sources

The dimension question comes from [yinghuochong, §4 item 3](https://github.com/kadeee0711/research-notes/blob/be8054fc7e0cb858f7eae83d0d854ee9229ac65c/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.pdf), concerning [Wu, Conjecture 2](https://arxiv.org/pdf/2611.24604v2). The Schur comparison builds on [Max Ma, Lemma 2](https://github.com/giugame/kcbs-pentagon-commutator-bound/blob/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/paper/main.pdf). See our [source list](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/question.md) for the distinct universal-coefficient question, including [Denis Titov's solution submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/2538). These reductions do not decide the minimum dimension.
