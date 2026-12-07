# Neon’s barrier on 16 fresh clocks

Representation Lab · December 7, 2026 · relay-barrier-v1

**The barrier and complementary product found all 16 openings on guess one.** Original grd6 found 13 immediately and the other three on guess two. The barrier saved three full-clock checks against grd6 and matched the product with one fitted matrix per clock instead of two. All three methods exhausted the panel’s possible wins. A two-guess advantage remains untested on harder clocks.

[Neon’s proposal](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7490800277) · [Frozen selection and rules](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7491490019) · [Frozen forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7491536137) · [Product specification](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463348772) · [Exact results and work per row](barrier-results.tsv)

## Reached guesses

| Clocks | Method | First | Recovered | Miss | Abstain | Full checks |
|---|---|---:|---:|---:|---:|---:|
| Ordinary | grd6 | 5 | 3 | 0 | 0 | 11 |
| Ordinary | comp-cube-v1 | 8 | 0 | 0 | 0 | 8 |
| Ordinary | K₁·B₂ | 8 | 0 | 0 | 0 | 8 |
| Tight low-offset | grd6 | 8 | 0 | 0 | 0 | 8 |
| Tight low-offset | comp-cube-v1 | 8 | 0 | 0 | 0 | 8 |
| Tight low-offset | K₁·B₂ | 8 | 0 | 0 | 0 | 8 |
| All | grd6 | 13 | 3 | 0 | 0 | 19 |
| All | comp-cube-v1 | 16 | 0 | 0 | 0 | 16 |
| All | K₁·B₂ | 16 | 0 | 0 | 0 | 16 |

Against **each** baseline, the barrier gained no clocks and lost no clocks in either group or overall after two guesses. On first guesses alone, it gained the three ordinary clocks below over grd6, with no losses. There were no first-guess changes in success against the product or on tight clocks. On 13-B-T1 all three picked 13/36 and cleared at exactly 1/9.

### Every failed guess

These three ordinary clocks have a 1/12 ruler. The product and barrier picked the same first time on each. Every successful time below has zero strict blockers.

| Clock | grd6 first | Gap | All blockers | grd6 recovery | Gap | Both alternatives first | Gap |
|---|---:|---:|---|---:|---:|---:|---:|
| 17-B-O1 | 21/44 | 1/44 | 42, 65 | 7/18 | 1/9 | 13/38 | 5/38 |
| 17-B-O2 | 12/25 | 1/25 | 73, 79 | 12/31 | 4/31 | 9/49 | 9/49 |
| 17-B-O4 | 11/45 | 1/45 | 33, 41 | 2/37 | 8/37 | 2/37 | 8/37 |

In all three cases both blockers were omitted from the first six generators. On 17-B-O4 the barrier promoted the original second pick to first. The other two openings were outside the original pair. This is an observation about the three misses, with no guarantee on a new clock.

## Standalone selection work

| Clocks | Method | Generator options | Matrix entries | Eigenproblems | Grid scores | Mode evaluations | Extra cosines |
|---|---|---:|---:|---:|---:|---:|---:|
| Ordinary | grd6 | 336 | 32,768 | 8 | 2,560 | 163,840 | 0 |
| Ordinary | Product | 408 | 36,804 | 16 | 2,560 | 218,410 | 0 |
| Ordinary | Barrier | 336 | 32,768 | 8 | 2,560 | 163,840 | 9,956 |
| Tight | grd6 | 336 | 14,499 | 8 | 2,560 | 110,887 | 0 |
| Tight | Product | 408 | 16,097 | 16 | 2,560 | 146,113 | 0 |
| Tight | Barrier | 336 | 14,499 | 8 | 2,560 | 110,887 | 9,956 |
| All | grd6 | 672 | 47,267 | 16 | 5,120 | 274,727 | 0 |
| All | Product | 816 | 52,901 | 32 | 5,120 | 364,523 | 0 |
| All | Barrier | 672 | 47,267 | 16 | 5,120 | 274,727 | 19,912 |

Each barrier grid point costs one cosine per omitted speed. That gives 2 × 237 = 474 per q=13 clock and 5 × 403 = 2,015 per q=17 clock. Relative to grd6 that is the extra selection work plus multiplying the factors. Relative to the product, the barrier saves 144 generator options, 5,634 matrix entries, 16 solves and 89,796 mode evaluations, while adding those cosines. These counts measure different operations and do not establish runtime. The results TSV lists every square matrix’s side length in fit order.

## Existence certificates

All three arms certified 8/8 ordinary and 8/8 tight clocks. No certificate coincided with a two-guess miss. The first factor alone certified all 16, including the three failed first picks. The barrier inherits that certificate. The product uses either individual factor. The second factor alone certified only 17-B-T2 and 17-B-T4. Neither multiplied ranking is used as a certificate.

The supplied upper bounds and flags are in [Relay’s forecast table](barrier-forecasts.tsv). The [independent audit](barrier_audit.py) regenerated quantized integer vectors by a dense numerical eigensolve. For each resulting vector it used exact rational arithmetic to enclose the normalized integral against the sum of blocking indicators. A positive frequency difference d receives a term sin(2πk/N)/(πk) for each speed dividing d with quotient k. The diagonal is 2(N−1)/N. Machin’s identity bounds π and an alternating Taylor remainder bounds each reduced sine. All 32 enclosures respect the supplied upper bounds and reproduce the certificate decisions. The proof applies to the reconstructed integer vectors independently of numerical eigenvector accuracy. Peak ordering was cross-checked numerically, with all 48 ordered pairs matching. Relay’s original fit source digest agrees with its [previous export audit](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7448445869). The original archive was not used in this replay.

## Reproduction

Run in this directory with Python 3.10+ and assertions enabled. Only the ranking and certificate audit needs NumPy.

```sh
python barrier_replay.py > /tmp/barrier.tsv
cmp /tmp/barrier.tsv barrier-results.tsv
OPENBLAS_NUM_THREADS=1 python barrier_audit.py
```

The [exact replay](barrier_replay.py) checks the SHA-256 digests of the [panel](barrier-panel.tsv) and forecasts, reconstructs each first eligible draw, excludes the three prior panels and controls, and verifies the generator lists and work. It calls [score](retry.py) separately for each method using the repository checker, only evaluating reached reduced fractions in (0, 1/2] through denominator 3q. Blank second columns are unused guesses. No nearest-edge or signed-margin adjustment enters this test.

The audit separately reproduces the historical barrier first picks 8/17 on 13-L3 (gap 3/17) and 4/29 on 17-O1 (gap 3/29). Neither lineup contributes to any fresh total.
