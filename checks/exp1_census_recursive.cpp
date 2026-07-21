#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using u64 = std::uint64_t;
using u128 = unsigned __int128;

static std::string decimal(u128 x) {
    if (x == 0) return "0";
    std::string s;
    while (x) { s.push_back(char('0' + x % 10)); x /= 10; }
    std::reverse(s.begin(), s.end());
    return s;
}

struct Hit { u64 m; u128 sigma, denominator, k; u64 gcd; };

int main(int argc, char **argv) {
    if (argc != 2) {
        std::cerr << "usage: exp1_census_recursive LIMIT\n";
        return 2;
    }
    const u64 limit = std::strtoull(argv[1], nullptr, 10);
    if (limit < 1) return 2;

    // This implementation enumerates unique prime-power factorizations; it
    // shares neither factorization state nor traversal order with the
    // segmented sieve implementation.
    std::vector<bool> composite(limit + 1, false);
    std::vector<u64> primes;
    for (u64 p = 3; p <= limit; p += 2) {
        if (composite[p]) continue;
        primes.push_back(p);
        if (p <= limit / p)
            for (u64 q = p * p; q <= limit; q += 2 * p) composite[q] = true;
    }

    u64 processed = 0, positive = 0, sum_sigma = 0, weighted_sigma = 0;
    std::vector<Hit> hits;
    std::function<void(u64, u128, std::size_t)> visit = [&](u64 m, u128 sigma, std::size_t start) {
        ++processed;
        sum_sigma += u64(sigma);
        weighted_sigma += u64(sigma) * m;
        const u128 twice_square = u128(2) * m * m;
        if (sigma < twice_square) {
            ++positive;
            const u128 denominator = twice_square - sigma;
            if (sigma % denominator == 0) {
                const u128 k = sigma / denominator;
                const u64 k_mod_m = m == 1 ? 0 : u64(k % m);
                hits.push_back({m, sigma, denominator, k, std::gcd(m, k_mod_m)});
            }
        }
        for (std::size_t i = start; i < primes.size(); ++i) {
            const u64 p = primes[i];
            if (p > limit / m) break;
            u64 next_m = m;
            u128 p_power = 1, sigma_factor = 1;
            while (p <= limit / next_m) {
                next_m *= p;
                p_power *= p; sigma_factor += p_power;
                p_power *= p; sigma_factor += p_power;
                visit(next_m, sigma * sigma_factor, i + 1);
            }
        }
    };
    visit(1, 1, 0);
    std::sort(hits.begin(), hits.end(), [](const Hit &a, const Hit &b) { return a.m < b.m; });

    std::cout << "{\"implementation\":\"recursive-prime-power-enumeration\",\"limit\":" << limit
              << ",\"odd_processed\":" << processed << ",\"positive_denominator\":" << positive
              << ",\"sum_sigma_mod_2^64\":" << sum_sigma
              << ",\"weighted_sigma_mod_2^64\":" << weighted_sigma
              << ",\"integral_count\":" << hits.size() << "}\n";
    for (const auto &h : hits)
        std::cout << "{\"m\":" << h.m << ",\"sigma_m2\":" << decimal(h.sigma)
                  << ",\"denominator\":" << decimal(h.denominator) << ",\"k\":" << decimal(h.k)
                  << ",\"gcd_m_k\":" << h.gcd << "}\n";
}
