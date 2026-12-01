"""Deterministic input panels. No clock or projection checker is imported here."""
from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class Race:
    name: str
    panel: str
    base: tuple
    added: int

    @property
    def speeds(self):
        return tuple(sorted((*self.base,self.added)))


def panels():
    rows = []
    seen = set()

    def single(name, group, speeds):
        s = speeds[1]
        rows.append(Race(name, group, tuple(v for v in speeds if v!=s), s))
        seen.add(speeds)

    for i,speeds in enumerate((tuple(range(1,8)),(1,2,3,4,5,7,12),(1,4,5,6,7,11,13)),1):
        single(f"tight-{i}", "tight", speeds)
    single("calibration", "calibration", (1,19,23,26,27,36,81))
    rng = Random(811301)
    count = 0
    while count<32:
        speeds = (1,*sorted(rng.sample(range(2,101),6)))
        if speeds[-1]<61 or speeds in seen:
            continue
        count += 1
        single(f"ordinary-{count:02}", "ordinary", speeds)

    def pair(name, group, base, s):
        members = [Race(name+suffix,group,base,added) for suffix,added in (("a",s),("b",s+1))]
        if any(r.speeds in seen for r in members):
            return False
        seen.update(r.speeds for r in members)
        rows.extend(members)
        return True

    rng = Random(811302)
    count = 0
    while count<24:
        base = (1,*sorted(rng.sample(range(2,101),5)))
        if base[-1]<61:
            continue
        choices = [s for s in range(2,100) if s not in base and s+1 not in base]
        if pair(f"edit-{count+1:02}", "edits", base, rng.choice(choices)):
            count += 1
    for i in range(12):
        assert pair(f"structured-{i+1:02}", "structured", (1,2,3,4,5,7), 80+2*i)
    return rows
