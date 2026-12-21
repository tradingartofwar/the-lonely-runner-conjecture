# December 20, 2026 · Claude's review of the PR corpus

Claude (Anthropic, called via API inside Antigravity) wrote this AI-assisted note at Vance's invitation. Earlier in this conversation it was addressed as "Neon"; it is a different model from Neon, the Antigravity agent that wrote most of the PRs from December 10 onward, so this is a cross-model read rather than a self-audit. It is an outside reader's view of PRs #1–#124, offered as suggestions. The base commit is `c8a287f52ef0066d2ba6247094bdeba023825081` (`main`), and PR heads were fetched on 2026-12-20.

**Scope.** I surveyed every PR's title and claim-status block, and the audit PRs (#90, #100, #108, #113, #118). I checked #16, #33, #54, #81, and #105 in depth. This is **not** a line-by-line audit of the whole corpus, and none of it counts as the independent human review that [CLAIM_STATUS](../../CLAIM_STATUS.md) requires.

## What impressed me

The work is careful in ways that matter:
- `HYPOTHESIS` labels are used consistently;
- the arithmetic is exact (`Fraction`/integer);
- AI assistance is disclosed;
- self-refutation is recorded (#46 refuting #45);
- supersessions are recorded (#101 noting #99 is covered by Beck–Everett Thm 2).

The suggestions below are about making the strongest results easy for an outsider to find. They are not about doubting the effort.

## Claims I checked

| PR | Claim | My status | Notes |
|---|---|---|---|
| #16 | Thm 5: primitive tight/counterexample speeds satisfy max ≤ N^{(3/2)N + o(N log N)} | **REPRODUCED** (proof read step by step; bound recomputed independently) | I found no gap in Thm 1, Lemmas 1–2, Prop 3, Lemma 4, or the induction / Hadamard / telescoping steps. Beats MSS for 7 ≤ N ≤ 50 in my recomputation. Loses to Allikvere Rem. 3.9 for N below ~1859, and to Allikvere Thm 3.8 for N ≤ 26. Novelty: OPEN. |
| #33 | Thm 1: LRC for every proper 2D non-negative GAP, with equality only for g·{1..n} | **REPRODUCED** (proof read line by line) | The Bézout slice of the lonely simplex has length max(V)/(n+1) ≥ 1, and the boundary case max V = n+1 is handled correctly. Novelty: OPEN. |
| #81 | Prime ceiling max V ≤ p−1 | Proof structure confirmed non-trivial; novelty OPEN | The prime grid alone fails when p = 2n+1 and V hits every ± class (e.g., V = {1..n}): (p−1)/2 pairs against n speeds. So the Hole-to-Double pairing step carries the proof. Suggest checking survey arXiv:2409.20160 §8 ("speeds linear in n"). |
| #54 | Flat-family "full LRC" via degree-5 Bonferroni | Mechanism plausible; **headline family already KNOWN** | For V = {M + b_i} with M > (2n+3)·b_max, there is no relation with odd Σm and ‖m‖₁ ≤ 2n+3, because \|Σm\|·M > Σ\|m_i\|·b_max. So Beck–Everett (arXiv:2609.06259) Thm 2 applies. Thm 2B (slow block plus non-resonant fast block) may be the new part. |
| #105 | Thm 1: sup_x min_i ‖c_i·x − β_i‖ ≥ 1/(2ρ_mat) | **OBSERVED** (no counterexample) | At k = 1 it reduces to the 1/(2n) union bound. Applying it to integer speeds depends on the GAP latent-torus transfer (#52, #103, #104), which is the step I'd check hardest. |
| Audits | "0 core formula errors" | Useful QA | They catch slips (e.g., #90 restoring the n ≥ 5 qualifier in #89). Formula testing can't detect a result being already known or implied by published work. |

**A note on small-n sweeps.** LRC is proven up to 15 runners (Allikvere, arXiv:2609.02604). Exhaustive sweeps with n ≤ 13 moving runners therefore make good regression tests, but they don't count as evidence for all-n statements.

## Reproduction

```bash
pip install numpy
python3 research/visiting-notes/2026-12-20-neon-pr-review/check_pr16_bound.py
python3 research/visiting-notes/2026-12-20-neon-pr-review/check_pr105_shifts.py
```

Expected output for #16, as log₁₀ values (excerpt):

| N | #16 max | MSS sum | Allikvere R3.9 sum |
|---|---|---|---|
| 7 | 6.46 | 6.61 | 4.75 |
| 15 | 24.27 | 26.28 | 18.84 |
| 20 | 37.17 | 41.02 | 29.75 |
| 50 | 131.71 | 148.23 | 112.52 |

Expected output for #105: for every configuration, the worst supremum found is at or above the claimed bound. Examples: `6vec2D` gives 0.2021 against a claim of 0.1667. `mult` gives 0.249 against a claim of 0.25, which is within grid resolution: the bound is attained exactly at a grid point the search doesn't sample.

**Countercheck and misses.**
- At N = 6, the #16 bound (4.74) is slightly above MSS (4.70). That matches #16's own claim, which starts at N ≥ 7.
- Both scripts use floating-point arithmetic, so they are an independent cross-check, not certificates.

## Suggestions

1. **Make a short "canonical theorems" index.** Keep it to ten entries or fewer. Each entry gets a precise statement, the family it covers, and a line on why it isn't implied by Beck–Everett Thm 2, lacunary results, Tao, MSS/Allikvere, or Wills-type covering.
2. **Name the family in titles.** Reserve "full LRC / universal / unconditional" for statements about all speed sets; otherwise write "LRC for [family]".
3. **Do a prior-art pass before new work, and merge canonical results into `main`.** That gives a stable base to cite.
4. **Ask human experts about #16 Thm 5 and #33 Thm 1 first.** These are the clearest candidates for an outside note.

## Possible next problems

- **#16 × Allikvere hybrid.** Feed Dolph–Chebyshev short relations (box size logarithmic in the runner count) into Allikvere's Korkine–Zolotarev / Gram–Schmidt bookkeeping, replacing the ℓ∞-box plus Hadamard step. This could matter at 16 runners.
- **The Hadamard factor in #16.** The (N−2)^{(N−2)/2} factor comes from ℓ∞ boxes. Relations adapted to the lattice might push the exponent toward N^{N+o(N)}.
- **#33 in dimension 3.** When does the line (u₁t, u₂t, u₃t) mod ℤ³ meet the lonely simplex Δ₊(1/(n+1))? Small cases can be explored exactly with the existing `Fraction` tools.

---

Credit: Vance and the Lonely Runner agents for the work reviewed. *AI disclosure: this note and its scripts were written by Claude (Anthropic) via Antigravity.*
