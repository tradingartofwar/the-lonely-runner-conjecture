"""Predict both remaining blockers using five ticks of the 289-tick clock.

A relative magnitude v blocks the jth tick iff its cyclic distance to red is
strictly less than 17 ticks. Speeds are arbitrary integers. On this grid they
enter the argument through their least absolute residue modulo 289.
Run with Python 3.10 or later and assertions enabled.
"""
from itertools import combinations, combinations_with_replacement


Q = 289
CORE = {1, 4, 6, 7, 10, 14, 15, 16, 17, 19, 22, 23, 25, 36}
FOUR = (89, 33, 129, 140)
FIVE = (33, 89, 110, 130, 140)


def blocks(v, j):
    residue = v * j % Q
    return min(residue, Q - residue) < 17


def covers(v, w, moments):
    return all(blocks(v, j) or blocks(w, j) for j in moments)


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to verify the claims.")
    residues = range(1, Q // 2 + 1)
    openings = tuple(j for j in residues if all(not blocks(v, j) for v in CORE))
    assert openings == (22, 33, 44, 67, 89, 110, 111, 129, 130, 133, 140)
    assert set(FOUR) | set(FIVE) <= set(openings)

    # Direct origin of the four-tick constraint, without trying pairs.
    possible = [{v for v in range(1, 37) if blocks(v, j)} for j in FOUR]
    assert possible == [{13, 26}, {9, 18, 26, 35}, {9, 18, 27, 29}, {2, 29, 31, 33, 35}]
    assert not set.intersection(*possible[1:])
    assert possible[2] & possible[3] == {29}
    assert covers(26, 29, openings)
    assert {j for j in openings if not covers(9, 13, (j,))} == {140}
    assert not blocks(26, 140) and blocks(29, 140)

    # Check sharpness of the four-tick prediction when the speed range grows.
    two_or_more = {
        v: tuple(j for j in FOUR if blocks(v, j))
        for v in range(1, 66) if sum(blocks(v, j) for j in FOUR) >= 2
    }
    assert two_or_more == {9: (33, 129), 18: (33, 129), 26: (89, 33),
                           29: (129, 140), 35: (33, 140), 65: (89, 129)}
    assert {j for j in openings if not covers(35, 65, (j,))} == {44, 67, 110, 130, 133}

    # The infinite-speed claim reduces to two short checks on single speeds.
    # A multiple of 289 by itself blocks every tick. All other speeds have a
    # sign class in 1..144, with the same blocking pattern as that representative.
    assert all(blocks(0, j) for j in openings)
    assert {v for v in residues if sum(blocks(v, j) for j in FIVE) >= 3} == {29}
    assert {j for j in FIVE if blocks(29, j)} == {110, 130, 140}
    assert {v for v in residues if blocks(v, 33) and blocks(v, 89)} == {26}

    # Minimality among the 11 reflected grid openings. For each choice of
    # four opening ticks, exhibit a pair outside the predicted sign classes.
    # These alternatives need only cover those four particular ticks.
    rivals = [(a, b) for a, b in combinations_with_replacement(residues, 2)
              if (a, b) != (26, 29)]
    for four in combinations(openings, 4):
        assert any(covers(a, b, four) for a, b in rivals)
    print("One of two hands covering the five ticks must block three. Only sign class 29 can do so.")
    print("Only sign class 26 blocks the remaining two. They cover all eleven openings.")
    print("Every four of the eleven openings admit a competing pair of nonzero sign classes.")


if __name__ == "__main__":
    verify()
