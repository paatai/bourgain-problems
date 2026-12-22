/* Auditor's own code (not derived from the constructor's scripts).
 *
 * Exact values of S_M(l) = sum_{b in (Z/M)^n, q(b) = 0 mod M} e(l.b/M),  q(b) = a_1 b_1^2 + ... + a_n b_n^2,
 * for every l in (Z/M)^n, by COUNTING (no Gauss sums, no floating point).
 *
 * For fixed l let c_t = #{ b : q(b) = 0, l.b = t mod M }.  The zero set is invariant under b -> ub (u a unit), so
 * c_t depends only on gcd(t,M).  With c'_g = c_g for g | M (c'_M = c_0) and the Ramanujan sum
 * sum_{t : gcd(t,M)=g} e(t/M) = mu(M/g) this gives the integer
 *        S_M(l) = sum_{g | M} mu(M/g) c'_g .
 * The invariance of c_t is itself checked (flag "full").
 *
 * The counts c_t come from the joint distribution of ( sum a_i b_i^2 , sum l_i b_i ) mod M, built up one coordinate at a
 * time (prefixes are shared).  l_i -> -l_i and permutations of coordinates with equal a_i do not change S_M(l); so l runs over
 * representatives with weights.
 *
 * usage: exact_sums n M full a_1 ... a_n
 * output: lines  "S multiplicity"  (all values of S_M(l), with the number of l), preceded by a header with N_M.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef int64_t i64;
#define MAXN 10
static int n, M, full, a[MAXN], allequal;
static i64 *dist[MAXN + 1];
static int l[MAXN];
static int ndiv, dv[64], mu_[64];

static int mobius(int m) {
    int r = 1;
    for (int p = 2; p * p <= m; p++)
        if (m % p == 0) {
            m /= p;
            if (m % p == 0) return 0;
            r = -r;
        }
    if (m > 1) r = -r;
    return r;
}
static int gcd(int x, int y) { return y ? gcd(y, x % y) : x; }

#define HS (1 << 16)
static i64 hkey[HS];
static i64 hval[HS];
static char hused[HS];
static void add(i64 key, i64 w) {
    uint64_t h = (uint64_t)key * 11400714819323198485ull;
    int i = (int)(h >> 48) & (HS - 1);
    while (hused[i] && hkey[i] != key) i = (i + 1) & (HS - 1);
    hused[i] = 1;
    hkey[i] = key;
    hval[i] += w;
}

static i64 fact[MAXN + 1];

static i64 weight(void) {
    i64 w = 1;
    for (int i = 0; i < n; i++)
        if ((2 * l[i]) % M != 0) w *= 2;
    if (allequal) {
        w *= fact[n];
        int run = 1;
        for (int i = 1; i < n; i++) {
            if (l[i] == l[i - 1]) run++;
            else { w /= fact[run]; run = 1; }
        }
        w /= fact[run];
    }
    return w;
}

static i64 total_l = 0;

static void leaf(void) {
    /* last coordinate: c_t = sum_x dist[n-1][ -a x^2 ][ t - l x ] */
    const i64 *D = dist[n - 1];
    int an = a[n - 1], ln = l[n - 1];
    i64 S = 0, cg[64];
    for (int d = 0; d < ndiv; d++) {
        int t = dv[d] % M;
        i64 c = 0;
        for (int x = 0; x < M; x++) {
            int r = (int)((((i64)-an * x) % M * x) % M);
            if (r < 0) r += M;
            int u = (t - ln * x) % M;
            if (u < 0) u += M;
            c += D[(size_t)r * M + u];
        }
        cg[d] = c;
        S += mu_[d] * c;
    }
    if (full) {
        for (int t = 0; t < M; t++) {
            i64 c = 0;
            for (int x = 0; x < M; x++) {
                int r = (int)((((i64)-an * x) % M * x) % M);
                if (r < 0) r += M;
                int u = (t - ln * x) % M;
                if (u < 0) u += M;
                c += D[(size_t)r * M + u];
            }
            int g = gcd(t, M);
            int d = 0;
            while (dv[d] != g) d++;
            if (c != cg[d]) { fprintf(stderr, "INVARIANCE FAILS\n"); exit(1); }
        }
    }
    i64 w = weight();
    total_l += w;
    add(S, w);
}

static void rec(int j) {
    int lo = (allequal && j > 0) ? l[j - 1] : 0;
    for (int v = lo; v <= M / 2; v++) {
        l[j] = v;
        if (j == n - 1) { leaf(); continue; }
        const i64 *D = dist[j];
        i64 *E = dist[j + 1];
        memset(E, 0, sizeof(i64) * (size_t)M * M);
        for (int x = 0; x < M; x++) {
            int q = (int)(((i64)a[j] * x % M) * x % M);
            if (q < 0) q += M;
            int sh = v * x % M;
            for (int r = 0; r < M; r++) {
                int r2 = r + q; if (r2 >= M) r2 -= M;
                const i64 *Dr = D + (size_t)r * M;
                i64 *Er = E + (size_t)r2 * M;
                for (int t = 0; t < M - sh; t++) Er[t + sh] += Dr[t];
                for (int t = M - sh; t < M; t++) Er[t + sh - M] += Dr[t];
            }
        }
        rec(j + 1);
    }
}

int main(int argc, char **argv) {
    n = atoi(argv[1]); M = atoi(argv[2]); full = atoi(argv[3]);
    allequal = 1;
    for (int i = 0; i < n; i++) { a[i] = atoi(argv[4 + i]); if (a[i] != a[0]) allequal = 0; }
    fact[0] = 1; for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i;
    for (int g = 1; g <= M; g++) if (M % g == 0) { dv[ndiv] = g; mu_[ndiv] = mobius(M / g); ndiv++; }
    for (int j = 0; j <= n; j++) dist[j] = calloc((size_t)M * M, sizeof(i64));
    dist[0][0] = 1;
    /* N_M by direct convolution of the distribution of a_i x^2 */
    i64 *P = calloc(M, sizeof(i64)), *Q = calloc(M, sizeof(i64));
    P[0] = 1;
    for (int j = 0; j < n; j++) {
        memset(Q, 0, sizeof(i64) * M);
        for (int x = 0; x < M; x++) {
            int q = (int)(((i64)a[j] * x % M) * x % M); if (q < 0) q += M;
            for (int r = 0; r < M; r++) Q[(r + q) % M] += P[r];
        }
        i64 *T = P; P = Q; Q = T;
    }
    rec(0);
    printf("# n=%d M=%d N=%lld total_l=%lld\n", n, M, (long long)P[0], (long long)total_l);
    for (int i = 0; i < HS; i++) if (hused[i]) printf("%lld %lld\n", (long long)hkey[i], (long long)hval[i]);
    return 0;
}
