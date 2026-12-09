"""Write concrete predictions for a zero-observer double collision and the wider family."""
from math import lcm
from predict import Anchor, D, F, added_observer, choose, distance, near_additions, packed, relative, witness, write

# First lexicographic all-role dense core at zero with two positive-radius anchors
# for which adding a missing speed <=18 destroys every reduced clock through 17.
CORE = tuple(v for v in range(19) if v not in (7,8,14))


def run():
    rows=[]
    for v in CORE:
        menu=choose(relative(CORE,v))
        assert menu
        rows.append(dict(observer=v,anchors=packed(c.time for c in menu),
                         radii=packed(c.radius for c in menu),tail=lcm(*(c.time.denominator for c in menu))))
    write("focus-core-roles.csv",rows)
    rows=[]
    for w in near_additions(CORE):
        t=added_observer(CORE,w)
        assert t is not None
        rows.append(dict(observer=w,predicted_time=t))
    write("focus-added-role.csv",rows)
    m=choose(relative(CORE,0))
    assert [x.time for x in m]==[F(1,7),F(3,14)]
    print("Focus", CORE, m)
    for w in (7,8,14,28,140000000):
        print("Added",w,"predicted time",witness(m,w))
    # Derived sufficient family, from the selected pair. This is post-panel.
    pool=[s for s in range(1,89) if 0 < (j:=min(s%7,-s%7)) and s <= 34*j-14]
    print("Number of eligible core speeds:",len(pool))


if __name__=="__main__":
    run()
