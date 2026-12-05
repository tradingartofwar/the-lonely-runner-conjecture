# What the projected shape says about an opening

For a stationary observer in these eight-runner races, a lattice point records a set of whole-lap counts the seven opponents can attain together while they all have the required clearance. The clock can be recovered afterward. An interior point has a margin: the requirement can rise and the point stays inside. A boundary point counts as an opening at exact equality.

The known speed-4 race has four boundary points at $1/8$ and no interior ones. With speed 3, four boundary points lift to the same four instants and four more points lie in the interior. The edited runner’s lap label can change between races. The larger opportunity becomes visible even though both races first qualify at the same isolated $1/8$ instant. **Our frozen prediction on the fresh race was wrong.** Two selected locations missed its interior points. The error identifies exactly when this geometric search stopped too soon.

![An exact section through each projected shape as clearance rises, showing integer zero survives with speed 3.](slice.svg)

## How to read the picture

Six speeds stay fixed: $1,5,6,7,11,13$. Choose their whole-lap counts $(0,1,1,1,2,3)$. Fixing these counts leaves one real coordinate free in the six-dimensional projection, the possible lap label of the edited runner. Each vertical cut through a colored band shows the entire allowed range of that coordinate at the indicated clearance. The six fixed speeds can realize an opening with the added runner exactly when that interval includes a whole number. Fractions on this *vertical* axis are spatial coordinates of the projection. Only integer values encode a physical lap count. The horizontal axis raises the required clearance.

| Required clearance | Possible label, speed 4 | Possible label, speed 3 |
|---|---|---|
| $1/8$ | $[9/104,81/88]$ | $[-2/13,29/44]$ |
| $3/16$ | $[35/208,147/176]$ | $[-1/13,51/88]$ |
| $1/4$ | $[1/4,3/4]$ | $[0,1/2]$ |

The orange band stays strictly between integers. The green band contains zero: as the band shrinks, its edge reaches that fixed integer. At $1/4$ the common speeds force $t=1/4$. Speeds 1, 5 and 13 are a quarter lap ahead. Speeds 3, 7 and 11 are a quarter lap behind. Speed 6 is opposite the observer. The zero in the green band means that speed 3 is still on its first lap. Speed 4 would have finished a whole lap and met the observer.

A single slice explains this point. A full enumeration establishes that the speed-4 shape has no better opening elsewhere:

| Requirement $d$ | All surviving integer points, speed 4 | All surviving integer points, speed 3 |
|---|---:|---:|
| $d=1/8$ | 4 | 8 |
| $1/8<d\le3/19$ | 0 | 4 |
| $3/19<d\le1/4$ | 0 | 2 |
| $1/4<d\le1/2$ | 0 | 0 |

The boundary point for the first opening has label $(0,0,0,0,0,1,1)$ in both races. Speed 1 needs at least $1/8$ of elapsed time and speed 7 needs at most $1/8$ in that lap pattern. Equality fixes the lift. The four speed-4 points lift to $1/8,3/8,5/8,7/8$. In the speed-3 race, two other points last through $3/19$, and the final pair last through $1/4$, lifting to $1/4$ and $3/4$. With the lattice cell as the unit of volume, the unshrunk shapes have volumes **47 and 46**, respectively, from the sum-of-speeds formula. At any shared requirement below $1/2$, the speed-4 shape has greater volume even as its lattice points disappear sooner. [All labels and their depths](lattice-points.csv)

## Where the equivalence comes from

The 2013 amplituhedron preprint recovers planar $N=4$ super–Yang–Mills scattering amplitudes through geometry. Its role here was to suggest asking what a shape can expose about the quantity of interest. The actual Lonely Runner equivalence is established in Proposition 1.5 of Malikiosis, Santos and Schymura, attributed there to Henze and Malikiosis. Remark 1.6 treats other clearance levels. We use common starts and the stationary observer throughout. Our explicit coordinates assume positive integer speeds including speed 1. [Amplituhedron paper](https://arxiv.org/abs/1312.2007) · [Projection paper, §1.2 and Eq. (1.3)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/linearly-exponential-checking-is-enough-for-the-lonely-runner-conjecture-and-some-of-its-variants/A51A991DE89B8C9C2E2FF13FBD4501DA) · [Prior exact race comparison](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/4264152bef199596ce20ca5ba44a07e7a82a7f92/experiments/2026-11-28/peak-margin/README.md)

In one period, a qualifying common clock $t$ gives phases $x_i=v_it-k_i$ in the closed safe cube $[d,1-d]^7$, where $k_i$ is an integer lap count. Set $v_1=1$ and $k_1=0$. The map $P_v(x)_i=v_i x_1-x_i$ for $i=2,\ldots,7$ kills the direction of motion and sends the integer lattice onto $\mathbb Z^6$. It is a coordinate realization of the paper's quotient. The projected cube $G_d$ is a zonotope. A point $k$ belongs to $G_d$ exactly when all intervals $[(k_i+d)/v_i,(k_i+1-d)/v_i]$ have a common value. Such a value is a clock for that lap pattern. As $d$ rises, $G_d$ shrinks about its center $c_i=(v_i-1)/2$ by a factor $1-2d$ relative to $G_0$. Strict interior at $d<1/2$ is equivalent to survival at some higher clearance.

Eliminating the clock gives the maximum clearance supported by each label directly:

$$D(k)=\min_{i,j}\frac{v_i(k_j+1)-v_jk_i}{v_i+v_j}.$$

The inequality for $(i,j)$ says that the left endpoint of interval $i$ does not overtake the right endpoint of interval $j$. In the picture, for each clearance $d$ from $1/8$ to $1/4$, the free coordinate for speed $s$ ranges exactly from $s(3+d)/13+d-1$ to $s(3-d)/11-d$. The lower and upper bounds come from common speeds 13 and 11. The bounds are affine throughout the displayed range. The verification checks which inequalities are active at both ends.

## A fresh race, called before checking the time

We fixed the race-generating hash and both places to inspect before drawing the lineup. We tested a single coordinatewise rounded center point and one line obtained by projecting away the second-smallest speed. For the latter we chose the lexicographically first deepest label of the remaining six runners, restored the seventh, and examined all integer labels on that line. All arithmetic in the predictor used speeds and pair inequalities. One interior point would certify **EXCEEDS**. When neither location produced one, the required binary forecast was **EQUALS**, a heuristic with no upper-bound certificate. This is one case, selected by a speed-only hash rather than from search outcomes. [Freeze](FREEZE.md) · [Immutable pre-check prediction](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/476e0c422e944b0bd50486f7269d2f2f627611d3/experiments/2026-11-30/projected-clearance/prediction.json)

The fresh speeds were **1, 19, 23, 26, 27, 36, 81**. The center point gave $13/107$. Restoring speed 19 to the chosen line gave just $4/45$. At threshold, this line's range for the speed-19 label was $[81/16,107/18]$, strictly between 5 and 6. The frozen call was **EQUALS**. The independent full-period checker returned **$1/4$**, at $31/108$ and $77/108$. There are 38 lattice points at $1/8$, of which 36 are interior. At $31/108$, speeds 27 and 81 flank the observer at opposite quarter laps. Speed 19 is $49/108$ away. [Exact answers](answers.json)

### Why stopping after one slice failed

Before restoring speed 19, the best clearance of each six-runner lap pattern is an upper bound on what its entire slice can achieve afterward. Rank these bounds, pairing each label with its time reflection. The 48 eligible base labels give 24 reflection classes. This ranking requires inspecting all eligible base labels. The following calculation was done **after** scoring the wrong forecast.

| Class inspected | Five fixed projected coordinates | Upper bound before restoring 19 | Depth after restoring 19 |
|---|---|---:|---:|
| First | $(7,8,8,11,25)$ | $28/107$ | $4/45$ |
| Second | $(6,7,7,10,23)$ | $1/4$ | $1/4$ |

The first class has a high ceiling and no lattice point on its line at the required height. The second class achieves its ceiling using lap label 5 for speed 19. All unexamined classes have upper bound at most $1/4$. Base labels omitted for falling below $1/8$ cannot compete. This certifies the peak **value** after testing two reflection representatives in the full projection. A further class tied at $1/4$ before restoration and reached only $9/46$ afterward. The separate full-period checker supplies all maximizing times. Even the frozen center was close in label space: changing just its speed-81 coordinate from 40 to 39 gives $13/53$.

**Research decision.** A failed slice can justify stopping only when the ceilings of the remaining slices are low enough for the question being asked. For a strict-improvement test, continue while an untested ceiling exceeds the threshold. For an exact peak, continue while a ceiling exceeds the best certified depth. This is an exact bound for the explicit enumeration. How few full-dimensional slices it requires on other races, and whether the work saved outweighs constructing the bounds, remain open.

## Reproduce and resume

Run **forecast.py** for the recorded pre-check calculation, then **verify.py** for the full projection and the repository checker. The verification matches lattice labels to full-period safe components at every critical height at or above $1/8$ and at a point between consecutive heights, including levels where only isolated instants survive. The underlying checker separately tests the piecewise-linear maximum. **figure.py** regenerates the displayed vector figure. A second computation using rational event times independently checked both fresh maximizing times and the ranked-column stopping certificate. [Forecast](forecast.py) · [Verification](verify.py) · [Exact figure](slice.svg)

The [17-runner boundary-clock checkpoint](../boundary-clocks/README.md) remains the return point for the source-selection investigation. Its open question is whether other runners' lap residues can tell us which boundary sources to discard within a fixed work budget.
