"""Claude countercheck 1: recompute PR #16 Theorem 5 product bound vs MSS and Allikvere Rem. 3.9.
Finds minimal M_r with C0(M_r, delta_r) > N-1 by numerical quadrature (float; independent of PR #16 code).
Requires numpy. Prints log10 of each bound."""
import numpy as np, math
u=np.linspace(0,0.5,40001)
def C0(M,d):
    z=np.cos(np.pi*u)/math.cos(math.pi*d)
    T=np.where(np.abs(z)<=1, np.cos(M*np.arccos(np.clip(z,-1,1))), np.cosh(M*np.arccosh(np.maximum(z,1))))
    return 2*np.trapezoid(T**2,u)
def Mmin(k,d):
    lo,hi=1,1
    while C0(hi,d)<=k: hi*=2
    while lo<hi:
        m=(lo+hi)//2
        if C0(m,d)>k: hi=m
        else: lo=m+1
    return lo
print("N  log10(PR16 max-speed bound)  log10(MSS sum bound)  log10(Allikvere R3.9 sum bound)")
for N in list(range(6,21))+[30,50]:
    k=N-1; tot=0.5*(N-2)*math.log10(N-2)
    for r in range(N-2):
        tot+=math.log10(Mmin(k,1/(r+2)-1/N))
    mss=(N-2)*math.log10(math.comb(N,2))
    al=(math.lgamma(N+1)+math.lgamma(N)-(N-1)*math.log(2))/math.log(10)
    print(N, round(tot,2), round(mss,2), round(al,2), flush=True)
