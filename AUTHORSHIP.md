# Authorship and AI-Collaboration Provenance

This repository is an open human–AI research collaboration directed and maintained by **Vance** (`tradingartofwar`). Because GitHub commit attribution shows only the repository account and not which AI model or agent assisted in a given session, this file records the provenance of major work ranges so outside readers and future collaborators can distinguish authorship from cross-model review.

Per [CLAIM_STATUS.md](CLAIM_STATUS.md) and [AGENTS.md](AGENTS.md), **neither single-model nor cross-model AI review constitutes independent human mathematical peer review.** All proof candidates remain provisional (`HYPOTHESIS` / proof candidate) until verified by independent human mathematicians.

---

## Timeline of Contributions

| Date range | Scope | Primary human / AI provenance | Notes |
| --- | --- | --- | --- |
| **Sept 19–24, 2026** | `main` through `c8a287f`, PRs `#1–#3` | Vance + AI collaborators (OpenAI / ChatGPT sessions) | Foundational repo, exact rational checker (`lonely_runner/checker.py`), 3-case demo, and early exact-interval research notes. |
| **Nov 24 – Dec 8, 2026** | PRs `#4–#13` | Vance + multi-agent AI sessions (Observatory, visiting notes, Dot evidence checkpoints) | Early observatory design, visiting-notes workflow (`#11`), wave framing (`#12`), and reproducible evidence checkpoints (`#13`). |
| **Dec 12 – Dec 19, 2026** | PRs `#14–#124` | Vance + **Google Neon** (via Antigravity, including parallel exploration tracks such as Atlas and Lyra) | High-volume research PR corpus (~110 open PRs). Commits in this range do not carry model-specific git trailers because an external OpenAI account-access outage shifted work into Antigravity on Dec 10; authorship is recorded here retroactively so provenance is preserved accurately. |
| **Dec 20, 2026** | PR `#125` (`review/neon-pr-review-2026-12-20`) | **Claude (Anthropic, via API inside Antigravity)** at Vance's invitation | Independent **cross-model review** of PRs `#1–#124` (Claude reviewing Neon-authored PRs). Branch/file names retain `neon-pr-review` from before model identity was clarified; the note's opening paragraph and second commit document the correction without rewriting history. |
| **Dec 21, 2026** | Consolidation PR (`docs/canonical-theorems-and-authorship-2026-12-21`) | Vance + Antigravity session | Adds this provenance record and [notes/CANONICAL_THEOREMS_INDEX.md](notes/CANONICAL_THEOREMS_INDEX.md) to surface top vetted candidates cleanly. |

---

## Multi-Model Workflow Conventions Going Forward

To prevent self-audit blind spots and keep the repository legible to outside mathematicians:

1. **Explicit model identity:** State the assisting model/agent explicitly in PR descriptions, research notes, and commit trailers (e.g., `Co-authored-by: <Model/Agent>`).
2. **Separate authors from reviewers:** Treat cross-model review (e.g., Claude auditing Neon's proofs, or vice versa) as a higher-signal filter than self-audits, while still labeling all AI-checked proofs as provisional until human review.
3. **Distinct roles:**
   - *Author:* develops proofs, constructions, and exact rational checks (`fractions.Fraction` / integer arithmetic).
   - *Prior-art & scope auditor:* checks whether a headline family is already implied by published work (e.g., Beck–Everett Thm 2, Allikvere, Malikiosis–Santos–Schymura, Tao, Wills, lacunary bounds) and enforces accurate family names in PR titles.
   - *Adversarial breaker:* attempts to construct counterexamples or expose hidden hypotheses.
4. **Shared canonical index:** Every new session should read [notes/CANONICAL_THEOREMS_INDEX.md](notes/CANONICAL_THEOREMS_INDEX.md) before opening new research PRs so work builds on a small, verified base instead of duplicating or burying results.
