"""Alternative root counts and rational checks of the box expansion."""
from flint import fmpq as Q, fmpq_poly as Poly
from itertools import product
import box

if not __debug__:raise RuntimeError("enable assertions")
def changes(seq):
    signs=[int(t>0) for t in seq if t]
    return sum(a!=b for a,b in zip(signs,signs[1:]))

def sturm(c):
    a=Poly(c)
    while not a[0]:a=a.right_shift(1)
    g=Poly([1,-1,-1])
    while not a%g:a=a//g
    R=Q(31,50)
    assert a(0)>0 and a(R)>0
    b=a.derivative()
    seq=[a]
    while b:
        seq.append(b)
        a,b=b,-(a%b)
        if b:b=Poly(b.numer())
    assert changes(p(0) for p in seq)==changes(p(R) for p in seq)

def sample(r,h,s,mode,bits):
    # Evaluate normalized expressions without clearing denominators.
    a=r*r
    U=1-a
    e=(r+U*h)/(1+h) if mode<3 else (U+h)/(1+h)
    y=e**2/(U+e**2)
    t=r*U*e/(U+e**2)
    l=1+t
    left,right=a*y/U,a*(1-y)
    lo,hi=[(right,1-2*y),(left,right),(0,left),(0,right)][mode]
    assert lo<=hi
    w=(lo+hi*s)/(1+s)
    x=1-y-w
    i,j,k,m=[p[b] for p,b in zip([(0,a),(1,max(U,x/(1-y))),(0,a),(1,max(U,y/(w+y)))],bits)]
    dp,dq=(t+i)*(t+j),(t+k)*(t+m)
    bp,bq=(1-i)*(1-j),(1-k)*(1-m)
    tau=a+i*j*k*m/a
    H=l**4-l*l*(2-i-j-k-m+tau)+bp*bq
    val=(w*t+t*t*l)*H-w*dp*dq-bp*dq*(t*w+l*x)-bq*dp*(t*w+l*y)
    D=(U+e*e)*(1+h)**2
    C=(1+s)*(U if mode in (1,2) else 1)
    J=(1-y)*D*C if bits[1] and mode>0 else 1
    M=(y+w)*D*C if bits[3] and mode>1 else 1
    return val*D**7*C*J*M

tests=list(product([Q(1,7),Q(3,8),Q(8,13)],[Q(0),Q(1,2),Q(8)],[Q(0),Q(1,3),Q(4)]))
total=0
for mode in range(4):
    for bits in product([0,1],repeat=4):
        f=box.poly(mode,*bits)
        vals=[Q(0)]*len(tests)
        for (j,k),c in box.rows(f):
            sturm(c)
            total+=1
            p=Poly(c)
            for n,(r,h,s) in enumerate(tests):
                vals[n]+=p(r)*h**j*s**k
        assert vals==[sample(*args,mode,bits) for args in tests]
print(total,"independent Sturm sign checks and",64*len(tests),"exact comparisons to normalized (4)")
