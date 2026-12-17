"""Exact polynomial checks for the endpoint argument. Requires SymPy."""
import sympy as s

if not __debug__: raise RuntimeError("enable assertions")
t,x,y,w,a,b,u,v,sigma = s.symbols('t x y w a b u v sigma')
l = 1+t
P1,P2,Q1,Q2 = roots = s.symbols('p1 p2 q1 q2')
p,p0,dp = P1*P2,(1-P1)*(1-P2),(t+P1)*(t+P2)
q,q0,dq = Q1*Q2,(1-Q1)*(1-Q2),(t+Q1)*(t+Q2)
j = sigma+p*q/sigma
H = l**4-l*l*(2-sum(roots)+j)+p0*q0
F = dp*dq+p0*dq*(t+l*u)+q0*dp*(t+l*v)-(t+t*t*l*(1+u+v))*H
for z in roots:
    assert s.diff(F,z,2)==0
A,B = a*(1-a),b*(1-b)
endpoint = dict(zip((*roots,sigma),(a,1-a,b,1-b,b)))
h = (l*l-b)*(l*l-(1-b)*A)
assert s.cancel(H.subs(endpoint)-h)==0
assert s.expand(s.diff(h,b)+(1-A)*l*l-(1-2*b)*A)==0
L = (A*(B+l*t)-t*t*h)/l-t*y*(A-B)-t*w*((1-b)*(1-b-A)+t+t*t)
assert s.cancel(w*F.subs(endpoint).subs({u:(1-y-w)/w,v:y/w})-l*l*L)==0
print("affinity in all four variables and endpoint expansion: OK")

# eta = sqrt(a)*xi. Use D = 1-a+eta^2.
r,e,d,z = s.symbols('r e d z')
D = 1-r*r+e*e
J = -L.subs(b,a).subs(w,a*(1-y)).subs(a,r*r)
N = s.Poly(s.cancel(D**5*J.subs({t:r*(1-r*r)*e/D,y:e*e/D})),r,e,domain='ZZ')
assert N.degree(e)==10
T = s.Poly(sum(c*r**i*(r+(1-r*r)*d)**j*(1+d)**(10-j)
               for (i,j),c in N.terms()),d,r,domain='ZZ')
U = T.exquo(s.Poly(r*r*(1-r-r*r),d,r,domain='ZZ'))
assert (U.degree(d),U.degree(r))==(10,25)
print("coefficient index, degree, #positive, #zero after interval substitution")
for i in range(11):
    p = s.Poly(U.as_expr().coeff(d,i),r)
    m = p.degree()
    q = s.Poly(sum(c*(31*z)**j*(50*(1+z))**(m-j) for (j,),c in p.terms()),z)
    assert q.degree()==m and all(c>=0 for c in q.all_coeffs())
    print(i,m,len(q.terms()),m+1-len(q.terms()))
print("all signs pass (including the leading coefficient at d = infinity)")
