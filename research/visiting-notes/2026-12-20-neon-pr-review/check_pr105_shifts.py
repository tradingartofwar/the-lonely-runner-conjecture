"""Claude countercheck 2: random-shift search against PR #105 Thm 1,
sup_x min_i ||c_i.x - beta_i|| >= 1/(2 rho_mat). Grid/Monte-Carlo, float; a lower-resolution search, not a proof.
Requires numpy."""
import numpy as np, itertools
from fractions import Fraction
rng=np.random.default_rng(1)
def dist(z): return np.abs(z-np.round(z))
def rho(C):
    C=np.array(C); k=C.shape[1]; best=0
    # subspaces spanned by subsets
    for r in range(1,k+1):
        for S in itertools.combinations(range(len(C)),r):
            M=C[list(S)]
            if np.linalg.matrix_rank(M)!=r: continue
            cnt=sum(np.linalg.matrix_rank(np.vstack([M,c]))==r for c in C)
            best=max(best,cnt/r)
    return best
configs={'4vec2D':[(1,0),(0,1),(1,1),(1,-1)],
 '6vec2D':[(1,0),(0,1),(1,1),(1,-1),(1,2),(2,1)],
 '5vec2D':[(1,0),(0,1),(1,1),(1,2),(2,1)],
 '7vec3D':[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1),(1,1,1)],
 'mult':[(1,0),(1,0),(0,1),(1,1)]}
G=400
for name,C in configs.items():
    C=np.array(C,float); k=C.shape[1]; r=rho(C); target=1/(2*r)
    if k==2:
        g=np.stack(np.meshgrid(np.arange(G)/G,np.arange(G)/G),-1).reshape(-1,2)
    else:
        g=rng.random((400000,3))
    P=g@C.T
    worst=1
    for trial in range(300):
        b=rng.random(len(C))
        v=dist(P-b).min(1).max()
        worst=min(worst,v)
    print(name,'rho',r,'claim',round(target,4),'worst sup found',round(worst,4))
