# The last orientation branch cannot violate the bound

Use the variables of [the real reduction](real.md) and [the spectral moves](pushing.md). In the remaining case $p=\bar p=A$, $q=\bar q=B$, $d_p=A+\ell t$, $d_q=B+\ell t$, $j=b+(1-b)A$. Hence $H=(\ell^2-b)(\ell^2-(1-b)A)$. Substitution into (4), using $x=1-y-w$, gives
$$
 \frac{F}{D\ell^2}
 =\frac{ A(B+\ell t)-t^2 H}{\ell}
 -t y(A-B)-t w[(1-b)(1-b-A)+t+t^2].
$$
Bound this expression above by replacing $b$ with $a$, including in $B=b(1-b)$, keeping $A,t,y,w$ fixed. Indeed $B$ increases, $H$ has derivative $-(1-A)\ell^2+(1-2b)A<0$, and $(1-b)(1-b-A)$ decreases. This is only an algebraic bound; the modified point need not be feasible.

Since $u\le(1-a)/a$, we have $w\ge a(1-y)$. The coefficient of $w$ is negative. Consequently $F/(D\ell^2)\le L_*$, where
$$
 L_*=\frac{A(A+\ell t)-t^2(\ell^2-a)(\ell^2-(1-a)A)}{\ell}
       -ta(1-y)[(1-a)(1-a-A)+t+t^2].
$$
Here $a\le y\le (1-a)/(2-a)$ by $x\ge y$ and the bound on $w$; $t^2=A y(1-y)$.

## Exact sign certificate

Let $r=\sqrt a$, so $0<r<(\sqrt5-1)/2<31/50$. Put
$$
 e=\sqrt{y(1-a)/(1-y)},\qquad D_0=1-a+e^2 .
$$
Then $r\le e\le 1-r^2$, $y=e^2/D_0$ and $t=r(1-r^2)e/D_0$. After substitution form
$$
 N(r,e)=-D_0^5 L_* .
$$
It is a polynomial: after expansion the term with division by $\ell$ in $-L_*$ becomes
$$
 t^2\ell^3-t^2\ell[a+(1-a)A]+(t-1)A^2-t A.
$$
For $d\ge0$ set $e=(r+(1-r^2)d)/(1+d)$ and expand
$$
 (1+d)^{10}N(r,e)=r^2(1-r-r^2)\sum_{i=0}^{10}p_i(r)d^i.
$$

All $p_i$ are positive on $0<r<31/50$. Here are compact reproduction details. For each polynomial of degree $m$ replace each monomial $c r^j$ by $c(31z)^j(50+50z)^{m-j}$ and collect. The following table gives the degrees and number of positive coefficients. All others are zero.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $m$ |16|17|20|21|22|23|24|25|25|25|24|
| positive |11|17|21|22|23|24|25|26|26|26|25|

These finite identities and signs are checked in [scalar.py](scalar.py) by polynomial arithmetic. [interpolate.py](interpolate.py) independently checks via rational values of (4), using a common degree 25 in the last substitution. Taking $z=50r/(31-50r)>0$ proves positivity. The upper endpoint $e=1-r^2$ uses $p_{10}$ by taking the limit after division by $(1+d)^{10}$. Thus $L_*<0$, contradicting $F>0$. This completes the proof that real examples suffice. It does not decide whether one exists.
