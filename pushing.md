# Moving the spectrum to a boundary

Use the [fixed data](real.md) and $\ell=1+t$. For $P$ set $p=\det P$, $\bar p=\det(I-P)$ and $d_p=\det(tI+P)$; use $q,\bar q,d_q$ for $Q$. Put $j=\operatorname{tr}(PQ)$ and
$$
 H=\ell^4-\ell^2(2-\operatorname{tr}P-\operatorname{tr}Q+j)+\bar p\bar q .
$$
This scalar is $\det(\ell^2 I-(I-P)(I-Q))\ge(\ell^2-1)^2$. By the [two-dimensional test](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/six.md), strict violation at threshold $t$ is equivalent to $F>0$ for
$$
 F=d_p d_q+\bar p d_q(t+\ell u)+\bar q d_p(t+\ell v)
  -(t+t^2\ell D)H. \tag{4}
$$
To verify the identity, let $C=tI+\ell g$, $J=tI+\ell h$. Then $R=(I+C^{-1}+J^{-1})^{-1}$. Use linearity of the two-by-two adjugate and
$$
 \det C=d_p/\bar p,\qquad
 \det C\det J\det(R^{-1})
 =\det\big((I+C)(I+J)-I\big)=H/(\bar p\bar q).
$$
In particular $F/H=z^*Rz-t-t^2\ell D$.

For the limit argument it is useful to keep the size of the gap. With $P_0,Q_0$ the projections onto the two graph columns $C,F$ of the linked test (not the matrix $C$ or scalar $F$ here), $Y=(\sqrt g,\sqrt h,I)^\top$ in block notation and $\psi=Yz/\sqrt D$, the same inverse computation there gives
$$
 \psi^*(tI+P_0+Q_0)^{-1}\psi-1=\frac{F}{H t\ell^2 D}.
$$
The denominator is positive and bounded above at fixed $u,v,t$ since $H\le\ell^4$.

## Orientation

Choose the first basis vector to be $z$. For eigenvalues $g_1\le g_2$ the diagonal of $g$ is then $(u,g_1+g_2-u)$, and the magnitude of its off-diagonal entry is $\sqrt{(u-g_1)(g_2-u)}$. Similarly for $h$. For fixed spectra and fixed means, these choices leave just the relative phase of the off-diagonals. The matrices $P,Q$ are affine functions of $g,h$ respectively, with positive slopes (for $g$ the slope is $1/\det(I+g)$). Thus $j$ fills a closed interval, its endpoints corresponding to relative phases $0,\pi$. Either endpoint gives simultaneous real data including $z$; so does a collapsed interval, e.g. when a mean meets a spectral endpoint or a spectrum repeats.

Increase $j$ within the interval. This increases $F$, and the eigenvalues $\mu_-\le\mu_+$ of $PQ$ have fixed product $pq$ and increasing sum, so $\mu_-$ decreases and $\mu_+$ increases. If they already lie on opposite sides of the forbidden interval $(b,1-b)$, we can go all the way to the real endpoint. Otherwise stop at that endpoint or at the first cap on the middle edge, whichever comes first. In the latter case we have
$$
 j=\sigma+pq/\sigma,\qquad
 (\sigma=b,\ pq\le b^2)\quad\text{or}\quad
 (\sigma=1-b,\ pq\ge(1-b)^2). \tag{5}
$$
Equality in a product condition gives a repeated eigenvalue. As $PQ$ is similar to a positive definite matrix, it must be scalar in that case. Then $P,Q$ commute, hence are simultaneously diagonalizable with phases free to make $z$ real.


## One eigenvalue at a time

On either branch (5), substituting for $j$ makes (4) affine in **each** of the four eigenvalues of $P,Q$ separately. For instance $\bar p,p,d_p$ are each products of two affine factors in distinct variables, and no two of these three quantities multiply each other. Fix all eigenvalues already at their cap endpoints. For any remaining eigenvalue, move in a direction giving nondecreasing $F$ until reaching a boundary.

Here are the details ensuring the move is legitimate. Work in the current component of the allowed spectral interval and keep the ordering, the two means inside their respective spectral ranges after inversion $s\mapsto s/(1-s)$, (5) with its product condition, and $j$ inside its attainable orientation interval. These are sufficient by the construction with first vector $z$, and their bounds depend continuously on the moving eigenvalue away from 1. Unless a real case above has already occurred, all conditions on that eigenvalue are strict locally. Go to the first boundary in the chosen direction, keeping (5) as an identity. A tie in ordering, mean endpoint, orientation endpoint or product equality has already given real data. A cap endpoint $a,1-a,b,1-b$ freezes another variable. At 0 one graph has a kernel, hence a common direction on its outer edge, impossible in a strict violation by reduction to dimension five. The only noncompact case is 1.

Suppose, for example, one eigenvalue of $P$ approaches 1. Diagonalize $g$ with its diverging eigenvalue last, make $h$ real by a diagonal phase and make $z_1$ nonnegative by an overall phase. Since $u$ stays finite, $z\to(1,0)^\top$. Pass to a subsequence so the bounded real $h$ and the bounded vector $\sqrt g z$ converge. The latter may have a complex second component. But the normalized frame of $U$ has columns
$$
 (e_i-\sqrt{g_i}\,k_i)/\sqrt{1+g_i}
$$
in the endpoint and middle bases $e_i,k_i$. The second column tends to $-k_2$. Thus in the limit the four planes are real, each invariant under a phase change on $e_2$. That change makes the one possibly complex component of the limiting ray real, since $\sqrt h z$ has a real limit. The crossing bound passes to the limit and the displayed inverse gap stays strictly positive by $F$ nondecreasing. Interchanging the endpoint planes handles $Q$ approaching 1.

After at most four moves the only unresolved possibility has two distinct inner endpoints on each spectrum, i.e. spectra $\{a,1-a\}$ and $\{b,1-b\}$. Now $pq=AB\le1/16<(1-b)^2$, so only the low branch is possible. The [scalar comparison](scalar.md) rules it out.
