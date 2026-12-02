# Adding hands to the million-hand clock

Put $p=500{,}009$ and $q=p^2=250{,}009{,}000{,}081$. Choose two distinct remainders modulo $p$. In each remainder class, choose any 500,000 of its $p$ speed slots modulo $q$. Thus the two classes have nine vacancies each. Every hand starts together and moves at its chosen constant speed. An observer needs $1/N$ of a turn in both directions on a clock with $N$ hands. Reflection of a time preserves clearance.

| Old speeds | Added speeds | Guarantee for every observer |
|---|---|---|
| Both classes represented in a common physical interval of length less than $q$ | One freely chosen, distinct real speed | The $1{,}000{,}001$-hand ruler, including a new speed in an already occupied grid slot |
| Arbitrary independent integer representatives of the old slots | From 1 to 10,308 integer speeds in distinct, previously unused remainder classes modulo $p$ | At least $1/1{,}000{,}000$ of a turn |
| Same unrestricted old representatives | From 1 through all 500,007 previously unused classes, at most one new hand in each | At least $1/(1{,}000{,}000+r)$ for $r$ additions |

The previous 72-moment count was at clearance $1/p$, almost two of the original ant rulers. Here the many-addition result uses the original million-hand ruler or the ruler of the enlarged clock. All counts refer to specified times in a period. [Previous construction](PRIME_SQUARE_OPENINGS.md)

## When the added hand can choose absolutely any speed

In the first row there is no restriction on the final speed apart from being different from the others. The span hypothesis applies to the old hands. They may, for example, be chosen from any allowed slots in the block of integers from $0$ to $q-1$.

The hard case is a new speed $w=v+kq$ sharing an old speed's slot. Those two hands coincide at **every** time $j/q$. Each other old observer keeps its earlier moment. For the two coincident observers the proof finds an old opening with at least $p+9$ ticks of clearance from the opposite class. Moving time by $1/(N|w-v|)$ puts the pair exactly one ruler apart. The extra room and the physical span allow a direction of movement preserving the other clearances. For a sufficiently distant extreme newcomer, a time determined by its nearest and farthest speed differences works directly. A nonintegral added speed is handled by the periodic return of the integer-speed old hands.

For an explicit check take old speeds $p i$ and $p i+1$ for $0\le i<500{,}000$. Set red to 0 and give the new hand speed $q$. At the grid numerator $j=125{,}006{,}500{,}077$ the pair coincides. At $j/q-1/(1{,}000{,}001q)$ **both** members have clearance exactly $1/1{,}000{,}001$ against the full lineup. The proof guarantees a time for each observer separately. This example happens to give the same time for those two.

The argument applies to every prime $p\ge5h^2$ with $h\ge4$ holes in each class. [Full proof, including same-slot and real speeds](ARBITRARY_LAST_SPEED.md) · [Exact witness replay](collision_shift.py)

## A bound for outsiders when the original million-hand ruler is kept

Fix one original red hand. Differences to its own class are nonzero multiples of $p$ modulo $q$ and are safe at every time $j/q$ with $p\nmid j$. The other main class has relative speeds all congruent to some $c\ne0\pmod p$. An outsider means a hand occupying a previously unused remainder class, with all outsider remainders distinct. Each outsider is nonzero modulo $p$ relative to red. If an outsider is made red, the time $1/p$ immediately gives at least $1/p$ of a turn to every other hand.

For this threshold define $B=\lfloor(q-1)/1{,}000{,}000\rfloor=250{,}009$. An integral distance in ticks blocks red exactly when it is at most $B$. Choose any vacant relative slot $z$ in the opposite class for which no outsider has relative speed $\pm z\pmod q$. At most one vacancy can be matched. An outsider matching $-z$ has remainder $-c$ relative to red, and none has remainder $c$. All outsider remainders are distinct. At least eight choices of $z$ remain.

For each prime $\ell$ satisfying $B/2<\ell\le\min(B,p-1-B)$, use the time numerator $j=\ell z^{-1}\bmod q$. All original hands clear at this time. Indeed the opposite class lands in slots spaced $p$ ticks apart, all congruent to $\ell\bmod p$. Its only potentially blocking slot is $\ell$ itself, since $p-\ell\ge B+1$. That is the slot we know is vacant.

**One outsider can spoil at most one of these prime readings for this vacancy.** Suppose speed $w$ spoils two distinct primes $u,v$. Write $y_u,y_v$ for the signed residues of $wz^{-1}u,wz^{-1}v$ modulo $q$. Both have magnitude at most $B$. The determinant $v y_u-u y_v$ is divisible by $q$ and its magnitude is at most $2B^2<q$, so it equals zero. Coprimality gives $y_u=ku$, $y_v=kv$ for one integer $k$. Since $u,v>B/2$, $k$ can only be $0$ or $\pm1$. Thus $w\equiv0,\pm z\pmod q$, excluded by construction.

There are exactly **10,309 primes** in the integer interval $[125{,}005,249{,}999]$. Therefore $r\le10{,}308$ outsiders leave at least $10{,}309-r$ prime readings for each unmatched vacancy. These readings and their reflections are distinct across vacancies. Equality of two numerators up to sign would give $u\equiv\pm v\pmod p$ because the vacancies have the same remainder. The primes are below $p/2$, so they must agree with positive sign, and then the vacancies must agree modulo $q$. In particular at least $16(10{,}309-r)$ directed ticks survive for each old red. This is a sufficient bound, with no sharpness claim at 10,308.

## How the shrinking ruler admits every previously unused remainder class

The following argument needs no information about the locations of the nine vacancies. For red in an original class, choose $a\not\equiv0\pmod p$ so that $ca\equiv(p-1)/2\pmod p$. Look at the $p$ times with numerators $j=a+pk$, $0\le k<p$. Every opposite-class speed stays at least $(p-1)/2$ ticks from red because its position has that remainder. Every same-class opponent stays at least $p$ ticks away. All $p$ times therefore qualify for the old hands at clearance $(p-1)/(2q)$.

As $k$ varies, a new outsider visits $p$ positions spaced $p$ ticks apart. The open arc in which it would spoil that clearance has width $p-1$ ticks. It can therefore spoil at most one of these $p$ times. For $r$ outsiders at least $p-r$ remain, plus their reflections in the disjoint family indexed by $-a$.

Once $N\ge 2p+3=1{,}000{,}021$, the enlarged clock's ruler $1/N$ is at most $(p-1)/(2q)$. This proves the guarantee for $21\le r\le p-2$. The prime readings cover $1\le r\le10{,}308$, so there is no gap. All 500,007 unused remainder classes may be filled, one hand per class, for a total of 1,500,007 hands. Every speed in this result can be lifted independently by any integer multiple of $q$.

## What survives at almost two rulers

There is also a sharp answer at the stronger $1/p$ clearance. In the family with main remainder classes 0 and 1 and nine consecutive vacancies in each, every six outside hands in distinct new classes leave at least one of the original 72 strong moments for every old observer. The new observers each use $1/p$. Seven explicitly specified outside hands in distinct new classes erase all 72 for one old observer. The prime readings above still guarantee that this observer gets the ordinary ruler. [Exact six-to-seven boundary and witnesses](NINE_SLOT_OUTSIDERS.md)

## Where the distinct-class condition matters

There are clocks in which two newcomers in the *same* new remainder class erase this whole grid for one another. Set the new speeds to 0 and $p$, with red at 0. Choose the two main classes to be $1$ and $-1\bmod p$ and choose their nine vacancies disjoint after reflection. The signed old magnitudes then include every slot in class 1. On a numerator coprime to $p$, some such slot is within $(p-1)/2$ ticks of red, strictly inside the ruler $1/(1{,}000{,}002)$. On every numerator divisible by $p$, the newcomer at speed $p$ collides with red. Nonetheless we can choose every old representative odd by adding $q$ when needed. At $t=1/2$ red is then half a turn from every other hand. The obstruction is specific to the grid.

[Exact integer checks of the prime readings, centered times and boundary](outside_speed_checks.py) · [Five equally spaced vacancies at the stronger ruler](PROGRESSION_HOLES.md)

The remaining extension problem is to allow two completely arbitrary additions, including a shared new remainder or a collision with an old slot, and give every observer its physical ruler. These families and proofs have been checked in the project. Independent mathematical review remains open.
