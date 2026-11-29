# Choosing Möbius factor exchanges from smaller counts

**Research note · 28 November 2026**

At a cutoff of 145,137, one group was short 49 positive partners. Making 48 factor exchanges attained the best possible global pairing. Making the 49th exchange broke a pair elsewhere. This note gives a rule for deciding how many partners a group can spare, proves an exact formula for what those exchanges achieve, and tests it against 50 million fresh cutoffs. A separate arithmetic calculation identifies the cancellation still needed for a square-root bound.

## The count and its benchmark

The Möbius sign of a squarefree integer with $k$ prime factors is $(-1)^k$. Integers with repeated prime factors contribute zero. Write $M(x)=\sum_{n\le x}\mu(n)$. Pairing odd squarefree integers with their doubles leaves the odd squarefree survivors in $(x/2,x]$. Their signed total is exactly $M(x)$. The best possible pairing without restrictions therefore leaves $|M(x)|$ numbers unmatched.

The baseline allows one prime to replace two primes wherever both integers survive. In the baseline exchange $rp\leftrightarrow rab$, the exchanged primes must be the largest factors on each side. All baseline pairings are optimized. Both new rules preselect some extra exchanges before applying that baseline to the remaining numbers. The prime count and $M(x)$ at the target are withheld from the exchange decision.

## First test — act on every smallest-prime deficit

For each odd prime $p$ able to start a squarefree triple, let $q$ be the next prime after $p$. In increasing order of $p$, take $s$ to be the first as-yet-unused prime greater than $pq$. The exchange is $pqt\leftrightarrow st$, with $t>s$ prime and both endpoints in $(x/2,x]$. The eligible primes satisfy

$$
\max(s,x/(2pq))<t\le x/s.
$$

Write $A_p$ for their count. Different routes use distinct three-factor groups $(p,q)$ and distinct two-factor groups $(s)$, so their pairs are disjoint. Routes with an empty interval have zero capacity.

Let $B_p(x)$ be the signed total of composite survivors with smallest prime $p$. It is available from smaller data by writing $n=pm$ and summing $-\mu(m)$ for odd $x/(2p)<m\le x/p$ with $m>1$ and every prime factor greater than $p$. All the relevant cofactors are at most $x/3$. The first rule takes the first $\min((-B_p)_+,A_p)$ eligible primes on each route, where $a_+=\max(a,0)$. Beyond $p^3>x$ a group cannot have a negative composite, so it never calls for a transfer.

The rule was fixed using the earlier work through 10 million. On the next **40,000,000 consecutive cutoffs**, the baseline missed the unrestricted minimum at 10,838,747 cutoffs. The deficit rule missed it at 15,992,281. It repaired 4,525,524 baseline misses and introduced 9,679,058 misses where baseline pairing had already been optimal. Eligible primes were plentiful enough at every cutoff. The failure was competition for partners inside the groups.

At $x=145137$, $M(x)=-46$. The baseline left 52 numbers. There were 414 eligible trades on the $15\leftrightarrow17$ route and a deficit of 49 in the smallest-prime-3 group. Spending all 49 left 48 unmatched. Spending 48 left 46. One of the apparent partners was needed by a deeper group.

## Second test — reserve what a smaller group needs

Sort a survivor's prime factors in increasing order. If $n=rt$ with $t$ its largest prime, group $n$ under prefix $r$. Group 1 contains the primes. The parent of a prefix drops its own largest prime factor. Every member of one group can pair with every member of its parent. This gives an optimal baseline matching by processing the groups from the leaves upward.

If group $r$ has $b_r$ members and its children have $c_r$ available members after their own pairings, set $h_r=b_r-c_r$. A positive $h_r$ counts group members available to its parent. A negative $h_r$ counts children the group cannot match. For $r>1$ with largest prime $P$, the group size is

$$
b_r=\bigl[\pi(\lfloor x/r\rfloor)-\pi(\max(P,\lfloor x/(2r)\rfloor))\bigr]_+ .
$$

Every nonroot prefix has $r\ge3$. Thus all its capacities can be reconstructed using primes through $x/3$. The original prime count in $(x/2,x]$ plays no part in choosing the exchanges. A separate implementation builds the groups from this formula.

On the **unmodified** tree, choose

$$
k_p=\min\{(-h_p)_+,\ (h_{pq})_+,\ (h_s)_+,\ A_p\},\qquad K=\sum_p k_p.
$$

This checks four quantities: the shortfall at $p$, what $pq$ can spare, what $s$ can spare, and the number of eligible exchanges. Take the first $k_p$ eligible primes $t$. All members of the same prefix group are interchangeable for subsequent baseline matching.

### Exact effect for every cutoff

Let $L$ be the number left under the baseline, and let $h_1$ be the root balance. After the selected exchanges, the exact leftover count is

$$
L_{\rm after}=L-2\min\{K,(-h_1)_+\}.
$$

**Proof.** At prefix $pq$, each removed member reduces by one the number passed to $p$. The slack condition at $pq$ reserves everything needed by its children. The shortfall at $p$ shrinks by one, with no change in what $p$ passes upward. Removing the matched member at $s$ consumes one unit of positive slack there, so the root receives one fewer member. There is no competition between different routes for a donor group $pq$ or a recipient group $s$. If one top-level prime is a donor on one route and a potential recipient on another, the original sign of its $h$ permits at most one role. The total stranded below the root therefore drops by $K$, and the root balance changes from $h_1$ to $h_1+K$. Baseline leftovers are the below-root stranded count plus $|h_1|$. Subtracting gives the formula. In particular, the selections never increase the number left. The root balance is needed only to score the effect afterward.

### Fresh interval

We fixed this revision after the scan through 50 million. Every integer from **50,000,001 through 100,000,000** was then tested using the same rule.

| Outcome on 50,000,000 fresh cutoffs | Count |
|---|---:|
| Baseline misses the unrestricted minimum | 11,063,003 |
| Revised rule reaches that minimum after a baseline miss | 6,563,252 |
| Revised rule improves the number left, including partial improvements | 8,536,846 |
| Revised rule still misses the minimum | 4,499,751 |
| Revised rule makes the result worse | 0 |

The rule went from 55 forced exchanges at the earlier cutoff 511,006 to 231 selected exchanges at its first fresh miss, 53,222,145. At that latter cutoff $M(x)=-94$. Baseline matching left 368, and the protected rule left 96. One positive was trapped under prefix 15. Inside the smallest-prime-3 group, the following additional exchange removes the last avoidable pair of leftovers:

$$
26{,}611{,}095=3\cdot5\cdot7\cdot253439
\quad\longleftrightarrow\quad
28{,}131{,}729=3\cdot37\cdot253439 .
$$

Both integers lie in the window. The first has a plus sign and the second a minus sign. We verified that the applicable prefix groups had slack and that optimal baseline matching on the remainder leaves exactly 94. This exchange was found after seeing the failure. Only the top-level rule has the stated fresh-range test.

## What the same data say about the size of the imbalance

Even the complete list of smallest-prime deficits can be identical while the global balance differs markedly. In the first fresh range all composite groups had nonnegative signed balance at both $x=40,390,714$ and $x=35,982,786$. The corresponding $M(x)$ values were $-1,030$ and $+2,470$. The deficits alone do not determine the sign or magnitude. These examples do not decide which growth bounds are possible.

There is also an exact identity requiring no current prime count. Standard Möbius inversion gives $\sum_{k\le x} M(\lfloor x/k\rfloor)=1$ for $x\ge1$. The even-indexed terms have sum 1 for $x\ge2$ by the same identity at $x/2$. Removing them and isolating $k=1$ yields

$$
M(x)=-\sum_{\substack{3\le k\le x\\k\ {\rm odd}}}M(\lfloor x/k\rfloor).
$$

Every input on the right is at or below $x/3$. Grouping equal quotients gives a separate computation from $M(0)=0$ and $M(1)=1$. At $x=100,000,000$, after the outer minus sign, the positive terms sum to 25,356,835 and the negative terms to −25,354,907. Their difference is 1,928.

**Why taking magnitudes cannot establish the desired bound.** Every odd $k$ between $x/2$ and $x$ supplies a term with $M(1)=1$. There are $x/4+O(1)$ such terms. Taking their absolute values already costs order $x$, regardless of how well the other individual terms are bounded. A proof using this identity would have to preserve cancellation across different quotient values. Choosing the best available factor pairs by itself does not control the size of the leftover $|M(x)|$. The RH-equivalent target is $O_\varepsilon(x^{1/2+\varepsilon})$ for every $\varepsilon>0$.

The recurrence is an elementary consequence of classical Möbius inversion. The matching guarantee is proved here for the specified family of exchanges. No priority claim is made. [NIST Digital Library of Mathematical Functions, §27.5](https://dlmf.nist.gov/27.5) · [Hu et al., *On a Mertens-type conjecture for number fields*](https://arxiv.org/abs/2109.06665)

## Reproduction

Both scans use integer arithmetic. The full Mertens sum appears only in scoring. The first scan obtains group deficits from scheduled signed cofactor events. The second maintains available group counts as numbers enter or leave the interval and checks the closed formula against direct changes to the prefix tree at checkpoints. A separate Python implementation builds nonroot groups from smaller prime counts and checks the highlighted cases. A quotient-recursion verifier uses no sieve or pairing data.

Save the four source blocks below under the indicated filenames in the same directory. Run:

```sh
g++ -O2 -std=c++17 experiment.cpp -o experiment
./experiment 50000000
g++ -O2 -std=c++17 safe.cpp -o safe
./safe 100000000
python3 verify_window.py
python3 odd_quotients.py 100000000
```

<details>
<summary>experiment.cpp</summary>

```cpp
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <unordered_map>
#include <vector>

struct Group { int size=0, children=0; };

class Tree {
    const std::vector<int>& largest;
    std::unordered_map<int,Group> groups;
    int blocked=0;
public:
    explicit Tree(const std::vector<int>& l) : largest(l) {}
    void change(int core, int delta) {
        int own=delta, children=0;
        for (;;) {
            auto& group=groups[core];
            int old=group.size-group.children;
            group.size+=own;
            group.children+=children;
            int now=group.size-group.children;
            blocked+=std::max(0,-now)-std::max(0,-old);
            children=std::max(0,now)-std::max(0,old);
            if (!children || core==1) break;
            own=0;
            core/=largest[core];
        }
    }
    int left() {
        auto root=groups[1];
        return blocked + std::max(0,root.size-root.children);
    }
    void show_blocks() const {
        for (auto [r,g]:groups) if (r!=1 && g.children>g.size)
            std::cout<<" prefix "<<r<<" stranded "<<g.children-g.size<<"\n";
    }
};

struct Route { int p,q,product,s,balance=0,eligible=0,selected=0; };
struct Range {
    int low=std::numeric_limits<int>::max(), high=std::numeric_limits<int>::min();
    int arg_low=0, arg_high=0, count=0;
    void add(int x,int m) {
        ++count;
        if (m<low) {low=m; arg_low=x;}
        if (m>high) {high=m; arg_high=x;}
    }
    void report() const {
        std::cout<<"count="<<count;
        if(count) std::cout<<" min="<<low<<" at "<<arg_low<<" max="<<high<<" at "<<arg_high;
        std::cout<<"\n";
    }
};
struct Stats {
    int count=0, no_swap_miss=0, miss=0, first=0, worst=0, worst_x=0;
    int rescues=0, regress=0, worse=0, active=0, limited=0, no_signal_misses=0;
    Range zero;
};
int main(int argc,char** argv) {
    const int limit=argc>1 ? std::atoi(argv[1]) : 50000000;
    if (limit<1000 || limit>100000000) return 2;
    std::vector<int> largest(limit+1);
    for (int p=2;p<=limit;++p) if (!largest[p])
        for (int n=p;n<=limit;n+=p) largest[n]=p;
    std::vector<int8_t> mu(limit+1);
    mu[1]=1;
    for (int n=2;n<=limit;++n) {
        int r=n/largest[n];
        if (r%largest[n]) mu[n]=-mu[r];
    }
    std::vector<int> primes;
    for (int n=3;n<=limit && 1LL*n*n*n<=limit;++n) if(largest[n]==n) primes.push_back(n);
    std::vector<Route> routes;
    int last_s=0;
    for (int p:primes) {
        int q=p+2; while(largest[q]!=q) q+=2;
        int product=p*q;
        int s=std::max(product,last_s)+2;
        while(largest[s]!=s) s+=2;
        routes.push_back({p,q,product,s});
        last_s=s;
    }
    assert(routes.size()<255);
    // Schedule signed group events using only odd cofactors m <= limit/p.
    // A factor p contributes -mu(m) at x=p*m and the opposite at x=2*p*m.
    std::vector<uint8_t> rough(limit/3+1,1), event(limit/2+1);
    std::vector<int> start_id(last_s+1,-1), end_id(last_s+1,-1);
    for (int i=0;i<(int)routes.size();++i) {
        auto& route=routes[i];
        int p=route.p;
        for (int m=p;m<=limit/p;m+=2*p) rough[m]=0;
        for (int m=3;m<=limit/p;m+=2) if(rough[m] && mu[m]) {
            int idx=(p*m)/2;
            assert(event[idx]==0);
            event[idx]=i+1;
        }
        if (route.s<2*route.product) {
            start_id[route.s]=i; end_id[route.product]=i;
        }
    }
    Tree base(largest), planned(largest);
    Stats stats[2];
    Range last_band;
    int m_global=1, deficit_total=0, selected_total=0, clipped_routes=0;
    for (int x=2;x<=limit;++x) {
        int n=(x%2 ? x : x/2), direction=(x%2 ? 1 : -1);
        if ((n%2) && n>1 && mu[n]) {
            int r=largest[n], core=n/r;
            base.change(core,direction);
            planned.change(core,direction);
            int balance_id=int(event[n/2])-1, capacity_id=-1;
            if (core<=last_s) {
                capacity_id=(direction>0?start_id[core]:end_id[core]);
                if (capacity_id>=0 && r<=routes[capacity_id].s) capacity_id=-1;
            }
            auto refresh=[&](int i,int balance_delta,int capacity_delta) {
                if (i<0) return;
                auto& g=routes[i];
                int d0=std::max(0,-g.balance);
                clipped_routes-=d0>g.eligible;
                g.balance+=balance_delta; g.eligible+=capacity_delta;
                int d1=std::max(0,-g.balance);
                clipped_routes+=d1>g.eligible;
                deficit_total+=d1-d0;
                assert(g.eligible>=0);
                int now=std::min(d1,g.eligible), diff=now-g.selected;
                if (diff) {
                    planned.change(g.product,-diff);
                    planned.change(g.s,-diff);
                    g.selected=now; selected_total+=diff;
                }
            };
            int signed_change=balance_id<0?0:-direction*mu[n/routes[balance_id].p];
            if(balance_id==capacity_id) refresh(balance_id,signed_change,direction);
            else {refresh(balance_id,signed_change,0); refresh(capacity_id,0,direction);}
        }
        int raw=base.left(), after=planned.left();
        // Only the scorer below sees the full M(x).
        m_global+=mu[x];
        int floor=std::abs(m_global), excess=after-floor;
        assert(raw>=floor && excess>=0 && excess%2==0);
        auto& s=stats[x>10000000];
        ++s.count; s.active+=selected_total>0; s.limited+=clipped_routes>0;
        s.no_swap_miss+=raw>floor; s.miss+=excess>0;
        s.rescues+=raw>floor && excess==0; s.regress+=raw==floor && excess>0; s.worse+=after>raw;
        if (!deficit_total) {s.zero.add(x,m_global);s.no_signal_misses+=excess>0;
            if (x>=49000000) last_band.add(x,m_global);}
        bool first=excess && !s.first;
        if(first) s.first=x;
        if(excess>s.worst) {s.worst=excess; s.worst_x=x;}
        if (first || x==511006 || x==1021070 || x==limit) {
            std::cout<<"x="<<x<<" M="<<m_global<<" base="<<raw<<" planned="<<after
                     <<" deficits="<<deficit_total<<" selected="<<selected_total<<"\n";
            for (auto& g:routes) if(g.balance<0)
                std::cout<<" p="<<g.p<<" balance="<<g.balance<<" eligible="<<g.eligible<<" k="<<g.selected<<"\n";
            if(first) planned.show_blocks();
        }
    }
    for (auto& s:stats) if(s.count) {
        std::cout<<"tested="<<s.count<<" base misses="<<s.no_swap_miss<<" planned misses="<<s.miss
                 <<" first="<<s.first<<" worst="<<s.worst<<" at "<<s.worst_x
                 <<" rescued="<<s.rescues<<" induced misses="<<s.regress<<" worse="<<s.worse
                 <<" active="<<s.active<<" capacity limited="<<s.limited<<" misses with zero signal="<<s.no_signal_misses<<"\n";
        s.zero.report();
    }
    std::cout<<"49M-50M with zero signal "; last_band.report();
}
```

</details>

<details>
<summary>safe.cpp</summary>

```cpp
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <unordered_map>
#include <vector>

struct Group { int size=0, children=0; };

class Tree {
    const std::vector<int>& largest;
    std::unordered_map<int,Group> groups;
    int blocked=0;
public:
    explicit Tree(const std::vector<int>& l) : largest(l) {}
    void change(int core, int delta) {
        int own=delta, children=0;
        for (;;) {
            auto& group=groups[core];
            int old=group.size-group.children;
            group.size+=own;
            group.children+=children;
            int now=group.size-group.children;
            blocked+=std::max(0,-now)-std::max(0,-old);
            children=std::max(0,now)-std::max(0,old);
            if (!children || core==1) break;
            own=0;
            core/=largest[core];
        }
    }
    int left() {
        auto root=groups[1];
        return blocked + std::max(0,root.size-root.children);
    }
    int gap(int r) const {
        auto it=groups.find(r);
        return it==groups.end()?0:it->second.size-it->second.children;
    }
    void show_blocks() const {
        for (auto [r,g]:groups) if (r!=1 && g.children>g.size)
            std::cout<<" prefix "<<r<<" stranded "<<g.children-g.size<<"\n";
    }
};

struct Route { int p,q,product,s,eligible=0,selected=0; };
struct Range {
    int low=std::numeric_limits<int>::max(), high=std::numeric_limits<int>::min();
    int arg_low=0, arg_high=0, count=0;
    void add(int x,int m) {
        ++count;
        if (m<low) {low=m; arg_low=x;}
        if (m>high) {high=m; arg_high=x;}
    }
    void report() const {
        std::cout<<"count="<<count;
        if(count) std::cout<<" min="<<low<<" at "<<arg_low<<" max="<<high<<" at "<<arg_high;
        std::cout<<"\n";
    }
};
struct Stats {
    int count=0, no_swap_miss=0, miss=0, first=0, worst=0, worst_x=0;
    int rescues=0, regress=0, worse=0, active=0, limited=0, no_signal_misses=0;
    Range zero;
};
int main(int argc,char** argv) {
    const int limit=argc>1 ? std::atoi(argv[1]) : 100000000;
    if (limit<1000 || limit>100000000) return 2;
    std::vector<int> largest(limit+1);
    for (int p=2;p<=limit;++p) if (!largest[p])
        for (int n=p;n<=limit;n+=p) largest[n]=p;
    std::vector<int8_t> mu(limit+1);
    mu[1]=1;
    for (int n=2;n<=limit;++n) {
        int r=n/largest[n];
        if (r%largest[n]) mu[n]=-mu[r];
    }
    std::vector<int> primes;
    for (int n=3;n<=limit && 1LL*n*n*n<=limit;++n) if(largest[n]==n) primes.push_back(n);
    std::vector<Route> routes;
    int last_s=0;
    for (int p:primes) {
        int q=p+2; while(largest[q]!=q) q+=2;
        int product=p*q;
        int s=std::max(product,last_s)+2;
        while(largest[s]!=s) s+=2;
        routes.push_back({p,q,product,s});
        last_s=s;
    }
    assert(routes.size()<255);
    // Each changing prefix affects at most two templates. Selection uses only
    // the nonroot group counts and the narrow eligible-prime intervals.
    std::vector<int> donor(last_s+1,-1), receiver(last_s+1,-1);
    std::vector<int> start_id(last_s+1,-1), end_id(last_s+1,-1);
    for (int i=0;i<(int)routes.size();++i) {
        auto& g=routes[i];
        donor[g.p]=i; donor[g.product]=i; receiver[g.s]=i;
        if (g.s<2*g.product) {start_id[g.s]=i; end_id[g.product]=i;}
    }
    Tree base(largest);
    Stats stats[3];
    int m_global=1, K=0;
    for (int x=2;x<=limit;++x) {
        int n=(x%2?x:x/2), direction=(x%2?1:-1);
        if (n%2 && n>1 && mu[n]) {
            int r=largest[n], core=n/r;
            base.change(core,direction);
            int cap=-1;
            if(core<=last_s) {
                cap=(direction>0?start_id[core]:end_id[core]);
                if(cap>=0 && r<=routes[cap].s) cap=-1;
            }
            if(cap>=0) routes[cap].eligible+=direction;
            auto refresh=[&](int i) {
                if(i<0) return;
                auto& g=routes[i];
                int k=std::max(0,std::min({-base.gap(g.p),base.gap(g.product),
                                          base.gap(g.s),g.eligible}));
                K+=k-g.selected; g.selected=k;
            };
            refresh(cap);
            for (int c=core;c>1;c/=largest[c]) if(c<=last_s) {
                refresh(donor[c]); refresh(receiver[c]);
            }
        }
        // Root and full M appear only in the scorer after the swaps are fixed.
        int raw=base.left(), root=base.gap(1);
        int after=raw-2*std::min(K,std::max(0,-root));
        m_global+=mu[x];
        int floor=std::abs(m_global);
        assert(raw>=after && after>=floor && (after-floor)%2==0);
        auto& s=stats[(x>10000000)+(x>50000000)];
        ++s.count; s.no_swap_miss+=raw>floor; s.miss+=after>floor;
        s.rescues+=raw>floor && after==floor; s.active+=K>0;
        s.worse+=after>raw; s.regress+=raw==floor && after>floor;
        if (!K) s.zero.add(x,m_global);
        if (raw>after) ++s.limited;  // counts genuinely improved cutoffs
        bool first=!s.first && after>floor;
        if(first) s.first=x;
        if(after-floor>s.worst) {s.worst=after-floor; s.worst_x=x;}
        // Reference check: reapply all selected pairs to actual group sizes,
        // run the original matching recurrence, then undo those changes.
        bool verify=first || x==145137 || x==511006 || x==1021070 ||
                    x==10644429 || x==50000000 || x==limit || x%99991==0;
        if(verify) {
            for(const auto& g:routes) if(g.selected) {
                base.change(g.product,-g.selected); base.change(g.s,-g.selected);
            }
            assert(base.left()==after);
            if(first || x==511006 || x==1021070 || x==50000000 || x==limit) {
                std::cout<<"x="<<x<<" M="<<m_global<<" base="<<raw
                         <<" safe="<<after<<" total swaps="<<K<<" root gap="<<root<<"\n";
                if(first) base.show_blocks();
            }
            for(const auto& g:routes) if(g.selected) {
                base.change(g.s,g.selected); base.change(g.product,g.selected);
            }
            assert(base.left()==raw);
        }
    }
    for (auto& s:stats) if(s.count) {
        std::cout<<"tested="<<s.count<<" base misses="<<s.no_swap_miss<<" safe misses="<<s.miss
                 <<" first="<<s.first<<" worst="<<s.worst<<" at "<<s.worst_x
                 <<" rescued="<<s.rescues<<" induced misses="<<s.regress<<" worse="<<s.worse
                 <<" active="<<s.active<<" improved="<<s.limited<<"\n";
        std::cout<<"no safe swap "; s.zero.report();
    }
}
```

</details>

<details>
<summary>odd_quotients.py</summary>

```python
from functools import cache
import sys

def groups(x):
    lo=3
    while lo<=x:
        quotient=x//lo
        hi=x//quotient
        odd_count=(hi+1)//2-lo//2
        if odd_count:
            yield quotient,odd_count
        lo=hi+1

@cache
def mertens(x):
    if x<2:
        return x
    return -sum(count*mertens(q) for q,count in groups(x))

def analyze(x):
    terms=[(mertens(q),count) for q,count in groups(x)]
    absolute=sum(abs(v)*count for v,count in terms)
    positive=sum(v*count for v,count in terms if v>0)
    negative=sum(-v*count for v,count in terms if v<0)
    print(x,mertens(x),positive,negative,absolute)

if __name__ == '__main__':
    for x in list(map(int,sys.argv[1:])) or [511006,1021070,50000000,100000000]:
        analyze(x)
```

</details>

<details>
<summary>verify_window.py</summary>

```python
from array import array
from bisect import bisect_right
from math import isqrt
import sys
from odd_quotients import mertens

def prime_table(limit):
    sieve = bytearray(b'\x01')*(limit+1)
    sieve[:2] = b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = b'\x00'*((limit-p*p)//p+1)
    return array('I',(n for n in range(2,limit+1) if sieve[n]))

def prime_window(x,primes):
    lo=x//2+1
    bits=bytearray(b'\x01')*(x-lo+1)
    for p in primes:
        if p*p>x:break
        start=max(p*p,lo+(-lo)%p)
        if start<=x: bits[start-lo::p]=b'\x00'*((x-start)//p+1)
    return sum(bits)

def inspect(x):
    # These are the only primes supplied to the rule.
    primes=prime_table(max(30,x//3))
    children={1:[]}
    sizes={}
    def visit(r,last_index):
        if r!=1:
            lo=max(primes[last_index],x//(2*r))
            sizes[r]=max(0,bisect_right(primes,x//r)-bisect_right(primes,lo))
        for i in range(last_index+1,len(primes)-1):
            p=primes[i]
            if r*p*primes[i+1]>x:break
            g=r*p
            children.setdefault(r,[]).append(g)
            visit(g,i)
    visit(1,0)  # prime at index 0 is 2
    def ledger():
        h={}
        for r in sorted(sizes,reverse=True):
            h[r]=sizes[r]-sum(max(0,h[c]) for c in children.get(r,()))
        return h
    h=ledger()
    transfers=[]
    last_s=0
    for i,p in enumerate(primes):
        if p==2:continue
        if p**3>x:break
        q=primes[i+1]
        a=p*q
        s=primes[bisect_right(primes,max(a,last_s))]
        last_s=s
        cnt=max(0,bisect_right(primes,x//s)-bisect_right(primes,max(s,x//(2*a))))
        k=max(0,min(-h.get(p,0),h.get(a,0),h.get(s,0),cnt))
        if k: transfers.append((a,s,k))
    for a,s,k in transfers:
        sizes[a]-=k; sizes[s]-=k
    after=ledger()
    # Only the evaluator now counts the primes in the original window.
    root_count=prime_window(x,primes)
    def leftovers(gaps):
        root=root_count-sum(max(0,gaps[p]) for p in children[1])
        return sum(max(0,-v) for v in gaps.values())+abs(root)
    previous,current=leftovers(h),leftovers(after)
    deep=None
    if x==53222145:
        low=max(37,x//(2*105))
        t=primes[bisect_right(primes,low)]
        assert x//2<105*t<111*t<=x and t>37
        assert after.get(15,0)<0 and after.get(105,0)>0 and after.get(111,0)>0
        sizes[105]-=1; sizes[111]-=1
        deep=(t,105*t,111*t,leftovers(ledger()))
    m=mertens(x)
    print(x,'M',m,'base',previous,'protected',current,'swaps',transfers,
          'stranded',[(r,-g) for r,g in after.items() if g<0][:12],
          'inside-3 exchange',deep,flush=True)
    assert abs(m)<=current<=previous

if __name__=='__main__':
    for x in list(map(int,sys.argv[1:])) or [145137,511006,1021070,10644429,53222145]:
        inspect(x)
```

</details>
