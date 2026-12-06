# How many openings can the added hands erase together?

**Research checkpoint.** The preceding result covers three freely chosen integer speeds on seven specified tight clocks, for any original hand chosen as red. We paused at the case where one of the newcomers is red. Subtracting its speed then translates every old speed by the same unknown. That problem is still open in this work. [Previous result and reproducible checks](TIGHT_CLOCK_INSERTIONS.md)

Here we keep red fixed and count how many distinct old-safe time windows must retain an instant after insertion. We also count windows that must retain a positive duration. The method gives sharp counts for the example and a terminating calculation for any *specified* integer clock when N>2k, with N the final number of hands and k the number added. A general lower bound of one for every clock has not been established.

## Sharp counts for the 14-hand clock

Start with red zero and old speeds 1 through 11, 13 and 24. For each row, reset the ant's ruler to 1/N and find the components where all old hands meet it *before* considering the newcomers. A component can itself be a single time. Count from t=0 to t=1/2 in the common unit period; the other half is its reflection. When one component splits after insertion, it retains its original identity and counts at most once. The three rows thus count different initial sets of openings.

| Added | N | Old openings | Most erased entirely | Fewest retaining any instant | Speeds attaining that minimum | Fewest retaining positive duration | Speeds attaining duration minimum |
|---:|---:|---:|---:|---:|---|---:|---|
| 1 | 15 | 7 | 4 | 3 | 75 | 1 | 14 |
| 2 | 16 | 11 | 7 | 4 | 15, 112 | 2 | 14, 15 |
| 3 | 17 | 15 | 11 | 4 | 15, 16, 17 | 2 | 14, 15, 16 |

The minima range over all admissible integer speeds, without an upper bound. In particular, with three additions at least four of fifteen openings always retain a qualifying instant, and at least two always retain positive duration. The two extrema may occur for different triples. On this clock no opening touches either 0 or 1/2, so full-period counts double. The table does not assume that the same four openings survive every choice.

For context, speed 14 erases the whole 15-hand window around the old qualifying moment 3/14. The window is [16/75,29/135], and the new hand stays within 1/75 of its third lap there. Yet the same speed leaves five of the seven windows alive. Four retain only a single time each (1/15, 2/15, 4/15, 7/15), and one retains an interval [31/75,149/360]. This distinguishes losing a particular old opening from losing them all and shows why a duration-only count can miss qualifying instants.

## What controls the count

Two clocks show the role of window location. Consider adding one integer speed to the four hands at 0,1,2,d. At the new radius 1/5 both clocks below have two positive-width openings on the half-period.

| d | First window | Second window | Guaranteed to survive |
|---:|---|---|---:|
| 6 | [1/5,3/10] | [11/30,2/5] | 1 of 2 |
| 7 | [1/5,9/35] | [11/35,2/5] | 2 of 2 |

The first window in each clock contains both 1/5 and 1/4. A single blocker would have to stay near one fixed whole lap z throughout. At a rational time a/b with b≤5, blocking forces bz=av: the two integers are within strictly less than b/5≤1. Thus 5z=v=4z would force a zero speed. For d=6, added speed 5 erases the second window since its phase ranges from 11/6 to 2, entirely within 1/5 of 2. For d=7, the second window contains both 1/3 and 2/5. Its blocker would need 3z=v and 5z=2v, again impossible. This is a concrete feature forcing survival even when the ant is allowed exactly one division.

## Bounding collective coverage without a speed ceiling

Keep the residual pieces of each original opening as one group when adding hands one at a time. To guarantee at least m original groups survive, find in each group the width of its widest remaining piece. Let W be the m-th largest such width. A single positive W identifies m different groups, each holding a piece of width at least W.

Suppose r≥2 unfixed magnitudes remain and the smallest is v. On an interval of width w, a speed u can crowd red for total length at most 2w/N+2/(Nu). This follows by dividing uw into whole periods and one remainder. Each whole period contributes its bad fraction 2/N; the remainder contributes at most one bad arc's length. By subadditivity, even if the hands coordinate, their combined bad time in that piece is at most 2rw/N+2r/(Nv). In particular, if

$$
v>\frac{2r}{(N-2r)W},
$$

the bound is strictly below the width on **each of m separate pieces**. All m retain positive duration. This is the step that turns an interval-length bound into a count of distinct openings. The one-interval estimate also appears in existing insertion arguments. [Davis, *Two unrestricted extra speeds on a short interval*](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

Below that threshold the slowest integer has finitely many possibilities. Fix it, intersect each piece with all of its closed safe arcs, and repeat with one fewer unknown. The same speed must act on every opening; the recursion never assigns one adversarial speed per window.

For the last remaining speed, a width-w piece cannot fit inside one open bad band when vw≥2/N. It keeps positive duration if vw>2/N. For smaller speeds, a closed piece [a,b] is erased exactly when both endpoint phases lie strictly inside the same bad band. It loses positive duration if it was already a point, or if both phases lie in the closure of the same band. These tests retain endpoints exactly.

If fewer than m groups contain a positive-length piece, a single sufficiently large common multiple of all the denominators of the remaining isolated times crowds every one of those points at once. This constructs a real counterexample to that *count target*, even if the conjectural existence target is achieved elsewhere. Any other remaining speeds can be distinct larger multiples. Empty groups require no action. All endpoints are rational because the speeds and ruler are rational. This branch handles the zero-width case without dividing by zero or discarding singletons.

Every branch either closes analytically or fixes one of finitely many magnitudes, reducing r. Searching m from one through the number of groups plus one therefore yields the exact minimum for any specified starting integer clock with N>2k. Absolute magnitudes suffice; sign changes preserve circular distances. Distinct positive magnitudes avoiding old magnitudes suffice as well. If an absolute magnitude repeats for distinct physical speeds, extend its set of distinct new constraints by unused magnitudes to reach k. Extra constraints can only decrease survival, and the extremal examples already have distinct admissible positive speeds. The proof gives no uniform positive minimum over arbitrary starting clocks, and there is no runtime bound asserted independently of their speeds.

## Replay

Run **python opening_counts.py** in this directory with Python 3.9 or later and assertions enabled. The program cross-checks the original components against an independent endpoint sweep, proves the lower bounds by the finite recursion, and verifies each attaining tuple by direct rational interval intersection. It also checks the two small clocks and a tight control where only isolated qualifying times survive. The results are computational proof candidates and have not undergone external mathematical review. [Exact checker](opening_counts.py)
