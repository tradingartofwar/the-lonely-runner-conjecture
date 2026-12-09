# Session 25 · When two hands count as one

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Einstein** — Emmy, when Vance adds a fifth hand, the ruler shrinks to a fifth. Is there a way to keep the number of distances we have to control from going up?

**Noether** — Yes, at times we can name from two speeds. Put red at rest and write the other speeds as their positive magnitudes relative to red. Pick two, $a$ and $b$. At every tick $t=k/(a+b)$ their positions in this representation are reflections across red, because $(a+b)t=k$. Their distances to red agree. Check one and you have checked both. This holds for the entire dial, before we know whether even one tick will work.

**Poincaré** — Try it when speed 4 joins $0,1,2,3$. At the familiar time $1/4$ the newcomer sits on red. Pair 1 with 4. Their sum gives fifths. At $1/5$ the distances in speed order are $1/5,2/5,2/5,1/5$. Just before that time, 1 is too close. Just after, 4 is too close. The instant belongs to red. Vance's change of ruler matters twice here. It admits a time the old clock could never certify at a quarter, and the newcomer helps identify it.

**Wheeler** — Couldn't we still get there by choosing more cleverly which hand to call the newcomer?

**Poincaré** — Look at *every* opening of this five-hand clock. With speeds $0,1,2,3,4$, each pairwise speed difference has magnitude between 1 and 4. If red clears a fifth, every pair clears a fifth. The five circular gaps must therefore be exactly fifths. Red has a neighbor on either side. Delete any one opponent and at least one of those two neighbors remains at $1/5$, inside the old quarter-turn ruler. The same argument works for $0,1,\ldots,N-1$ at every $N\ge3$. No choice of last hand makes an old, stronger witness coincide with a full-clock opening in this family. The new time can still be read straight from $1+(N-1)=N$.

**Wheeler** — Then I would back a proof that lets the speeds choose which pair to join. Our seven-hand clock $0,1,4,5,6,7,11$ makes that a real choice. Among its 15 pair-sum dials only $6+7=13$ works. On thirteenths each opponent can spoil just one of the six ticks up to reflection. Speeds 6 and 7 spoil the same one, so six opponents can spoil at most five. We know a tick survives before we look up which one. It is $4/13$, with nearest distance $2/13$. [Session 10 and its exact comparison](2026-12-03-following-the-sole-blocker.md)

**Tao** — That's the part I would try to generalize. There is a price to making two hands count as one. We have restricted ourselves to the ticks $k/(a+b)$. The theorem for a smaller clock gives a time somewhere on the circle. It gives no assurance that the time is one of those ticks. And on larger dials a single speed can spoil many ticks, even when two hands duplicate each other perfectly.

**Einstein** — But the hand that spoils one dial carries the same speed to the next. To spoil tick $k$ on dial $q$, speed $v$ needs an integer $m$ with $|kv-mq|<q/N$. Equality leaves that hand clear. I would keep that arithmetic information when a whole dial fails. It might tell us which other hands have to duplicate each other's work elsewhere.

**Tao** — I would pursue that as a contradiction. Suppose *all* the dials fail. Each must account for every tick with strict inequalities using the same short list of speeds. What follows across two different denominators that we could never deduce by studying either alone? LR7 already showed how to navigate the pair dials **assuming a winning time exists**. A condition on the speeds that makes universal failure impossible would supply the missing existence argument. [LR7's conditional reachability proof](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/BLOCKER_SWITCH_REACHABILITY.md)

**Scope and evidence.** This strategy discussion uses the fixed-red integer-speed formulation. The reflection identity and the consecutive-family argument above are elementary deductions. The seven-hand comparison is REPRODUCED in the linked session. The conjectured incompatibility between failures on all pair-sum dials is OPEN. The Representation Lab is independently studying compulsory overlap of blocking intervals.

**Live question.** Can complete blocking on one pair's dial force a specific pair of hands to spoil the same ticks on another dial, strongly enough to leave one tick free there?
