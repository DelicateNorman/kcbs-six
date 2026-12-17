"""Second coefficient check, via rational samples of (4) and interpolation."""
from fractions import Fraction as R

if not __debug__: raise RuntimeError("enable assertions")

def target(j,k):
    # d=j, z=k; avoid removable singularities in the sampling formula.
    r = R(31*k,50*(1+k))
    a = r*r
    A = a*(1-a)
    e = (r+j*(1-a))/(1+j)
    den = 1-a+e*e
    t = r*(1-a)*e/den
    l = 1+t
    y = e*e/den
    w = a*(1-y)
    x = 1-y-w
    u,v = x/w,y/w
    dp = (t+a)*(t+1-a)
    j0 = a+A*A/a
    H = l**4-l*l*j0+A*A
    F = dp**2+A*dp*(2*t+l*(u+v))-(t+t*t*l*(1+u+v))*H
    return -F*w/l**2 * den**5 * (1+j)**10 * (50*(1+k))**25 / (a*(1-r-a))

def coeff(values,degree):
    # Newton interpolation at positive integers followed by monomial conversion.
    row = list(values)
    ans = [R(0)]*(degree+1)
    term = [R(1)]
    for i in range(degree+1):
        for s,c in enumerate(term):
            ans[s] += c*row[0]
        row = [b-a for a,b in zip(row,row[1:])]
        term = [b/(i+1)-a for a,b in zip(term+[R(0)],[R(0)]+term)]
    assert row and not any(row)
    return ans

table = [coeff([target(j,k) for k in range(1,33)],25) for j in range(1,17)]
C = [coeff(col,10) for col in zip(*table)]
assert all(x.denominator==1 and x>=0 for row in C for x in row)
nz = [sum(x>0 for x in col) for col in zip(*C)]
assert min(nz)>0 and all(x>0 for x in C[-1])
print("512 exact samples of (4), bidegree (10,25); nonzero counts by d power:",nz)
print("integer coefficients:",sum(nz),"positive,",26*11-sum(nz),"zero")
