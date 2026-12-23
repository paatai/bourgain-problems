// AUDIT2, check 5: one genuine instance of Theorem 1, checked for every vertex and every colour sequence.
//
// Two colours. For EVERY word w with |w| <= D+1, D = 2h, the exact law of the state S(w) under uniform signs is
// propagated as an integer count vector (total mass 2^{|w|}, so 32-bit integers suffice for |w| <= 31). Checked:
//   * |S_i(w)| <= B on the support                                                      (Lemma 4.1)
//   * 2^{|w|} E|S(w)|^2 = sum over strict prefixes v of 2^{|w|} P(G_v = 1)               (Lemma 4.3)
//   * the minimum of P(G_w = 1) over all w in V, which is a lower bound for the Rademacher-Sidon constant (Prop. 5.1)
// For EVERY colour sequence c_0..c_D (these are the words of length D+1) some colour occurs at least h+1 times, and the
// sum of the x_w over its first h+1 occurrences is the coordinate S_i of the state at the next word (identity (7) of
// [E], tested on small trees in a1/a4 from the definition), so it is bounded by B by the first item.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

static int B, h, D, W, R; // grid [-R,R]^2, R = B
static std::vector<int> r2;
static std::vector<uint32_t> minopen; // by depth
static uint64_t nwords = 0, violations = 0;
static std::vector<uint32_t> law; // (D+2) layers

static void rec(int d, uint64_t sumOpenScaled) {
    // law layer d holds counts with total 2^d; sumOpenScaled = 2^d * sum_{v<w} P(G_v=1)
    uint32_t *a = &law[(size_t)d * W * W];
    uint64_t open = 0, e = 0;
    for (int k = 0; k < W * W; ++k) if (a[k]) {
        e += (uint64_t)a[k] * r2[k];
        if (r2[k] < B * B) open += a[k];
    }
    ++nwords;
    if (e != sumOpenScaled) ++violations;
    if (d <= D) {
        if (open < minopen[d]) minopen[d] = (uint32_t)open;
        for (int j = 0; j < 2; ++j) {
            uint32_t *b = &law[(size_t)(d + 1) * W * W];
            std::memset(b, 0, sizeof(uint32_t) * W * W);
            int step = j == 0 ? 1 : W;
            for (int k = 0; k < W * W; ++k) if (a[k]) {
                if (r2[k] < B * B) {
                    int c = j == 0 ? k % W : k / W;
                    if (c == 0 || c == W - 1) { std::puts("pointwise bound violated"); std::exit(1); }
                    b[k + step] += a[k];
                    b[k - step] += a[k];
                } else b[k] += 2 * a[k];
            }
            rec(d + 1, 2 * (sumOpenScaled + open));
        }
    }
}

int main(int argc, char **argv) {
    h = std::atoi(argv[1]);
    B = std::atoi(argv[2]);
    D = 2 * h;
    R = B; W = 2 * R + 1;
    r2.resize(W * W);
    for (int y = 0; y < W; ++y) for (int x = 0; x < W; ++x) r2[y * W + x] = (x - R) * (x - R) + (y - R) * (y - R);
    law.assign((size_t)(D + 2) * W * W, 0);
    minopen.assign(D + 1, 0xffffffffu);
    law[R * W + R] = 1;
    rec(0, 0);
    double m = 1;
    int at = 0;
    for (int d = 0; d <= D; ++d) { double p = minopen[d] / (double)(uint64_t(1) << d); if (p < m) { m = p; at = d; } }
    std::printf("M=2 h=%d B=%d D=%d: n=%llu vectors, %llu words visited, energy identity violations: %llu\n", h, B, D,
                (unsigned long long)((uint64_t(1) << (D + 1)) - 1), (unsigned long long)nwords, (unsigned long long)violations);
    std::printf("  min over ALL words of P(G_w=1) = %u/2^%d = %.6f  (Markov bound 1-D/B^2 = %.6f)\n", minopen[at], at, m,
                1.0 - (double)D / (B * B));
    std::printf("  so (a) holds with gamma = %.6f, and for every 2-colouring some class contains h+1 = %d vectors whose\n"
                "  sum has sup norm <= %d, i.e. ratio <= %.6f\n", m, h + 1, B, (double)B / (h + 1));
    return violations != 0;
}
