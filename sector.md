# Two exclusions and a real reduction for the mixed ranks

Keep the [fixed data](real.md), including $x\ge y$, $w=1/D$ and $0<b\le a<y$; $P=g(I+g)^{-1}$ and $Q=h(I+h)^{-1}$. Write $\mu_-\le\mu_+$ for the eigenvalues of $PQ$. Here and below we work with finite positive definite Grams, which suffice by perturbation for a strict inequality.

**Claim.** In any violation one must have
$$
 \mu_- \le b,\qquad \mu_+ \ge 1-b,\qquad
 \frac{xy}{(1-y)(1-x)}<1-b. \tag{6}
$$
Moreover a real violation with the same $x,y,w$ and no larger crossing maximum then exists.

## The high end

Set $c=u/(1+u)=x/(1-y)$ and $d=v/(1+v)=y/(1-x)$. Suppose $cd\ge1-b$. The scalar graph with parameters $u,v$ is a qutrit pentagon with squared scores $f(c), f(cd), f(d), f(y), f(x)$ in chord order. The first three are at most $B$ since all three arguments belong to $[1-b,1]$. Thus its crossing maximum is at most $t$ by [the score caps](real.md).

In the inverse test $z^*Rz$ cannot exceed the scalar value
$$
 (1+1/(t+\ell u)+1/(t+\ell v))^{-1}.
$$
Indeed $z^*Rz$ is the minimum of $\sum_{i=0}^2 z_i^* C_i z_i$ with $\sum z_i=z$ and $(C_0,C_1,C_2)=(I,tI+\ell g,tI+\ell h)$. The optimizer is $z_i=C_i^{-1}Rz$ by completing squares. Restricting the three vectors to scalar multiples of $z$ gives the stated upper bound. The two-dimensional inverse test works verbatim for one-dimensional Grams. Since the qutrit obeys $V\le M$ by the two-ray result, this upper bound is at most $t+t^2\ell D$, ruling out a violation.

In particular $\mu_-\ge1-b$ is impossible. Otherwise $Q\succeq(1-b)P^{-1}$, so by scalar concavity of $h\mapsto h/(1+h)$ on its eigenvalues and Cauchy–Schwarz for $g$,
$$
 d\ge z^*Qz\ge(1-b)(1+z^*g^{-1}z)\ge (1-b)/c.
$$

## The low end

Suppose $\mu_+\le b$. Enlarge the spectral caps to $a$ throughout, so outer eigenvalues are in $[0,a]\cup[1-a,1]$ and $\mu_+\le a$. Each outer matrix has a high eigenvalue: the largest is at least $c$ or $d$ respectively, both greater than $a$. Neither can have two high eigenvalues. If $P\succeq(1-a)I$, then $Q^{1/2}PQ^{1/2}\succeq(1-a)Q$, giving $\mu_+\ge(1-a)^2>a$; similarly for $Q$.

Write the two ordered spectra as $(i,j)$ and $(k,m)$. In this section write $\tau$ for the trace of $PQ$ (called $j$ in [formula (4)](pushing.md)). Since $\det(a I-PQ)\ge0$,
$$
 \tau\le a+ijkm/a.
$$
Substitute this upper bound into (4) to obtain $\widehat F\ge F$. The substitution need not be attainable: we are only bounding an expression, and the coefficient of the trace is positive. The resulting expression is affine in each of $i,j,k,m$ separately. It suffices to bound it at the 16 corners of the following box, since all intermediate values are convex combinations:
$$
 0\le i,k\le a,\quad
 \max(1-a,1-w/(1-y))\le j\le1,\quad
 \max(1-a,y/(w+y))\le m\le1.
$$
The last two constraints use $j\ge c$ and $m\ge d$. The [finite sign proof](corners.md) gives $\widehat F\le0$ throughout. This excludes the low end.


## Straddling the forbidden interval

The caps leave just (6). Now fix the two outer spectra and use $z$ as first coordinate. As shown in [the orientation argument](pushing.md), the largest attainable trace occurs for simultaneous real data including $z$. Increasing the trace at fixed product decreases $\mu_-$ and increases $\mu_+$, so the middle cap is preserved. Formula (4) is increasing in this trace, hence the strict inequality persists. Taking real square roots in the graph gives real projections. This proves the claim without using singular limits. The longer spectral continuation argument in the companion note gives an independent route to reality, without the two exclusions.
