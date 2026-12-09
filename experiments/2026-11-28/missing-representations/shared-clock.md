# The shared lap number

Fix a stationary reference among $N\ge3$ common-start runners on a unit circle. The $N-1$ positive integer relative speeds are distinct. Equality with the threshold $1/N$ counts. If a particular runner of speed $m$ is at a prescribed phase $x$, every possible time in one period has the form
$$t_j=(j+x)/m,\qquad j=0,\ldots,m-1.$$
The integer $j$ is the completed lap count of that runner. All other runners must accept the **same** $j$. The examples below ask what happens when a record keeps the number of lap choices each group blocks but discards their identities.

## An exact existence question

Use $x=1/N$. If a feasible time exists, its first occurrence belongs to this list for some $m$. Indeed the feasible set is closed, excludes time zero, and is a finite union of closed intervals and singletons. At the left endpoint of its first component some increasing phase must enter its safe arc at $1/N$. Otherwise all phases would already satisfy the bound a little earlier. This includes singleton components. Thus it suffices to find a surviving $j$ for at least one of the $N-1$ anchors.

Write $g=\gcd(v,m)$, $h=m/g$, $a=v/g$. The allowed choices for another speed $v$ have the exact modular description
$$h\le a(Nj+1)\bmod Nh\le Nh-h.$$
Its forbidden set $B_v$ depends only on $j\bmod h$. The number of common witnesses at this anchor is $m-|\bigcup_v B_v|$. The earlier [full-period verifier](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/71dce107215d3bfe4ac7692795241ce2ee30fca2/experiments/2026-11-28/answer-transfer/select-interval/large-clock/audit.py) already uses threshold-entry times. The experiment here asks which joint information their modular description needs. Modular filtering has substantial precedent. [Perarnau and Serra, 2025, §§3.1 and 6.5](https://arxiv.org/html/2409.20160v3)

## Two actual races with identical pair summaries

**REPRODUCED.** Take $N=5$ and $m=4$. The four times are $(5j+1)/20$. The other three slots are labelled A, B and C. Their speeds are $(3,7,2)$ in one race and $(3,7,10)$ in the other. The tested record stores the anchor, runner count and blocked counts for each labelled subset of slots up to a stated order. The original speed values and the lap labels of blocked choices are omitted.

| Slot | Speed | Forbidden lap numbers |
|---|---:|---|
| A | 3 | 0, 1 |
| B | 7 | 1, 2 |
| C in the first race | 2 | 0, 2 |
| C in the second race | 10 | 1, 3 |

For both inputs the three individual counts are $(2,2,2)$ and the three labelled pair intersections all have size one. In the first race the three pair collisions occur at different laps, leaving lap 3 free at $t=4/5$. In the second they coincide at lap 1 and all four choices are blocked. No decoder receiving just those labelled marginal and pair counts can decide existence at this anchor on both inputs. The triple intersection, of size zero versus one, distinguishes the inputs. The second race still has a valid time $1/15$ at anchor speed 3.

## Even complete triple counts can agree

**REPRODUCED.** Take $N=6$, anchor $m=16$, with the remaining speeds in fixed slot order $(12,27,40,v)$. Replace $v=1$ by $v=23$. The following counts are identical in both races. Subsets of the four ordered slots are listed lexicographically.

| Order | Counts of jointly blocked laps |
|---:|---|
| 1 | 8, 6, 8, 5 |
| 2 | 2, 4, 2, 3, 2, 2 |
| 3 | 1, 1, 1, 1 |

The four-way blocked count is one for $v=1$ and zero for $v=23$. By inclusion–exclusion the free count is $16-27+15-4$ plus that four-way count. For $v=1$ the sole surviving lap is $j=6$, giving $37/96$. For $v=23$ all lifts are blocked at this anchor, but $1/72$ works at anchor speed 12. This controls for the possibility that storing one more order would solve the first example once and for all. The result establishes a distinction between these compressed records for the **fixed-anchor** question. It leaves open which summary suffices across arbitrary anchors or at higher orders.

## When local choices can be assembled

**HYPOTHESIS with elementary proof candidate.** Anchor $m$ at phase $x=1/2$ to obtain a wider safety margin. Suppose every other speed has $h_v=m/\gcd(m,v)\ge2$ and these $h_v$ are pairwise coprime. Each individual runner ranges over $h_v$ evenly spaced phases as $j$ varies. A nearest phase to the antipodal point lies within $1/(2h_v)$ of it. Choose a local lap residue realizing that phase. The Chinese remainder theorem assembles all those residues into one $j$ since the $h_v$ divide $m$ and are pairwise coprime. The anchor has clearance $1/2$ and each other runner has clearance at least $(h_v-1)/(2h_v)\ge1/4$. This suffices whenever $N\ge4$. The calculation needs one local inverse and a CRT combination per opponent. Integer sizes still grow with the anchor speed.

For arbitrary $N\ge4$, take $N-2$ distinct odd primes $p_i$, set $m=\prod p_i$, and use speeds $m$ and $2m/p_i$. Here $h_i=p_i$ and the constructed clearance is at least $1/3$ regardless of the runner count. With $p_i=3,5,7$ the moving speeds are $30,42,70,105$ and $53/210$ attains clearance $1/3$. The script constructs exact witnesses for 5, 20 and 1,000 runners using the first $N-2$ odd primes. These are deliberately structured lineups. For this specific family $1/4$ also supplies a simpler threshold witness. The CRT result additionally attains the stated clearance with the chosen anchor antipodal, and its criterion applies to general speeds satisfying the coprimality assumptions.

When the projected moduli share prime factors, independent local choices can disagree on a shared residue. A direct strategy keeps the possible assignments to just those shared prime-power coordinates when combining groups of runners. The open problem is to control these overlapping constraints for at least one anchor in every race without enumerating all its laps.

## Replay and scope

Run `python shared_clock.py` from this directory. It reconstructs the forbidden sets from modular arithmetic, checks them against exact physical distances, checks both collisions entry by entry, and compares the earliest time across all boundary anchors with a separate full-period closed-interval checker on each of the four example lineups. It also verifies the constructive family. The counterexample pairs were found by exploratory search. No prospective success rate, universal fourth-order sufficiency, efficiency advantage on general inputs or publication priority is claimed.

## All anchors in one race can defeat pair-count bounds

For the eight-runner lineup with moving speeds $(22,25,29,32,81,82,89)$, the actual numbers of safe laps at the seven boundary anchors in speed order are $(3,2,3,6,15,13,18)$. For **each** anchor an abstract, fully blocked table nevertheless has the same total number of laps and every labelled individual and pairwise blocked count as the physical table. Thus no lower bound valid for arbitrary finite set systems and based only on these counts can certify a surviving lap at any of these anchors. An argument could still exploit the arithmetic restrictions on which tables come from a single lineup.

In the [integer tables](shared-clock-pair-control.json), each row is a blocking bitmask and its positive multiplicity. Bits index the other speeds in increasing order, starting with bit zero. No row has mask zero. The verifier checks totals and intersections against the exact physical phases. The abstract tables were constructed separately for the seven anchors. They are not assumed to be realizable by physical runners, individually or together.
