# Research record for November 28, 2026

All runners start together. Each reference runner may use its own time. The notes below use the claim categories in [CLAIM_STATUS.md](../../CLAIM_STATUS.md). The family arguments are AI-assisted proof candidates awaiting independent mathematical review. Finite counts describe only the domains specified in the respective notebooks.

| Research question | Record and replay |
| --- | --- |
| Which subset-sum relations can obstruct a strict lonely time? | [Subset sums and a Fourier bound](notebooks/Lonely-Runner-Subset-Sum-Approach.ipynb) |
| Can two interlocking progressions protect every reference? | [Coupled grids](notebooks/Lonely-Runner-Coupled-Grids.ipynb) |
| What changes when a speed is removed from the grid? | [One missing speed](notebooks/Lonely-Runner-One-Missing-Speed.ipynb) |
| How far does the phase method carry outside rectangular grids? | [Three other families](notebooks/Lonely-Runner-Three-Families.ipynb) |
| What short integer relations must an almost tight lineup satisfy? | [Working backward from tightness](notebooks/Lonely-Runner-Tightness-Forces-Structure.ipynb) |
| What happens to a designated runner after up to six unbounded replacements in the consecutive speeds? | [Six replacements](notebooks/Lonely-Runner-Six-Unbounded-Replacements.ipynb) |
| Can several doubling chains guarantee a positive duration at the eighteen-runner threshold? | [Four chains](doubling-chains/FOUR_CHAINS.md) and [five chains with exact verifier](doubling-chains/FIVE_CHAINS.md) |

## Reproduction

Run from the repository root with Python 3.10+, NumPy and a C++17 compiler available as `c++` on the path (the notebooks specify their compiler commands). Each notebook includes its derivation, code and captured output. The replay compares each code cell's printed result with the checked-in copy. Some exhaustive searches take several minutes.

```sh
for book in experiments/2026-11-28/notebooks/*.ipynb; do
    python3 experiments/2026-11-28/replay_notebook.py "$book" || exit 1
done
```
