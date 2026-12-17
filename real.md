# Real counterexamples suffice

**Claim for review.** For [the six-dimensional question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2558), there is a strict counterexample over the complex numbers if and only if there is one using real symmetric projections in the same dimension.

In the all-double case this follows from the [graph reduction](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/six.md). We prove the assertion with one ray. We use the rank reduction, the one-channel comparison and the endpoint bound from the [same note](https://github.com/DelicateNorman/kcbs-threshold/blob/7eb7d67b3c038f0955201e1b7be2621c9e3ee30d/boundary.md). They allow us to assume four doubles and one ray, with positive scores at the ray. Indeed a zero overlap precludes positive excess; a unit ray overlap gives a joint direction, reducing to dimension five.

Use chord order $E,U,W,L,Z$ with $Z$ a ray. By graph approximation start with finite positive definite Grams $g,h$ on the two-space $H$. We may make them real by simultaneous conjugation and choose the maps into the two endpoint planes to be their positive square roots by independent choices of coordinates. Only the line parameter $z\in\mathbb C^2$ of unit length need still be complex. The ray is spanned by $(\sqrt g z,\sqrt h z,z)$.

## Fixing the ray data

Write
$$
 u=z^*gz,\quad v=z^*hz,\quad D=1+u+v,\qquad x=u/D,\quad y=v/D,\quad w=1/D.
$$
Reverse the order if necessary so $x\ge y$. Thus $0<y\le x$ and $x+y<1$. Let $f(s)=s(1-s)$. The squared scores on the ray edges to $E,L$ are $f(x),f(y)$, with $f(x)\ge f(y)$.

Suppose $V>t=M$. Then $t>0$ by the dimension-free estimate in [#2533](https://github.com/OpenRSI-Foundation/physics-commons/issues/2533). The comparison at the ray edge to $L$ gives
$$
 V(1-y+(1+\sqrt y)V)\le t .
$$
Consequently $t<y/(1+\sqrt y)$, and $t<\sqrt5-2$ by the phase bound. Hence $t<f(y)$: for $y\le (3-\sqrt5)/2$ use $(1-y)(1+\sqrt y)\ge1$, and for larger $y\le1/2$ use $f(y)\ge\sqrt5-2$.

Hold $t,u,v$ fixed for the rest of the proof. Put
$$
 A=t^2/f(y)=a(1-a),\quad B=t^2/f(x)=b(1-b),\qquad
 0<b\le a<y,\quad a<(3-\sqrt5)/2.
$$
Use the smaller roots. The last bound follows from $A<t<\sqrt5-2$. For the three remaining edges $EU,UW,WL$, the exact squared-score caps needed for crossing maximum at most $t$ are
$$
 A,\qquad B,\qquad B ,
$$
respectively: the ray crossings give these caps, and $AB<t^2$ already handles the outer pair. Thus if
$$
 P=g(I+g)^{-1},\qquad Q=h(I+h)^{-1},
$$
the eigenvalues of $P$ must belong to $[0,a]\cup[1-a,1]$, those of $Q$ and $PQ$ to $[0,b]\cup[1-b,1]$. Endpoints 1 for $P,Q$ are only used in limits.
