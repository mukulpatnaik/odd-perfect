#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using u64 = std::uint64_t;
using u128 = unsigned __int128;

static std::string decimal(u128 x) {
    if (x == 0) return "0";
    std::string s;
    while (x) {
        s.push_back(char('0' + x % 10));
        x /= 10;
    }
    std::reverse(s.begin(), s.end());
    return s;
}

struct Hit { u64 m; u128 sigma, denominator, k; u64 gcd; };

int main(int argc, char **argv) {
    if (argc != 2) {
        std::cerr << "usage: exp1_census_segmented LIMIT\n";
        return 2;
    }
    const u64 limit = std::strtoull(argv[1], nullptr, 10);
    if (limit < 1) return 2;

    u64 root = 1;
    while ((root + 1) <= limit / (root + 1)) ++root;
    std::vector<bool> composite(root + 1, false);
    std::vector<u64> primes;
    for (u64 p = 3; p <= root; p += 2) {
        if (composite[p]) continue;
        primes.push_back(p);
        if (p <= root / p)
            for (u64 q = p * p; q <= root; q += 2 * p) composite[q] = true;
    }

    constexpr u64 ODDS_PER_BLOCK = 1'000'000;
    u64 processed = 0, positive = 0, sum_sigma = 0, weighted_sigma = 0;
    std::vector<Hit> hits;
    for (u64 lo = 1; lo <= limit;) {
        u64 hi = lo + 2 * (ODDS_PER_BLOCK - 1);
        if (hi < lo || hi > limit) hi = (limit & 1) ? limit : limit - 1;
        const std::size_t size = std::size_t((hi - lo) / 2 + 1);
        std::vector<u64> remainder(size);
        std::vector<u128> sigma(size, 1);
        for (std::size_t i = 0; i < size; ++i) remainder[i] = lo + 2 * i;

        for (u64 p : primes) {
            if (p > hi / p) break;
            u64 first = ((lo + p - 1) / p) * p;
            if ((first & 1) == 0) first += p;
            for (u64 n = first; n <= hi; n += 2 * p) {
                std::size_t i = std::size_t((n - lo) / 2);
                if (remainder[i] % p) continue;
                unsigned e = 0;
                do { remainder[i] /= p; ++e; } while (remainder[i] % p == 0);
                u128 term = 1, power = 1;
                for (unsigned j = 0; j < 2 * e; ++j) { power *= p; term += power; }
                sigma[i] *= term;
            }
        }

        for (std::size_t i = 0; i < size; ++i) {
            const u64 m = lo + 2 * i;
            if (remainder[i] > 1) {
                u128 p = remainder[i];
                sigma[i] *= p * p + p + 1;
            }
            ++processed;
            sum_sigma += u64(sigma[i]);
            weighted_sigma += u64(sigma[i]) * m;
            const u128 twice_square = u128(2) * m * m;
            if (sigma[i] >= twice_square) continue;
            ++positive;
            const u128 denominator = twice_square - sigma[i];
            if (sigma[i] % denominator) continue;
            const u128 k = sigma[i] / denominator;
            const u64 k_mod_m = m == 1 ? 0 : u64(k % m);
            hits.push_back({m, sigma[i], denominator, k, std::gcd(m, k_mod_m)});
        }
        if (hi == ((limit & 1) ? limit : limit - 1)) break;
        lo = hi + 2;
    }

    std::cout << "{\"implementation\":\"segmented-factor-sieve\",\"limit\":" << limit
              << ",\"odd_processed\":" << processed << ",\"positive_denominator\":" << positive
              << ",\"sum_sigma_mod_2^64\":" << sum_sigma
              << ",\"weighted_sigma_mod_2^64\":" << weighted_sigma
              << ",\"integral_count\":" << hits.size() << "}\n";
    for (const auto &h : hits)
        std::cout << "{\"m\":" << h.m << ",\"sigma_m2\":" << decimal(h.sigma)
                  << ",\"denominator\":" << decimal(h.denominator) << ",\"k\":" << decimal(h.k)
                  << ",\"gcd_m_k\":" << h.gcd << "}\n";
}
