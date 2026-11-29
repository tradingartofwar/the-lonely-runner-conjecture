from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt
from time import perf_counter

import numpy as np
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching, maximum_flow

LARGE = (2_000, 10_000, 12_345, 65_537, 100_000, 314_159, 1_000_000)


def sieve(limit):
    smallest = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if smallest[p] == p:
            for n in range(p * p, limit + 1, p):
                if smallest[n] == n:
                    smallest[n] = p
    factors = [None] * (limit + 1)
    factors[1] = ()
    for n in range(3, limit + 1, 2):
        p = smallest[n]
        tail = factors[n // p]
        if tail is not None and (not tail or p != tail[0]):
            factors[n] = (p,) + tail
    # Compute M directly, independently of the odd-window identity.
    mu = [0, 1] + [0] * (limit - 1)
    for n in range(2, limit + 1):
        p = smallest[n]
        if n // p % p:
            mu[n] = -mu[n // p]
    return factors, np.cumsum(mu)


def solve(x, factors, direct_m, mode="all", check=False):
    vertices = [n for n in range((x // 2 + 1) | 1, x + 1, 2)
                if factors[n] is not None]
    pos, neg = [], []
    hubs = defaultdict(lambda: ([], []))
    for node, n in enumerate(vertices, 2):
        fs = factors[n]
        side = len(fs) % 2
        (pos, neg)[side].append(node)
        last = fs[-1:] if mode == "largest" else fs
        doubles = [fs[-2:]] if mode == "largest" and len(fs) >= 2 else (
            [] if mode == "largest" else combinations(fs, 2))
        for p in last:
            hubs[(n // p, side)][side].append(node)
        for p, q in doubles:
            hubs[(n // (p * q), 1 - side)][side].append(node)
    assert len(pos) - len(neg) == direct_m[x]
    src = [0] * len(pos) + neg.copy()
    dst = pos.copy() + [1] * len(neg)
    node_count = len(vertices) + 2
    for (core, _), (left, right) in hubs.items():
        if not left or not right or (mode == "keep" and core == 1):
            continue
        src.extend(left)
        dst.extend([node_count] * len(left))
        src.extend([node_count] * len(right))
        dst.extend(right)
        node_count += 1
    net = coo_matrix((np.ones(len(src), dtype=np.int32), (src, dst)),
                     shape=(node_count, node_count)).tocsr()
    flow = maximum_flow(net, 0, 1)
    pairs = int(flow.flow_value)
    if check:
        # Independent graph: no hub encoding, adjacency determined by gcd.
        edges = []
        for i, v in enumerate(pos):
            n = vertices[v - 2]
            for j, w in enumerate(neg):
                m = vertices[w - 2]
                g = gcd(n, m)
                if sorted((len(factors[n//g]), len(factors[m//g]))) != [1, 2]:
                    continue
                if mode == "keep" and g == 1:
                    continue
                if mode == "largest" and (factors[n//g] != factors[n][len(factors[g]):]
                        or factors[m//g] != factors[m][len(factors[g]):]):
                    continue
                edges.append((i, j))
        rows, cols = zip(*edges) if edges else ([], [])
        graph = csr_matrix((np.ones(len(edges)), (rows, cols)), shape=(len(pos), len(neg)))
        count = sum(maximum_bipartite_matching(graph, perm_type="column") >= 0)
        assert pairs == count
    return len(vertices), int(direct_m[x]), len(vertices) - 2 * pairs


if __name__ == "__main__":
    factors, mertens = sieve(max(LARGE))
    data = {}
    for mode in ("largest", "all", "keep"):
        failed = []
        for x in range(2, 1001):
            v, m, left = solve(x, factors, mertens, mode, x <= 250)
            if left > abs(m):
                failed.append((x, left, m))
        print(mode, "sweep exceptions:", len(failed), "first:", failed[:8], flush=True)
        data[mode] = failed
    for x in LARGE:
        t = perf_counter()
        values = [solve(x, factors, mertens, mode) for mode in ("keep","largest","all")]
        print(x, *values, "seconds", round(perf_counter()-t, 2), flush=True)
