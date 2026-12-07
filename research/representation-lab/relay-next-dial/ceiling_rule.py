import math
from fractions import Fraction as F
def logRh_gp_kap(speeds, N, tf):
    CN = math.cos(2.0 * math.pi / N)
    lr = gp = kap = 0.0
    for v in speeds:
        ang = 2.0 * math.pi * v * tf
        c = math.cos(ang)
        gap = CN - c
        if gap <= 1e-15:
            return None
        s = math.sin(ang)
        lr += math.log(gap)
        gp += 2.0 * math.pi * v * s / gap
        kap += 4.0 * math.pi * math.pi * v * v * (1.0 - CN * c) / (gap * gap)
    return lr, gp, kap
def sigma_h(speeds, N, t, steps=5):
    h = F(1, N)
    max_step = 1.0 / (N * max(speeds))
    dirs = set()
    for v in speeds:
        p = (v * t) % 1
        if p == h:
            dirs.add(1)
        elif p == 1 - h:
            dirs.add(-1)
    if len(dirs) == 2:
        return 0.0, float(t), 0, 0
    x = float(t)
    evals = 0
    if len(dirs) == 1:
        d = next(iter(dirs))
        delta = 0.25 * max_step
        while delta > 1e-14:
            evals += 1
            cur = logRh_gp_kap(speeds, N, x + d * delta)
            if cur is not None:
                x = x + d * delta
                break
            delta *= 0.5
        else:
            return 0.0, x, 0, evals
    else:
        evals += 1
        cur = logRh_gp_kap(speeds, N, x)
        if cur is None:
            return 0.0, x, 0, evals
    lr, gp, kap = cur
    accepted = 0
    for _ in range(steps):
        step = max(-max_step, min(max_step, gp / kap))
        alpha = 1.0
        for _ in range(25):
            evals += 1
            nxt = logRh_gp_kap(speeds, N, x + alpha * step)
            if nxt is not None and nxt[0] > lr:
                x = x + alpha * step
                lr, gp, kap = nxt
                accepted += 1
                break
            alpha *= 0.5
        else:
            break
    return 1.0 / math.sqrt(kap), x, accepted, evals
