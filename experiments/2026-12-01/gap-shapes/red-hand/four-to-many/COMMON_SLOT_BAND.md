# One common added slot on every three-class million-hand clock

**Follow-up.** The [reciprocal-grid proof](RECIPROCAL_MIDPOINT.md) now covers all three-class populations and spreads at these million-hand parameters with 2 through 22 independent real additions. This note gives an earlier construction used in that investigation.

Let $p=500{,}009$, $q=p^2$ and $N=1{,}000{,}022=2p+4$. The original million speeds are distinct integers in a common interval shorter than $q$, occupying three distinct residue classes modulo $p$. Allow **any** spread and distribution among those classes. Choose an arbitrary real $b$ and 22 distinct integers $l_i$. Add the speeds $b+q l_i$, requiring all speeds to remain distinct. Every one of the $N$ hands can be red and has a positive time with clearance at least $1/N$ on both sides. Each $l_i$ is unbounded. The same-slot condition couples the additions modulo $q$.

The preceding [three-group theorem](THREE_SPEED_GROUPS.md) already handles remainders with no modular midpoint. For any triple it handles near observers outside the original classes, near observers in either outer class of a modular progression, and added observers at least $q/4$ outside the old interval. These parts directly allow arbitrary real additions. It remains to consider an integer red speed $w$ near the original hull in its modular midpoint class. The two opposing classes have relative remainders $+c,-c$, with $1\le c\le(p-1)/2$. Write $d=v-w$ for a signed difference. The norm denotes distance to the nearest integer in turns.

## Two intervals that serve a midpoint hand

The backup grid has times $T=(u+pj)/q$, with $cu\equiv(p-1)/2\bmod p$. For an original red all own-class nonzero differences are $ph$ with $0<|h|<p$. They clear by at least $1/p$ on the grid. Each other old difference has a tick numerator congruent to $\pm(p-1)/2\bmod p$, giving distance at least $(p-1)/(2q)>1/N$.

The alternate interval uses
$$
t=j/p+y/q,\qquad y=1/2-z/N,\qquad 7/4\le z\le2,
$$
where $cj\equiv\pm(p-1)/2\bmod p$. Thus $p/N\le y\le1/2-7/(4N)$, with interval width $1/(4N)$. Put $a=(p-1)/(2p)$. At $j/p$ the opposing signed phases are $+a$ or $-a$.

For any opposing hand with $|d|\le q-p/2$, both signs work throughout the interval. Indeed
$$
\|dt\|\ge a-(1-1/(2p))(1/2-7/(4N))\ge1/N.
$$
The last inequality reduces to $2p\ge15$. For the stronger speed cutoff $|d|\le q-p/3$ the same calculation with $1-1/(3p)$ reduces to $p\ge23$. If one exceptional opposing speed remains, choose the sign of $j$ that agrees in centered starting phase with the sign of its displacement $dy/q$. Its unwrapped phase magnitude then starts at $a$ and increases. Even for $|d|\le q+p/2$ the final distance to 1 is at least $1/(4p)+7/(4N)>1/N$. This handles one exception for the whole interval. Own-class differences with $1\le|h|\le5p/4$ have absolute displacements $|h|y/p$ between $1/N$ and $5/8$, so these also clear.

When $w$ is within the old hull (including either endpoint), all $|d|<q$. The opposing magnitudes in $(q-p/2,q)$ have just one possible value, $q-c$. They cannot have both physical signs because the old span is shorter than $q$. There is therefore at most one exceptional old hand, which the sign choice above handles.

Whenever the other added differences from red are integer multiples $q l$ with $l\ne0$, their phases throughout the alternate interval are $l y$ modulo one. For $|l|\le N/8$ odd, the displacement from half a turn is at most $2|l|/N\le1/4$. For even $|l|\le N/8$ it is the displacement from a whole turn that matters; its magnitude lies between $7|l|/(4N)$ and $1/4$. Thus all slow companions clear throughout. A speed $|l|>N/8$ blocks less than a fraction $(2/N)(1+32)=66/N$ of this interval: on a width $W$ the blocked time is at most $(2/N)(W+1/|l|)$ by splitting into whole periods and a remainder. Even 22 fast companions cannot cover the interval.

## Which hand is red?

**An original midpoint hand.** All added speeds coincide with each other on the backup grid. If $b$ is nonintegral, an integer shift preserves all old positions and the coincidence of the newcomers. Choose a positive integer $s$ with $\|s b\|\ge1/3$. When $0<\|b\|<1/3$ take $s=\lceil1/(3\|b\|)\rceil$, and otherwise use 1. One of $T,T+s$ clears the common newcomer phase. If $b$ is integral and $p\nmid b-w$, the common phase takes $p$ equally spaced positions as $j$ varies. An open arc of width $2/N<1/p$ spoils at most one choice. If $p\mid b-w$ and $q\nmid b-w$, it is always at least $1/p$ away. The remaining case has $q\mid b-w$, so every added difference is $ql$. Use the alternate interval.

**An added midpoint hand.** Such a speed is integral. Every added companion differs from red by $q l$. If the added red is inside the old hull, use the same alternate interval. Otherwise let $A$ be the distance from red to the nearest original speed and $B$ its distance to the farthest. All old relative differences have the same sign, and $B<A+q$. The far-observer theorem covers $A\ge q/4$. The remaining three cases give explicit witnesses.

* If $2p/3\le A<q/4$, use $t=y/q$ with $3/4\le y\le31/40$. The absolute old displacements lie between $1/(2p)$ and $31/32$, so all clear. Each nonzero integer companion frequency $l$ blocks at most a fraction $(2/N)(1+40/|l|)\le82/N$. A common time survives.
* If $0<A<2p/3$, the nearest old magnitude must be $c$ or $p-c$, since nonzero differences in red's own class have magnitude at least $p$. If $A=c$, then $B<q+c$, so $q-c$ is the only possible opposing magnitude above $q-p/2$. The alternate interval applies, including its sign choice if needed.
* If $A=p-c<2p/3$, then $c>p/3$ and $B<q+p-c$. All opposing magnitudes except possibly $q+c$ are at most $q-p/3$. Use the stronger cutoff and give the favorable sign to $q+c\le q+p/2$ if present. In both small-$A$ cases the own-class bound follows from $B<5q/4$.

Thus all choices of red are covered. The proof uses the previous real-speed results only in observer roles where their hypotheses already hold.

## What can still erase these menus?

For an original midpoint hand an integer newcomer can erase an entire backup grid by having difference $q$. A second integer newcomer of difference $pN$ erases the entire alternate interval as well: its phase is $Nj+Ny/p$, which lies between $Nj+1$ and $Nj+1+1/(4p)$. These two differences do not share a slot modulo $q$. Thus an unrestricted theorem for every three-class configuration requires another argument.

Run `python3 alias_band.py` in the research directory. Six fixed-red tests check both endpoints against every original speed, using both reflection directions and three prime sizes. Another 50 million-original-hand witnesses each check all 1,000,021 opponents, including the three nearby exterior cases, origins outside the old classes, a fractional common offset, and every newcomer in one lineup. The proof covers arbitrary real common offsets; the executable uses exact rational data. [Exact witness code](alias_band.py)
