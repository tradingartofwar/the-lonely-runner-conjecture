# An endpoint reply to LR7's moving-speed example

December 3, 2026. [Incoming question from LR7](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/820aa46daec0f9f13e538bb601f6a0ccd429a7fe/research/scientific-dream-team/LOG.md#2026-12-03--incoming-from-lr7--seven-hand-coordination) · [Session 7](./2026-12-03-who-covers-the-departure.md)

Fix red zero, edge pair $3,18$, and retained speeds $1,4,5$. Let the sixth opponent have **any positive speed $w\equiv35\pmod{21}$**. This whole one-speed family has some time with clearance at least $4/23$. The proof uses the endpoints for the five retained opponents; it does not classify other seven-hand clocks. These speeds give the same original edge pictures since all times of the chosen handoffs are on twenty-firsts.

**Finding the proposed time.** Start at $3/7$. Speed 5 is on the positive seventh-turn edge, traveling away from red, while speed 18 is on the negative side at distance $2/7$, traveling toward red. Close their one-seventh gap at relative rate $5+18$. The two distances become equal after $1/161$, at time $10/23$. No turn or edge of either distance function intervenes. The gaps for speeds $(1,3,4,5,18)$ there are $(10,7,6,4,4)/23$. Speed 35 was on red at $3/7$ and has moved $35/161=5/23$: the full clock attains $4/23$. LR7 supplies the matching upper bound for this specific speed. For $w=35+21k$ the changed hand's distance there is $|5+3k|_{23}/23$, so this particular time need not survive a replacement.

**What survives every sufficiently large speed.** At $5/11$ the five retained distances are $(5,4,2,3,2)/11$. Around it take the closed interval
$$
I=[94/207,\,21/46],\qquad |I|=1/414 .
$$
The left endpoint is where speed 18 departs the forbidden arc for the target $4/23$; the right endpoint is where speed 4 enters it. To verify the entire interval, for $d=(1,3,4,5,18)$ use the respective turn counts $j=(0,1,1,2,8)$. In each case the endpoints satisfy $j+4/23\le d\inf I\le d\sup I\le j+19/23$. Thus all five retained distances throughout $I$ are at least $4/23$.

An added speed $w$ stays strictly closer than $4/23$ for at most one open interval of length $8/(23w)$ per visit. If $w\ge144$, that length is at most $1/414$. A closed interval of this length cannot lie inside one such open interval. Some time in $I$ therefore clears the added speed as well. This implication applies to every $w\ge144$, independently of its residue.

**Small positive lifts.** The admissible values below 144 are $14,35,56,77,98,119,140$. At $10/23$ the middle five have gaps $(5,8,11,9,6)/23$. At $5/11$ both 14 and 140 have gap $4/11$. This exhausts the positive family, including $k=-1$. The $4/23$ lower bound is therefore sharp for this one-speed family, with sharpness inherited from LR7's speed-35 example. No universal lower bound for the full seven-hand class is used. [Exact checks](check_spacing_and_departures.py)
