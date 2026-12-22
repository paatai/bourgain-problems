// AUDIT2, check 3 (oracle). Exact Rademacher average of the gated colour-history tree with M = 2 colours, depth D.
//
//   F(l) = E_r sup_{omega} | sum_w l_w r_w x_w(omega) |,   n = 2^{D+1}-1 vertices in heap order
//          (root 0, the children of v are 2v+1 [letter 1] and 2v+2 [letter 2]).
//
// For fixed r the supremum over omega is a dynamic program over the tree: the value of the subtree of v in the state
// S is 0 if |S|_2 >= B (the gate of v and of all its descendants is closed, S no longer moves), and otherwise
//        max_{e = +-1} [ l_v r_v e + value(v1, S + e e_1) + value(v2, S + e e_2) ].
// The two subtrees below the root use disjoint sets of signs, so the average over the 2^n patterns r is computed
// exactly from the 2^{(n-1)/2} patterns of each half by sorting. Integers only in exact mode (T = long long).
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <numeric>
#include <vector>

template <class T> struct Tree {
    int D, B, n;
    const T *l;
    std::vector<int> r;   // current signs
    std::vector<signed char> best; // argmax sign choices along the optimal strategy, filled by trace()
    int depth(int v) const { int d = 0; while (v) { v = (v - 1) / 2; ++d; } return d; }

    T value(int v, int s0, int s1, int d) const {
        if (s0 * s0 + s1 * s1 >= B * B) return T(0);
        T a = l[v] * r[v];
        if (d == D) return a >= 0 ? a : -a;
        T p = a + value(2 * v + 1, s0 + 1, s1, d + 1) + value(2 * v + 2, s0, s1 + 1, d + 1);
        T m = -a + value(2 * v + 1, s0 - 1, s1, d + 1) + value(2 * v + 2, s0, s1 - 1, d + 1);
        return p >= m ? p : m;
    }
    void trace(int v, int s0, int s1, int d, signed char *g) const { // g_w = r_w x_w at an optimal point
        if (s0 * s0 + s1 * s1 >= B * B) return; // zeros
        T a = l[v] * r[v];
        if (d == D) { g[v] = (signed char)((a >= 0 ? 1 : -1) * r[v]); return; }
        T p = a + value(2 * v + 1, s0 + 1, s1, d + 1) + value(2 * v + 2, s0, s1 + 1, d + 1);
        T m = -a + value(2 * v + 1, s0 - 1, s1, d + 1) + value(2 * v + 2, s0, s1 - 1, d + 1);
        int e = p >= m ? 1 : -1;
        g[v] = (signed char)(e * r[v]);
        trace(2 * v + 1, s0 + e, s1, d + 1, g);
        trace(2 * v + 2, s0, s1 + e, d + 1, g);
    }
};

static void subtree(int v, int n, std::vector<int> &out) {
    if (v >= n) return;
    out.push_back(v);
    subtree(2 * v + 1, n, out);
    subtree(2 * v + 2, n, out);
}

template <class T, class Acc>
static Acc average(int D, int B, const T *l, double *grad) {
    const int n = (1 << (D + 1)) - 1;
    std::vector<int> half[2];
    subtree(1, n, half[0]);
    subtree(2, n, half[1]);
    const int m = (int)half[0].size();
    const int64_t K = int64_t(1) << m;
    std::vector<T> P[2], Q[2];
    std::vector<signed char> gP[2], gQ[2];
    for (int h = 0; h < 2; ++h) {
        P[h].resize(K); Q[h].resize(K);
        if (grad) { gP[h].assign(K * n, 0); gQ[h].assign(K * n, 0); }
#pragma omp parallel
        {
            Tree<T> t; t.D = D; t.B = B; t.n = n; t.l = l; t.r.assign(n, 1);
#pragma omp for schedule(static)
            for (int64_t k = 0; k < K; ++k) {
                for (int i = 0; i < m; ++i) t.r[half[h][i]] = (k >> i & 1) ? -1 : 1;
                int a = h == 0 ? 1 : 0, b = h == 0 ? 0 : 1;
                P[h][k] = t.value(half[h][0], a, b, 1);
                Q[h][k] = t.value(half[h][0], -a, -b, 1);
                if (grad) {
                    t.trace(half[h][0], a, b, 1, &gP[h][k * n]);
                    t.trace(half[h][0], -a, -b, 1, &gQ[h][k * n]);
                }
            }
        }
    }
    Acc total = 0;
    if (grad) std::fill(grad, grad + n, 0.0);
    // sum over r0 = +-1 and pairs (a,b): max( l0 r0 + P0[a]+P1[b], -l0 r0 + Q0[a]+Q1[b] )
    for (int side = 0; side < 2; ++side) { // side 0: value (and gradient of half 0); side 1: gradient of half 1 only
        if (side == 1 && !grad) break;
        std::vector<int64_t> ord(K);
        std::iota(ord.begin(), ord.end(), 0);
        const int o = 1 - side;
        std::vector<T> dl(K);
        for (int64_t k = 0; k < K; ++k) dl[k] = P[o][k] - Q[o][k];
        std::sort(ord.begin(), ord.end(), [&](int64_t x, int64_t y) { return dl[x] < dl[y]; });
        std::vector<T> sorted(K);
        std::vector<Acc> preQ(K + 1, 0), sufP(K + 1, 0);
        for (int64_t k = 0; k < K; ++k) sorted[k] = dl[ord[k]];
        for (int64_t k = 0; k < K; ++k) preQ[k + 1] = preQ[k] + (Acc)Q[o][ord[k]];
        for (int64_t k = K; k-- > 0;) sufP[k] = sufP[k + 1] + (Acc)P[o][ord[k]];
        for (int s = -1; s <= 1; s += 2) {
            for (int64_t a = 0; a < K; ++a) {
                T c = 2 * l[0] * s + P[side][a] - Q[side][a];
                // plus is chosen iff c + dl >= 0
                int64_t idx = std::lower_bound(sorted.begin(), sorted.end(), (T)-c) - sorted.begin();
                if (side == 0) {
                    total += (Acc)(l[0] * s + P[side][a]) * (Acc)(K - idx) + sufP[idx];
                    total += (Acc)(-l[0] * s + Q[side][a]) * (Acc)idx + preQ[idx];
                    if (grad) grad[0] += s * ((double)(K - idx) - (double)idx);
                }
                if (grad) {
                    double wp = (double)(K - idx), wq = (double)idx;
                    const signed char *gp = &gP[side][a * n], *gq = &gQ[side][a * n];
                    for (int v : half[side]) grad[v] += wp * gp[v] + wq * gq[v];
                }
            }
        }
    }
    if (grad) { double N = 2.0 * (double)K * (double)K; for (int v = 0; v < n; ++v) grad[v] /= N; }
    return total;
}

extern "C" {
// exact: returns the integer sum over all 2^n patterns r (the average is this divided by 2^n)
long long exact_sum(int D, int B, const long long *l) { return average<long long, long long>(D, B, l, nullptr); }
double real_avg(int D, int B, const double *l, double *grad) {
    double t = average<double, double>(D, B, l, grad);
    int n = (1 << (D + 1)) - 1; int m = (n - 1) / 2;
    return t / (2.0 * (double)(int64_t(1) << m) * (double)(int64_t(1) << m));
}
}
