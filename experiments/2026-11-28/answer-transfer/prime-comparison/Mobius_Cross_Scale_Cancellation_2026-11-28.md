# Where cancellation happens across Mertens scales

**Research note · 28 November 2026**

At 100 million, two signed totals of about 25.35 million differ by 1,928. This investigation identifies whole families of terms whose net contribution is known exactly. It also separates an error caused by integer rounding from the part that still requires a square-root bound. Shared prime factors determine the complete-period mean square of that error. Used as a numerical prediction on a fresh interval of 400 million consecutive integers, the formula gave 29.4582 and the measured root-mean-square error was 29.4524.

The arithmetic identities and estimates below use classical Möbius inversion, elementary periodic sums and the large sieve. These are deductions for the present representation. Their mathematical priority has not been independently assessed.

## 1. Whole families cancel

The Möbius function $\mu(n)$ is zero on integers divisible by a square greater than 1 and otherwise gives the sign $(-1)^r$ for an integer with $r$ prime factors. Write $M(y)=\sum_{n\le y}\mu(n)$, with $M(y)=0$ for $y<1$.

Summing the divisor identity $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ gives $\sum_{k\le x} M(x/k)=1$ for $x\ge1$. The even-indexed terms have the same sum at $x/2$. Therefore the sum over **all odd** $k$, including 1, is zero for $x\ge2$, is one for $1\le x<2$, and is zero below 1. In particular,

$$
M(x)=-\sum_{3\le k\le x,\ k\text{ odd}}M(x/k)\qquad (x\ge2).
$$

For an odd $d\ge3$, the terms on the right indexed by multiples of $d$ are a complete copy of that odd sum at $x/d$. Before the outer minus sign, their total is exactly $\mathbf1_{x/2<d\le x}$. All odd multiples of 3 therefore cancel for every $x\ge6$.

At $x=30$, the multiples of 3 have indices $3,9,15,21,27$. Their values are $-1,-1,0,+1,+1$. The odd multiples of 7 also cancel. The two groups overlap at 21, whose contribution is $+1$. Their union therefore has sum $-1$. More generally, if odd $a,b\le x/2$ are individually balanced, their union has raw sum $-1$ exactly when $x/2<\operatorname{lcm}(a,b)\le x$, and zero otherwise. Inclusion–exclusion gives the analogous rule for any finite list. This boundary condition is why independently valid deletions cannot always be combined.

### How much cancellation can be removed exactly?

Take $Q$ to be the product of 2 and successive small odd primes. Möbius inversion gives

$$
\sum_{k\le x,\ (k,Q)=1} M(x/k)=\sum_{d\mid Q,\ d\le x}\mu(d).
$$

For $x\ge Q>1$, the right side vanishes. Isolate $k=1$ and the remaining terms reproduce $M(x)$ exactly. At $x=100,000,000$, the following are the positive and negative totals **after** applying the outer minus sign.

| Multipliers retained | Largest $M$ argument used | Positive total | Magnitude of negative total | Difference |
|---|---:|---:|---:|---:|
| Odd multipliers starting at 3 | 33,333,333 | 25,356,835 | 25,354,907 | 1,928 |
| Coprime to 6, starting at 5 | 20,000,000 | 16,905,244 | 16,903,316 | 1,928 |
| Coprime to 30, starting at 7 | 14,285,714 | 13,524,338 | 13,522,410 | 1,928 |
| Coprime to every prime through 19, starting at 23 | 4,347,826 | 8,673,775 | 8,671,847 | 1,928 |

The last row deletes 16,683,060 units from each side. Across 256 prespecified, stratified cutoffs between 100 million and 200 million, this rule removed between 65.7938% and 65.8005% of the original combined magnitude. Every signed result agreed with a direct Möbius sieve.

There is an obstruction to simply repeating these deletions. Every prime index $k$ in $(x/2,x]$ contributes $M(1)=1$ before the outer sign. It belongs to no block of multiples of an odd $d$ with $3\le d\le x/2$. Even an arbitrary union of those blocks cannot cover these indices. Other terms have to offset them.

## 2. Separate the integer rounding

For $x\ge2$, choose an integer $1\le J<x$. Let $H(t)=\lfloor(t+1)/2\rfloor$ count odd positive integers through $t$, and put

$$
K=\lfloor x/(J+1)\rfloor,\qquad
h_J=\sum_{j\le J}\frac{\mu(j)}j,\qquad
A_J(x)=\sum_{3\le k\le K,\ k\text{ odd}}M(x/k).
$$

Split the odd recurrence at $K$. In its remaining part, expand each $M(x/k)$ into individual Möbius values. For $j\le J$, the number of remaining eligible odd $k$ is $H(x/j)-H(K)$. Hence

$$
M(x)=H(K)M(J)-A_J(x)-T_J(x),\qquad
T_J(x)=\sum_{j\le J}\mu(j)H(x/j).
$$

Replace $T_J(x)$ by its linear part on integer inputs. The resulting approximation is

$$
P_J(x)=H(K)M(J)-A_J(x)-(x/2+1/4)h_J.
$$

For each $j$, $f_j(x)=H(x/j)-x/(2j)-1/(4j)$ has period $2j$ on the integers, mean zero and magnitude at most $(2j-1)/(4j)$. Consequently,

$$
M(x)-P_J(x)=-\sum_{j\le J}\mu(j) f_j(x),\qquad
|M(x)-P_J(x)|\le \tfrac12\sum_{j\le J}|\mu(j)|\le J/2.
$$

For $J=\lfloor\sqrt{x}\rfloor$ this is a **pointwise** square-root bound on the rounding error. For $x\ge9$ all Mertens and Möbius inputs of the approximation are at or below $x/3$. The remaining RH-equivalent task is to bound the magnitude of $P_J(x)$ itself by $O_\varepsilon(x^{1/2+\varepsilon})$ for every $\varepsilon>0$. Its definition still uses exact smaller Mertens values. Computing a good approximation from them does not bound its magnitude.

## 3. Shared factors determine the size of the rounding oscillations

Fix $J$ while $x$ varies, and average over a full common period of the $f_j$. For $g=\gcd(i,j)$ the exact covariance is

$$
\mathbb E(f_i f_j)=
\begin{cases}
g^2/(12ij)-1/(48ij), & i/g,j/g\text{ both odd},\\
-g^2/(24ij)-1/(48ij), & \text{otherwise}.
\end{cases}
$$

**Derivation.** At integer $x$, $f_i(x)=((2i-1)/2-((x+i)\bmod 2i))/(2i)$. Conditional on $x\bmod 2g$, the two lifted residues modulo $2i$ and $2j$ are independent by the Chinese remainder theorem. Each conditional mean is a centered ramp on $2g$ equally likely residues, divided by $2i$ or $2j$. When the shifts agree, the covariance numerator is the variance of the integers from 0 to $2g-1$, namely $((2g)^2-1)/12$. Otherwise the ramps differ by a half-period. The mean square of their difference before dividing is $g^2$, so their covariance numerator drops by $g^2/2$. This gives the formula and the simpler bound $|\mathbb E(f_i f_j)|\le g^2/(12ij)$; the latter also follows by Cauchy–Schwarz on the conditional means.

Let $\sigma_J^2$ be the complete-period mean square of $M-P_J$, using the periodic expression for the error. It can be computed without enumerating the period. For each $d\le J$ let $U_d$ and $V_d$ be the sums of $\mu(j)/j$ over, respectively, the odd and even multiples of $d$ through $J$. Set $J_2(d)=d^2\prod_{p\mid d}(1-p^{-2})$. Since $g^2=\sum_{d\mid g}J_2(d)$ and a squarefree even integer has only one factor of 2, the covariance formula gives

$$
\sigma_J^2=\frac1{12}\sum_{d\le J}J_2(d)
\bigl(U_d^2+V_d^2-U_dV_d\bigr)-\frac{h_J^2}{48}.
$$

It agrees with direct enumeration of every residue for $J=1,\ldots,11$. There is also a size estimate independent of RH:

- For the upper bound, write $i=ga$, $j=gb$ with $\gcd(a,b)=1$. Dropping coprimality after extracting the gcd bounds $\sum_{i,j\le J}(i,j)^2/(ij)$ by $2J\sum_{b\ge1}H_b/b^2\le6J$, where $H_b$ is the harmonic number. Here $H_b\le1+\log b$ and the integral bound for the decreasing function $(1+\log t)/t^2$ gives a sum at most 3. Thus $\sigma_J^2\le J/2$.
- For the lower bound, each squarefree $d\in(J/2,J]$ contributes $J_2(d)/(12d^2)\ge1/(12\zeta(2))$ to the nonnegative sum. Such integers have positive density, and $h_J^2=O((1+\log J)^2)$. Thus $\sigma_J^2$ is bounded above and below by positive constants times $J$ for large $J$.

### A bound on any consecutive interval

A complete period can be much longer than the test interval. The periodic error has a finite Fourier expansion whose distinct reduced frequencies have denominators at most $2J$. Their circular spacing is at least $1/(4J^2)$. Parseval identifies their squared coefficient sum with $\sigma_J^2$. The dual large sieve therefore gives, for any $N$ consecutive integers where the decomposition applies,

$$
\frac1N\sum_x |M(x)-P_J(x)|^2
\le(1+4J^2/N)\sigma_J^2
\le (1+4J^2/N)J/2.
$$

Taking a fixed $J=\lfloor\sqrt N\rfloor$ throughout the interval gives an **RMS** bound of order $N^{1/4}$. The complete-period lower bound does not assert a matching lower bound on every such interval. The pointwise guarantee is the separate bound in section 2.

## 4. A quantitative prediction on fresh cutoffs

The first exploratory density approximation replaced the counts at quotients $j\le\lfloor\sqrt x\rfloor$ by their density times interval length. On the prespecified sample of 256 cutoffs, its odd-multiplier version had mean absolute error 18.20, compared with 1,858.86 for predicting zero. It performed better than zero at 255 of 256 cutoffs. This early approximation used the uncorrected density sum $-A_J(x)-(x/2)\sum_{j\le J}M(j)/(j(j+1))$. The boundary and centering corrections in section 2 led to the distinct formula $P_J$ tested below.

| Consecutive integer cutoffs | Fixed $J$ | Complete-period RMS | Measured interval RMS | Largest absolute error |
|---|---:|---:|---:|---:|
| 200,000,001–400,000,000 | 14,142 | 24.76287 | 24.77476 | 131.23156 |
| 400,000,001–800,000,000 | 20,000 | 29.45823 | 29.45241 | 148.01320 |

For the second row the prediction and a 10% tolerance were fixed before executing the scan. The relative discrepancy was about **0.020%**. The short-interval theorem is an upper bound. This much closer agreement between the actual and complete-period RMS is empirical.

The scan evaluated the exact error formula at every integer using $T_J(x)-T_J(x-1)=\sum_{j\mid x,\ j\le J,\ x/j\ {\rm odd}}\mu(j)$. The integer component was checked at the endpoints. A separate implementation reconstructed $M(x)$ and $P_J(x)$ independently at selected cutoffs, including the worst observed errors. At $x=761,274,507$ it found $M(x)=4,122$ and $P_J(x)=4,270.01319638$. At $x=800,000,000$ it found $M(x)=1,130$ and $P_J(x)=1,136.17408902$. The full-band scan used the exact residual identity and floating-point evaluation of its small harmonic coefficient; it did not separately sieve all 400 million target values.

**Research consequence.** Whole-block removal explains a large, exactly balanced portion of the original signed totals. The periodic rounding component has both a pointwise bound and an average size controlled by common divisors. The remaining expression $H(K)M(J)-A_J(x)-(x/2+1/4)h_J$ is where a pointwise RH-scale bound is still needed. The present results do not establish one.

## Mathematical sources

- The divisor identity and Möbius inversion are classical. [NIST Digital Library of Mathematical Functions, §27.5](https://dlmf.nist.gov/27.5)
- Earlier Mertens recurrences and hyperbola decompositions provide context for the scaled sums. [Benito and Varona (2008)](https://www.benthamopenarchives.com/contents/pdf/TOMATJ/TOMATJ-1-25.pdf) · [Hurst (2018)](https://doi.org/10.1090/mcom/3275)
- The finite-interval estimate uses the dual of Theorem 1 in the original large-sieve paper. [Montgomery and Vaughan (1973)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
- Connections between greatest-common-divisor sums and correlations of dilated functions have a substantial literature. The density of squarefree integers used above is classical. [Aistleitner, Berkes and Seip (2015)](https://ems.press/journals/jems/articles/12412) · [Squarefree numbers](https://mathworld.wolfram.com/Squarefree.html)
- The RH equivalence used to identify the remaining term is the estimate for $M(x)$ with exponent $1/2+\varepsilon$ for every positive $\varepsilon$. [Hu et al.](https://arxiv.org/abs/2109.06665)

## Reproducibility

Store the five source blocks below in one folder. The sample study requires Python, NumPy, a C++17 compiler and about 270 MB of temporary disk space. It directly sieves the Möbius signs through 200 million and retains smaller counts only through one-third of that cutoff for the sample calculations. Its seed, sample construction, anchor points and square-boundary tests are in the source. The RMS scans use the C++ standard library. The independent formula checker uses Python and NumPy.

```sh
python3 study.py
python3 variance.py
g++ -std=c++17 -O2 band.cpp -o band
./band 200000000
./band 400000000
python3 check.py
```

<details>
<summary>sieve.cpp</summary>

```cpp
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

// Compute all reference answers by directly summing the Möbius function.
int main(int argc, char** argv) {
    if (argc!=4) return 2;
    std::ifstream input(argv[1]);
    std::vector<int> targets;
    int x;
    while(input>>x) targets.push_back(x);
    if(targets.empty()) return 2;
    const int high=targets.back(), past=high/3;
    std::vector<int8_t> mu(high+1,2);
    std::vector<int> primes;
    mu[1]=1;
    for(int i=2;i<=high;++i){
        if(mu[i]==2){mu[i]=-1; primes.push_back(i);}
        for(int p:primes){
            if(p>high/i) break;
            if(i%p==0){mu[i*p]=0; break;}
            mu[i*p]=-mu[i];
        }
    }
    std::vector<int32_t> prefix(past+1);
    std::ofstream truth(argv[3]);
    int total=0;
    std::size_t next=0;
    for(int i=1;i<=high;++i){
        total+=mu[i];
        if(i<=past) prefix[i]=total;
        if(next<targets.size() && targets[next]==i){
            truth<<i<<" "<<total<<"\n";
            ++next;
        }
    }
    std::ofstream out(argv[2],std::ios::binary);
    out.write(reinterpret_cast<const char*>(prefix.data()),prefix.size()*sizeof(int32_t));
    return out.good() && truth.good() && next==targets.size()?0:1;
}
```

</details>

<details>
<summary>study.py</summary>

```python
from pathlib import Path
from math import isqrt
import csv, random, subprocess, sys
import numpy as np

D=Path(__file__).resolve().parent
PRIMES=(2,3,5,7,11,13,17,19)
L,H,N=100_000_001,200_000_000,256
rng=random.Random(20261128)
held=set()
for i in range(N):
    a=L+(H-L+1)*i//N
    b=L+(H-L+1)*(i+1)//N
    held.add(rng.randrange(a,b))
challenge={m*m+d for m in (10001,11501,14001) for d in (-1,0,1)}
targets=sorted(held|challenge|{100_000_000,200_000_000})
(D/'cutoffs.txt').write_text(''.join(f'{x}\n' for x in targets))
subprocess.run(['g++','-std=c++17','-O2',str(D/'sieve.cpp'),'-o',str(D/'sieve')],check=True)
subprocess.run([str(D/'sieve'),str(D/'cutoffs.txt'),str(D/'past.bin'),str(D/'answers.txt')],check=True)
past=np.memmap(D/'past.bin',dtype=np.int32,mode='r')
wheels=[]
Q=1
for index,p in enumerate(PRIMES):
    Q*=p
    flags=np.ones(Q+1,dtype=np.int8)
    for prime in PRIMES[:index+1]: flags[::prime]=0
    prefix=np.cumsum(flags,dtype=np.int32)
    phi=int(prefix[-1]); rho=phi/Q
    # Exact supremum over real y: at integers and immediately before them.
    # Work in slices to limit the amount of temporary memory.
    numer=0
    for start in range(1,Q+1,500000):
        n=np.arange(start,min(start+500000,Q+1),dtype=np.int64)
        e=Q*prefix[n].astype(np.int64)-n*phi
        numer=max(numer,int(np.abs(e).max()),int(np.abs(e-Q*flags[n].astype(np.int64)).max()))
    wheels.append((Q,phi,numer,prefix,flags))
def count(y,Q,phi,prefix):
    return y//Q*phi+prefix[y%Q]
rows=[]
for x in targets:
    J=isqrt(x)
    j=np.arange(1,J+1,dtype=np.int64)
    k=np.arange(3,x//(J+1)+1,2,dtype=np.int64)
    values=past[j].astype(np.int64)
    high=past[x//k].astype(np.int64)
    squarefree=int(np.abs(np.diff(np.r_[0,values])).sum())
    harmonic=np.sum(values.astype(np.longdouble)/(j*(j+1)),dtype=np.longdouble)
    old_pos=old_neg=None
    for Q,phi,numer,prefix,flags in wheels:
        multiplicities=count(x//j,Q,phi,prefix)-count(x//(j+1),Q,phi,prefix)
        active=high[flags[k%Q].astype(bool)]
        lowpos=int(np.dot(values.clip(min=0),multiplicities))
        lowneg=int(np.dot((-values).clip(min=0),multiplicities))
        A=int(active.sum()); B=np.longdouble(phi)/Q*x*harmonic
        pos=lowneg+int((-active).clip(min=0).sum())
        neg=lowpos+int(active.clip(min=0).sum())
        exact=pos-neg
        pred=float(-A-B)
        bound=numer/Q*(squarefree+abs(int(values[-1])))
        error=abs(pred-exact)
        assert error<=bound+1e-7
        if old_pos is not None:
            assert old_pos-pos==old_neg-neg>=0
        old_pos,old_neg=pos,neg
        rows.append(dict(x=x,kind='test' if x in held else 'square' if x in challenge else 'anchor',
                         wheel=Q,J=J,M=exact,positive=pos,negative=neg,high=A,
                         smooth=float(B),prediction=pred,error=error,bound=bound))
# Only after all predictions have been formed is the target column scored.
truth=dict(map(int,line.split()) for line in (D/'answers.txt').read_text().splitlines())
for r in rows: assert r['M']==truth[r['x']]
with (D/'rows.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
for Q,phi,numer,prefix,flags in wheels:
    tested=[r for r in rows if r['kind']=='test' and r['wheel']==Q]
    odd={r['x']:r for r in rows if r['kind']=='test' and r['wheel']==2}
    reduction=[100*(1-(r['positive']+r['negative'])/(odd[r['x']]['positive']+odd[r['x']]['negative'])) for r in tested]
    errors=np.array([r['error'] for r in tested])
    zeros=np.array([abs(r['M']) for r in tested])
    print('Q',Q,'disc',numer/Q,'removed min/median/max',np.round(np.percentile(reduction,[0,50,100]),4),
          'MAE',round(float(errors.mean()),3),'worst',round(float(errors.max()),3),
          'better than zero',int((errors<zeros).sum()),'baseline MAE',round(float(zeros.mean()),3))
for x in (100_000_000,200_000_000):
    for r in rows:
        if r['x']==x and r['wheel'] in (2,6,30,210,9699690):print('anchor',r)
```

</details>

<details>
<summary>variance.py</summary>

```python
from math import gcd, lcm, sqrt
from statistics import pvariance
import sys

def data(J):
    mu=[1]*(J+1)
    jordan=[d*d for d in range(J+1)]
    for p in range(2,J+1):
        if jordan[p]!=p*p:continue
        for n in range(p,J+1,p):
            mu[n]*=-1
            jordan[n]=jordan[n]//(p*p)*(p*p-1)
        for n in range(p*p,J+1,p*p):
            mu[n]=0
    return mu,jordan

def variance(J,brute=False):
    mu,jordan=data(J)
    h=sum(mu[j]/j for j in range(1,J+1))
    energy=0.
    for d in range(1,J+1):
        odd=even=0.
        for j in range(d,J+1,d):
            if j%2:odd+=mu[j]/j
            else:even+=mu[j]/j
        energy+=jordan[d]*(odd*odd+even*even-odd*even)
    v=energy/12-h*h/48
    if brute:
        period=lcm(*(2*j for j in range(1,J+1)))
        terms=[sum(mu[j]*((x//j+1)//2) for j in range(1,J+1))-(x/2+.25)*h for x in range(period)]
        assert abs(sum(terms)/len(terms))<1e-9
        assert abs(pvariance(terms)-v)<1e-9
    return v
if __name__=='__main__':
    for J in range(1,12):variance(J,True)
    for J in (10000,14142,20000):
        v=variance(J)
        print(J,'period variance',v,'period RMS',sqrt(v),'RMS/sqrt(J)',sqrt(v/J))
```

</details>

<details>
<summary>band.cpp</summary>

```cpp
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <vector>

// Frozen after the first sample. Scan every integer x in (X,2X], with one
// fixed cutoff J=floor(sqrt(X)). Directly compute the signed residual.
int main(int argc,char**argv){
    const int X=argc>1?std::atoi(argv[1]):200000000;
    if(X<100 || X>500000000) return 2;
    const int J=static_cast<int>(std::sqrt(X));
    assert(J*J<=X && int64_t(J+1)*(J+1)>X);
    std::vector<int> mu(J+1,1);
    for(int p=2;p<=J;++p) {
        bool prime=true;
        for(int k=2;k*k<=p;++k) if(p%k==0){prime=false;break;}
        if(!prime) continue;
        for(int n=p;n<=J;n+=p) mu[n]*=-1;
        for(int64_t n=int64_t(p)*p;n<=J;n+=int64_t(p)*p) mu[n]=0;
    }
    long double h=0, sum=0, squares=0, absolute=0, largest=0;
    int64_t T=0;
    for(int j=1;j<=J;++j) {
        h+=static_cast<long double>(mu[j])/j;
        T+=int64_t(mu[j])*((X/j+1)/2);
    }
    int largest_x=0;
    constexpr int block=1<<18;
    std::vector<int16_t> jumps(block);
    for(int lo=X+1;lo<=2*X;lo+=block){
        int hi=std::min(2*X,lo+block-1);
        std::fill(jumps.begin(),jumps.end(),0);
        for(int j=1;j<=J;++j) if(mu[j]){
            int q=(lo+j-1)/j;
            if(q%2==0) ++q;
            for(int n=q*j;n<=hi;n+=2*j) jumps[n-lo]+=mu[j];
        }
        for(int x=lo;x<=hi;++x){
            T+=jumps[x-lo];
            long double err=(static_cast<long double>(x)/2+0.25L)*h-T;
            sum+=err; squares+=err*err; absolute+=std::abs(err);
            if(std::abs(err)>largest){largest=std::abs(err);largest_x=x;}
        }
    }
    int64_t check=0;
    for(int j=1;j<=J;++j)check+=int64_t(mu[j])*((2*X/j+1)/2);
    assert(T==check);
    std::cout<<std::setprecision(14)<<"X "<<X<<" J "<<J<<" n "<<X
             <<" mean "<<sum/X<<" MAE "<<absolute/X<<" RMS "<<std::sqrt(squares/X)
             <<" max "<<largest<<" at "<<largest_x<<" bound "
             <<std::sqrt((J/2.0L)*(1+4.0L*J*J/X))<<"\n";
}
```

</details>

<details>
<summary>check.py</summary>

```python
from functools import cache
from math import gcd, lcm
from pathlib import Path
import numpy as np
from variance import data
D=Path(__file__).resolve().parent
mu,_=data(20000)
small=np.r_[0,np.cumsum(mu[1:])]
@cache
def M(x):
    if x<len(small):return int(small[x])
    # Full divisor recurrence, distinct from the odd-scale formula under test.
    lo=2; ans=1
    while lo<=x:
        y=x//lo; hi=x//y
        ans-=(hi-lo+1)*M(y); lo=hi+1
    return ans
def check(x,J):
    K=x//(J+1)
    A=sum(M(x//k) for k in range(3,K+1,2))
    C=((K+1)//2)*M(J)-A
    T=sum(mu[j]*((x//j+1)//2) for j in range(1,J+1))
    assert C-T==M(x)
    h=sum(np.longdouble(mu[j])/j for j in range(1,J+1))
    P=C-(np.longdouble(x)/2+.25)*h
    error=float(M(x)-P)
    assert abs(error)<=.5*sum(abs(v) for v in mu[1:J+1])+1e-7
    return M(x),float(P),error
for x in range(2,801):
    for J in sorted({1,int(x**.5),x-1}):check(x,J)
for x in (30,60,140,186,399):
    for a in range(3,min(x//2,25)+1,2):
        for b in range(a+2,min(x//2,37)+1,2):
            raw=sum(M(x//k) for k in range(3,x+1,2) if k%a==0 or k%b==0)
            assert raw==-int(x//2<lcm(a,b)<=x)
for x,J in [(100000000,10000),(200000000,10000),(248826172,14142),
            (400000000,14142),(761274507,20000),(800000000,20000)]:
    print('check',x,J,check(x,J),flush=True)
```

</details>
