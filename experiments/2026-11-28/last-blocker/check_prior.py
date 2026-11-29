"""Replay prior four-weight draws and test for the two tuples seeded by daf52ca0.

From the repository root:
    python experiments/2026-11-28/last-blocker/check_prior.py

Reads only sibling evidence/pinned-source and evidence/research/prospective.
"""
import json
import sys
from pathlib import Path


EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"
PINNED = EVIDENCE / "pinned-source"
ESCAPE = PINNED / "observatory/escape_trial"
SEALED = EVIDENCE / "research/prospective"
TARGETS = {(117, 126, 833, 1172), (39, 97, 225, 460)}
sys.dont_write_bytecode = True
sys.path.insert(0, str(PINNED))
from observatory.escape_trial.adaptive_anchor.sample import exclusions, prior


def add_draws(seen, seed, domain, band, count):
    rng = prior.stream(seed, domain, band)
    seen.update(prior.draw_weights(rng, band, "stretch_middle") for _ in range(count))


def report(label, rows):
    overlap = sorted(rows & TARGETS)
    print(label, "distinct tuples:", len(rows), "exact matches:", overlap)
    assert not overlap


def main():
    seen = exclusions()
    report("Pinned starting exclusions", seen)
    manifests = (
        ("last_anchor/selected.json", "last-anchor-conditional-v1", "conditional", "raw"),
        ("adaptive_anchor/panel.json", "adaptive-anchor-v1", "cells", "draws"),
        ("ordinary_adoption/panel.json", "ordinary-adoption-v1", "cells", None),
    )
    for name, domain, cells, count_field in manifests:
        data = json.loads((ESCAPE / name).read_text())
        seed = bytes.fromhex(data["seed_hex"])
        draws = 0
        for cell in data[cells]:
            count = cell[count_field] if count_field else data["raw_per_band"]
            add_draws(seen, seed, domain, tuple(cell["band"]), count)
            draws += count
        print(domain, "raw draws:", draws)
        report("Cumulative exclusions", seen)

    panel = json.loads((SEALED / "inputs.json").read_text())
    assert len(seen) == panel["opened"]
    retained = [tuple(w) for cell in panel["bands"] for w in cell["rows"]]
    print("Subsequent sealed panel retained rows:", len(retained))
    report("Retained panel only", set(retained))
    seed = bytes.fromhex((SEALED / "seed.hex").read_text().strip())
    raw = set()
    for cell in panel["bands"]:
        add_draws(raw, seed, "prime-fallback-prospective-v1", tuple(cell["band"]), cell["raw"])
    assert set(retained) <= raw
    print("Subsequent panel raw draws:", sum(cell["raw"] for cell in panel["bands"]))
    report("Cumulative archive including all subsequent raw draws", seen | raw)


if __name__ == "__main__":
    main()
