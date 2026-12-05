# When can a blocker return?

## A necessary inequality at any two adjacent slow safe intervals

Fix an observer and a local group of distinct positive relative speeds. Normalize the slowest local speed to one lap per unit time. At clearance $1/(2q)$ choose time units so the slow period is $q$. Its consecutive closed safe intervals are $[0,q-1]$ and $[q,2q-1]$. A faster opponent of relative period $P$ has open blocking bands of width $P<1$ and period $qP$. A handoff chain advances from the left endpoint to the right end of a band containing the current instant, ending strictly past the right endpoint. The latest-exit search selects the furthest such right end. The necessary inequalities apply even when the selection is more permissive.

Suppose $v$ supplies an exit at position $i$ on the first lap and at position $j$ on the second. Write $A$ for the sum of the first chain's widths **after** position $i$, and $B$ for the sum of the second chain's widths **before** position $j$. Let $X,Y$ be those exits. The first chain must get beyond $q-1$, so $X>q-1-A$. The second chain starts at $q$, so $Y<q+B+P_v$. All first-chain exits are below $q$ since the final selected band starts before or at the right end and has width less than one. All second-chain exits exceed $q$. Therefore $Y-X$ is at least one period $qP_v$. Together these give

$$ (q-1)P_v < 1+A+B. $$

When $v$ closes the first lap, $A=0$ and $1+B\le j$. Thus **$j>(q-1)P_v$**. Strictness matters. Touching open bands leave their common endpoint clear.

## Why one inequality rules out all 16 pairs

Consider an integer $q\ge4$ and a first chain of exactly $q$ handoffs, beginning and ending with $H$. Each of the other $q-2$ faster opponents appears once. Their widths are below one, and the sum of all widths must exceed $q-1$. This gives $P_H>1/2$. Both $H$ exits lie strictly between 0 and $q$, so there is exactly one $H$ period between them. The first exit is below $P_H$ and the last exceeds $q-1$. Consequently

$$P_H>\frac{q-1}{q+1},\qquad j>\frac{(q-1)^2}{q+1}=q-3+\frac4{q+1}.$$

The earliest possible return is therefore **at least position $q-2$**. This statement concerns the specified shape of the first order. The more general width inequality above has no such shape requirement.

At $q=6$ the [earlier exact classification](../PROOF.md) supplies four possible starting orders for two covered intervals: $ebfdce,ecfdbe,fbedcf,fcedbf$. For any one of those first orders, the returning endpoint runner would have position one in two of the proposed next orders and position three in the other two. Its earliest legal return is fourth. This explains all 16 exclusions on paper. The earlier enumeration is still used to identify the four possible starting orders. In the actual two-lap race the return is fourth, exactly as allowed.

## The seven-local-speed panel has a unique successor

Use lowercase letters for the **blocking widths** of the matching uppercase runners, with $1>b>c>d>e>h>g>0$. Fix $HBGDECH$ as the first chain. On the next interval require $G$ at both ends and each of $B,C,D,E,H$ once. The following argument was derived after scoring. The [earlier freeze](FREEZE.md) named the surviving order before any of these 120 outcomes were checked.

1. Both endpoint runners cover both ends on their respective laps, so $h,g>3/4$. Between the two $H$ bands of the first interval the other five blocks must cover a length of at least $6h$. Thus $6h<b+c+d+e+g<4+h$, giving $h<4/5$. Total first-lap coverage gives $b+c+d+e>6-2h-g>18/5$. Therefore $b>9/10$ and $c>13/15$.
2. $H$ cannot be earlier than fifth. It cannot be sixth either. Its first ever selected exit in the first chain is below $h$. After the first chain's last exit (above 6) it cannot make two further returns by time 14, since $14h>10.5$. Its only next-lap exit that could be selected therefore occurs before $15h<12$ in the shared coordinates. A sixth-position exit must exceed $13-g>12$, or the final $G$ block could not cover the end. Hence **$H$ is fifth**.
3. On the first lap $C$ is penultimate, leaving just width $h$ in the suffix. If it appeared at position $j\le4$ on the second lap, the return inequality would give $6c<1+h+B<j+1\le5$, contradicting $c>13/15$. Thus **$C$ is sixth**.
4. $B$ now has to be second, third or fourth. Its next exit lies below 11, so there is exactly one period between its selected exits, since $14b>11$. In coordinates relative to the second lap, it exits before $h+b+7(b-1)<2$. At position three or later it would leave at most four bands, each narrower than one, to reach beyond 6. Therefore **$B$ is second**.
5. Suppose $E$ followed $B$ on the next lap. On the first lap $E$'s exit $X_E$ must exceed $6-c-h$, since only $C,H$ remain. The second-lap $E$ band starts no earlier than $X_E+6e$. To take the handoff it must start before $B$ exits, which happens before $h+8b$. Hence $6e<8b+c+2h-6<3+2h<3+2e$. This would give $e<3/4$, contradicting $e>h>3/4$. Therefore **$D$ is third and $E$ fourth**.

Only $GBDEHCG$ remains. The [common-start integer example](integer_races.py) realizes these handoffs with the actual latest-exit rule. For example $GBDCHEG$ also puts $H$ fifth, but it puts $C$ fourth. The return slot alone could not tell these two proposed schedules apart.

## Scope and reproduction of the computational comparison

The [shared-clock checker](clocks.py) tests specified chains without using any return-rank exclusions. First selected exits of each clock are in $(0,q)$. For the frozen word shape at $q\ge6$, its repeated clock has width $h<(q-2)/(q-1)$ from the intervening blocks. Every singleton has width greater than $2-2h>2/(q-1)$ from the total first-chain width. The repeated clock also exceeds $2/(q-1)$ for the tested values of $q$. These bounds make the relevant periodic indices finite. First it allows any chain of strictly overlapping bands, then for every satisfiable chain it enforces the latest exit and the smaller-speed tie rule. Ruling out the relaxed chain rules out the greedy one. An alternative hand proof above and explicit common-start witnesses check the decisive seven-speed result independently of the rational arithmetic solver.
