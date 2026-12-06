// kenergy.c -- KILLER checks for targets/sl2-energy. Exact integer arithmetic for every count;
// floating point is used only to place points into KAK bins (it decides which pairs are tested,
// never the outcome of a test).
//
// Build: gcc -O3 -march=native -fopenmp -o kenergy kenergy.c -lm
// Norms: F = strict Frobenius ball a^2+b^2+c^2+d^2 < N^2 (as in BK);  S = max|entry| <= N.
// Usage:
//   ./kenergy energy N F|S thr [sym]        E(S_N), max_{M!=0} r(M), top r(M), classes by D = det M
//                                           (sym = 0/1/2: exact symmetry reduction, identical results)
//   ./kenergy xcount N F|S k1 [k2 ...]      #X(kappa) (complement of BK's (6.22) with kappa_1 = kappa)
//   ./kenergy layers N F|S K thr            layers P_0 = S'(1/(3K)), P_j = X(j/(3K)) \ X((j+1)/(3K)), X(1/3)
//   ./kenergy fam N F|S                     r(M) along special families (exact, direct count)
//   ./kenergy slab N F|S c k1 [k2 ...]      lem:slab and spacing (F2) checks in KAK bins of size c/N,c/N,c
//   ./kenergy dec N F c thr k1 [k2 ...]     F3 test: E(P) / sum_bins E(P cap bin) for P in the shell N/2<=||g||_F<N
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

typedef long long ll;
typedef unsigned long long ull;
typedef struct { int a, b, c, d; } M4;

static int N; static char NORM;

static inline int inball(ll a, ll b, ll c, ll d) {
    if (NORM == 'F') return a*a + b*b + c*c + d*d < (ll)N*N;
    return llabs(a) <= N && llabs(b) <= N && llabs(c) <= N && llabs(d) <= N;
}
static ll ext_gcd(ll a, ll b, ll *x, ll *y) {
    ll x0 = 1, y0 = 0, x1 = 0, y1 = 1;
    while (b != 0) { ll q = a / b, t; t = a - q*b; a = b; b = t; t = x0 - q*x1; x0 = x1; x1 = t; t = y0 - q*y1; y0 = y1; y1 = t; }
    if (a < 0) { a = -a; x0 = -x0; y0 = -y0; }
    *x = x0; *y = y0; return a;
}
static ll gcdll(ll a, ll b) { a = llabs(a); b = llabs(b); while (b) { ll t = a % b; a = b; b = t; } return a; }

// enumerate S_N grouped by first row (a,b) in lexicographic order; if store==0 only call back
typedef void (*cb_t)(int, int, int, int, void *);
static long enumerate(M4 **out, cb_t cb, void *ctx) {
    long cap = 0, n = 0; M4 *S = NULL;
    if (out) { cap = 1 << 20; S = malloc(cap * sizeof(M4)); }
    for (int a = -N; a <= N; a++) for (int b = -N; b <= N; b++) {
        ll x, y; if (ext_gcd(a, b, &x, &y) != 1) continue;
        ll c0 = -y, d0 = x;              // a*d0 - b*c0 = 1
        double tlo, thi;
        if (NORM == 'F') {
            double qq = (double)a*a + (double)b*b, l = (double)a*c0 + (double)b*d0;
            double rest = (double)N*N - qq - ((double)c0*c0 + (double)d0*d0);
            double disc = l*l/(qq*qq) + rest/qq; if (disc < 0) disc = 0;
            double ctr = -l/qq, hw = sqrt(disc);
            tlo = floor(ctr - hw) - 2; thi = ceil(ctr + hw) + 2;
        } else {
            tlo = -1e18; thi = 1e18;
            if (a) { double t1 = (-(double)N - c0)/a, t2 = ((double)N - c0)/a; if (t1 > t2) { double tt = t1; t1 = t2; t2 = tt; } if (t1 > tlo) tlo = t1; if (t2 < thi) thi = t2; }
            if (b) { double t1 = (-(double)N - d0)/b, t2 = ((double)N - d0)/b; if (t1 > t2) { double tt = t1; t1 = t2; t2 = tt; } if (t1 > tlo) tlo = t1; if (t2 < thi) thi = t2; }
            tlo = floor(tlo) - 2; thi = ceil(thi) + 2;
        }
        for (ll t = (ll)tlo; t <= (ll)thi; t++) {
            ll c = c0 + t*a, d = d0 + t*b;
            if (!inball(a, b, c, d)) continue;
            if (a*d - b*c != 1) { fprintf(stderr, "det bug\n"); exit(1); }
            if (out) { if (n == cap) { cap *= 2; S = realloc(S, cap * sizeof(M4)); } S[n].a = a; S[n].b = b; S[n].c = (int)c; S[n].d = (int)d; }
            if (cb) cb(a, b, (int)c, (int)d, ctx);
            n++;
        }
    }
    if (out) *out = S;
    return n;
}

// ---------------------------------------------------------------- energy core
#define TOPK 40
typedef struct { ull r; int m[4]; } topent;
typedef struct {
    ull E, sumr, r0;
    ull cls2[5], cls1[5];          // 0: D=0 (M!=0), 1: D=4, 2: D in {1,2,3}, 3: D<0, 4: D>4
    ull maxr, maxr_gen, maxr_genprim, maxr_bigM, maxr_genprim_bigM;
    int am[4], am_gen[4], am_gp[4], am_big[4], am_gpb[4];
    ull hist[24];                  // generic class: r in [2^j, 2^{j+1})
    ull d4even2, d4small2, d0small2;   // D=4 with M in 2Z^4; D=4 with ||M||<N/2; D=0 with ||M||<N/2
    topent top[TOPK];
} Stats;

static void upd(ull r, const int *m, ull *best, int *am) { if (r > *best) { *best = r; memcpy(am, m, 4*sizeof(int)); } }
static void top_insert(topent *top, ull r, const int *m) {
    int mi = 0; for (int i = 1; i < TOPK; i++) if (top[i].r < top[mi].r) mi = i;
    if (r > top[mi].r) { top[mi].r = r; memcpy(top[mi].m, m, 4*sizeof(int)); }
}

// P sorted by (a,b); first rows in [-R,R]^2, |c|,|d| <= R.
// sym = 0: all slices (s1,s2) = first row of M.
// sym = 1: P invariant under g -> -g and g -> D0 g D0 (D0 = diag(1,-1)); slices s1,s2 >= 0, weight 4/2/1.
// sym = 2: also under g -> gJ (J = rotation by 90 deg); dihedral group of order 8 on (s1,s2):
//          slices 0 <= s2 <= s1, weight 8/4/1. These maps send M -> -M, D0 M D0, MJ, preserve r(M), det M,
//          content and ||M||, so every statistic is a weighted sum over the fundamental domain.
static int SYM = 0;
static inline int slice_weight(int s1, int s2) {
    if (SYM == 0) return 1;
    if (SYM == 1) { if (s1 < 0 || s2 < 0) return 0; return (s1 ? 2 : 1)*(s2 ? 2 : 1); }
    if (s1 < 0 || s2 < 0 || s2 > s1) return 0;
    if (s1 == 0) return 1;
    if (s2 == 0 || s2 == s1) return 4;
    return 8;
}
static void energy_core(const M4 *P, long nP, int R, int thr, Stats *out) {
    int W1 = 2*R + 1, W2 = 4*R + 1;
    long *start = calloc((size_t)W1*W1, sizeof(long)); int *cnt = calloc((size_t)W1*W1, sizeof(int));
    int *key = malloc(nP * sizeof(int));
    for (long i = 0; i < nP; i++) {
        long id = (long)(P[i].a + R)*W1 + (P[i].b + R);
        if (cnt[id] == 0) start[id] = i;
        else if (start[id] + cnt[id] != i) { fprintf(stderr, "not grouped\n"); exit(1); }
        cnt[id]++;
        key[i] = (P[i].c + R)*W2 + (P[i].d + R);
    }
    memset(out, 0, sizeof(Stats));
    int nth = thr;
    Stats *loc = calloc(nth, sizeof(Stats));
    #pragma omp parallel num_threads(nth)
    {
        int tid = omp_get_thread_num();
        Stats *st = &loc[tid];
        uint32_t *acc = calloc((size_t)W2*W2, sizeof(uint32_t));
        int *touched = malloc((size_t)W2*W2*sizeof(int));
        #pragma omp for schedule(dynamic,1)
        for (int s1 = -2*R; s1 <= 2*R; s1++) {
            for (int s2 = -2*R; s2 <= 2*R; s2++) {
                ull wgt = (ull)slice_weight(s1, s2);
                if (!wgt) continue;
                int nt = 0;
                int alo = s1 - R > -R ? s1 - R : -R, ahi = s1 + R < R ? s1 + R : R;
                int blo = s2 - R > -R ? s2 - R : -R, bhi = s2 + R < R ? s2 + R : R;
                for (int a = alo; a <= ahi; a++) {
                    long rowA = (long)(a + R)*W1, rowB = (long)(s1 - a + R)*W1;
                    for (int b = blo; b <= bhi; b++) {
                        int n1 = cnt[rowA + b + R]; if (!n1) continue;
                        int n2 = cnt[rowB + s2 - b + R]; if (!n2) continue;
                        long i0 = start[rowA + b + R], j0 = start[rowB + s2 - b + R];
                        for (long i = i0; i < i0 + n1; i++) {
                            int ki = key[i];
                            for (long j = j0; j < j0 + n2; j++) {
                                int idx = ki + key[j];
                                if (acc[idx]++ == 0) touched[nt++] = idx;
                            }
                        }
                    }
                }
                for (int t = 0; t < nt; t++) {
                    int idx = touched[t]; ull r = acc[idx]; acc[idx] = 0;
                    int cc = idx / W2 - 2*R, dd = idx % W2 - 2*R;
                    int m[4] = {s1, s2, cc, dd};
                    st->E += wgt*r*r; st->sumr += wgt*r;
                    if (s1 == 0 && s2 == 0 && cc == 0 && dd == 0) { st->r0 = r; continue; }
                    ll D = (ll)s1*dd - (ll)s2*cc;
                    int cl = (D == 0) ? 0 : (D == 4) ? 1 : (D >= 1 && D <= 3) ? 2 : (D < 0) ? 3 : 4;
                    st->cls2[cl] += wgt*r*r; st->cls1[cl] += wgt*r;
                    upd(r, m, &st->maxr, st->am);
                    ll nm2 = (ll)s1*s1 + (ll)s2*s2 + (ll)cc*cc + (ll)dd*dd;
                    if (cl == 1 && !(s1 & 1) && !(s2 & 1) && !(cc & 1) && !(dd & 1)) st->d4even2 += wgt*r*r;
                    if (cl == 1 && 4*nm2 < (ll)N*N) st->d4small2 += wgt*r*r;
                    if (cl == 0 && 4*nm2 < (ll)N*N) st->d0small2 += wgt*r*r;
                    if (nm2 >= (ll)N*N) upd(r, m, &st->maxr_bigM, st->am_big);
                    top_insert(st->top, r, m);
                    if (cl >= 2) {
                        upd(r, m, &st->maxr_gen, st->am_gen);
                        int j = 0; while ((2ULL << j) <= r) j++; st->hist[j] += wgt;
                        if (gcdll(gcdll(s1, s2), gcdll(cc, dd)) == 1) {
                            upd(r, m, &st->maxr_genprim, st->am_gp);
                            if (nm2 >= (ll)N*N) upd(r, m, &st->maxr_genprim_bigM, st->am_gpb);
                        }
                    }
                }
            }
        }
        free(acc); free(touched);
    }
    for (int t = 0; t < nth; t++) {
        Stats *st = &loc[t];
        out->E += st->E; out->sumr += st->sumr; if (st->r0) out->r0 = st->r0;
        for (int k = 0; k < 5; k++) { out->cls2[k] += st->cls2[k]; out->cls1[k] += st->cls1[k]; }
        for (int k = 0; k < 24; k++) out->hist[k] += st->hist[k];
        out->d4even2 += st->d4even2; out->d4small2 += st->d4small2; out->d0small2 += st->d0small2;
        upd(st->maxr, st->am, &out->maxr, out->am);
        upd(st->maxr_gen, st->am_gen, &out->maxr_gen, out->am_gen);
        upd(st->maxr_genprim, st->am_gp, &out->maxr_genprim, out->am_gp);
        upd(st->maxr_bigM, st->am_big, &out->maxr_bigM, out->am_big);
        upd(st->maxr_genprim_bigM, st->am_gpb, &out->maxr_genprim_bigM, out->am_gpb);
        for (int k = 0; k < TOPK; k++) if (st->top[k].r) top_insert(out->top, st->top[k].r, st->top[k].m);
    }
    free(loc); free(start); free(cnt); free(key);
}

static int cmp_top(const void *x, const void *y) {
    const topent *p = x, *q = y; return (p->r < q->r) - (p->r > q->r);
}
static void print_stats(const char *tag, long n, Stats *s) {
    printf("[%s] N=%d norm=%c  #=%ld  E=%llu  E/#^2=%.6f  E/N^4=%.4f  sum r=%llu (#^2=%llu %s)  r(0)=%llu\n",
        tag, N, NORM, n, s->E, (double)s->E/((double)n*n), (double)s->E/pow(N, 4), s->sumr, (ull)n*n,
        s->sumr == (ull)n*n ? "ok" : "MISMATCH", s->r0);
    const char *cn[5] = {"D=0,M!=0", "D=4", "D=1..3", "D<0", "D>4"};
    for (int k = 0; k < 5; k++)
        printf("[%s]   class %-9s sum r^2=%llu (/N^3=%.3f, /#^2=%.5f)  sum r=%llu (/(N^2 log^2 N)=%.4f)\n", tag, cn[k], s->cls2[k],
            (double)s->cls2[k]/pow(N, 3), (double)s->cls2[k]/((double)n*n), s->cls1[k], (double)s->cls1[k]/((double)N*N*log(N)*log(N)));
    printf("[%s]   D=4 split: M in 2Z^4: %llu (/N^3=%.3f), M not in 2Z^4: %llu (/N^3=%.3f);  ||M||<N/2: %llu (/N^3=%.3f);  D=0 with ||M||<N/2: %llu (/N^3=%.3f)\n", tag,
        s->d4even2, s->d4even2/pow(N, 3), s->cls2[1] - s->d4even2, (s->cls2[1] - s->d4even2)/pow(N, 3), s->d4small2, s->d4small2/pow(N, 3), s->d0small2, s->d0small2/pow(N, 3));
    printf("[%s]   max_{M!=0} r = %llu (= %.3f N = %.3f N log N) at M=(%d %d; %d %d)\n", tag, s->maxr, (double)s->maxr/N, (double)s->maxr/(N*log(N)), s->am[0], s->am[1], s->am[2], s->am[3]);
    printf("[%s]   max r, ||M||>=N        = %llu (= %.3f N) at M=(%d %d; %d %d)\n", tag, s->maxr_bigM, (double)s->maxr_bigM/N, s->am_big[0], s->am_big[1], s->am_big[2], s->am_big[3]);
    printf("[%s]   max r, D not in {0,4}  = %llu (= %.3f N) at M=(%d %d; %d %d)\n", tag, s->maxr_gen, (double)s->maxr_gen/N, s->am_gen[0], s->am_gen[1], s->am_gen[2], s->am_gen[3]);
    printf("[%s]   max r, generic primitive = %llu at M=(%d %d; %d %d);  with ||M||>=N: %llu at (%d %d; %d %d)\n", tag, s->maxr_genprim,
        s->am_gp[0], s->am_gp[1], s->am_gp[2], s->am_gp[3], s->maxr_genprim_bigM, s->am_gpb[0], s->am_gpb[1], s->am_gpb[2], s->am_gpb[3]);
    printf("[%s]   generic histogram (j: #M with r in [2^j,2^j+1)):", tag);
    for (int k = 0; k < 24; k++) if (s->hist[k]) printf(" %d:%llu", k, s->hist[k]);
    printf("\n");
    qsort(s->top, TOPK, sizeof(topent), cmp_top);
    printf("[%s]   top r(M), M!=0:", tag);
    for (int k = 0; k < 16; k++) if (s->top[k].r) {
        ll D = (ll)s->top[k].m[0]*s->top[k].m[3] - (ll)s->top[k].m[1]*s->top[k].m[2];
        printf(" %llu@(%d %d;%d %d|D=%lld)", s->top[k].r, s->top[k].m[0], s->top[k].m[1], s->top[k].m[2], s->top[k].m[3], D);
    }
    printf("\n"); fflush(stdout);
}

// ---------------------------------------------------------------- X(kappa)
// bad bit k set at (u,v) iff exists primitive k with 0<|k|<T and |k| |k1 u + k2 v| <= T, T = N^{1-kappa}
static unsigned char *bad; static int BW;
static void build_bad(double *kap, int nk) {
    BW = 2*N + 1;
    bad = calloc((size_t)BW*BW, 1);
    for (int bit = 0; bit < nk; bit++) {
        long double T = powl((long double)N, 1.0L - kap[bit]), T2 = T*T;
        int Ki = (int)ceill(T);
        for (int k1 = -Ki; k1 <= Ki; k1++) for (int k2 = 0; k2 <= Ki; k2++) {
            if (k2 == 0 && k1 <= 0) continue;            // one of +-k
            ll kk = (ll)k1*k1 + (ll)k2*k2;
            if (!((long double)kk < T2)) continue;
            ll x, y; if (ext_gcd(k1, k2, &x, &y) != 1) continue;
            ll ymax = (ll)floorl(sqrtl(T2/(long double)kk)) + 1;
            for (ll yy = -ymax; yy <= ymax; yy++) {
                if (!((long double)kk*(long double)(yy*yy) <= T2)) continue;
                // k1 u + k2 v = yy: (u,v) = yy*(x,y) + s*(k2,-k1)
                ll u0 = yy*x, v0 = yy*y;
                // need |u0 + s k2| <= N, |v0 - s k1| <= N
                double slo = -1e18, shi = 1e18;
                if (k2) { double t1 = (-(double)N - u0)/k2, t2 = ((double)N - u0)/k2; if (t1 > t2) { double tt = t1; t1 = t2; t2 = tt; } if (t1 > slo) slo = t1; if (t2 < shi) shi = t2; }
                if (k1) { double t1 = ((double)v0 - N)/k1, t2 = ((double)v0 + N)/k1; if (t1 > t2) { double tt = t1; t1 = t2; t2 = tt; } if (t1 > slo) slo = t1; if (t2 < shi) shi = t2; }
                for (ll s = (ll)floor(slo) - 1; s <= (ll)ceil(shi) + 1; s++) {
                    ll uu = u0 + s*k2, vv = v0 - s*k1;
                    if (llabs(uu) > N || llabs(vv) > N) continue;
                    if (k1*uu + k2*vv != yy) { fprintf(stderr, "line bug\n"); exit(1); }
                    bad[(uu + N)*BW + (vv + N)] |= (unsigned char)(1u << bit);
                }
            }
        }
    }
}
static inline unsigned char xbits(int a, int b, int c) { return bad[(a + N)*BW + (b + N)] | bad[(a + N)*BW + (c + N)]; }

typedef struct { int nk; ull cnt[8]; ull tot; } xctx;
static void xcb(int a, int b, int c, int d, void *vp) {
    (void)d; xctx *X = vp; unsigned char m = xbits(a, b, c);
    X->tot++; for (int k = 0; k < X->nk; k++) if (m & (1u << k)) X->cnt[k]++;
}

// ---------------------------------------------------------------- KAK bins
typedef struct { double al, be, t; ll key; long id; } KP;
static int nbA; static int nbT; static double cW, tW;
static void kak(const M4 *g, double *al, double *be, double *t) {
    double x = 0.5*(g->a + g->d), y = 0.5*(g->a - g->d), z = 0.5*(g->b - g->c), w = 0.5*(g->b + g->c);
    *al = atan2(z, x); *be = atan2(w, y);
    *t = asinh(sqrt(y*y + w*w));
}
static ll binkey(int ia, int ib, int it) { return ((ll)it*nbA + ia)*nbA + ib; }
static int cmpkp(const void *x, const void *y) { const KP *p = x, *q = y; return (p->key > q->key) - (p->key < q->key); }
// open-addressing map: bin key -> first index in the sorted KP array
static ll *hkey; static long *hval; static long hcap;
static ull hmix(ll k) { ull x = (ull)k * 0x9E3779B97F4A7C15ULL; x ^= x >> 29; x *= 0xBF58476D1CE4E5B9ULL; x ^= x >> 32; return x; }
static void hbuild(const KP *A, long n) {
    hcap = 1; while (hcap < 4*n + 16) hcap <<= 1;
    hkey = malloc(hcap*sizeof(ll)); hval = malloc(hcap*sizeof(long));
    for (long i = 0; i < hcap; i++) hval[i] = -1;
    for (long i = 0; i < n; i++) if (i == 0 || A[i].key != A[i - 1].key) {
        ull h = hmix(A[i].key) & (hcap - 1);
        while (hval[h] >= 0) h = (h + 1) & (hcap - 1);
        hkey[h] = A[i].key; hval[h] = i;
    }
}
static long lower_bound(const KP *A, long n, ll key) {
    (void)A; ull h = hmix(key) & (hcap - 1);
    while (hval[h] >= 0) { if (hkey[h] == key) return hval[h]; h = (h + 1) & (hcap - 1); }
    return n;
}
static double wrap(double x) { while (x > M_PI) x -= 2*M_PI; while (x <= -M_PI) x += 2*M_PI; return x; }

// ---------------------------------------------------------------- main
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: see header\n"); return 1; }
    const char *mode = argv[1]; N = atoi(argv[2]); NORM = argv[3][0];
    if (!strcmp(mode, "energy")) {
        int thr = argc > 4 ? atoi(argv[4]) : 4;
        M4 *S; long n = enumerate(&S, NULL, NULL);
        Stats st; double t0 = omp_get_wtime();
        SYM = argc > 5 ? atoi(argv[5]) : 2;
        energy_core(S, n, N, thr, &st);
        print_stats("full", n, &st);
        printf("[time] %.1fs\n", omp_get_wtime() - t0);
    } else if (!strcmp(mode, "xcount")) {
        int nk = argc - 4; double kap[8]; for (int k = 0; k < nk; k++) kap[k] = atof(argv[4 + k]);
        build_bad(kap, nk);
        xctx X; memset(&X, 0, sizeof X); X.nk = nk;
        enumerate(NULL, xcb, &X);
        printf("[xcount] N=%d norm=%c #S_N=%llu", N, NORM, X.tot);
        for (int k = 0; k < nk; k++) printf("  kappa=%.4f: #X=%llu  #X/N^(2-k)=%.4f  #X/(N^(2-k) log N)=%.4f", kap[k], X.cnt[k],
            X.cnt[k]/pow(N, 2 - kap[k]), X.cnt[k]/(pow(N, 2 - kap[k])*log(N)));
        printf("\n");
    } else if (!strcmp(mode, "layers")) {
        int K = atoi(argv[4]); int thr = argc > 5 ? atoi(argv[5]) : 4;
        if (K > 7) { fprintf(stderr, "K<=7\n"); return 1; }
        double kap[8]; for (int j = 1; j <= K; j++) kap[j - 1] = j/(3.0*K);   // bit j-1 <-> kappa_j
        build_bad(kap, K);
        M4 *S; long n = enumerate(&S, NULL, NULL);
        SYM = 2;
        Stats full; energy_core(S, n, N, thr, &full);
        ull maxr = full.maxr;
        SYM = 1;   // X(kappa) is invariant under g -> -g and g -> D0 g D0 but not under g -> gJ
        printf("[layers] N=%d norm=%c #S=%ld E=%llu  max_{M!=0} r=%llu  K=%d (eps0=1/%d)\n", N, NORM, n, full.E, maxr, K, 3*K);
        // layer index: 0 if not in X(kappa_1); j if in X(kappa_j) \ X(kappa_{j+1}); K if in X(kappa_K)=X(1/3)
        M4 *L = malloc(n*sizeof(M4));
        for (int j = 0; j <= K; j++) {
            long m = 0;
            for (long i = 0; i < n; i++) {
                unsigned char bits = xbits(S[i].a, S[i].b, S[i].c);
                int lay = 0; for (int q = 1; q <= K; q++) if (bits & (1u << (q - 1))) lay = q;
                // monotonicity check: X(kappa_q) decreasing in q
                for (int q = 1; q < lay; q++) if (!(bits & (1u << (q - 1)))) { fprintf(stderr, "X not nested\n"); return 1; }
                if (lay == j) L[m++] = S[i];
            }
            Stats st; energy_core(L, m, N, thr, &st);
            double kj = j/(3.0*K), kj1 = (j + 1)/(3.0*K);
            ull nX = 0; for (long i = 0; i < n; i++) { unsigned char bits = xbits(S[i].a, S[i].b, S[i].c); if (j >= 1 && (bits & (1u << (j - 1)))) nX++; }
            if (j < K)
                printf("[layers] P_%d: #=%ld  E=%llu  E/#^2=%.3f  E/N^(4+kappa_j)=%.4g  (#X(kappa_j)=%llu)  claimed bound N^{2+2k_{j+1}}*#X(k_j)=%.4g\n",
                    j, m, st.E, m ? (double)st.E/((double)m*m) : 0, st.E/pow(N, 4 + kj), j ? nX : (ull)n, pow(N, 2 + 2*kj1)*(j ? nX : n));
            else
                printf("[layers] X(1/3): #=%ld (N^{5/3}=%.0f)  E=%llu  E/#^2=%.3f  trivial bound #^2(1+max r)=%.4g  E/N^{13/3}=%.4g  max_{M!=0} r_X=%llu\n",
                    m, pow(N, 5.0/3), st.E, m ? (double)st.E/((double)m*m) : 0, (double)m*m*(1.0 + maxr), st.E/pow(N, 13.0/3), st.maxr);
        }
    } else if (!strcmp(mode, "fam")) {
        M4 *S; long n = enumerate(&S, NULL, NULL);
        printf("[fam] N=%d norm=%c #S=%ld\n", N, NORM, n);
        // r(M) = #{g in S : M - g in S}
        #define RM(p_, q_, s_, u_) ({ long _c = 0; for (long _i = 0; _i < n; _i++) { ll A = (p_) - S[_i].a, B = (q_) - S[_i].b, C = (s_) - S[_i].c, Dd = (u_) - S[_i].d; if (A*Dd - B*C == 1 && inball(A, B, C, Dd)) _c++; } _c; })
        const char *names[] = {"m*I", "m*diag(1,-1)", "m*E11", "2I+m*E12", "m*(0 1;1 0)", "m*J"};
        for (int f = 0; f < 6; f++) {
            long best = -1; int bm = 0; double sum2 = 0;
            for (int m = -2*N; m <= 2*N; m++) {
                ll p = 0, q = 0, s = 0, u = 0;
                switch (f) { case 0: p = m; u = m; break; case 1: p = m; u = -m; break; case 2: p = m; break;
                             case 3: p = 2; u = 2; q = m; break; case 4: q = m; s = m; break; case 5: q = -m; s = m; break; }
                if (p == 0 && q == 0 && s == 0 && u == 0) continue;
                long r = RM(p, q, s, u); sum2 += (double)r*r;
                if (r > best) { best = r; bm = m; }
            }
            printf("[fam]  %-14s max_m r = %ld (=%.3f N = %.3f N log N) at m=%d;  sum_m r^2/N^3=%.3f\n", names[f], best, (double)best/N, best/(N*log(N)), bm, sum2/pow(N, 3));
        }
        int small[][4] = {{2,0,0,2},{2,2,0,2},{4,2,2,2},{2,0,0,-2},{0,-2,2,0},{1,0,0,0},{2,0,0,0},{1,1,1,1},{3,0,0,3},{1,0,0,1},{4,0,0,4},{6,0,0,6}};
        for (int k = 0; k < 12; k++) {
            long r = RM(small[k][0], small[k][1], small[k][2], small[k][3]);
            printf("[fam]  r(%d %d; %d %d) = %ld  (= %.3f N = %.3f N log N)\n", small[k][0], small[k][1], small[k][2], small[k][3], r, (double)r/N, r/(N*log(N)));
        }
        // unipotent count check: r(2I) = #{tr g = 2}
        long tr2 = 0; for (long i = 0; i < n; i++) if (S[i].a + S[i].d == 2) tr2++;
        printf("[fam]  #{g in S_N: tr g = 2} = %ld\n", tr2);
        // 2I + m E12 versus the single unipotent line {(1 b; 0 1)} through M/2
        int ms[] = {1, 2, 3, 4, 5, 6, 8, 12, 24, 25, 48, 60, 96, 120, 150, 180};
        printf("[fam]  2I+mE12: m r(M) line(m) r-line:");
        for (int k = 0; k < 16; k++) {
            int m = ms[k]; if (m >= 2*N) break;
            long r = RM(2, m, 0, 2), line = 0;
            for (int b = -2*N; b <= 2*N; b++) if (inball(1, b, 0, 1) && inball(1, m - b, 0, 1)) line++;
            printf("  %d:%ld,%ld,%ld", m, r, line, r - line);
        }
        printf("\n");
    } else if (!strcmp(mode, "dec")) {
        // F3 test: P subset of the shell N/2 <= ||g||_F < N (F norm only).  ratio = E(P) / sum_alpha E(P cap bin_alpha),
        // bins of size (c/N, c/N, c) in (alpha, beta, t) (lemma slabs = decoupling planks).  F3 predicts ratio << N^{2+eps}.
        double c = atof(argv[4]); int thr = atoi(argv[5]); int nk = argc - 6; double kap[8]; for (int k = 0; k < nk; k++) kap[k] = atof(argv[6 + k]);
        if (NORM != 'F') { fprintf(stderr, "dec: F only\n"); return 1; }
        if (nk) build_bad(kap, nk);
        M4 *S; long n = enumerate(&S, NULL, NULL);
        M4 *Sh = malloc(n*sizeof(M4)); long ns = 0;
        for (long i = 0; i < n; i++) { ll f2 = (ll)S[i].a*S[i].a + (ll)S[i].b*S[i].b + (ll)S[i].c*S[i].c + (ll)S[i].d*S[i].d; if (4*f2 >= (ll)N*N) Sh[ns++] = S[i]; }
        nbA = (int)ceil(2*M_PI*N/c); cW = 2*M_PI/nbA; tW = c;
        ll *bk = malloc(ns*sizeof(ll));
        for (long i = 0; i < ns; i++) {
            double al, be, t; kak(&Sh[i], &al, &be, &t);
            int ia = (int)floor((al + M_PI)/cW); if (ia >= nbA) ia = nbA - 1; if (ia < 0) ia = 0;
            int ib = (int)floor((be + M_PI)/cW); if (ib >= nbA) ib = nbA - 1; if (ib < 0) ib = 0;
            bk[i] = binkey(ia, ib, (int)floor(t/tW));
        }
        // sets: 0 = shell, 1..nk = shell cap S'(kappa_k), nk+1..2nk = shell cap X(kappa_k)
        int nsets = 1 + 2*nk;
        for (int set = 0; set < nsets; set++) {
            M4 *P = malloc(ns*sizeof(M4)); ll *pk = malloc(ns*sizeof(ll)); long np = 0;
            for (long i = 0; i < ns; i++) {
                int keep = 1;
                if (set >= 1) {
                    int k = (set - 1) % nk; int isX = (xbits(Sh[i].a, Sh[i].b, Sh[i].c) >> k) & 1;
                    keep = (set <= nk) ? !isX : isX;
                }
                if (keep) { P[np] = Sh[i]; pk[np] = bk[i]; np++; }
            }
            if (np == 0) { printf("[dec] set %d empty\n", set); continue; }
            SYM = 1; Stats st; energy_core(P, np, N, thr, &st);
            // sum over bins of E(P cap bin): sort indices by bin key, then pair sums per bin
            long *ord = malloc(np*sizeof(long)); for (long i = 0; i < np; i++) ord[i] = i;
            // simple sort by key
            for (long gap = np/2; gap > 0; gap /= 2) for (long i = gap; i < np; i++) { long tmp = ord[i]; long j = i; while (j >= gap && pk[ord[j - gap]] > pk[tmp]) { ord[j] = ord[j - gap]; j -= gap; } ord[j] = tmp; }
            ull sumE = 0; long maxocc = 0; long i0 = 0; ull occ1 = 0;
            ll *sums = NULL; long scap = 0;
            while (i0 < np) {
                long i1 = i0; while (i1 < np && pk[ord[i1]] == pk[ord[i0]]) i1++;
                long m = i1 - i0; if (m > maxocc) maxocc = m; if (m == 1) occ1++;
                if (m*m > scap) { scap = m*m; sums = realloc(sums, scap*sizeof(ll)); }
                long q = 0;
                for (long x = i0; x < i1; x++) for (long y = i0; y < i1; y++) {
                    const M4 *A = &P[ord[x]], *B = &P[ord[y]];
                    ll s0 = A->a + B->a + 4*N, s1 = A->b + B->b + 4*N, s2 = A->c + B->c + 4*N, s3 = A->d + B->d + 4*N;
                    sums[q++] = ((s0*(8*N + 1) + s1)*(8*N + 1) + s2)*(8*N + 1) + s3;
                }
                // count multiplicities
                for (long gap = q/2; gap > 0; gap /= 2) for (long x = gap; x < q; x++) { ll tmp = sums[x]; long y = x; while (y >= gap && sums[y - gap] > tmp) { sums[y] = sums[y - gap]; y -= gap; } sums[y] = tmp; }
                long x = 0; while (x < q) { long y = x; while (y < q && sums[y] == sums[x]) y++; sumE += (ull)(y - x)*(ull)(y - x); x = y; }
                i0 = i1;
            }
            const char *nm = set == 0 ? "shell" : set <= nk ? "shell&S'" : "shell&X";
            double kk = set == 0 ? 0 : kap[(set - 1) % nk];
            printf("[dec] N=%d c=%.2f %-9s kappa=%.4f  #P=%ld  E(P)=%llu  sum_bins E=%llu  ratio=%.2f  ratio/N^2=%.4f  max bin occupancy=%ld  singleton bins=%llu\n",
                N, c, nm, kk, np, st.E, sumE, (double)st.E/sumE, (double)st.E/sumE/((double)N*N), maxocc, occ1);
            fflush(stdout);
            free(P); free(pk); free(ord); free(sums);
        }
    } else if (!strcmp(mode, "slab")) {
        double c = atof(argv[4]); int nk = argc - 5; double kap[8]; for (int k = 0; k < nk; k++) kap[k] = atof(argv[5 + k]);
        if (nk) build_bad(kap, nk);
        M4 *S; long n = enumerate(&S, NULL, NULL);
        nbA = (int)ceil(2*M_PI*N/c); cW = 2*M_PI/nbA; tW = c; nbT = (int)ceil(log(2.0*N)/c) + 2;
        KP *K = malloc(n*sizeof(KP));
        for (long i = 0; i < n; i++) {
            double al, be, t; kak(&S[i], &al, &be, &t);
            int ia = (int)floor((al + M_PI)/cW); if (ia >= nbA) ia = nbA - 1; if (ia < 0) ia = 0;
            int ib = (int)floor((be + M_PI)/cW); if (ib >= nbA) ib = nbA - 1; if (ib < 0) ib = 0;
            int it = (int)floor(t/tW);
            K[i].al = al; K[i].be = be; K[i].t = t; K[i].key = binkey(ia, ib, it); K[i].id = i;
        }
        qsort(K, n, sizeof(KP), cmpkp);
        hbuild(K, n);
        // (i) lem:slab: all pairs with |theta'|,|phi'| < c/N and |dt| < c have det(A-B)=0 (and so lie on one line)
        // (ii) F2: for A in S'(kappa) and B != A in the window, ||A-B||_F >= N^{1-kappa}
        // (iii) max # of S'(kappa) points in one bin (bins are lemma slabs = decoupling planks)
        ull pairs = 0, viol = 0; ll maxabsdet = 0; double minsp[8]; ull sppairs[8]; for (int k = 0; k < 8; k++) { minsp[k] = 1e300; sppairs[k] = 0; }
        ull bigpairs = 0; ll maxabsdet_big = 0;  // window 2c (informative)
        int dA = 5;   // |d alpha|,|d beta| <= |theta'|+|phi'| < 4c/N  => at most 5 bins of width <= c/N
        for (long p = 0; p < n; p++) {
            const KP *P = &K[p]; const M4 *A = &S[P->id];
            ll key = P->key; int it = (int)(key / ((ll)nbA*nbA)); int ia = (int)((key / nbA) % nbA); int ib = (int)(key % nbA);
            unsigned char xa = nk ? xbits(A->a, A->b, A->c) : 0;
            for (int di = -dA; di <= dA; di++) for (int dj = -dA; dj <= dA; dj++) for (int dt = -2; dt <= 2; dt++) {
                int ja = ((ia + di) % nbA + nbA) % nbA, jb = ((ib + dj) % nbA + nbA) % nbA, jt = it + dt; if (jt < 0) continue;
                ll k2 = binkey(ja, jb, jt);
                for (long q = lower_bound(K, n, k2); q < n && K[q].key == k2; q++) {
                    if (q == p) continue;
                    const KP *Q = &K[q]; const M4 *B = &S[Q->id];
                    double dal = wrap(Q->al - P->al), dbe = wrap(Q->be - P->be);
                    double th = 0.5*(dal - dbe), ph = 0.5*(dal + dbe), ddt = fabs(Q->t - P->t);
                    ll e0 = B->a - A->a, e1 = B->b - A->b, e2 = B->c - A->c, e3 = B->d - A->d;
                    ll det = e0*e3 - e1*e2;
                    if (fabs(th) < 2*c/N && fabs(ph) < 2*c/N && ddt < 2*c) { bigpairs++; if (llabs(det) > maxabsdet_big) maxabsdet_big = llabs(det); }
                    if (!(fabs(th) < c/N && fabs(ph) < c/N && ddt < c)) continue;
                    pairs++; if (det != 0) viol++; if (llabs(det) > maxabsdet) maxabsdet = llabs(det);
                    ll nm2 = e0*e0 + e1*e1 + e2*e2 + e3*e3;
                    for (int k = 0; k < nk; k++) if (!(xa & (1u << k))) {
                        double ratio = sqrt((double)nm2)/pow(N, 1 - kap[k]);
                        sppairs[k]++; if (ratio < minsp[k]) minsp[k] = ratio;
                    }
                }
            }
        }
        printf("[slab] N=%d norm=%c c=%.3f  #S=%ld  bins: %d x %d x %d\n", N, NORM, c, n, nbA, nbA, nbT);
        printf("[slab] lem:slab window (c/N,c,c/N): ordered pairs=%llu  det(A-B)!=0: %llu  max|det|=%lld\n", pairs, viol, maxabsdet);
        printf("[slab] doubled window (2c/N,2c,2c/N): ordered pairs=%llu  max|det|=%lld\n", bigpairs, maxabsdet_big);
        for (int k = 0; k < nk; k++)
            printf("[slab] F2 kappa=%.4f: pairs (A in S',B in window)=%llu  min ||A-B||/N^(1-kappa)=%.4f %s\n", kap[k], sppairs[k],
                sppairs[k] ? minsp[k] : 0.0, (sppairs[k] && minsp[k] < 1) ? "VIOLATION" : "ok");
        // per-bin occupancy
        long maxall = 0, maxk[8] = {0}; long i0 = 0;
        while (i0 < n) {
            long i1 = i0; long cntk[8] = {0};
            while (i1 < n && K[i1].key == K[i0].key) {
                const M4 *A = &S[K[i1].id]; unsigned char xa = nk ? xbits(A->a, A->b, A->c) : 0;
                for (int k = 0; k < nk; k++) if (!(xa & (1u << k))) cntk[k]++;
                i1++;
            }
            if (i1 - i0 > maxall) maxall = i1 - i0;
            for (int k = 0; k < nk; k++) if (cntk[k] > maxk[k]) maxk[k] = cntk[k];
            i0 = i1;
        }
        printf("[slab] max points of S_N in one bin = %ld (N=%d)\n", maxall, N);
        for (int k = 0; k < nk; k++) printf("[slab] kappa=%.4f: max points of S'(kappa) in one bin = %ld  (N^kappa=%.2f)\n", kap[k], maxk[k], pow(N, kap[k]));
    }
    return 0;
}
