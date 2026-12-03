// Independent exhaustive check at a single denominator. Normalize the anchor to 1.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>

constexpr int q = 896;
constexpr int last_tick = q / 2;
constexpr int words = last_tick / 64 + 1;
using Mask = std::array<std::uint64_t, words>;
using Role = std::array<Mask, 32>;

Mask clear_positions(int speed) {
    Mask result{};
    for (int j = 1; j <= last_tick; ++j) {
        const int phase = (speed * j) % q;
        if (std::min(phase, q - phase) >= 157)
            result[j / 64] |= std::uint64_t{1} << (j % 64);
    }
    return result;
}

int main() {
    // After multiplying speeds by the inverse of the original anchor, which
    // is 3 modulo 28, the other five residues are multiplied by 19 modulo 28.
    const std::array<int, 5> residues{4, 24, 11, 14, 10};
    const Mask anchor = clear_positions(1);
    std::array<Role, 5> roles{};
    for (int role = 0; role < 5; ++role)
        for (int lift = 0; lift < 32; ++lift)
            roles[role][lift] = clear_positions((19 * residues[role]) % 28 + 28 * lift);

    std::uint64_t checked = 0;
    for (const Mask &a : roles[0])
        for (const Mask &b : roles[1])
            for (const Mask &c : roles[2])
                for (const Mask &d : roles[3]) {
                    Mask common{};
                    for (int k = 0; k < words; ++k)
                        common[k] = anchor[k] & a[k] & b[k] & c[k] & d[k];
                    for (const Mask &e : roles[4]) {
                        int k = 0;
                        while (k < words && (common[k] & e[k]) == 0)
                            ++k;
                        if (k == words) {
                            std::cerr << "Uncovered normalized lift at row " << checked << '\n';
                            return 1;
                        }
                        ++checked;
                    }
                }
    std::cout << checked << " normalized lifts clear 157/896 on the fixed grid.\n";
    return checked == 33554432 ? 0 : 1;
}
