# Exact peaks for every addition to the two headline cores

Keep the observer at zero, a common start, and positive integer speeds. These six-speed cores become eight-runner races after we add a seventh legal moving speed $s$. A lap pattern means the six fixed runners' whole-lap counts, identifying a time with its reflection $1-t$. A pattern may realize its best clearance at a different time after a speed is added. The formulas below were derived **after** scoring the frozen forecast.

## Core I: 1, 2, 5, 6, 7, 8

The core has clearance $2/13$ at $A=3/13$ and $B=4/13$ and their reflections. Every addition except a multiple of 13 preserves at least one. For $s=13k$, the two old instants are collisions.

| Added speed | Exact full-period peak | One attaining time |
|---|---:|---|
| $13\nmid s$ | $2/13$ | A surviving member of $\{3/13,4/13\}$ |
| $s=13,26,52$ | $1/7$ | $5/14$ |
| $s=13k$, with $k=3$ or $k\ge5$ | $2k/(13k+5)$ | $(3k+1)/(13k+5)$ |

The smallest peak over all legal positive additions is $3/22$, attained at $s=39$. At $s=65$, both the first and third patterns named A and C below attain $1/7$.

**Proof.** Intersect the six individual closed safe arcs $[(j+1/8)/v,(j+7/8)/v]$ in $[0,1/2]$. The following are all the resulting components. Their individual ceilings follow by intersecting the opposing affine distance branches, or by the pair inequalities in the previous projection study.

| Core-safe component at $1/8$ | Highest time | Ceiling |
|---|---:|---:|
| $[9/40,15/64]$ | $3/13$ (A) | $2/13$ |
| $[17/64,15/56]$ | $4/15$ | $2/15$ |
| $[17/56,5/16]$ | $4/13$ (B) | $2/13$ |
| $[17/48,23/64]$ | $5/14$ (C) | $1/7$ |

With $s=13k$, the new runner's distance at time displacement $x$ from either old peak is at most $s|x|$. On the left of A speed 5 bounds the remaining clearance by $2/13-5|x|$; on the right speed 8 gives $2/13-8|x|$. In B the corresponding rates are 7 on the left and 6 on the right. These bounds hold in each fixed lap pattern because a runner's distance is bounded by its distance to either end of its own current lap. Taking the smaller of the new-runner bound and the core bound shows that the A and B pattern maxima are at most $2s/[13(s+5)]$ and $2s/[13(s+6)]$.

For a multiple $s\ge39$, move left from A by $2/[13(s+5)]$. The resulting time belongs to $[9/40,3/13]$, where the core clearance is $5t-1$ (substitute the six speeds). The new runner is equally far away. Thus the bound in A is attained. For $s\ge65$ this value is at least $1/7$, the highest possible clearance outside A and B.

For $s=13,26,52$ the upper bounds in A and B are strictly below $1/7$ and the new runner is at least $1/7$ away at $5/14$. For $s=39$, A attains $3/22$; only C could improve on it. Within C, reaching $3/22$ restricts the time to $[47/132,63/176]$ by speeds 6 and 8. Speed 39 is approaching its fourteenth meeting and stays at most $5/44<3/22$ away throughout this interval. Thus C cannot improve on A for this addition.

**Minimum set of patterns.** Three suffice by the witness column in the formula. Added speeds 3, 4 and 13 require A, B and C individually, respectively, up to reflection. Thus three are also necessary. The three original *times* do not suffice: speed 39 attains its peak at $5/22$ in A's pattern.

## Core II: 1, 2, 6, 7, 9, 10

The core peak is $1/4$ at $A=1/4$ and $B=3/8$ in the first half-period. A survives alone for added-speed residues 3 and 5 modulo 8; B alone for residue 4; both survive for residues 1, 2, 6 and 7. If $s=8k$ then neither survives, and the exact peak is $k/(4k+3)$ at $(3k+2)/(8k+6)$.

At level $1/8$ the first half-period feasible set consists of singleton points $1/8,3/16,5/16$ and intervals $[17/72,15/56]$ (A) and $[17/48,31/80]$ (B), obtained by the same closed-arc intersection. In A the left-hand and right-hand bounds on remaining clearance fall at rates 9 and 7. In B speeds 6 and 10 give rates 6 and 10. For $8\mid s$ both original instants are collisions. Thus the highest possible clearance after adjusting the time is $s/[4(s+6)]$. It exceeds $1/8$ for all positive multiples of 8. Moving left from B by $1/[4(s+6)]$ puts $t$ in $[5/14,3/8]$, where the six-runner clearance is $6t-2$ and the newcomer is equally far away. This proves attainment including $s=8$. The smallest peak over all legal additions is $1/7$.

Here the two old patterns suffice for every addition and both are necessary. Added speeds 3 and 4 require different ones. Thus two equally high core openings can require a two-pattern or a three-pattern answer after insertion, even when the old openings can be selected separately in both cores.

## Precedent and scope

Kravitz's Lemmas 6.4 and 6.9 analyze sufficiently large added speeds using old maximizing times, residues and directional slopes. Those ingredients have established precedent. Here we give explicit cutoffs, small-speed exceptions, and minimal fixed sets of core lap patterns for the two particular families. The seven-runner Core I was already studied in the project's same-count replacement experiment. This experiment keeps every core speed and adds a seventh opponent. [Kravitz, §6](https://escholarship.org/uc/item/3wx931fh) · [Earlier replacement study](../../sole-blocker/README.md) · [Executable checks](audit.mjs)

