"""Optional numerical cross-check of nomination order. No clearance queries."""
from fractions import Fraction as F
import numpy as np
from fresh_replay import factor
from retry import HERE, clocks, grid, read_tsv


def kernel(c, generators, times):
    modes = {0}
    for v in generators:
        modes |= {x+v for x in modes}
    f = np.array(sorted(modes))
    d = f[:, None] - f[None, :]
    # Fourier coefficients of the sum of the blocking-interval indicators.
    a = sum(np.where(d % v == 0, (2/c.n)*np.sinc(2*d/(v*c.n)), 0.) for v in c.speeds)
    u = np.linalg.eigh(a)[1][:, 0]
    coeff = np.rint(1024*u/max(abs(u)))
    return abs(np.exp(2j*np.pi*np.outer(times, f)) @ coeff)**2 / (coeff @ coeff)


def peaks(ticks, values):
    rank = lambda i: (-values[i], ticks[i].denominator, ticks[i].numerator)
    indices = range(len(ticks))
    high = [i for i in indices if values[i] >= max(values[max(0,i-1):i+2])]
    order = sorted(high, key=rank) + sorted(set(indices)-set(high), key=rank)
    return [ticks[i] for i in order[:2]]


for c, row in zip(clocks(HERE/"additive-panel.tsv"), read_tsv(HERE/"additive-forecasts.tsv"), strict=True):
    ticks = grid(c.q)
    times = np.array(list(map(float, ticks)))
    remaining = set(c.speeds)
    values = np.ones(len(times))
    for name in ("grd6", "product"):
        values *= kernel(c, factor(remaining)[0], times)
        expected = [F(row[name+"_"+k]) for k in ("first", "second")]
        assert peaks(ticks, values) == expected, (c.case, name, peaks(ticks, values), expected)
    print(c.case, "both rankings match")
