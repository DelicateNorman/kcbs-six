"""Symbolic identities for five scalar invariants, then independent frame checks."""
from sympy import symbols,expand,Matrix,eye,zeros,Rational as R,I,Poly
from random import Random
if not __debug__:raise ValueError("enable assertions")
def data(c):
    m=[c[i-1]*c[i-4] for i in range(5)]
    x=[1-c[i]+m[i] for i in range(5)]
    F=[x[i]**2-4*m[i] for i in range(5)]
    A=sum(c[i]*(1-c[i-3]) for i in range(5))
    B=sum(c[i]*(1-c[i])*c[i-3]*c[i-2] for i in range(5))
    P=c[0]*c[1]*c[2]*c[3]*c[4]
    return m,x,F,A,B,P
c=symbols("a b c d e")
m,x,F,A,B,P=data(c)
for i in range(5):
    r=i-3
    assert not expand(F[i]*F[r]-(2*x[i-4]-(2-x[i])*(2-x[r]))**2-4*c[i-4]*(1-A+B+P))
    assert expand(c[i]*m[i]*c[r]*m[r]-P*c[i-4])==0
    assert expand(x[i]*(1-x[i])+2*m[i]-c[i]-m[i]+(c[i]-m[i])**2)==0
z=[c[i]+c[i-4]-1+x[i]*x[i-4]-c[i]*c[i-4]*c[i-2] for i in range(5)]
s2=2*sum(x)-6
s3=22-6*sum(x)
s4=-54+12*sum(x)+2*sum(t*t for t in x)-4*sum(m)+4*sum(z)
assert expand(s4+2*s3+A*s2-4*B)==0
print("orientation, crossings, trace and Newton identities")

def star(X):return X.conjugate().T
def proj(X):return (X*(star(X)*X).inv()*star(X)).expand()
def check(x,y):
    E,L,H=eye(6)[:,:2],eye(6)[:,2:4],eye(6)[:,4:]
    frames=[E,E-H*star(x),L-H*star(y),L,E*x+L*y+H]
    projs=list(map(proj,frames))
    cs=[]
    for i,W in enumerate(frames):
        T=star(W)*(eye(6)-projs[i-4])*W
        cs.append(expand(T.det()/((star(W)*W).det())))
    m,tr,F,A,B,P=data(cs)
    S=sum(projs,zeros(6))-2*eye(6)
    # Direct characteristic polynomial, no compressed determinant formula.
    coeffs=S.charpoly().all_coeffs()
    assert all(expand(s-t)==0 for s,t in zip(coeffs,[1,2,A,0,-B,-2*P,P]))
    for i,X in enumerate(projs):
        assert expand((X*projs[i-4]).trace()-tr[i])==0
    assert 1-A+B+P>=0
    return 1-A+B+P
rng=Random(233)
def draw():
    while True:
        X=Matrix(2,2,lambda i,j:R(rng.randrange(-4,5),2)+I*R(rng.randrange(-3,4),3))
        if X.det()!=0:return X
values=[check(draw(),draw()) for _ in range(30)]
assert check(eye(2),eye(2))==0
assert check(Matrix([[0,0],[0,1]]),Matrix([[2,1],[1,1]]))>=0
print("32 exact complex or boundary realizations;",sum(bool(v>0) for v in values),"strict orientation checks")
