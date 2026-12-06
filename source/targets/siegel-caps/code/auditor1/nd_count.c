// AUDITOR1: exact N_5(lam) with full classification, written independently of code/killer/ncount.c.
//
//   F = {x in Z^5 : |x|^2 = lam},  rho^2 = lam^{1/4};  x ~ y iff |x-y|^2 < rho^2 iff s = |x-y|^2 has s^4 < lam.
//   N_5 = #{(x^1..x^4) in F^4 pairwise ~}.  T_k = #{k-tuples of pairwise distinct, pairwise ~ points}.
//   T_4 is split by rank (4,3,2), T_3 by rank (3,2).  The program checks N_5 = T_4 + 6 T_3 + 7 T_2 + T_1.
//
// For every rank-4 4-tuple it records the reduced Gram matrix of (x^1, y^2, y^3, y^4), y^i = x^i - x^1,
//   key (a2,a3,a4,G23,G24,G34), a_i = |y^i|^2/2, G_ij = y^i.y^j.
// The number of tuples with a given key is exactly A(I_5,T) for that T (Lemma 3.3 of CONSTRUCTOR.md: the map
// tuple -> X = [x^1|y^2|y^3|y^4] is a bijection onto {X : X^T X = T} for T in the exact box). The table is
// written to a file for gram_table.py.
//
// mode "full": every x in F.  mode "orbit": representatives 0 <= x_1 <= ... <= x_5 weighted by the orbit size
// under signed permutations (all counted quantities are invariant).  Both modes are run on small lam and must agree.
//
// Build: gcc -O3 -march=native -fopenmp nd_count.c -o nd_count
// Run:   ./nd_count full|orbit lam [gram_table_file]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

typedef long long ll;

static ll LAM;
static int SMAX, AMAX, GMAX, NH;
static int *HV;   // NH x 5
static int *HN;   // norms
static ll *GT;    // Gram table, dense
static size_t GTSIZE;

static size_t gkey(int a2, int a3, int a4, int g23, int g24, int g34) {
    size_t W = 2 * GMAX + 1;
    return ((((((size_t)(a2 - 1) * AMAX + (a3 - 1)) * AMAX + (a4 - 1)) * W + (g23 + GMAX)) * W + (g24 + GMAX)) * W
            + (g34 + GMAX));
}

// rank of k vectors in Z^5 (rows), exact Bareiss elimination in __int128
static int rank_rows(ll v[][5], int k) {
    __int128 a[4][5];
    for (int i = 0; i < k; i++)
        for (int j = 0; j < 5; j++) a[i][j] = v[i][j];
    int r = 0;
    __int128 prev = 1;
    for (int c = 0; c < 5 && r < k; c++) {
        int piv = -1;
        for (int i = r; i < k; i++)
            if (a[i][c] != 0) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != r)
            for (int j = 0; j < 5; j++) { __int128 t = a[r][j]; a[r][j] = a[piv][j]; a[piv][j] = t; }
        for (int i = r + 1; i < k; i++) {
            for (int j = c + 1; j < 5; j++) a[i][j] = (a[r][c] * a[i][j] - a[i][c] * a[r][j]) / prev;
            a[i][c] = 0;
        }
        prev = a[r][c];
        r++;
    }
    return r;
}

static ll orbit_weight(const int *x) {
    // x is sorted nondecreasing and nonnegative
    static const ll fact[6] = {1, 1, 2, 6, 24, 120};
    ll o = 120;
    int i = 0;
    while (i < 5) {
        int j = i;
        while (j < 5 && x[j] == x[i]) j++;
        o /= fact[j - i];
        i = j;
    }
    for (i = 0; i < 5; i++) if (x[i]) o *= 2;
    return o;
}

typedef struct {
    ll T1, T2, T3r3, T3r2, T4r4, T4r3, T4r2, N5;
} Cnt;

static void process(const int *x, ll w, Cnt *c) {
    int nb[4096];
    int n = 0;
    for (int t = 0; t < NH; t++) {
        const int *h = HV + 5 * t;
        int dot = x[0] * h[0] + x[1] * h[1] + x[2] * h[2] + x[3] * h[3] + x[4] * h[4];
        if (2 * dot + HN[t] == 0) {
            if (n >= 4096) { fprintf(stderr, "neighbour overflow\n"); exit(1); }
            nb[n++] = t;
        }
    }
    // index 0 = x itself (h = 0), indices 1..n = neighbours
    int m = n + 1;
    static __thread unsigned char C[4097][4097 / 8 + 1];
    int hv[4097][5];
    for (int j = 0; j < 5; j++) hv[0][j] = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < 5; j++) hv[i + 1][j] = HV[5 * nb[i] + j];
    for (int i = 0; i < m; i++)
        for (int j = 0; j < m; j++) {
            int s = 0;
            for (int q = 0; q < 5; q++) { int d = hv[i][q] - hv[j][q]; s += d * d; }
            if (s <= SMAX) C[i][j >> 3] |= (1 << (j & 7)); else C[i][j >> 3] &= ~(1 << (j & 7));
        }
#define CL(i, j) ((C[i][(j) >> 3] >> ((j) & 7)) & 1)
    c->T1 += w;
    c->T2 += w * n;
    ll N5 = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < m; j++) {
            if (!CL(i, j)) continue;
            for (int k = 0; k < m; k++)
                if (CL(i, k) && CL(j, k)) N5++;
        }
    c->N5 += w * N5;
    for (int i = 1; i < m; i++)
        for (int j = 1; j < m; j++) {
            if (i == j || !CL(i, j)) continue;
            ll v[4][5];
            for (int q = 0; q < 5; q++) { v[0][q] = x[q]; v[1][q] = hv[i][q]; v[2][q] = hv[j][q]; }
            int r3 = rank_rows(v, 3);
            if (r3 == 3) c->T3r3 += w; else c->T3r2 += w;
            for (int k = 1; k < m; k++) {
                if (k == i || k == j || !CL(i, k) || !CL(j, k)) continue;
                for (int q = 0; q < 5; q++) v[3][q] = hv[k][q];
                int r4 = rank_rows(v, 4);
                if (r4 == 4) {
                    c->T4r4 += w;
                    if (GT) {
                        int a2 = 0, a3 = 0, a4 = 0, g23 = 0, g24 = 0, g34 = 0;
                        for (int q = 0; q < 5; q++) {
                            a2 += hv[i][q] * hv[i][q]; a3 += hv[j][q] * hv[j][q]; a4 += hv[k][q] * hv[k][q];
                            g23 += hv[i][q] * hv[j][q]; g24 += hv[i][q] * hv[k][q]; g34 += hv[j][q] * hv[k][q];
                        }
                        size_t key = gkey(a2 / 2, a3 / 2, a4 / 2, g23, g24, g34);
#pragma omp atomic
                        GT[key] += w;
                    }
                } else if (r4 == 3) c->T4r3 += w;
                else c->T4r2 += w;
            }
        }
#undef CL
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s full|orbit lam [gramfile]\n", argv[0]); return 1; }
    int orbit = strcmp(argv[1], "orbit") == 0;
    LAM = atoll(argv[2]);
    SMAX = 0;
    while ((ll)(SMAX + 1) * (SMAX + 1) * (SMAX + 1) * (SMAX + 1) < LAM) SMAX++;
    AMAX = SMAX / 2;
    GMAX = 2 * AMAX;
    int R = (int)floor(sqrt((double)SMAX));
    HV = malloc(sizeof(int) * 5 * 200000);
    HN = malloc(sizeof(int) * 200000);
    NH = 0;
    int h[5];
    for (h[0] = -R; h[0] <= R; h[0]++)
    for (h[1] = -R; h[1] <= R; h[1]++)
    for (h[2] = -R; h[2] <= R; h[2]++)
    for (h[3] = -R; h[3] <= R; h[3]++)
    for (h[4] = -R; h[4] <= R; h[4]++) {
        int s = h[0] * h[0] + h[1] * h[1] + h[2] * h[2] + h[3] * h[3] + h[4] * h[4];
        if (s > 0 && s <= SMAX && s % 2 == 0) { memcpy(HV + 5 * NH, h, sizeof h); HN[NH++] = s; }
    }
    GT = NULL;
    if (argc > 3 && AMAX >= 1) {
        size_t W = 2 * GMAX + 1;
        GTSIZE = (size_t)AMAX * AMAX * AMAX * W * W * W;
        GT = calloc(GTSIZE, sizeof(ll));
        if (!GT) { fprintf(stderr, "alloc fail\n"); return 1; }
    }
    ll r = (ll)floor(sqrt((double)LAM));
    while (r * r > LAM) r--;
    while ((r + 1) * (r + 1) <= LAM) r++;
    Cnt tot = {0};
    double t0 = omp_get_wtime();
#pragma omp parallel
    {
        Cnt c = {0};
#pragma omp for schedule(dynamic)
        for (ll x0 = (orbit ? 0 : -r); x0 <= r; x0++) {
            int x[5];
            x[0] = (int)x0;
            ll s0 = x0 * x0;
            for (ll x1 = (orbit ? x0 : -r); x1 <= r; x1++) {
                ll s1 = s0 + x1 * x1;
                if (s1 > LAM) { if (x1 > 0) break; else continue; }
                x[1] = (int)x1;
                for (ll x2 = (orbit ? x1 : -r); x2 <= r; x2++) {
                    ll s2 = s1 + x2 * x2;
                    if (s2 > LAM) { if (x2 > 0) break; else continue; }
                    x[2] = (int)x2;
                    for (ll x3 = (orbit ? x2 : -r); x3 <= r; x3++) {
                        ll s3 = s2 + x3 * x3;
                        if (s3 > LAM) { if (x3 > 0) break; else continue; }
                        ll rem = LAM - s3;
                        ll y = (ll)floor(sqrt((double)rem));
                        while (y * y > rem) y--;
                        while ((y + 1) * (y + 1) <= rem) y++;
                        if (y * y != rem) continue;
                        x[3] = (int)x3;
                        if (orbit) {
                            if (y < x3) continue;
                            x[4] = (int)y;
                            process(x, orbit_weight(x), &c);
                        } else {
                            x[4] = (int)y;
                            process(x, 1, &c);
                            if (y > 0) { x[4] = (int)-y; process(x, 1, &c); }
                        }
                    }
                }
            }
        }
#pragma omp critical
        {
            tot.T1 += c.T1; tot.T2 += c.T2; tot.T3r3 += c.T3r3; tot.T3r2 += c.T3r2;
            tot.T4r4 += c.T4r4; tot.T4r3 += c.T4r3; tot.T4r2 += c.T4r2; tot.N5 += c.N5;
        }
    }
    ll T3 = tot.T3r3 + tot.T3r2, T4 = tot.T4r4 + tot.T4r3 + tot.T4r2;
    ll id = T4 + 6 * T3 + 7 * tot.T2 + tot.T1;
    double l15 = pow((double)LAM, 1.5);
    printf("mode=%s lam=%lld smax=%d nshort=%d r5=%lld N5=%lld N5/lam^1.5=%.4f T4=%lld T4r4=%lld T4r3=%lld "
           "T4r2=%lld T3r3=%lld T3r2=%lld T2=%lld T1=%lld identity_ok=%d T4r4/lam^1.5=%.5f T3r3/lam^1.5=%.5f "
           "T2/lam^1.5=%.5f K_T3=%.4f K_P2=%.4f time=%.1fs\n",
           argv[1], LAM, SMAX, NH, tot.T1, tot.N5, tot.N5 / l15, T4, tot.T4r4, tot.T4r3, tot.T4r2, tot.T3r3,
           tot.T3r2, tot.T2, tot.T1, id == tot.N5, tot.T4r4 / l15, tot.T3r3 / l15, tot.T2 / l15,
           (double)(T3 + 3 * tot.T2 + tot.T1) / tot.T1, (double)(tot.T2 + tot.T1) / tot.T1, omp_get_wtime() - t0);
    if (GT) {
        FILE *f = fopen(argv[3], "w");
        fprintf(f, "# lam=%lld smax=%d  a2 a3 a4 G23 G24 G34 A(I5,T)\n", LAM, SMAX);
        size_t W = 2 * GMAX + 1;
        for (size_t key = 0; key < GTSIZE; key++) {
            if (!GT[key]) continue;
            size_t k = key;
            int g34 = (int)(k % W) - GMAX; k /= W;
            int g24 = (int)(k % W) - GMAX; k /= W;
            int g23 = (int)(k % W) - GMAX; k /= W;
            int a4 = (int)(k % AMAX) + 1; k /= AMAX;
            int a3 = (int)(k % AMAX) + 1; k /= AMAX;
            int a2 = (int)k + 1;
            fprintf(f, "%d %d %d %d %d %d %lld\n", a2, a3, a4, g23, g24, g34, GT[key]);
        }
        fclose(f);
    }
    return 0;
}
