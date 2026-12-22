// Independent check for D = 8 that does not use the witness construction at all.
// F_8 is typed out from the recursion, points X are random integers mod 2q (q prime),
// theta = pi X / q, and each pattern is read off by exact 64-bit integer arithmetic.
// Stops when all 2^20 patterns have been seen.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <array>

static uint64_t state = 20261222ULL;
static uint64_t next64() {
    uint64_t z = (state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

int main() {
    std::vector<std::vector<int>> E = {{1}};
    for (int r = 1; r < 8; r *= 2) {
        std::vector<std::vector<int>> F;
        for (int s : {1, -1})
            for (auto& a : E) {
                std::vector<int> f = a;
                for (int t : a) f.push_back(s * t);
                F.push_back(f);
            }
        for (int i = 0; i < r; i++) {
            std::vector<int> f(2 * r, 0);
            f[i] = 1;
            F.push_back(f);
        }
        E = F;
    }
    const int n = (int)E.size();
    const int64_t q = 1000003;
    std::vector<uint32_t> count(1u << n, 0);
    uint64_t samples = 0, zeros = 0;
    uint32_t found = 0;
    const uint64_t cap = 400000000ULL;
    while (found < (1u << n) && samples < cap) {
        std::array<int64_t, 8> X;
        for (auto& x : X) x = (int64_t)(next64() % (uint64_t)(2 * q));
        samples++;
        uint32_t p = 0;
        bool zero = false;
        for (int i = 0; i < n; i++) {
            int64_t m = 16 * q;  // even multiple of q: keeps m >= 0, parity of floor unchanged
            for (int j = 0; j < 8; j++) m += E[i][j] * X[j];
            if (m < 0) { std::puts("range error"); return 2; }
            if (m % q == 0) { zero = true; break; }
            p |= (uint32_t)((m / q) & 1) << i;
        }
        if (zero) { zeros++; continue; }
        if (count[p]++ == 0) found++;
    }
    std::printf("|F_8| = %d, random points used: %llu (discarded with a vanishing sine: %llu)\n", n,
                (unsigned long long)samples, (unsigned long long)zeros);
    std::printf("distinct patterns found: %u of %u\n", found, 1u << n);
    return found == (1u << n) ? 0 : 1;
}
