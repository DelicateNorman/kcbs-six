# Finite sign certificate for the low end

Use the [box](sector.md) and [formula (4)](pushing.md) with the trace replaced by $\tau=a+ijkm/a$. Our target at the corners is
$$
 -w\widehat F=(tw+t^2\ell)H-wd_p d_q-\bar p d_q(tw+\ell x)-\bar q d_p(tw+\ell y)\ge0.
$$
We only use $0<a<(3-\sqrt5)/2$, $a\le y\le1/2$, $t^2=a(1-a)y(1-y)$ and $0<w\le1-2y$. Set
$$
 r=\sqrt a,\quad U=1-a,\quad e=\sqrt{Uy/(1-y)},\quad
 l_0=ay/U,\quad l_1=a(1-y).
$$
Thus $0<r<(\sqrt5-1)/2$, $r\le e\le\sqrt U$. If $e\le U$ then $l_0\le l_1\le 1-2y$. If $e\ge U$ these inequalities reverse. The lower limits for $j$ and $m$ change formula at $w=l_1$ and $w=l_0$, respectively. The table covers all possibilities. The last row extends the intervals: it uses $e\le1$ and $w\le l_1$; this only adds points and the same lower-limit formulas still apply.

|row|$e$|$w$|lower $j$|lower $m$|
|:--|:--|:--|:--|:--|
|1|$[r,U]$|$[l_1,1-2y]$|$U$|$U$|
|2|$[r,U]$|$[l_0,l_1]$|$1-w/(1-y)$|$U$|
|3|$[r,U]$|$[0,l_0]$|$1-w/(1-y)$|$y/(w+y)$|
|4|$[U,1]$|$[0,l_1]$|$1-w/(1-y)$|$y/(w+y)$|

In each row, for $d,s\ge0$, set $h=1+d$, $E=e_{\min}+d e_{\max}$ and $e=E/h$. Then set $w=(w_{\min}+s w_{\max})/(1+s)$ with bounds taken at this $e$. With
$$
 Y=E^2,\quad Z=U h^2,\quad D'=Y+Z,\quad T=rUEh,\quad L=D'+T,
$$
we have $y=Y/D'$, $t=T/D'$, $\ell=L/D'$, and $w=W/(CD')$. Here $(W,C)$ in table order are
$$
 \begin{aligned}
 &(aZ+s(Z-Y),1+s), & &(a(Y+sZU),U(1+s)),\\
 &(aYs,U(1+s)), & &(aZs,1+s).
 \end{aligned}
$$
Use both choices $0,a$ for $i,k$. For $j,m$ use 1 and their lower limits. Denote the chosen denominators for $j,m$ by $J,M'$: use 1 for constants, $ZC$ for $1-w/(1-y)$ and $CY+W$ for $y/(w+y)$. These denominators are positive.

Multiply the target by $CJM'(D')^7$ and expand in powers of $d,s$. In particular $H$ uses denominator $JM'(D')^4$, and $t^2\ell$ uses $(D')^3$. For each nonzero coefficient polynomial in $r$, divide once by $1-r-r^2$ if exact. This factor is positive here. For the remaining polynomial $\sum_{j=0}^n c_j r^j$ check
$$
 \sum_{j=0}^k \binom{n-j}{k-j}\,31^j 50^{n-j}c_j\ge0,\qquad 0\le k\le n .
$$

These are the coefficients after $r=31z/(50(1+z))$ and multiplication by $(50(1+z))^n$. They prove nonnegativity since $r<31/50$. Thus the target is nonnegative for finite $d,s$. The upper endpoints follow by continuity of the **normalized** expression (first let $s$ tend to infinity, then $d$ as needed).

The integer operations above are implemented in [box.py](box.py). In row order the 16 choices each give, in aggregate, 480, 648, 832, 832 nonzero coefficient polynomials. Respectively 120, 204, 76, 4 admit the division. No negative transformed coefficients occur. [audit.py](audit.py) checks the signs again by Sturm counts and compares the cleared expansions at 1,728 rational points to direct substitution into the normalized expression. The rational samples are controls; the coefficient inequalities prove the result.
