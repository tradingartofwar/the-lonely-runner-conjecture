# How many relationships can a difficult clock require?

For $N$ distinct constant real speeds starting together on a circle of circumference one, fix any red speed $w$, put $k=N-1$, and let $d_i=v_i-w$ be the signed speeds of the other hands relative to red. Write $\|x\|$ for distance to the nearest integer. A **strict opening** means $\min_i\|td_i\|>1/N$ at an actual positive time $t$. The conjecture requires the weak inequality.

**Result.** Let $N\ge4$, $L=N^6$, and $j=\lfloor(N-1)/2\rfloor$. If the red hand has no strict opening, there are at least $j$ linearly independent integer vectors $m$ satisfying
$$
 \sum_{i=1}^k m_i d_i=0, \qquad |m_i|\le L .
$$
Independence is over the rationals. The bound on coefficient size matters even for integer speeds, where unbounded integer relations are common. The argument works for real speeds and for repeated absolute magnitudes with different signs.

As a consequence, one can start with a suitable old core and add as many as $j-1$ completely unrestricted distinct real speeds. Every hand then gets strictly more than one ruler. At one million hands this allows 499,998 arbitrary newcomers to a 500,002-hand core. The core criterion and an explicit way to satisfy it appear below. This is a conditional family theorem. Deciding the clocks that already have many short relations remains the obstacle to a universal proof.

## 1. Turn the relations into a clock with adjustable phases

Take the real span of all integer relations of the displayed size. Suppose its dimension is $r<j$, and let $U$ be its orthogonal complement in $\mathbb R^k$. The true speed vector belongs to $U$. Consequently no coordinate is identically zero on $U$. The subspace is rational and has dimension $b=k-r$.

Choose a rational basis matrix with $k$ rows and $b$ columns for $U$. Pick a nonsingular $b$-row minor and right-multiply by its inverse. After clearing all denominators the pivot rows form $D I_b$ for a positive integer $D$. Denote the resulting integer matrix by $A$. By choosing $b$ parameters $\theta_1,\ldots,\theta_b$ modulo one, we can construct a point $y=A\theta\pmod1$. Every relation used to define $U$ satisfies $m\cdot y=0\pmod1$.

Group each row by the last index where its entry is nonzero. Each group has its own pivot row and at most $r$ other rows. Set the parameters in increasing order. In group $i$, the previously chosen parameters fix an offset for each row. The remaining expression is that offset plus a nonzero integer multiple of $\theta_i$. As $\theta_i$ varies uniformly on the circle, the fraction of values falling within $\rho$ of zero is $2\rho$ for each row. For $\rho<1/[2(r+1)]$, the sum of all excluded fractions in the group is strictly below one. Some choice clears every row in this group and preserves all earlier groups. By compactness of the parameter torus as $\rho$ increases to its endpoint, there is a single $y$ with
$$
 \min_i\|y_i\|\ge\frac1{2(r+1)}\ge\frac1k .
$$
The last inequality follows from $r<\lfloor k/2\rfloor$. This ideal clock has at least $\delta=1/(kN)$ of a turn to spare beyond the target $1/N$.

## 2. Why the actual clock must get close enough

For this $y$ consider the nonnegative trigonometric polynomial
$$
 F(x)=\prod_{i=1}^k \cos^{2L}\bigl(\pi(x_i-y_i)\bigr).
$$
Each unshifted factor has only frequencies $-L,\ldots,L$ and nonnegative Fourier coefficients, by the binomial theorem. They sum to one. The largest coefficient is the central one, so it is at least $1/(2L+1)$.

Average $F(td)$ over $0\le t\le T$ and let $T$ tend to infinity. In this finite sum of exponentials, precisely the frequencies satisfying $m\cdot d=0$ survive. Every such frequency lies in the defining short-relation space. Thus its translation factor $\exp(-2\pi i m\cdot y)$ is one. No cancellation is possible, and the average is at least $(2L+1)^{-k}$, the lower bound from the constant term alone. This averaging step requires neither periodicity nor rational independence.

There is also a parity consequence. If every short relation has even coefficient sum, the point with all coordinates $1/2$ aligns every surviving frequency, regardless of rank. Applying the same comparison below shows that a clock with no strict opening must have at least one short relation with odd coefficient sum. Much stronger restrictions on odd relations are given by [Yi, Gill and Bu](https://arxiv.org/abs/2610.40694).

If the actual clock never has a strict opening, then at every time some coordinate has distance at most $1/N$ from zero and is at least $\delta$ away from its target $y_i$ on the circle. The product is therefore at most $\cos^{2L}(\pi\delta)\le\exp(-4L\delta^2)$. Here $\sin(\pi u)\ge2u$ for $0\le u\le1/2$ and $1-x\le e^{-x}$. For $N\ge4$, $4L\delta^2=4N^4/k^2>4N^2>k\log(2N^6+1)$. For instance $\log(2N^6+1)\le\log3+6\log N<4N$ on this range. This upper bound is strictly below the average just proved. Hence an actual positive time gives strict clearance, contradicting the assumption. This proves the result for all $N$ at once.

## 3. Adjoining completely unrestricted speeds

Let $h<j$ hands be newcomers, and set $B=(h+1)!(kL)^{h+1}$. An affine relation on the old physical speeds is an integer vector $c$ with both $\sum c_i=0$ and $\sum c_i v_i=0$. These equations are unaffected by a common translation of all speeds.

**All-red certificate.** If the old core has fewer than $j-h$ independent affine relations with all $|c_i|\le B$, then every red in the enlarged clock has a strict opening. The $h$ added real speeds can be chosen independently, subject only to distinctness. The statement includes choosing a newcomer as red.

To prove it, a failing red supplies $j$ independent short relations by the preceding theorem. Lift each relation to coefficients on the whole clock by taking the other coefficients unchanged and at red inserting the negative of their sum. This operation is injective, and each lifted coefficient has size at most $kL$. The lifted vectors are affine relations. Restrict the rows to the $h$ newcomer columns and let the rank be $t\le h$. Choose $t$ pivot rows and $t$ columns with nonzero determinant. For each of the other $j-t$ rows, eliminate its entries in those columns using the pivot rows and Cramer's rule, multiplied through by the pivot determinant. The same combination kills every newcomer column since the chosen columns span the restricted column space. The result uses at most $t+1$ rows with multipliers of size at most $t!(kL)^t$. It is nonzero and all $j-t$ resulting vectors are independent: in the original independent row basis each has the same nonzero pivot determinant in its own nonpivot position and zero in the other nonpivot positions. For $t=0$ take the original rows. Hence the core would have $j-t\ge j-h$ independent affine relations with coefficients at most $(t+1)!(kL)^{t+1}\le B$, a contradiction.

An explicit integer core of any prescribed size is $0,1,Q,Q^2,\ldots$ truncated to that size, with integer $Q>B+1$. A nonzero coefficient on the largest power has size at least one. All lower positive powers with coefficients of size at most $B$ contribute strictly less in total magnitude than this top power, by the geometric sum. Once all coefficients on powers vanish, the zero-sum requirement kills the coefficient at speed zero as well. This is one way to satisfy the condition. The theorem allows any core meeting the rank bound, including some cores with preexisting relations. The million-hand claim follows symbolically. The current checker uses smaller exact examples.

## 4. Using the solved sizes in the same proof

There is a second way to choose $y$. Under the theorem of Yi, Gill and Bu on coalescing coordinates, the torus $U\pmod1$ contains a circle with no vanished coordinate and at most $r+1$ distinct absolute speeds. Their [Lemma 11.2](https://arxiv.org/html/2610.40694v2#S11.L2) gives precisely this statement. If the conjecture is known for up through $s$ moving speeds **besides red**, with $s<k$, then $r<s$ supplies an ideal point of clearance at least $1/(s+1)\ge1/k$. Section 2 gives the same contradiction. Thus one can replace $j$ above by $\max(\lfloor k/2\rfloor,s)$ whenever that smaller theorem is available.

In particular, a least failing runner count, if one exists, would have $k-1$ independent relations of bounded size. This reduces the integer problem at that count to finitely many primitive directions (via the maximal minors of a relation matrix). The number of counts is unbounded. Finite reductions and structural restrictions from short relations already have a mathematical literature. See [Malikiosis, Santos and Schymura](https://arxiv.org/abs/2411.06903), [Beck and Everett](https://arxiv.org/abs/2609.06259) and [Yi, Gill and Bu, Section 11](https://arxiv.org/html/2610.40694v2#S11). The elementary argument here uses loose constants for a self-contained proof and makes no priority claim.

## 5. The remaining gap and a test for any further proof

The harmonic clock $0,1,\ldots,N-1$ has many short affine relations. With red zero, every difference between two hands' positions is itself a red-relative distance. At a qualifying time all $N$ positions must therefore be equally spaced. Its best clearance is exactly $1/N$. This explains why ruling out all clocks with small or equal clearance by a strict inequality cannot finish the conjecture. The high-rank cases must distinguish exact openings from genuine complete coverage.

Approximating by easier speeds does not automatically pass a witness to a limit. For odd $q$ replace each even positive harmonic speed $i$ by $i+1/q$, keeping the odd speeds. At $q/2$ all opponents are antipodal to zero. The limiting harmonic clock can reach only $1/N$, so witnesses with any fixed clearance strictly between $1/N$ and $1/2$ escape every bounded time interval. At the exact boundary the harmonic clock still has witnesses, requiring a separate argument.

* [Short-grid repair](SHORT_GRID_REPAIR.md) gives an explicit correction in real time when one hand closes a modular opening. It also constructs examples defeating arbitrarily many successive pair choices.
* [Half-turn repair](HALF_TURN_REPAIR.md) proves an exact second-grid test for the exceptional prime residues from the preceding [pair-sum work](PAIR_SUM_OPENINGS.md).
* Run `python3 check_general_proof.py` for exact examples of elimination, the core with arbitrary newcomers, and the equality obstruction. The two linked notes include their own checkers.

A remaining research target is a structural theorem inside these high-rank relation families that forces even a single boundary time to survive. The rank obstruction explains which families require that argument. It does not supply the boundary time for them.
