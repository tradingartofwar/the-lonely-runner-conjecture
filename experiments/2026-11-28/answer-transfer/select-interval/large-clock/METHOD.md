# Predicting the first witness from a blocking runner

Let $N\ge3$ be the total runner count and $V$ the positive integer speeds relative to a stationary observer. All runners start together. A time passes when $\|vt\|\ge\delta=1/N$ for every $v\in V$, where $\|x\|$ is distance to the nearest integer. Write $m=\min V$ and $M=\max V$. The [protocol](PROTOCOL.md) tests a fixed budget of three jumps and two auxiliary forecasts.

## The skip rule

Start at $g=\delta/m$. Every earlier nonnegative time fails because $mt<\delta$. At the current time $t$, test all speeds. If one fails, let $k_v$ be the nearest integer to $vt$ for each failing speed $v$. It is unique since $\|vt\|<\delta<1/2$. That runner blocks precisely the open interval around this meeting

$$
\left(\frac{k_v-\delta}{v},\frac{k_v+\delta}{v}\right).
$$

Jump to

$$
J(t)=\max_{v:\,\|vt\|<\delta}\frac{k_v+\delta}{v}.
$$

The runner attaining the maximum blocks **every time in $[t,J(t))$**. The meeting responsible for the jump is $k_v/v$ and can lie before or after $t$. A tie gives the same next time, and the protocol records the smaller speed. At $J(t)$ the selected runner attains exactly $\delta$. Test the endpoint itself, since the full passing window may be a singleton.

By induction every time skipped since zero has failed. **Any time the rule returns is therefore the globally first nonnegative witness.** A stop after three unsuccessful jumps leaves later times undecided. With no jump budget, each step increases time strictly. Within $[0,1)$ there are at most $\sum_{v\in V}v$ possible right endpoints $(k+\delta)/v$. Thus the process reaches a witness or takes a step to $J(t)\ge1$ after finitely many jumps. In the latter case the skipped intervals cover the rest of $[0,1)$ and periodicity certifies that the lineup has no witness.

The first jump can be computed directly from speeds. Write $v=k_vNm+e_v$ with centered remainder $e_v$. At $g=1/(Nm)$ the blockers are exactly those with $|e_v|<m$. Their required displacements are $(m-e_v)/(Nmv)$. A speed at either equality $|e_v|=m$ already passes.

## The next-meeting diagnostic

The first meeting strictly after $g$ is

$$
R=\min_{v\in V}\frac{\lfloor vg\rfloor+1}{v}.
$$

To test the cell containing $g$ (the right cell if $g$ is a meeting), put $h_v=\lfloor vg\rfloor$. Its passing window from $g$ onward has endpoints

$$
A=\max\left(g,\max_v\frac{h_v+\delta}{v}\right),
\qquad B=\min_v\frac{h_v+1-\delta}{v}.
$$

If $A\le B$, the first witness is $A$. If $A>B$, repeat the formula with $R$ in place of $g$ to test the next cell. These bounds follow from the two inclusive phase constraints during each runner’s current lap. After any successful forecast $t$, its containing open meeting interval is $(\max_v\lfloor vt\rfloor/v,\ \min_v(\lfloor vt\rfloor+1)/v)$.

A separate forecast uses $2/(m+M)$. The phases of the two extreme speeds sum to two there, so their distances to the observer agree. Testing every speed decides whether this particular time qualifies. The skip argument supplies the earliest-time guarantee only for forecasts preceded by a certified exclusion of all earlier times.

## Two hand checks

**Nine runners.** For $V=\{2,8,9,17,18,19,20,21\}$, $g=1/18$. The blocking speeds $17,18,19$ have next exits $10/153,10/162,10/171$. Speed 17 selects the meeting $1/17$ and the jump lands at $10/153$. In speed order the folded phase numerators over 153 are $20,73,63,17,27,37,47,57$. All are at least $17$, so $10/153$ is the first witness. Its meeting interval is $(1/17,2/21)$.

**Four runners.** For $V=\{2,9,11\}$, $g=1/8$. Speed 9 is still inside the forbidden interval around its previous meeting $1/9$. Its exit $5/36$ gives folded distances $10/36,9/36,17/36$, so it is the first witness. The next meeting after $g$ is $2/11>5/36$. Skipping directly to that meeting would miss the first witness.

**Claim status.** The skip argument is an AI-assisted proof candidate concerning the first witness of an individual integer lineup. The success rate under a fixed jump budget is an empirical question.
