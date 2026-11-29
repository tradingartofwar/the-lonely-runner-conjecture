"""Replay the sealed input selection with the pinned repository supplied as argv[1]."""
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(REPO))
from observatory.escape_trial.adaptive_anchor.sample import exclusions, prior

def read(path):
    return json.loads(path.read_bytes())

def add_stream(seen, seed, domain, band, count):
    rng = prior.stream(seed, domain, band)
    for _ in range(count):
        seen.add(prior.draw_weights(rng, band, "stretch_middle"))

def main():
    previous = REPO / "observatory/escape_trial"
    seen = exclusions()
    for name, file, domain, key, amount in (
        ("last_anchor","selected.json","last-anchor-conditional-v1","conditional","raw"),
        ("adaptive_anchor","panel.json","adaptive-anchor-v1","cells","draws"),
        ("ordinary_adoption","panel.json","ordinary-adoption-v1","cells",None),
    ):
        data = read(previous/name/file)
        seed = bytes.fromhex(data["seed_hex"])
        for row in data[key]:
            add_stream(seen, seed, domain, tuple(row["band"]), row[amount] if amount else data["raw_per_band"])
    seed = bytes.fromhex((HERE/"seed.hex").read_text().strip())
    assert hashlib.sha256(seed).hexdigest() == (HERE/"seed.sha256").read_text().strip()
    panel = []
    for band in prior.SCALES:
        rng = prior.stream(seed, "prime-fallback-prospective-v1", band)
        draws = [prior.draw_weights(rng, band, "stretch_middle") for _ in range(2048)]
        primitive = [w for w in draws if math.gcd(*w)==1]
        rows = [w for w in primitive if w not in seen]
        panel.append(dict(band=band, raw=len(draws), primitive=len(primitive), opened_excluded=len(primitive)-len(rows), repeats=len(rows)-len(set(rows)), rows=rows))
    data = (json.dumps(dict(opened=len(seen),bands=panel),sort_keys=True,separators=(",",":"))+"\n").encode()
    (HERE/"inputs.json").write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    (HERE/"inputs.sha256").write_text(digest+"\n")
    print(digest, [len(r["rows"]) for r in panel])
if __name__ == "__main__":
    main()
