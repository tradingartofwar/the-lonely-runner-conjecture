# How many openings one added hand can erase on a prime-square clock

Let $p$ be an odd prime. Use $p$ moving hands, a ruler of $1/p$ of a turn, and the times $j/p^2$. Fix red and express all speeds relative to red. A primitive tick has $p\nmid j$. Opposite ticks give the same clearance. At a primitive tick every relative speed divisible by $p$ but not by $p^2$ is clear. A speed divisible by $p^2$ collides with red on the whole grid. For all-observer statements below, the speeds have distinct residues modulo $p^2$.

## A pair of missing speeds determines the time

Fix a nonzero residue $r\bmod p$. A relative speed congruent to $-r$ may be negated without changing its clearance. The $p$ possible residues modulo $p^2$ in the resulting class are $v_x=r+px$, with $x\in\mathbb F_p$. At each primitive tick, exactly two of the $p$ lifts block red. In fact **the primitive ticks up to reflection correspond bijectively to the unordered pairs of lifts**.

To recover the tick for distinct $x,y$, set $a=(y-x)^{-1}\bmod p$ and choose $c\in\{1,\dots,p-1\}$ congruent to $ra$. Take $j\equiv(c-p)v_x^{-1}\bmod p^2$. Then $j\equiv a\bmod p$, $v_xj\equiv c-p\bmod p^2$, and $v_yj\equiv c\bmod p^2$. Both signed residues have absolute value strictly below $p$. All the lifts multiplied by $j$ give distinct residues congruent to $c\bmod p$, so these two are the only blockers. Reversing $x,y$ gives the reflected tick. There are $\binom p2=(p^2-p)/2$ unordered pairs and that many primitive tick pairs.

Thus $h$ unoccupied lifts leave exactly $\binom h2$ candidate moments up to reflection. Write a vertex for each missing lift and an edge for each candidate time. An additional hand erases precisely the edges on which it blocks. This turns the question about a list of times into a question about pairs of missing speeds.

## An additional hand always leaves one of three moments

For any unit speed $w\bmod p^2$, **the graph of edges it erases has no triangle**. This holds for every choice of the reference residue $r$ and every odd prime $p$.

Multiply all relative speeds by $w^{-1}$ modulo $p^2$ and relabel grid ticks by multiplication by $w$. The additional hand now has speed 1, and the reference lifts still form a full residue class. Its blocked primitive ticks, up to reflection, are exactly $k=1,\ldots,p-1$.

At tick $k$, the two blocking reference lifts have signed residues $y^-,y^+$ with $-p<y^-<0<y^+<p$ and $y^+-y^-=p$. Orient that edge from the negative end to the positive end. Associate the real number $y/k$ to each end. Traversing the edge in its orientation increases this number by $p/k$.

At a shared vertex of two edges labelled $k,l$, the two signed residues satisfy $y_k l-y_l k\equiv0\bmod p^2$, because both come from the same speed. If the signs agree, the absolute determinant is less than $p^2$, so the two numbers $y_k/k$ and $y_l/l$ agree. If the signs differ, the absolute determinant is positive and less than $2p^2$, hence is exactly $p^2$. The positive number exceeds the negative one by $p^2/(kl)$.

A triangle would have one of two orientations.

* A directed cycle on edges labelled $a,b,c$ would have total upward change $p/a+p/b+p/c$ on the edges and downward change $p^2/(ab)+p^2/(bc)+p^2/(ca)$ at its vertices. Equality gives $ab+bc+ca=p(a+b+c)$, impossible since $a,b,c<p$.
* In the other orientation write the edges $X\to Y$, $Y\to Z$, $X\to Z$ with labels $a,b,c$ respectively. The numbers agree on the two incidences of $X$ and on the two incidences of $Z$. At $Y$ they drop by $p^2/(ab)$. Equating the changes on the two routes gives $ab=c(a+b-p)$. The right-hand factor $a+b-p$ must be positive. But $ab-p(a+b-p)=(p-a)(p-b)>0$, forcing $c>p$.

Any three missing lifts give three candidate moments, and a single additional hand can erase at most two. This bound is sharp at every odd prime. Its graph has $p-1$ edges on $p$ vertices, so some vertex has degree at least two. That vertex and two of its neighbors give a triple on which the hand erases exactly two moments. For $h$ missing lifts its general upper bound is $\min\{p-1,\lfloor h^2/4\rfloor\}$. It blocks only $p-1$ primitive tick pairs in total. For the second bound, the degrees of the endpoints of any edge of a triangle-free graph on $h$ vertices sum to at most $h$. Summing over all $e$ edges gives $\sum d_i^2\le he$. Cauchy's inequality gives $(2e)^2\le h\sum d_i^2$, yielding the stated bound. A nonzero multiple of $p$ modulo $p^2$ erases none of these primitive candidates.

At $p=17$ the exact maxima for an outside signed residue class are listed below. The finite calculation checks all missing subsets and all possible outsiders up to multiplication by a unit and reflection. The value 2 for three holes is attained.

| Missing lifts $h$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum erased | 1 | 2 | 4 | 5 | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 13 | 14 | 15 | 15 | 16 |

## All choices of red and two additional hands

**One additional hand.** Choose $p$ integer speeds distinct modulo $p^2$. Suppose $p-1$ of the speeds occupy at most two residue classes modulo $p$. The remaining speed can occupy any unoccupied residue modulo $p^2$. Every choice of red has a qualifying grid time.

If red is alone in its residue class modulo $p$, it clears at $1/p$. Otherwise at least one opponent in red's own residue class has a nonzero multiple of $p$ as its relative speed modulo $p^2$ and is safe at any primitive tick. If the lineup occupies at most two classes, there are at most $p-2$ opponents in the other class, leaving two missing lifts and an explicit pair time. If there are three classes, the additional hand is alone in the third. For red in a main class with a classmate, the other main class has at most $p-3$ opponents, leaving at least three missing lifts. One outsider cannot erase their triangle. The same argument covers a main class with no opponents outside its class by taking any reference residue. If $p=3$, the three-class case has only singletons.

**Two additional hands with six missing lifts.** If at least six lifts remain unoccupied, two outside unit speeds cannot cover all the pairs among them. If they could, color each edge by one of its blocking hands. At each vertex, at least three of its five incident edges have the same color. A same-colored edge between their other endpoints creates a triangle of that color. Otherwise the three endpoints have a triangle of the other color. Both conflict with the theorem. In particular if two main residue classes each contain at least four of the $p$ runners and the two other runners have mutually distinct singleton residue classes outside them, every red hand qualifies on the grid. In a main class of size $m$ there are at least $m+2\ge6$ missing lifts in the other main class. The two singleton observers qualify at $1/p$.

**A four-hole failure at 17.** Take red at 0, one opponent at 17, all thirteen speeds $1+17k$ with $0\le k\le16$ and $k\notin\{7,11,13,15\}$, and two outside speeds 7 and 11. The two outsiders erase all six missing-pair moments and speed 17 covers all nonprimitive ticks. Thus all 289 ticks are blocked. The same red hand has clearance $1/8$ at $t=1/8$. For $p=5,7,11,13,17,19,23,29,31$ an exact separate check finds that five missing lifts suffice against two outsiders. This improves the threshold to five at those primes. The all-primes proof above gives six. The coloring step is the classical two-color triangle theorem. [Background on Ramsey numbers](https://math.mit.edu/~apost/courses/18.204_2018/ramsey-numbers.pdf)

## A million hands and nine empty slots in each class

The pair-to-time formula counts openings for a ruler of length $1/p$ even when the physical number of hands differs from $p$. Choose the prime $p=500{,}009$. Choose two distinct remainder classes modulo $p$. Each has $p$ slots modulo $p^2$. In each class choose *any* 500,000 distinct slots, then add to each speed any integer multiple of $p^2$. This gives exactly one million hands and leaves nine empty slots in each class.

For any chosen red hand, its classmates have relative magnitudes that are nonzero multiples of $p$ modulo $p^2$. All of them clear at every primitive tick. The 500,000 hands in the opposite class all have the same nonzero remainder after subtracting red. Their nine missing relative slots give exactly $\binom 92=36$ reflected pairs of primitive times at which every opponent clears by at least $1/500{,}009$ of a turn. The formula above produces a time from any two of the nine vacancies. The guaranteed clearance in million-hand ant rulers is $1{,}000{,}000/500{,}009$, approximately 1.999964. Each observer can use its own time. Counting the reflections separately, these are exactly 72 distinct primitive ticks. More generally, if there are $h$ empty slots in the opposite class and $k$ are filled by added hands, the count for this observer goes from $h(h-1)$ to $(h-k)(h-k-1)$. The difference is $k(2h-k-1)$. Here filling one opposite slot erases exactly 16 of the 72 moments and leaves 56, still at the stronger clearance $1/500{,}009$. Filling two opposite slots leaves $7\cdot6=42$. Each new hand alone erases 16, but together they erase 30 because both block the two reflected moments indexed by those very slots. Adding a hand in a previously empty slot of red's own class erases none of those primitive moments.

This construction requires both the restriction to two remainder classes and distinct slots within those classes. The prime-size result with one further free residue class is a separate theorem with $p$ total hands. A second prime-size consequence allows $p-2$ old hands in a single remainder class and two extra hands in any unoccupied slots modulo $p^2$, because $p-1$ of those $p$ hands necessarily occupy at most two classes.

[Exact graph replay and 17-hand counterexample](lift_edges.py) · [Million-hand parameters, formula checks and all-observer checks](prime_square_examples.py)

Prime-power filtering has precedent in Lonely Runner proofs, including the seven-runner work of Barajas and Serra. The graph argument above is included in full for independent review. [Prime filtering in the seven-runner case](https://doi.org/10.37236/772)
