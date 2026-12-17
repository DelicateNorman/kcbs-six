"""Integer polynomial certificate for all 64 boxes; see corners.md."""
from flint import fmpz_mpoly_ctx
from math import comb
from itertools import product
from collections import defaultdict
r,d,s=fmpz_mpoly_ctx.get(("r","d","s")).gens()

def poly(mode,il,jl,kl,ml):
 # Each bit picks one endpoint. Here j/J and m/M are the high values.
 a=r*r;U=1-a;h=1+d;E=(r+U*d if mode<3 else U+d)
 Y=E**2;Z=U*h*h;D=Y+Z;T=r*U*E*h;L=D+T
 W,C=[(a*Z+s*(Z-Y),1+s),(a*(Y+s*Z*U),U*(1+s)),(a*Y*s,U*(1+s)),(a*Z*s,1+s)][mode]
 X=C*Z-W
 i=il*a;k=kl*a
 j,J=(U,1) if mode==0 else (Z*C-W,Z*C)
 m,M=(U,1) if mode<=1 else (C*Y,C*Y+W)
 if not jl:j=J=1
 if not ml:m=M=1
 bp=(1-i)*(J-j);bq=(1-k)*(M-m)
 dp=(T+i*D)*(T*J+j*D);dq=(T+k*D)*(T*M+m*D)
 # N/(JM) is the trace bound for (I-P)(I-Q).
 N=(2-i-k+a)*J*M-j*M-m*J+il*kl*a*j*m
 H=L**4*J*M-L**2*D**2*N+bp*bq*D**4
 return (T*W*D+T*T*L*C)*H-dp*dq*W*D**2-bp*dq*(T*W+L*X)*D**3-bq*dp*(T*W+L*C*Y)*D**3

def rows(f):
    blocks=defaultdict(dict)
    for (i,j,k),x in f.to_dict().items():
        blocks[int(j),int(k)][int(i)]=int(x)
    for jk,co in sorted(blocks.items()):
        yield jk,[co.get(i,0) for i in range(max(co)+1)]

def positive(c):
    # Optional exact division by 1-r-r^2 in ascending powers.
    q=c[:]
    for j in range(len(q)-2):
        q[j+1]+=q[j]
        q[j+2]+=q[j]
    removed=int(q[-2:]==[0,0])
    if removed: c=q[:-2]
    n=len(c)-1
    v=[0]*(n+1)
    for i,p in enumerate(c):
        h=p*31**i*50**(n-i)
        for j in range(i,n+1):
            v[j]+=comb(n-i,j-i)*h
    if min(v)<0 or v[-1]<=0:raise ArithmeticError("sign certificate failed")
    return removed

if __name__=="__main__":
    for mode in range(4):
        count=removed=0
        for bits in product([0,1],repeat=4):
            f=poly(mode,*bits)
            for jk,c in rows(f):
                count+=1
                removed+=positive(c)
        print("region",mode+1,"16 corners;",count,"nonzero rows;",removed,"divisions")
