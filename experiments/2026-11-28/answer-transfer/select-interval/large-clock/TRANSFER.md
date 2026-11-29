# Which other speeds preserve the first jump?

Fix a designated observer and a total of $N\ge3$ runners starting together on the unit circle. Let the $N-1$ positive integer relative speeds be distinct. Assume their minimum is $m\ge2$ and that the speed $c=Nm-1$ is present. For this pair the earliest possible safe time is
$$
T=\frac{N+1}{Nc}.
$$
The following criterion identifies exactly which choices of the remaining speeds attain it. The target clearance is $1/N$, including equality. This is an AI-assisted proof candidate.

## A modular test for the whole lineup

For every remaining speed $v$, take the least nonnegative residue
$$
r_v=(N+1)v\bmod Nc.
$$
Then $T$ is the globally first safe time **if and only if**
$$
c\le r_v\le Nc-c\qquad\text{for every remaining }v.
$$
When this holds, the [blocking-runner rule](METHOD.md) succeeds on its first jump and selects speed $c$'s meeting at $1/c$.

**Why earlier times fail.** Set $g=1/(Nm)$. For $0\le t<g$ the slowest speed $m$ has traveled less than $1/N$. At $g$, speed $c$ has traveled $1-1/(Nm)$ laps and is strictly within $1/N$ of its first meeting. It remains too close throughout $[g,T)$, reaching $1+1/N$ laps at $T$. Meanwhile $1/N\le mT\le 1-1/N$. The upper inequality is equivalent to $(N^2-2N-1)m\ge N-1$, which holds for $N\ge3$, $m\ge2$. Thus both specified speeds pass at $T$, and every other speed passes exactly when its residue satisfies the displayed test.

**Why the selected meeting is $1/c$.** Each runner blocking $g$ rules out the entire interval from $g$ up to its own forward exit. If $T$ passes, no such exit can lie after $T$. Speed $c$ exits exactly at $T$. A speed $m\le v<c$ has $1/N\le vg<1$, so if it blocks $g$ it must be near lap one. Its exit would then be $(N+1)/(Nv)>T$, contradicting feasibility at $T$. Therefore no smaller speed ties $c$ for the latest exit. If a larger speed ties, the rule chooses $c$ by its specified smaller-speed tie break.

## Exact classes and arbitrarily fast choices

Put $d=\gcd(N+1,c)=\gcd(N+1,m+1)$ and $P=Nc/d$. The reduced numerator $(N+1)/d$ is invertible modulo $P$. It maps the admissible speed classes bijectively onto the integer ticks from $c/d$ through $P-c/d$, inclusive. Hence **exactly $(N-2)c/d+1$ residue classes modulo $P$** pass. For an intermediate speed $m\le v<c$, the test simplifies to $(N+1)v\le(N-1)c$, since its phase at $T$ lies strictly between zero and $1+1/N$ and has already reached $1/N$.

Keeping $m$ and $c$ fixed, one can replace any remaining speed by a larger member of the same class. One can also fill the $N-3$ available positions with distinct speeds $m+jP$, using positive integers $j$ large enough that each speed exceeds $c$. These speeds all have the same position as $m$ at $T$, and can be arbitrarily large. The preserved result is the first safe time and its selected blocking runner. The surrounding meetings and the largest gap in that interval can change.

For the [two-band example](FAMILY.md), $m=2$ and $c=2N-1$. The nine-runner lineup selects meeting $1/17$ and first passes at $10/153$. With 1,000 runners and $c=1999$, the meeting is $1/1999$ and the time is $1001/1999000$. Here $P=1999000$ and 1,995,003 of its speed classes pass. For example, keeping speeds 2 and 1999 and replacing the other 997 by distinct speeds of the form $2+1999000j$ preserves this first witness for a 1,000-runner lineup beyond the two-band family.
