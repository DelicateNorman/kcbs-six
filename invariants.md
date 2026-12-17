# The all-double sector in five scalar coordinates

This note concerns the six-dimensional [KCBS threshold question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2558). We use chord order $A_j=P_{2j}$ so $A_j A_{j+2}=0$. Assume the five ranks are two. When looking for a strict counterexample we may assume every neighboring overlap has both singular values in $(0,1)$: a common vector would reduce the problem to dimension five; see [the lower-dimensional comparison](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/boundary.md). Alternatively use the graph representation below and a small generic perturbation. We do not require a simple spectrum.

Let $X_i$ be the overlap between orthonormal frames at $i,i+1$, mapping coordinates at $i+1$ to those at $i$. Write
$$
 c_i=\det(I-X_i X_i^*),\quad
 m_i=c_{i-1}c_{i+1},\quad
 x_i=1-c_i+m_i,\quad F_i=x_i^2-4m_i.
$$
Set
$$
 A=\sum_i c_i(1-c_{i+2}),\qquad
 B=\sum_i c_i(1-c_i)c_{i+2}c_{i+3},\qquad
 P=\prod_i c_i,\qquad \Delta=1-A+B+P .
$$

**Theorem.** The possible five-tuples with the open singular-value convention above are exactly
$$
 0<c_i<1,\qquad \sqrt{c_i}+\sqrt{m_i}\le1,\qquad\Delta\ge0. \tag{1}
$$
All are realizable over the reals. On this set the squared scores $T_i$ in chord order, so that $M^2=\max_i T_iT_{i+2}$, are
$$
 T_i=\tfrac12\left(c_i+m_i-(c_i-m_i)^2+|c_i-m_i|\sqrt{F_i}\right). \tag{2}
$$
The characteristic polynomial of $\sum_i A_i-2I_6$ is
$$
 p(v)=v^6+2v^5+A v^4-Bv^2-2P v+P. \tag{3}
$$
Thus $V$ is its largest real zero, and $V\le M$ if and only if $p(M)\ge0$ and $p'(M)\ge0$. Indeed $A,B,P>0$; Descartes' rule of signs gives exactly one positive zero of $p'$, with a change from decreasing to increasing for $p$. The matrix has positive eigenvalues as shown below.

## Geometric invariants

In the [graph representation](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/six.md) use the order $E,U,W,L,Z$. Here the two Gram parameters are $g,h$ and $G=I+g$, $K=I+h$, $D=I+g+h$. They are available without perturbation since the full overlaps at $E,U$ and $W,L$ make the graph pivots invertible. Further, $g,h$ are positive definite since these overlaps have no singular value one.


Set $H_0=I-G^{-1}$, $H_2=I-K^{-1}$. The middle squared cosines are the eigenvalues of $H_0H_2$, with product $c_0 c_2$. Rotate to obtain $\det(X_i X_i^*)=m_i$ at every edge. This gives the trace $x_i$ and makes the squared cosines the roots $\lambda_\pm$ of $z^2-x_i z+m_i$. The sum $\sqrt{c_i}+\sqrt{m_i}$ is at most one by Cauchy–Schwarz on $(\sqrt{\lambda_\pm},\sqrt{1-\lambda_\pm})$. Conversely (1) makes both roots strictly between zero and one. The larger of $\lambda_\pm(1-\lambda_\pm)$ is (2). The smaller times the larger is $p_i=c_i m_i$. In particular
$$
 M^4\ \ge\ \max_i p_i p_{i+2}=P\max_i c_i.
$$

For the orientation of $H_0,H_2$, the two traces are $2-x_0,2-x_2$ and their eigenvalue gaps are $\sqrt{F_0},\sqrt{F_2}$. The matrix product has trace $x_1$. Thus
$$
 \big(2x_1-(2-x_0)(2-x_2)\big)^2\le F_0 F_2 .
$$
This condition is also sufficient for those matrices to have that product trace. In diagonal coordinates for the first, a real rotation of the second at angle $\theta$ makes the unsquared left expression $\sqrt{F_0 F_2}\cos(2\theta)$; the complex case cannot exceed these extremes. This includes zero gaps. By expansion, right minus left in this inequality is $4c_1\Delta$.


This proves necessity. Given (1), choose real $H_0,H_2$ as just described, with eigenvalues the complements of the two roots on each corresponding edge. Use $g=(I-H_0)^{-1}-I$ and $h=(I-H_2)^{-1}-I$ for the graph construction, taking both square roots real and the full two-space at $Z$. We realize $c_0,c_2$ and $c_1=1-x_1+c_0c_2$. The determinant identities at 0 and 2 force $c_4=m_0/c_1$ and $c_3=m_2/c_1$ as required. At $\Delta=0$ the two matrices commute, giving an orthogonal sum of two qutrit systems. A strict violation therefore needs $\Delta>0$.


## Characteristic polynomial: high coefficients

Let $S=\sum_i A_i$. At the common site $i+1$ set $Y=X_i^* X_i$ and $Z'=X_{i+1}X_{i+1}^*$. The determinant of $I-Y-Z'$ equals $c_i c_{i+1}c_{i+3}$. Indeed rotate the common site to $Z$ in the graph representation, so $i=3$. Its two incident squared-overlap forms are $D^{-1/2}g D^{-1/2}$ and $D^{-1/2}h D^{-1/2}$. Their residual has determinant $1/\det D$. Moreover
$$
 c_3=\det G/\det D,\quad c_4=\det K/\det D,\quad
 c_1=\det D/(\det G\det K).
$$
For the last identity multiply $I-H_0H_2$ on the left by $G$ and right by $K$, obtaining $D$. The two-by-two determinant formula now gives
$$
 z_i=\operatorname{tr}(Y Z')
 = c_i+c_{i+1}-1+x_i x_{i+1}-c_i c_{i+1}c_{i+3}.
$$
Write $X=\sum_i x_i$. The nonzero eigenvalues of $S$ equal those of a $10$-dimensional Gram with identity diagonal blocks and off-diagonal blocks $X_i$ and their adjoints. Counting closed walks of length at most four yields
$$
 \begin{aligned}
 \operatorname{tr} S&=10,\quad \operatorname{tr} S^2=10+2X,\quad
 \operatorname{tr} S^3=10+6X,\\
 \operatorname{tr} S^4&=10+12X+2\sum_i(x_i^2-2m_i)+4\sum_i z_i.
 \end{aligned}
$$


The last two sums come respectively from alternating across a single edge and from using both edges of a two-step path. With $s_j=\operatorname{tr}(S-2I)^j$ the first four power sums are therefore
$$
 -2,\quad 2X-6,\quad 22-6X,\quad -54+12X+2\sum_i(x_i^2-2m_i)+4\sum_i z_i .
$$
Newton's identities give the coefficients below the leading one, in descending order:
$$
 2,\quad 5-X=A,\quad 0,\quad -(s_4+2s_3+A s_2)/4=-B.
$$

## Constant and linear terms

Since $S-2I=Z-Q-P_0$ with $Q,P_0$ the projections onto $C,F$ in the graph representation, the coordinate matrix $J=[Y,C,F]$ gives
$$
 S-2I=J\operatorname{diag}(D^{-1},-G^{-1},-K^{-1})J^*.
$$
Here $C=(A_0',0,I)^\top$, $F=(0,B_0',I)^\top$, $Y=(A_0',B_0',I)^\top$ for $A_0'^*A_0'=g$ and $B_0'^*B_0'=h$ (block columns). Subtract the last two columns of blocks from the first; the result has $-I$ in the bottom and zeros above. Thus $J$ is invertible with $|\det J|^2=\det g\det h$. This gives two positive eigenvalues by inertia and
$$
 p(0)=\frac{\det g\det h}{\det D\det G\det K}=P.
$$


Solving for the three block coordinates gives the diagonal blocks of $J^{-1}J^{-*}$:
$$
 I+g^{-1}+h^{-1},\qquad I+h^{-1},\qquad I+g^{-1}.
$$
Thus $\operatorname{tr}(S-2I)^{-1}=\operatorname{tr}\big(D(I+g^{-1}+h^{-1})-G(I+h^{-1})-K(I+g^{-1})\big)=2$. Jacobi's formula gives $p'(0)=-2P$. This completes (3).


## Why only one sign test is needed

In fact if $\Delta>0$ in (1), the second largest eigenvalue of $S-2I$ is **strictly below** $M$. Thus a violation is equivalent simply to $p(M)<0$.

Take $b$ to be the smallest of the ten principal cosines. Every one is between $b$ and $\sqrt{1-b^2}$ since the two incident overlap squares at each site sum to at most the identity. Put $r=(\sqrt5-1)/2$. The bounds in (1) give $c_i\le(1-b^2)^2$, whereas $c_{i-1} c_{i+1}=m_i\ge b^4$. Thus $b\le1-b^2$, and equality forces constant spectra and $\Delta=0$. Consequently
$$
 t=M\ge b^2(1-b^2)>b^2/(1+b).
$$
Use the [four-vertex comparison](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/boundary.md) in order $L,U,W,R,Z$ with middle edge containing that cosine. Use $\ell=1+t$ in the two Schur complements. In the singular decomposition of $U|_{\operatorname{ran}W}$ denote the left singular vectors by $p_1,p_2$ and right by $q_1,q_2$, with $b$ at index 1.


Restrict the left endpoint to $(L p_2)^\perp$ in $\operatorname{ran}L$, with projection $L_0$. The second channel contributes a nonnegative diagonal term to the Schur difference on this subspace, since its left direction is killed. The first channel together with the scalar background, scaled by $(1-b^2)(\ell^2-b^2)/(\ell+1)$, is strictly positive. Indeed in the normalized endpoint directions of $L_0p_1,Rq_1$ the matrix is
$$
 \begin{pmatrix}
 t(D+b^2\alpha^2)&-m(\ell-b^2)\\
 -m(\ell-b^2)&t(D+b^2\gamma^2)
 \end{pmatrix},\quad
 D=(1-b^2)(\ell^2-b^2),
$$
where $\alpha=\|L_0p_1\|,\gamma=\|Rq_1\|$ and $m=b\alpha\gamma$. The crucial bound is $m=\|L_0 U W R\|\le\|[L,U][W,R]\|\le M$, since $L_0$ kills the second channel. Then
$$
 t\sqrt{(D+b^2\alpha^2)(D+b^2\gamma^2)}
 \ge t(D+bm)>m(\ell-b^2),
$$
the strict inequality being equivalent to $t(1-b^2+(1+b)t)>m$. The remaining directions have positive diagonal $tD$.

It follows that the difference, hence also the upper Schur complement for $(2+t)I$ minus the Gram, is positive definite on a subspace of codimension at most one. All eliminated pivots are positive definite. By inertia this Gram has at most one eigenvalue at least $2+t$, as claimed.
