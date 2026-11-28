"""Replay the designed collision controls directly from circle positions."""
import json
from collections import Counter
from math import prod
from pathlib import Path

PRIMES = [17, 19, 23, 29, 31]
GRIDS = PRIMES + [961]

def grid_witness(speeds, r, den):
    for a in range(1, den//2 + 1):
        offsets = [(a*(v-r)) % den for v in speeds if v != r]
        if min(min(x,den-x) for x in offsets)*16 >= den:
            return a
    return None

def main():
    output = {"counts": {}, "lineups": []}
    for label, k in [("binary-lifts",1),("square-of-31",961),("all-grid-collisions",prod(PRIMES[:-1])*961)]:
        counts = Counter()
        for j in range(1,16,2):
            weights = [1,2,4,8*j*k]
            speeds = [0]
            for w in weights:
                speeds += [s+w for s in speeds]
            assert len(set(speeds))==16
            roles = []
            for r in speeds:
                grid = {}
                for den in GRIDS:
                    if (a:=grid_witness(speeds,r,den)) is not None:
                        grid[den]=a
                clearance = min(min((v-r)%16,(r-v)%16) for v in speeds if v!=r)
                assert clearance == 1
                if label == "all-grid-collisions":
                    assert not grid
                roles.append({"runner":r, "first_numerators":grid,"control_time":"1/16"})
                counts["roles"]+=1
                counts["any_grid_witness"]+=bool(grid)
                counts["five_prime_witness"]+=any(p in grid for p in PRIMES)
            output["lineups"].append({"arm":label,"weights":weights,"roles":roles})
        output["counts"][label]=dict(counts)
    print(output["counts"])
    Path(__file__).with_name("evidence.json").write_text(json.dumps(output,indent=2)+"\n")

if __name__=="__main__":
    main()
