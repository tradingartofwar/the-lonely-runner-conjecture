# What makes room for a lonely runner?

Vance asked what our representations leave out. Here is one distinction we could test directly. Knowing how often each pair of runners blocks a proposed time can hide whether three of them block **the same lap**. A second distinction appears when we look at the unoccupied positions on a clock. The same two empty positions can tell us which observer has a qualifying time. Both ideas concern one physical race with one shared time variable.

Throughout, $N$ counts all runners. They start together on a unit circle and have distinct integer speeds. A particular runner qualifies when every other runner is at circular distance at least $1/N$ from it. Equality counts. Different runners may qualify at different times. The mathematical derivations in this packet are **AI-assisted proof candidates for independent review**. The numerical results are exact checks on the stated inputs. The general conjecture remains open.

## What the old record could hide

Consider five runners, one stationary and one moving at speed 4. Look at the four times in a period when speed 4 first reaches distance $1/5$ on a lap. With the other speeds $3,7,2$, each of the three blocks two candidate times, and each pair blocks one candidate together. Change speed 2 to 10 and every one of those counts stays the same. Yet the first race leaves $t=4/5$ free and the second blocks all four times. In the second race all three pairwise conflicts fall on the same lap. A different anchor gives that race a witness. A six-runner example goes further: even all the labelled triple counts agree while the answer at the anchor changes. [Exact lap tables and replay](shared-clock.md)

## How a small case tells us where to look at a thousand

Take a stationary observer and moving speeds $1,\ldots,N$, omitting one speed $r$. Suppose $2r\le N$. At a reduced fraction $a/r$, speed $2r$ still hits the observer. Removing speed $r$, however, leaves the blocked interval about that meeting narrower. Its two endpoints are safe at $a/r\pm1/(2Nr)$. Following which blocked intervals overlap gives exactly $2\varphi(r)$ connected components of safe time per period. The proof also covers $2r>N$, when there are $\varphi(r)$ components.

| Total runners | Omitted speed | What the observer can use |
|---:|---:|---|
| 9 | 4 | Four separate components. One witness each lies $1/72$ to either side of $1/4$ and $3/4$. |
| 1,000 | 499 | 996 separate components. One witness each lies $1/998000$ to either side of each $a/499$ for $1\le a\le498$. |

In the thousand-runner example every reduced denominator through 1,000 divides a moving speed. A search restricted to those denominators sees only collisions. A sweep of all 1,000,002 entry and exit events reproduced the count, and direct distances verified every proposed witness. The consecutive structure of the remaining speeds explains how the argument extends from nine to a thousand. Zhang studies closely related openings under speed deletion with a different baseline and threshold. [Derivation and checks](winding.md) · [Literature and scope](precedents.md)

There is also a setting in which a single summary *does* suffice. Suppose a new runner of speed $W$ meets the observer at every endpoint of the old safe windows. Each window then contains a whole number of its laps, each contributing exactly one surviving interval. The new component count is $W$ times the old total safe duration. For speeds $0,1,2,3,420$ at target $1/5$, the old duration $2/15$ gives exactly 56 components. The endpoint condition explains precisely when we can discard the positions of the windows and still get the right count. [Derivation and independent checks](winding.md#two-deletions-and-one-fast-replacement)

## Using the same empty positions for every observer

Put the original speeds on the residue circle modulo the prime $p=2N-1$. Suppose all $N$ occupy different positions. An observer has a time of the form $a/p$ precisely when its residue is the midpoint of two empty positions. Multiplication by the right $a$ puts those holes immediately to its left and right. Everyone else is then at least two ticks away, which exceeds $1/N$.

The consequence is that **at most two observers miss this grid**. Two miss precisely when the occupied residues form an arithmetic progression, and the misses are its endpoints. For 1,000 runners with distinct speeds modulo 1999 this gives witnesses for at least 998 of them. Repeated residues change the conclusion: runners sharing a residue collide on the grid. This distinction matters when applying the result to actual speeds. [Midpoint proof, exact census and limits](roles.md)

The grid can also suggest an off-grid time for a missed observer. Start when a fast rival is one tick away and advance until it reaches the threshold. Under an explicit speed-ratio condition, exactly one other rival needs to be checked. On 320 fresh rows selected to defeat both the grid and the fastest-rival version, allowing another qualifying fast rival produced 199 witnesses. Seven of these also defeated the project's earlier three-jump method. The proof identifies a cycle of speed residues that forces a successful choice in a restricted family. [Derivation, failures and frozen comparison](heavy.md)

## The route to a general proof

Each meeting blocks an **open** interval of time. For one observer to be blocked forever, runners must be able to pass responsibility from one meeting to the next all the way around the time circle. Each handoff must overlap strictly, and the entire chain must use one consistent assignment of lap numbers. We derived an exact arithmetic test for that consistency. In a four-speed example, each consecutive triple of meetings can occur, yet the whole chain would require speed 2 to meet the observer three tenths of a period after a meeting of speed 1. That is impossible.

This gives a specific obstruction to pursue. At the target clearance, a smallest counterexample must have a connected graph of speeds that can hand off, and those handoffs must admit a physically consistent winding cycle. The missing universal step is to rule out such a cycle, or force a complementary safe time, even in dense lineups. The sparse graph bound already certifies 572 of 34,222 archived difficult inputs. Its failures and a tighter calculation on the consecutive family are included. [Cycle criterion, arithmetic obstruction and controls](winding.md)

The [follow-up handoff test](handoff-test/README.md) shows how a smaller race can rule out a full blocking chain even when its known safe time fails in the larger race. The graph certified 97 of 384 prespecified examples, with 64 certificates supplied by smaller groups. An exhaustive nine-runner control identifies where this representation requires almost all the original lap information.

## Other representations and replay

- [Signed subset sums](energy.md) give an existence test using just coefficients of a polynomial made from the speeds. The second-power test certified 114 of 128 prespecified inputs. The proof explains why finite unweighted tests miss families whose best time just reaches equality.
- [Combining smaller races](subrace-gluing.md) shows when two individually safe phases can be assembled into one physical time, with an exact example and a case where the retained phases are insufficient.
- The [initial protocol](PROTOCOL.md) and [follow-up protocol](HEAVY-PROTOCOL.md) describe calibration, seeds, selection and prior exposure. The [precedent notes](precedents.md) connect the arguments to modular filtering, sumsets, interval covers and Fourier methods.

Run the following from this directory with Python 3. The scripts use exact integer or rational checks and the standard library.

```sh
python -B shared_clock.py
python -B winding_check.py
python -B roles.py
python -B heavy.py
python -B energy.py
```
