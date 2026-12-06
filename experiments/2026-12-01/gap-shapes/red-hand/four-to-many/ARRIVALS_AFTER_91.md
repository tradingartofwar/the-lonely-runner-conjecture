# Which hands can enter after speed 91 clears?

**Result.** The speeds determine exactly which hands can enter red’s ruler between the departure of 91 and the arrival of 19. A single additional comparison for each possible entrant decides whether the last of the original blockers leaves red an opening. On the Lab’s missed clock, this singles out 1638 and gives the first opening at $6508/15561$.

## Count ticks to the inward edge

Use positive speed relative to red, reflecting a negative relative speed if necessary. Red is at zero and the ruler is $h=1/19$ turn. Speed 91 clears at $T=723/1729$. Speed 19 reaches the inward edge at $D=151/361$. Both endpoints count. On a dial with $Q=1729$ ticks, the inward edge is $-91$ and the outward edge is $+91$. The open arc between them through zero is forbidden.

At $T$, a speed $v$ sits at tick $723v\bmod Q$. Its forward distance to its next inward edge is

$$
e_v=(-91-723v)\bmod 1729,\qquad 0\le e_v<1729.
$$

It can travel $Qv(D-T)=4v/19$ ticks by the deadline. Thus **$19e_v<4v$ is necessary and sufficient for a new entry into the strict interior before $D$.** If $e_v=0$, it touches the edge at $T$ and blocks immediately afterward. If $19e_v=4v$, it first touches the inward edge at $D$ and that contact is clear. For a hand already strictly inside at $T$, the test concerns its next *re-entry*. This distinction keeps the initial blockers in the calculation.

## Is the last initial exit an opening?

1. For each hand initially strictly inside, take its signed tick $r_v\in\{-90,\ldots,90\}$. Its first outward edge is $T+(91-r_v)/(Qv)$. Let $E$ be the latest of these times, or $T$ when the list is empty.
2. If $E>D$, a hand blocks the entire closed window. Otherwise every instant in $[T,E)$ is blocked by the hand whose first exit is $E$.
3. Keep the hands passing $19e_v<4v$. For $E=a/b$, take $z=av\bmod b$ for each retained hand. A hand spoils $E$ exactly when $19\min(z,b-z)<b$. Equality leaves the hand exactly on the ruler. If every retained hand clears, $E$ is the first opening in the window.

To see why the short list is sufficient, suppose a hand is strictly inside at $E$. Any strict blocking spell already in progress at $T$ has ended by $E$. Thus the current spell began on an inward edge at or after $T$ and strictly before $E$. The hand must pass the entry test, including when it has made several complete turns. A rejected $E$ alone does not decide whether a later opening exists.

## Where 1638 takes over

The Lab’s late-arrival clock has only 1894 strictly inside at $T$, at tick $-6$. Its first exit is $E=T+97/(1729\cdot1894)=15049/35986$. **Only 1638 passes the entry test on this lineup.** The reason it is easy to miss at $T$ is visible in the speeds themselves. Since $1638=1729-91$, it mirrors 91 at that instant. As 91 goes out at $+91$, 1638 is exactly at $-91$ and moves in.

| Instant | What red sees |
| --- | --- |
| $T=723/1729$ | 1638 is exactly on the inward edge. 1894 is strictly inside. |
| $E=15049/35986$ | 1894 is exactly on the outward edge. The gap to 1638 is $74/17993<1/19$. |
| $S=T+182/(1729\cdot1638)=6508/15561$ | 1638 reaches the outward edge. Every hand clears. |
| $D=151/361$ | 19 reaches the inward edge. Every hand still clears at this instant. |

The ordering is $T<E<S<D$. The strict spell of 1638 runs from just after $T$ until just before $S$. It travels less than a full turn in the whole window, and no other hand enters before $D$. The complete answer is the **closed** interval $[S,D]$. On the Lab’s opposite-edge control, removing the initial blocker also preserves the isolated instant $T$. On the tied-deadline control the initial blockers 342 and 703 both exit at $D$ and the only opening is $\{D\}$.

## Checks and scope

**Observed.** Applied retrospectively to the [Lab’s 20 recorded clocks](../../../../../research/representation-lab/speed-91-handoff/outcomes.tsv), the test accepts ten exact first times, certifies nine shut windows, and rejects the single false exit, identifying 1638. Across these lineups the only speeds satisfying the entry inequality were 1638, 1901, 1903 and 1927. Faster hands need not be rare entrants. Every integer $v>8208$ passes on this dial since $e_v\le1728$.

The same reasoning works for any specified $T,D$ and ruler $0<h<1/2$. In turns, take the fractional part $g_v=\{-h-vT\}$. The hand newly enters before the deadline exactly when $g_v<v(D-T)$. At a candidate exit $E$, the hand is strictly inside exactly when $0<\{v(E-T)-g_v\}<2h$. This is a local decision for a specified window. An existence proof would still have to guarantee at least one successful window.

Two controls illustrate why the comparison at $E$ matters. On the five-hand clocks $(0,3,9,10,v)$ between $T=2/5$ and $D=19/45$, speed 10 first clears at $E=21/50$. Both $v=29$ and $v=39$ newly enter before $E$. Speed 29 is still inside and delays the first opening to $61/145$. Speed 39 has already cleared at $27/65$, so $E$ survives. In a separate nineteen-hand control, replacing 1638 by 34092 makes an inward edge coincide with 1894’s outward edge at $E$. Although 34092 travels over four turns in the window, the common edge contact leaves $E$ an isolated opening.

[Exact checker](check_arrivals_after_91.py) · [Lab’s handoff and original forecast](../../../../../research/representation-lab/speed-91-handoff/README.md). From the repository root, run:

~~~sh
python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_arrivals_after_91.py
~~~
