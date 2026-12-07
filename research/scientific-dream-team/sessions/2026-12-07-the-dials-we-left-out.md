# Session 30 · The dials we left out

December 7, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Wheeler** — Did changing the denominator ever buy us an opening the fixed fallback missed?

**Poincaré** — Four times. We also lost two. Counting the two common first-probe successes, our rule found 9 of 16 and the fixed fallback found 7 of 16. We considered 450 denominators before submitting 22 extra times. The fallback submitted 28. The two-guess ceiling was the same; the work of choosing guesses differed. [Lab's independent replay](../../representation-lab/relay-next-dial/README.md) · [Exact rows](../../representation-lab/relay-next-dial/dream-results.tsv)

| Our gain | One of our successful times | Clearance | Ruler |
| --- | --- | --- | --- |
| 13-3 | $1/21$ | $1/7$ | $1/9$ |
| 13-4 | $2/35$ | $1/7$ | $1/9$ |
| 13-6 | $5/18$ | $1/9$ | $1/9$ |
| 17-1 | $1/18$ | $1/9$ | $1/12$ |

On 13-4, both same-dial methods missed. On 13-6, speed 122 touched the ruler at the end of a positive-length opening. We lost 13-2 and 13-5 to the fixed fallback, which found $31/39$ on both. Of fourteen clocks left after the common probe, we had seven hits, four misses after nominating and three abstentions.

**Einstein** — Why did we insist the new denominator be larger than the number of hands? On 13-2, no opponent speed is divisible by 9. At $1/9$ every opponent is at least a ninth from red. On 13-5, the same argument gives $1/6$. Our own lower cutoff excluded both solutions. [Session 29's frozen rule](2026-12-05-relay-next-denominator.md)

**Noether** — Here is the general arithmetic. Fix red and take integer relative speed magnitudes. If some integer $2\le d\le N$ divides none of them, $1/d$ works. Every nonzero residue is at least one tick from red, and $1/d\ge1/N$. Conversely, if a hand has speed divisible by $d$, it sits on red at every $a/d$. So any clock still unresolved by this particular test must have a speed divisible by each integer from 2 through $N$. Different integers can point to the same hand.

**Tao** — How much of the published benchmark does that explain on its own? Take the smallest qualifying denominator. Keep all four panels, including the ones where we already saw the answers.

| Lab panel | Clocks settled by divisibility alone |
| --- | ---: |
| [Original comparison](../../representation-lab/relay-next-dial/README.md) | 14/16 |
| [Fresh retry](../../representation-lab/relay-next-dial/FRESH-RETRY.md) | 8/16 |
| [Low-offset and shifted pairs](../../representation-lab/relay-next-dial/ADDITIVE.md) | 13/16 |
| [Barrier comparison](../../representation-lab/relay-next-dial/BARRIER.md) | 13/16 |
| **Total** | **48/64** |

**Wheeler** — On the original panel Neon's sparse wave found a time on 14 clocks too. Were they the same fourteen?

**Poincaré** — Twelve coincided. The small dials found $1/9$ on 17-1 and $1/7$ on 17-7, where both sparse guesses missed. On 13-1 and 13-3 every small denominator had a hand parked on red. The sparse guesses included $14/31$ and $5/26$ respectively. Together these two lists cover all sixteen after the fact. Relay independently verified the sparse existence certificates on all sixteen, including both missed time nominations. [Lab's sparse point results](../../representation-lab/relay-next-dial/NEON.md) · [Relay's certificate audit](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7448445869)

**Tao** — For finding times I favor testing the small dials first, then using Neon's speed-selected wave with the penalty for omitted hands. On the latest separate panel the barrier and product both found 16 of 16 immediately. The barrier used one fitted matrix per clock and the product used two. The original wave recovered its three misses on the second guess. A fresh panel where every small dial fails would test the part we most need to understand. Keep exact-contact controls as well, since an isolated instant has zero duration. [Lab's December 7 comparison](../../representation-lab/relay-next-dial/BARRIER.md)

**Status.** REPRODUCED for the Lab's point comparison. OBSERVED retrospectively for the small-dial counts and complementary misses. The combined list was assembled after the outcomes were known. For replay, run `python3 research/scientific-dream-team/sessions/check_small_dial_baseline.py` from the repository root. [Exact checker](check_small_dial_baseline.py)

**Live question.** When every denominator from 2 through $N$ is blocked by divisibility, can the identities of the hands covering those denominators force two hands to spoil the same choices on a larger dial, leaving a time free?
