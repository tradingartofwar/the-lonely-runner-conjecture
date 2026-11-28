// Exact comparison of two periodic blocked-time sets. See FIVE_CHAINS.md.
#include <algorithm>
#include <cstdint>
#include <numeric>
#include <vector>

using Int = std::int64_t;
using Wide = __int128_t;
using Record = void (*)(Int, Int, Int);

static Int ceil_ratio(Wide n, Wide d) {
    return static_cast<Int>((n + d - 1) / d);
}

// The Python caller supplies disjoint intervals on grids D and M, with D | M.
// Each interval list starts at zero and ends at the period, so the first and
// last runs join into a single circular component. In list mode emit(p,q,v)
// records every reduced scale pair below the target. In minimum mode the
// current certificate can decrease, which shortens subsequent searches.
extern "C" Int scan_overlap(Int D, const Int* left, const Int* right, Int count,
                            Int M, const Int* core_left, const Int* core_right, Int runs,
                            Int units, Int target, Record emit) {
    if (D <= 0 || M % D || !count || !runs || left[0] || core_left[0] ||
        right[count-1] != D || core_right[runs-1] != M) return -1;
    if (target <= 0) return target;
    Int N = 0, K = 0;
    for (Int i = 0; i < count; ++i) N += right[i] - left[i];
    for (Int i = 0; i < runs; ++i) K += core_right[i] - core_left[i];

    const Int den = M * D, base = K * N, factor = M / D;
    Wide gap = Wide(base) * units - Wide(target) * den;
    if (gap <= 0) return -1;
    Int best = target;
    const Int end_q = ceil_ratio(Wide(count - 1) * K * units * D, gap);
    std::vector<Int> height(D), prefix(D + 1);
    for (Int q = 1; q < end_q; ++q) {
        // Count shifted q-grid hits by changes at the endpoints' remainders.
        std::fill(height.begin(), height.end(), 0);
        Int hits = 0, min_hits = q;
        for (Int j = 0; j < count; ++j) {
            const Int l = q * left[j], r = q * right[j];
            hits += r/D - l/D;
            ++height[l%D];
            --height[r%D];
        }
        prefix[0] = 0;
        for (Int j = 0; j < D; ++j) {
            hits += height[j];
            min_hits = std::min(min_hits, hits);
            height[j] = D * hits - q * N;
            prefix[j+1] = prefix[j] + height[j];
        }
        if (prefix[D] != 0) return -1;
        const Int threshold = emit ? target : best;
        if (Wide(min_hits) * K * units >= Wide(threshold) * q * M) continue;
        gap = Wide(base) * units - Wide(threshold) * den;
        const auto bounds = std::minmax_element(prefix.begin(), prefix.end());
        const Int oscillation = *bounds.second - *bounds.first;
        const Int end_p = ceil_ratio(Wide(runs - 1) * oscillation * units * M,
                                     Wide(q) * D * gap);
        // The periodic primitive of the centered counts, multiplied by D*M.
        auto primitive = [&](Int x) {
            const Int cell = x / factor;
            return factor * prefix[cell] + (x % factor) * height[cell];
        };
        for (Int p = 1; p < end_p; ++p) {
            if (std::gcd(p,q) != 1) continue;
            Wide correction = 0;
            for (Int j = 0; j < runs; ++j) {
                correction += primitive(p * core_right[j] % M)
                              - primitive(p * core_left[j] % M);
            }
            const Wide numerator = (Wide(p) * q * base + correction) * units;
            if (numerator < 0) return -1;
            const Int value = static_cast<Int>(numerator / (Wide(p) * q * den));
            if (value < target && emit) emit(p, q, value);
            best = std::min(best, value);
        }
    }
    return best;
}
