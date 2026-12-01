# When a four-hand opening carries to 1,000

Pick any four distinct integer speeds. We can build a 1,000-hand clock from them and give every one of its hands an exact qualifying time using only the four-hand clock. The construction preserves what Vance proposed measuring: the nearest gap in units of one average division. A second construction shows how much the speeds can change once a four-hand opening has clearance to spare. The unrestricted problem is to start from a *given* large clock and find an explanation for its speeds.

## The same opening at two sizes

![Two clock snapshots in the frame of speed 1](four-to-eight.svg)

Four hands have speeds 1, 2, 3 and 6. At a quarter hour, looking from speed 1, the others stand at a quarter, a half and a quarter turn clockwise. Its nearest gap is exactly one division. Give every speed a second copy that travels 12 turns per hour faster. At an eighth of an hour, each pair is half a turn apart. Doubling positions around the circle now recovers the original picture. The nearest gap for each copy of speed 1 is an eighth of a turn, again exactly one division.

For the 1,000-hand version use the speeds $v+12j$ with $v\in\{1,2,3,6\}$ and $0\le j<250$. The full set of qualifying hands at each of these three times was checked by comparing every hand with every other.

| Time in hours | Original speed of the qualifying copies | Hands qualifying | Nearest gap for each |
| --- | --- | ---: | ---: |
| $1/3000$ | 6 | 250 | $1/1000$ |
| $1/1000$ | 1 and 3 | 500 | $1/1000$ |
| $7/3000$ | 2 | 250 | $1/750$ |

These three disjoint groups cover the clock. There is no instant when all 1,000 qualify together. At such an instant every gap would equal $1/1000$, so speeds 1 and 2 would force the time to be an integer multiple of $1/1000$ hour. Speeds 2 and 1002 coincide at every such time.

## Why the scaling is exact

Use $h$ parent hands with speeds $v_i$. Let $\|x\|$ be the distance to the nearest integer and let $d_i(T)=\min_{k\ne i}\|(v_k-v_i)T\|$ be red's clearance. Give each parent $m\ge2$ children with speeds $v_i+jS$, $0\le j<m$, choosing $S$ so all speeds are distinct. Whenever $ST$ is an integer relatively prime to $m$, at time $t=T/m$ the children of each parent occupy all $m$ equally spaced preimages of its original position under $x\mapsto mx\bmod1$.

Fix any child of red. Its nearest opponent from the family of $k$ is exactly $\|(v_k-v_i)T\|/m$ away: the $m$ choices sweep every residue modulo $m$. Its nearest sibling is $1/m$ away. Since $d_i(T)\le1/2$, its nearest gap overall is exactly $d_i(T)/m$. Equivalently,

$$ (hm)\,d_{\rm child}(T/m)=h\,d_i(T). $$

Every copy inherits the same clearance in division units. Different red labels can use different $T$. For the table, the parent times in row order are $1/12$, $1/4$ and $7/12$. Multiplying by 12 gives 1, 3 and 7, each coprime to 250.

### A construction for every four-hand integer parent

Subtract a common speed and divide by the gcd of all differences to normalize the parent. Its speed diameter is $D$. In those units the stride $S=4(1+mD^2)$ works for all four labels. Undoing the normalization returns the speeds to the original units, including the four original speeds as the $j=0$ children.

* If a red hand has peak exactly $1/4$, its absolute relative speeds after normalization must be $1,2,3$. This is Kravitz’s tight-case classification. A repeated absolute speed would leave at most two distinct opponents to check, giving at least $1/3$. At $T=1/4$ we have $ST=1+mD^2$, coprime to $m$. This covers openings that last only an instant. [Kravitz, Corollary 5.3](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf)
* Otherwise its peak is strictly greater than $1/4$, by the four-runner theorem. The distance curve is piecewise linear, with slopes of absolute value at most $D$. A maximum is a corner of a single distance curve or the meeting of two opposite slopes. The time has reduced denominator at most $2D$, as does the clearance there. The peak therefore exceeds $1/4$ by at least $1/(8D)$. It gives a closed safe interval of length at least $1/(4D^2)$. The grid $T=(1+mk)/S$ has smaller spacing and hits that interval. [Kravitz, Proposition 2.1](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf)

Thus each hand has a usable parent time before the large clock is examined. This result constructs clocks of every size divisible by four.

## What survives when the copies cease to line up?

Take parent speeds 1, 2, 5 and 9, stride 27 and 250 copies. Multiply every speed by 8, then independently change each resulting speed by any amount in $[-1,1]$. At $t=T/2000$ the relative position of any two hands changes by at most $2t$. Hence each child of the selected red has gap at least $(d_i(T)-T/4)/250$.

| Red parent | Parent time $T$ | Parent clearance | Guaranteed child clearance |
| --- | --- | --- | --- |
| 1 and 9 | $1/3$ | $1/3$ | $1/1000$ |
| 2 | $13/27$ | $10/27$ | $1/1000$ |
| 5 | $1/9$ | $1/3$ | $11/9000$ |

Here $27T$ is respectively 9, 13 and 3, all coprime to 250. The speed intervals are disjoint, so integer changes of $-1,0,+1$ alone give $3^{1000}$ different sorted clocks. The bound permits exact equality. For example, changing 8 to 9 and 16 to 15 puts the marked speed 9 at exactly $1/1000$ at $1/6000$ hour.

Now change just 8 to 9. The resulting clock has 999 even speeds and one odd speed. It can never split into 500 pairs of opposite hands. The odd speed's antipodal partner would have even speed. Their difference is odd, so the reduced denominator of the time is twice an odd integer. At such a time every antipodal pair needs an odd speed difference and thus exactly one odd hand. Yet the same three snapshots still certify every red label. Direct checks give nearest gaps of $1/750$ for 250 labels at $1/18000$, $7/6000$ for 500 at $1/6000$, and $1/675$ for 250 at $13/54000$.

Even at eight hands, the speeds $1,2,4,8,16,32,64,128$ never form four antipodal pairs. At a reduced time $p/q$ all antipodal speed differences have the same power of two dividing them, namely $2^{\nu_2(q)-1}$. The difference $2^j-2^i$ for $j>i$ is divisible by exactly $2^i$. All prospective pairs would need the same slower hand. Nevertheless, red $2^i$ clears at least a quarter turn at $1/2^{i+1}$: all faster hands are at zero and the slower ones are at most a quarter turn clockwise from zero.

## What to try on an arbitrary supplied clock

Remove one opponent. Find a time for the smaller clock at its own threshold. Lower the threshold to the full clock’s $1/n$, then allow time to move continuously while every retained hand remains clear. Does *some* choice of removed opponent always allow us to reach a time when that hand also clears? This would enable induction from the four-hand theorem if established at all larger sizes. A correct argument must include isolated instants.

The consecutive-speed family already defeats direct reuse of the old instant for an end observer. For that same family the movable-time rule succeeds exactly when the removed speed is relatively prime to $n$. Among 3,221 primitive lineups of 3–8 hands with distinct positive relative speeds at most 12, nine defeated reuse for every deletion, and zero defeated the movable-time rule for every deletion. This is a finite result for a fixed observer in each lineup. The [interval proof and counterexamples](WINDOWS.md) give the exact certificates and describe what would disprove the proposed rule.

The team also gives an [integer speed construction that preserves a quarter turn across successive additions](PARITY.md) and a [sufficient condition involving short integer relations](RELATIONS.md). Related constructions, equality classifications and reductions in the literature are credited in the notes. We make no priority claim.

## Reproduce the checks

The [frozen test](TEST.md) specifies the parents and multipliers. From this directory run:

    python check.py
    python windows.py
    python parity.py

The first script selects witnesses on each four-hand parent and independently measures all gaps on its expanded dial. It checked 493 primitive parent clocks of diameter at most 16 at multipliers 2, 3 and 250, covering 1,479 expanded clocks and 502,860 marked hands. It also checks the explicit 1,000-hand examples above by all-opponent comparisons. The other scripts check the interval census and the repeated parity construction. The [figure source](figure.py) reconstructs both clock snapshots from the speeds and times.
