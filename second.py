"""Independent spectral check: rational lower bounds on M and exact inertia."""
from random import Random
from math import isqrt
from sympy import Matrix,eye,zeros,Rational as R,I,expand

if not __debug__: raise RuntimeError("enable assertions")

def proj(x): return (x*(x.H*x).inv()*x.H).expand()

def lower(x):
    # dyadic floor, including irrational roots
    scale = 2**80
    assert x>=0
    return R(isqrt(int(x*scale*scale)),scale)

def check(A,B):
    E,L,K = eye(6)[:,:2],eye(6)[:,2:4],eye(6)[:,4:]
    fs = [E,E-K*A.H,L-K*B.H,L,E*A+L*B+K]
    ps = [proj(U) for U in fs]
    scores = []
    for i,U in enumerate(fs):
        D = ps[i]*ps[i-4]-ps[i-4]*ps[i]
        T = (-(U.H*U).inv()*U.H*D*D*U).expand()
        tr,det = expand(T.trace()),expand(T.det())
        scores.append((tr+lower(tr*tr-4*det))/2)
    t = lower(max(scores[i]*scores[i-3] for i in range(5)))
    S = sum(ps,zeros(6))-2*eye(6)
    roots = S.charpoly().set_domain("QQ")
    # Sturm counts, with simple roots checked separately.
    assert roots.gcd(roots.diff()).degree()==0
    assert roots.count_roots(0,None)==2 and roots.count_roots(t,None)<=1
    return bool(roots.count_roots(t,None))

rng = Random(1217)
def draw():
    while True:
        A = Matrix(2,2,lambda i,j:R(rng.randint(-3,4),3)+I*R(rng.randint(-4,5),2))
        if A.det():return A

results = [check(draw(),draw()) for _ in range(36)]
# Nearly coincident scalar graph parameters, one very small overlap,
# and an extreme anisotropy. Keep the noncommuting perturbations.
for j in [2,5,10,15]:
    d = R(1,10**j)
    for x,y in [(R(127202,100000),R(127202,100000)),(d,2),(d,1/d)]:
        results.append(check(Matrix.diag(x,y+d),Matrix([[x+d,d],[0,y]])))
print(len(results),"Sturm counts on six-space frames: second eigenvalue strictly below M")
print(sum(results),"largest eigenvalues above the dyadic lower threshold")
