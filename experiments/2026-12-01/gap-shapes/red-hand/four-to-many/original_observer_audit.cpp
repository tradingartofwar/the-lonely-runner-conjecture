// Independent exact audit for an original observer on the 14 + 3 clock.
// Any 13 old magnitudes from [1,24] are permitted, and three additional
// integer relative speeds have no magnitude bound. The fixed ruler is 1/17.
//
// Build: g++ -O3 -std=c++17 original_observer_audit.cpp -o audit
// Run:   ./audit            (original span-24 audit)
//        ./audit --span26   (both bounded-magnitude lemmas for span 26)
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string_view>
#include <limits>
#include <utility>
#include <vector>

namespace {

constexpr int hand_count = 17;
constexpr int max_denominator = 84;
using Mask = std::uint64_t;
using Flags = std::vector<unsigned char>;
using Partition = std::vector<std::pair<Mask, std::vector<int>>>;

int cardinality(Mask mask) {
    return __builtin_popcountll(mask);
}

struct Center {
    int numerator;
    int denominator;
};

// Can at most 'budget' old magnitudes meet every obstruction mask? Each
// branch fixes whether one chosen old magnitude belongs to the hitting set.
bool can_hit_all(std::vector<Mask> masks, int budget) {
    while (!masks.empty()) {
        Mask forced = 0;
        for (Mask mask : masks) {
            if (mask == 0) {
                return false;
            }
            if ((mask & (mask - 1)) == 0) {
                forced |= mask;
            }
        }
        if (forced == 0) {
            break;
        }

        budget -= cardinality(forced);
        if (budget < 0) {
            return false;
        }
        auto met = [forced](Mask mask) { return (mask & forced) != 0; };
        masks.erase(std::remove_if(masks.begin(), masks.end(), met), masks.end());
    }

    if (masks.empty()) {
        return true;
    }
    if (budget == 0) {
        return false;
    }
    if (static_cast<int>(masks.size()) <= budget) {
        return true;  // Choose one member of each nonempty mask.
    }

    Mask disjoint_union = 0;
    int disjoint_count = 0;
    std::array<int, std::numeric_limits<Mask>::digits> priority{};
    for (Mask mask : masks) {
        if ((mask & disjoint_union) == 0) {
            disjoint_union |= mask;
            ++disjoint_count;
        }
        // Weight smaller masks more heavily when selecting a branching bit.
        const int weight = 1024 / cardinality(mask);
        for (Mask bits = mask; bits != 0; bits &= bits - 1) {
            priority[__builtin_ctzll(bits)] += weight;
        }
    }
    if (disjoint_count > budget) {
        return false;
    }

    const auto best = std::max_element(priority.begin(), priority.end());
    const Mask selected = Mask{1} << (best - priority.begin());
    std::vector<Mask> with_selected;
    std::vector<Mask> without_selected;
    for (Mask mask : masks) {
        if ((mask & selected) == 0) {
            with_selected.push_back(mask);
        }
        without_selected.push_back(mask & ~selected);
    }
    return can_hit_all(std::move(with_selected), budget - 1)
        || can_hit_all(std::move(without_selected), budget);
}

class UniformWindowAudit {
public:
    UniformWindowAudit(int maximum_speed, int budget)
        : maximum_speed_(maximum_speed), budget_(budget) {
        for (int q = 2; q <= max_denominator; ++q) {
            for (int j = 1; 2 * j <= q; ++j) {
                if (std::gcd(j, q) == 1) {
                    centers_.push_back({j, q});
                }
            }
        }
    }

    // Find a common lower bound on window width. The choice of center is
    // allowed to depend on the old lineup and on the conditioned opponents.
    int inverse_width(const std::vector<int>& fixed_speeds) {
        for (int scale : {220, 260, 320, 380, 440, 500, 580, 660,
                          800, 1000, 1400, 2000, 3000, 5000}) {
            if (certifies_all(fixed_speeds, scale)) {
                return scale;
            }
        }
        throw std::runtime_error("No uniform positive-width certificate.");
    }

    bool certifies_all(const std::vector<int>& fixed_speeds, int scale) {
        std::vector<const Flags*> flags;
        for (int speed : fixed_speeds) {
            flags.push_back(&passing_centers(speed, scale));
        }

        std::vector<Mask> necessary_masks;
        for (const auto& [mask, indices] : centers_by_old_mask(scale)) {
            // Hitting an existing subset automatically hits this superset.
            const bool redundant = std::any_of(
                necessary_masks.begin(), necessary_masks.end(),
                [mask](Mask existing) { return (existing & mask) == existing; });
            if (redundant) {
                continue;
            }

            for (int index : indices) {
                const bool fixed_pass = std::all_of(
                    flags.begin(), flags.end(),
                    [index](const Flags* passed) { return (*passed)[index] != 0; });
                if (fixed_pass) {
                    if (mask == 0) {
                        return true;
                    }
                    necessary_masks.push_back(mask);
                    break;  // All centers in this group have the same old mask.
                }
            }
        }
        return !can_hit_all(std::move(necessary_masks), budget_);
    }

private:
    const int maximum_speed_;
    const int budget_;
    std::vector<Center> centers_;
    std::map<int, Partition> partitions_;
    std::map<std::pair<int, int>, Flags> pass_cache_;

    // At scale zero test the single rational time j/q. At positive scale,
    // reserve worst-case phase travel speed/(2*scale) on either side.
    static bool safe(int speed, int scale, Center center) {
        const auto [j, q] = center;
        const int residue = (speed * j) % q;
        const int slack = hand_count * std::min(residue, q - residue) - q;
        if (scale == 0) {
            return slack >= 0;
        }
        return 2LL * scale * slack >= 1LL * hand_count * speed * q;
    }

    const Flags& passing_centers(int speed, int scale) {
        auto [entry, inserted] = pass_cache_.try_emplace({speed, scale});
        if (inserted) {
            Flags& flags = entry->second;
            flags.reserve(centers_.size());
            for (Center center : centers_) {
                flags.push_back(safe(speed, scale, center));
            }
        }
        return entry->second;
    }

    const Partition& centers_by_old_mask(int scale) {
        auto [entry, inserted] = partitions_.try_emplace(scale);
        if (!inserted) {
            return entry->second;
        }

        std::map<Mask, std::vector<int>> grouped;
        for (int i = 0; i < static_cast<int>(centers_.size()); ++i) {
            Mask mask = 0;
            for (int speed = 1; speed <= maximum_speed_; ++speed) {
                if (!safe(speed, scale, centers_[i])) {
                    mask |= Mask{1} << (speed - 1);
                }
            }
            grouped[mask].push_back(i);
        }
        Partition& partition = entry->second;
        for (auto& [mask, indices] : grouped) {
            partition.emplace_back(mask, std::move(indices));
        }
        auto order = [](const auto& left, const auto& right) {
            return std::make_pair(cardinality(left.first), left.first)
                 < std::make_pair(cardinality(right.first), right.first);
        };
        std::sort(partition.begin(), partition.end(), order);
        return partition;
    }
};

int audit_three(int maximum_speed) {
    UniformWindowAudit audit(maximum_speed, 13);
    const int root_scale = audit.inverse_width({});
    std::int64_t singles = 0, pairs = 0, triples = 0;

    // With r remaining opponents, their combined bad length is at most
    // 2r*W/17 + 2r/(17*smallest). Here W = 1/scale. Above each cutoff
    // some of the whole window survives, for every old lineup.
    for (int a = 1; a <= 6 * root_scale / (hand_count - 6); ++a) {
        ++singles;
        const int first_scale = audit.inverse_width({a});
        for (int b = a + 1; b <= 4 * first_scale / (hand_count - 4); ++b) {
            ++pairs;
            const int second_scale = audit.inverse_width({a, b});
            // Equality suffices: a closed segment of width 2/(17*c)
            // cannot be hidden in a single open bad band of that width.
            for (int c = b + 1; hand_count * c < 2 * second_scale; ++c) {
                ++triples;
                if (!audit.certifies_all({a, b, c}, 0)) {
                    std::cerr << "Inconclusive triple: " << a << ", " << b
                              << ", " << c << '\n';
                    return 1;
                }
            }
        }
    }

    std::cout << "Denominator " << max_denominator << ", width 1/"
              << root_scale << ", branches " << singles << ' ' << pairs
              << ' ' << triples << '\n';
    return 0;
}

int audit_two() {
    UniformWindowAudit audit(34, 14);
    const int root_scale = audit.inverse_width({});
    int singles = 0, pairs = 0;
    for (int a = 1; a <= 4 * root_scale / (hand_count - 4); ++a) {
        ++singles;
        const int first_scale = audit.inverse_width({a});
        for (int b = a + 1; hand_count * b < 2 * first_scale; ++b) {
            ++pairs;
            if (!audit.certifies_all({a, b}, 0)) {
                std::cerr << "Inconclusive pair: " << a << ", " << b << '\n';
                return 1;
            }
        }
    }
    std::cout << "Denominator " << max_denominator << ", width 1/" << root_scale
              << ", branches " << singles << ' ' << pairs << '\n';
    return 0;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc == 1) {
        return audit_three(24);
    }
    if (argc == 2 && std::string_view(argv[1]) == "--span26") {
        return audit_two() == 0 ? audit_three(26) : 1;
    }
    std::cerr << "Usage: audit [--span26]\n";
    return 2;
}
