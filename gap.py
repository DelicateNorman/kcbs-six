"""Exact inverse-gap check using independent Gaussian rational six-space frames."""
from random import Random
from sympy import Matrix,eye,zeros,I,Rational as R,expand,cancel

if not __debug__: raise RuntimeError("enable assertions")
rng = Random(1508)
def mat(n):
    return Matrix(2,n,lambda i,j: R(rng.randrange(-5,6),3)+I*R(rng.randrange(-4,5),3))

def scalar(x):
    return expand(x[0,0])

def proj(X):
    return (X*(X.H*X).inv()*X.H).expand()

def gap(A,B,z,t):
    E,L,K = eye(6)[:,:2],eye(6)[:,2:4],eye(6)[:,4:]
    U,W = E-K*A.H,L-K*B.H
    ray = (E*A+L*B+K)*z
    other = proj(E)+proj(U)+proj(W)+proj(L)
    # Directly invert the six-dimensional shifted sum; only the ray is omitted.
    actual = scalar(ray.H*((2+t)*eye(6)-other).inv()*ray)/scalar(ray.H*ray)-1
    g,h = (A.H*A).expand(),(B.H*B).expand()
    u = scalar(z.H*g*z)/scalar(z.H*z)
    v = scalar(z.H*h*z)/scalar(z.H*z)
    D,l = 1+u+v,1+t
    J = eye(2)
    P,Q = J-(J+g).inv(),J-(J+h).inv()
    dp,dq = (t*J+P).det(),(t*J+Q).det()
    bp,bq = (J-P).det(),(J-Q).det()
    H = expand(l**4-l*l*(2-P.trace()-Q.trace()+(P*Q).trace())+bp*bq)
    F = expand(dp*dq+bp*dq*(t+l*u)+bq*dp*(t+l*v)-(t+t*t*l*D)*H)
    assert cancel(actual*H*t*l*l*D-F)==0
    assert (l*l-1)**2 <= H <= l**4
    return int(bool(F>0))-int(bool(F<0))

out = [gap(mat(2),mat(2),mat(1),t) for t in [R(1,200),R(1,10),R(1,4)] for _ in range(12)]
out.append(gap(eye(2),zeros(2),Matrix([1,I]),R(1,20)))
assert min(out)<0<max(out)
print("exact six-dimensional inverse gap:",len(out),"verified; signs",out.count(-1),out.count(0),out.count(1))
