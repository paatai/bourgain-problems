/*
 * KILLER2 numerics for targets/sl2-energy/ALT.md (independent of code/alt, code/constructor, code/killer).
 *
 * Objects (Frobenius norm):  Sh_N = {A in SL_2(Z) : N/2 <= ||A|| < N}.
 *   mu(A)^2 = min over primitive x of max(|x|^2, |Ax|^2)  (exact: Gauss reduction of |x|^2+|Ax|^2, then all
 *   candidates i u + j v, |i|,|j| <= 2, of the reduced basis).  x_A = a minimiser (choice rule selectable),
 *   w_A = A x_A.  Layer P_{X,W}: X <= |x_A| < 2X, W <= |w_A| < 2W (X, W powers of 2), M = max(X,W).
 *   Angles (BK): A = k_theta a_t k_phi,  theta+phi = atan2(b-c, a+d),  phi-theta = atan2(b+c, a-d),
 *   (theta,phi) taken modulo the lattice L = {(m pi, n pi): m = n mod 2};  t = acosh(||A||^2/2)/2.
 *   Row direction v1 = (cos phi, sin phi), column direction u1 = (cos theta, -sin theta).
 *
 * Modes:
 *   ./k2 geom N rule nthr          Lemma 2, Lemma 5, minimiser multiplicity, BK-slab occupancy and
 *                                   collinearity (grid slabs, 4 offsets, c = 0.05, 0.1, 0.2, 0.45), slab line
 *                                   (x',w') vs Lemma 4, per-layer occupancy vs 1+N/M^2, cap counts at
 *                                   K = M^2 (4 offsets, box side s/M^2 for s = 1, 2, 4), Farey direction counts.
 *   ./k2 energy N rule nthr        exact E(P_{X,W}) for every layer, sum_beta E(P_beta) for boxes of side 1/K
 *                                   (K = M^2, 2M^2, N/2, N), slab sums (c = 0.1), canonical-line cube sums,
 *                                   and the two ALT bounds evaluated with the actual data.
 *   ./k2 sweep N rule nthr X W     R(K) = E(P)/(K^2 sum_beta E(P_beta)) for K = 1, 2, 4, ..., 2N on one layer.
 *   ./k2 lines N rule nthr         grid-free Lemma 4 test over every line with step < 2N (see mode_lines).
 *   ./k2 full N nthr               E(S_N) for the full ball (validation against known values).
 *   rule: 0 = among minimisers prefer smallest |x| (then lexicographic), 1 = prefer largest |x|.
 *
 * Build: gcc -O3 -march=native -fopenmp -o k2 k2.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>

typedef struct {
    int a, b, c, d;
    int x0, x1, w0, w1;
    int64_t mu2;
    int nmin;
    double th, ph, tr;
    int lx, lw;
} mat;

static long N, L;
static mat *S; static long nS, capS;
static int RULE = 0;

static long gcdl(long a, long b) { a = labs(a); b = labs(b); while (b) { long t = a % b; a = b; b = t; } return a; }
static long egcd(long a, long b, long *x, long *y) {
    if (b == 0) { *x = (a >= 0) ? 1 : -1; *y = 0; return labs(a); }
    long x1, y1; long g = egcd(b, a % b, &x1, &y1);
    *x = y1; *y = x1 - (a / b) * y1; return g;
}
static long floordiv(long p, long q) { long r = p / q; if ((p % q != 0) && ((p < 0) != (q < 0))) r--; return r; }

static void push(int a, int b, int c, int d) {
    if (nS == capS) { capS = capS ? 2 * capS : 1 << 16; S = realloc(S, capS * sizeof(mat)); }
    memset(&S[nS], 0, sizeof(mat));
    S[nS].a = a; S[nS].b = b; S[nS].c = c; S[nS].d = d; nS++;
}

/* shell = 1: N/2 <= ||A|| < N ; shell = 0: ||A|| < N */
static void enumerate(int shell) {
    L = N - 1;
    for (long a = -L; a <= L; a++) for (long b = -L; b <= L; b++) {
        if (a * a + b * b >= N * N) continue;
        long x, y; if (egcd(a, b, &x, &y) != 1) continue;
        long d0 = x, c0 = -y;                       /* a d0 - b c0 = 1 */
        long n2 = a * a + b * b;
        double ts = -(double)(c0 * a + d0 * b) / (double)n2;
        double rad = sqrt((double)N * N / (double)n2) + 2;
        for (long t = (long)floor(ts - rad); t <= (long)ceil(ts + rad); t++) {
            long c = c0 + t * a, d = d0 + t * b;
            long f2 = a * a + b * b + c * c + d * d;
            if (f2 >= N * N) continue;
            if (shell && 4 * f2 < N * N) continue;
            push((int)a, (int)b, (int)c, (int)d);
        }
    }
}

/* exact mu and minimisers */
static void mu_exact(mat *A) {
    long a = A->a, b = A->b, c = A->c, d = A->d;
    long q11 = 1 + a * a + c * c, q12 = a * b + c * d, q22 = 1 + b * b + d * d;
#define QF(p0, p1) (q11 * (p0) * (p0) + 2 * q12 * (p0) * (p1) + q22 * (p1) * (p1))
#define BF(p0, p1, r0, r1) (q11 * (p0) * (r0) + q12 * ((p0) * (r1) + (p1) * (r0)) + q22 * (p1) * (r1))
    long u0 = 1, u1 = 0, v0 = 0, v1 = 1, t;
    for (int it = 0; it < 200; it++) {
        if (QF(u0, u1) > QF(v0, v1)) { t = u0; u0 = v0; v0 = t; t = u1; u1 = v1; v1 = t; }
        long qu = QF(u0, u1), bb = BF(u0, u1, v0, v1);
        long m = floordiv(2 * bb + qu, 2 * qu);     /* nearest integer to bb/qu */
        if (m == 0) break;
        v0 -= m * u0; v1 -= m * u1;
    }
    if (QF(u0, u1) > QF(v0, v1)) { t = u0; u0 = v0; v0 = t; t = u1; u1 = v1; v1 = t; }
    {   /* verify reduction */
        long qu = QF(u0, u1), qv = QF(v0, v1), bb = BF(u0, u1, v0, v1);
        if (!(labs(2 * bb) <= qu && qu <= qv)) { fprintf(stderr, "reduction failed\n"); exit(7); }
    }
    long best = -1; int nm = 0; long bx0 = 0, bx1 = 0;
    long cand[64][2]; int nc = 0;
    for (long i = -2; i <= 2; i++) for (long j = -2; j <= 2; j++) {
        long x0 = i * u0 + j * v0, x1 = i * u1 + j * v1;
        if (x0 == 0 && x1 == 0) continue;
        if (gcdl(x0, x1) != 1) continue;
        if (x0 < 0 || (x0 == 0 && x1 < 0)) continue;     /* up to sign */
        long y0 = a * x0 + b * x1, y1 = c * x0 + d * x1;
        long nx = x0 * x0 + x1 * x1, ny = y0 * y0 + y1 * y1, m2 = nx > ny ? nx : ny;
        if (best < 0 || m2 < best) { best = m2; nc = 0; }
        if (m2 == best) { cand[nc][0] = x0; cand[nc][1] = x1; nc++; }
    }
    /* dedupe */
    nm = 0;
    for (int i = 0; i < nc; i++) {
        int dup = 0;
        for (int j = 0; j < i; j++) if (cand[j][0] == cand[i][0] && cand[j][1] == cand[i][1]) dup = 1;
        if (dup) continue;
        nm++;
        long nx = cand[i][0] * cand[i][0] + cand[i][1] * cand[i][1];
        long nb = bx0 * bx0 + bx1 * bx1;
        int take;
        if (nm == 1) take = 1;
        else if (RULE == 0) take = (nx < nb) || (nx == nb && (cand[i][0] < bx0 || (cand[i][0] == bx0 && cand[i][1] < bx1)));
        else take = (nx > nb) || (nx == nb && (cand[i][0] < bx0 || (cand[i][0] == bx0 && cand[i][1] < bx1)));
        if (take) { bx0 = cand[i][0]; bx1 = cand[i][1]; }
    }
    A->x0 = (int)bx0; A->x1 = (int)bx1;
    A->w0 = (int)(a * bx0 + b * bx1); A->w1 = (int)(c * bx0 + d * bx1);
    A->mu2 = best; A->nmin = nm;
    long nx = bx0 * bx0 + bx1 * bx1, nw = (long)A->w0 * A->w0 + (long)A->w1 * A->w1;
    int lx = 0; while ((1L << (2 * (lx + 1))) <= nx) lx++;
    int lw = 0; while ((1L << (2 * (lw + 1))) <= nw) lw++;
    A->lx = lx; A->lw = lw;
#undef QF
#undef BF
}

static void reduce_torus(double *th, double *ph) {
    /* (theta,phi) modulo (pi,pi) and (0,2pi): theta in [0,pi), phi in [0,2pi) */
    double k = floor(*th / M_PI);
    *th -= k * M_PI; *ph -= k * M_PI;
    if (*th >= M_PI) { *th -= M_PI; *ph -= M_PI; }
    if (*th < 0) { *th += M_PI; *ph += M_PI; }
    *ph = fmod(*ph, 2 * M_PI); if (*ph < 0) *ph += 2 * M_PI;
    if (*ph >= 2 * M_PI) *ph -= 2 * M_PI;
}

static void angles(mat *A) {
    double a = A->a, b = A->b, c = A->c, d = A->d;
    double al = atan2(b - c, a + d), be = atan2(b + c, a - d);
    double th = 0.5 * (al - be), ph = 0.5 * (al + be);
    reduce_torus(&th, &ph);
    A->th = th; A->ph = ph;
    double n2 = a * a + b * b + c * c + d * d;
    A->tr = 0.5 * acosh(n2 / 2.0);
}

static void prepare(int nthr) {
    #pragma omp parallel for num_threads(nthr) schedule(static)
    for (long i = 0; i < nS; i++) { mu_exact(&S[i]); angles(&S[i]); }
}

/* ------------------------------------------------------------------------------------------------ */
/* exact additive energy of a subset (indices into S)                                                */
/* ------------------------------------------------------------------------------------------------ */
static int cmp_u64(const void *p, const void *q) { uint64_t a = *(const uint64_t *)p, b = *(const uint64_t *)q; return (a > b) - (a < b); }

static uint64_t energy_small(const long *idx, long n) {
    if (n == 0) return 0;
    uint64_t *k = malloc((size_t)n * n * sizeof(uint64_t));
    long off = 2 * N + 2; size_t m = 0;
    for (long i = 0; i < n; i++) for (long j = 0; j < n; j++) {
        const mat *P = &S[idx[i]], *Q = &S[idx[j]];
        uint64_t key = (uint64_t)(P->a + Q->a + off);
        key = (key << 13) | (uint64_t)(P->b + Q->b + off);
        key = (key << 13) | (uint64_t)(P->c + Q->c + off);
        key = (key << 13) | (uint64_t)(P->d + Q->d + off);
        k[m++] = key;
    }
    qsort(k, m, sizeof(uint64_t), cmp_u64);
    uint64_t E = 0;
    for (size_t u = 0; u < m;) { size_t v = u; while (v < m && k[v] == k[u]) v++; uint64_t r = v - u; E += r * r; u = v; }
    free(k);
    return E;
}

/* large sets: group by first row; slice by first row (A,B) of the sum; count (C,D) in a dense 2D array */
typedef struct { int b; int off; int len; } rowrec;
static uint64_t energy_large(const long *idx, long n, int nthr) {
    long FW = 2 * L + 1;
    int *rowcnt = calloc((size_t)FW * FW, sizeof(int));
    for (long i = 0; i < n; i++) { const mat *P = &S[idx[i]]; rowcnt[(long)(P->a + L) * FW + (P->b + L)]++; }
    /* rows grouped by a, sorted by b */
    long *astart = calloc(FW + 1, sizeof(long));
    long nrows = 0;
    for (long a = 0; a < FW; a++) { astart[a] = nrows; for (long b = 0; b < FW; b++) if (rowcnt[a * FW + b]) nrows++; }
    astart[FW] = nrows;
    rowrec *R = malloc((nrows + 1) * sizeof(rowrec));
    int *rowpos = malloc((size_t)FW * FW * sizeof(int));
    long pos = 0, cdoff = 0;
    for (long a = 0; a < FW; a++) for (long b = 0; b < FW; b++) {
        int k = rowcnt[a * FW + b];
        if (!k) { rowpos[a * FW + b] = -1; continue; }
        R[pos].b = (int)(b - L); R[pos].off = (int)cdoff; R[pos].len = k; rowpos[a * FW + b] = (int)pos;
        pos++; cdoff += k;
    }
    int *cdc = malloc(n * sizeof(int)), *cdd = malloc(n * sizeof(int));
    int *fill = calloc(nrows, sizeof(int));
    for (long i = 0; i < n; i++) {
        const mat *P = &S[idx[i]];
        int r = rowpos[(long)(P->a + L) * FW + (P->b + L)];
        long o = R[r].off + fill[r]++;
        cdc[o] = P->c; cdd[o] = P->d;
    }
    free(fill); free(rowpos); free(rowcnt);
    long W = 4 * L + 1, off = 2 * L;
    uint64_t E = 0;
    #pragma omp parallel num_threads(nthr) reduction(+:E)
    {
        uint32_t *cnt = calloc((size_t)W * W, sizeof(uint32_t));
        uint32_t *touched = malloc((size_t)W * W * sizeof(uint32_t));
        long *bcount = malloc((W + 1) * sizeof(long));
        size_t pcap = 1 << 20; uint32_t *pairs = malloc(pcap * 2 * sizeof(uint32_t));
        #pragma omp for schedule(dynamic, 1)
        for (long As = -2 * L; As <= 2 * L; As++) {
            /* count row pairs per B */
            memset(bcount, 0, (W + 1) * sizeof(long));
            size_t np = 0;
            for (long a1 = -L; a1 <= L; a1++) {
                long a2 = As - a1; if (a2 < -L || a2 > L) continue;
                long s1 = astart[a1 + L], e1 = astart[a1 + L + 1], s2 = astart[a2 + L], e2 = astart[a2 + L + 1];
                if (s1 == e1 || s2 == e2) continue;
                for (long i = s1; i < e1; i++) for (long j = s2; j < e2; j++) { bcount[R[i].b + R[j].b + off + 1]++; np++; }
            }
            if (np == 0) continue;
            for (long k = 1; k <= W; k++) bcount[k] += bcount[k - 1];
            if (np > pcap) { pcap = np; pairs = realloc(pairs, pcap * 2 * sizeof(uint32_t)); }
            for (long a1 = -L; a1 <= L; a1++) {
                long a2 = As - a1; if (a2 < -L || a2 > L) continue;
                long s1 = astart[a1 + L], e1 = astart[a1 + L + 1], s2 = astart[a2 + L], e2 = astart[a2 + L + 1];
                if (s1 == e1 || s2 == e2) continue;
                for (long i = s1; i < e1; i++) for (long j = s2; j < e2; j++) {
                    long p = bcount[R[i].b + R[j].b + off]++;
                    pairs[2 * p] = (uint32_t)i; pairs[2 * p + 1] = (uint32_t)j;
                }
            }
            /* bcount[k] now = end of bucket k; bucket k starts at previous end */
            long start = 0;
            for (long k = 0; k < W; k++) {
                long end = bcount[k];
                if (end == start) continue;
                size_t tn = 0;
                for (long p = start; p < end; p++) {
                    const rowrec *r1 = &R[pairs[2 * p]], *r2 = &R[pairs[2 * p + 1]];
                    const int *c1 = cdc + r1->off, *d1 = cdd + r1->off, *c2 = cdc + r2->off, *d2 = cdd + r2->off;
                    for (int u = 0; u < r1->len; u++) {
                        long base = (long)(c1[u] + off) * W + (d1[u] + off);
                        for (int v = 0; v < r2->len; v++) {
                            long ix = base + (long)c2[v] * W + d2[v];
                            if (cnt[ix]++ == 0) touched[tn++] = (uint32_t)ix;
                        }
                    }
                }
                for (size_t q = 0; q < tn; q++) { uint64_t r = cnt[touched[q]]; E += r * r; cnt[touched[q]] = 0; }
                start = end;
            }
        }
        free(cnt); free(touched); free(bcount); free(pairs);
    }
    free(R); free(astart); free(cdc); free(cdd);
    return E;
}

static uint64_t energy_set(const long *idx, long n, int nthr) {
    if (n <= 2500) return energy_small(idx, n);
    return energy_large(idx, n, nthr);
}

/* ------------------------------------------------------------------------------------------------ */
/* box decompositions                                                                                 */
/* ------------------------------------------------------------------------------------------------ */
typedef struct { uint64_t key; long i; } kv;
static int cmp_kv(const void *p, const void *q) { uint64_t a = ((const kv *)p)->key, b = ((const kv *)q)->key; return (a > b) - (a < b); }

static uint64_t boxkey(const mat *A, double K, double oth, double oph) {
    double th = A->th + oth, ph = A->ph + oph;
    reduce_torus(&th, &ph);
    uint64_t i = (uint64_t)floor(th * K), j = (uint64_t)floor(ph * K);
    return (i << 32) | j;
}
static uint64_t slabkey(const mat *A, double c, double oth, double oph, double ot) {
    double th = A->th + oth, ph = A->ph + oph;
    reduce_torus(&th, &ph);
    uint64_t i = (uint64_t)floor(th * N / c), j = (uint64_t)floor(ph * N / c), k = (uint64_t)floor((A->tr + ot) / c);
    return (i << 42) | (j << 21) | k;
}

/* sort the subset by key; returns array of kv */
static kv *group(const long *idx, long n, int mode, double K, double c, double oth, double oph, double ot) {
    kv *g = malloc((n + 1) * sizeof(kv));
    for (long i = 0; i < n; i++) {
        g[i].i = idx[i];
        g[i].key = (mode == 0) ? boxkey(&S[idx[i]], K, oth, oph) : slabkey(&S[idx[i]], c, oth, oph, ot);
    }
    qsort(g, n, sizeof(kv), cmp_kv);
    return g;
}

/* sum over boxes of E(P_box) (exact) */
static uint64_t boxsum_energy(const long *idx, long n, double K, int nthr) {
    kv *g = group(idx, n, 0, K, 0, 0, 0, 0);
    uint64_t tot = 0;
    long *tmp = malloc((n + 1) * sizeof(long));
    for (long s = 0; s < n;) {
        long e = s; while (e < n && g[e].key == g[s].key) e++;
        for (long u = s; u < e; u++) tmp[u - s] = g[u].i;
        tot += energy_set(tmp, e - s, nthr);
        s = e;
    }
    free(tmp); free(g);
    return tot;
}

static long iabs(long v) { return v < 0 ? -v : v; }
static int det0(const mat *P, const mat *Q) {
    long da = P->a - Q->a, db = P->b - Q->b, dc = P->c - Q->c, dd = P->d - Q->d;
    return da * dd - db * dc == 0;
}
/* line through P != Q (det(P-Q)=0): returns |x'|^2, |w'|^2 */
static void line_xw(const mat *P, const mat *Q, long *nx2, long *nw2) {
    long da = Q->a - P->a, db = Q->b - P->b, dc = Q->c - P->c, dd = Q->d - P->d;
    /* D = m w (Jx)^T ; column space spanned by w: take a nonzero column */
    long w0, w1;
    if (da != 0 || dc != 0) { w0 = da; w1 = dc; } else { w0 = db; w1 = dd; }
    long g = gcdl(w0, w1); w0 /= g; w1 /= g;
    long r0, r1;   /* row space spanned by Jx */
    if (da != 0 || db != 0) { r0 = da; r1 = db; } else { r0 = dc; r1 = dd; }
    g = gcdl(r0, r1); r0 /= g; r1 /= g;
    *nx2 = r0 * r0 + r1 * r1; *nw2 = w0 * w0 + w1 * w1;
}

/* ------------------------------------------------------------------------------------------------ */
static int layer_id(const mat *A) { return A->lx * 64 + A->lw; }

static void mode_geom(int nthr) {
    enumerate(1); prepare(nthr);
    printf("N=%ld shell=%ld rule=%d\n", N, nS, RULE);
    /* Lemma 2 and 5, multiplicity */
    double r1 = 0, r2 = 0, mumax = 0; long multi = 0; int maxmult = 0;
    double sig1min = 1e300;
    for (long i = 0; i < nS; i++) {
        mat *A = &S[i];
        double v0 = cos(A->ph), v1 = sin(A->ph), u0 = cos(A->th), u1 = -sin(A->th);
        double nx = sqrt((double)A->x0 * A->x0 + (double)A->x1 * A->x1), nw = sqrt((double)A->w0 * A->w0 + (double)A->w1 * A->w1);
        double s1 = fabs(v0 * A->x0 + v1 * A->x1) / nx;               /* |sin angle(v1, Jx)| */
        double s2 = fabs(u0 * A->w1 - u1 * A->w0) / nw;               /* |sin angle(u1, w)| */
        double q1 = s1 / (nw / (N * nx)), q2 = s2 / (nx / (N * nw));
        if (q1 > r1) r1 = q1; if (q2 > r2) r2 = q2;
        double mu = sqrt((double)A->mu2) / sqrt((double)N); if (mu > mumax) mumax = mu;
        if (A->nmin > 1) multi++; if (A->nmin > maxmult) maxmult = A->nmin;
        double sg = exp(A->tr) / N; if (sg < sig1min) sig1min = sg;
    }
    printf("LEMMA2 max |sin(v1,Jx)|*N|x|/|w| = %.5f ; max |sin(u1,w)|*N|w|/|x| = %.5f (claimed <= 2.05)\n", r1, r2);
    printf("LEMMA5 max mu/sqrt(N) = %.5f (claimed <= 1.2; Minkowski 1.128*(1+2/N^2)^(1/4))  min sigma1/N = %.5f\n", mumax, sig1min);
    printf("MINIMISERS non-unique: %ld of %ld (max multiplicity %d)\n", multi, nS, maxmult);

    /* layers */
    int maxl = 0; for (long i = 0; i < nS; i++) { if (S[i].lx > maxl) maxl = S[i].lx; if (S[i].lw > maxl) maxl = S[i].lw; }
    long *lcount = calloc(64 * 64, sizeof(long));
    for (long i = 0; i < nS; i++) lcount[layer_id(&S[i])]++;

    /* slabs */
    double cs[4] = {0.05, 0.1, 0.2, 0.45};
    double offs[4][3] = {{0, 0, 0}, {0.37, 0.61, 0.29}, {0.73, 0.19, 0.83}, {0.11, 0.89, 0.53}};
    long *all = malloc(nS * sizeof(long)); for (long i = 0; i < nS; i++) all[i] = i;
    for (int ci = 0; ci < 4; ci++) {
        double c = cs[ci];
        long noncol = 0, maxocc = 0; double worst_mu = 0, worst_line = 0, worst_line_big = 0; long occ_big_max = 0;
        long lay_maxocc[64 * 64]; memset(lay_maxocc, 0, sizeof lay_maxocc);
        double lay_worst[64 * 64]; for (int q = 0; q < 64 * 64; q++) lay_worst[q] = 0;
        long nslabs = 0, nmulti = 0;
        for (int oi = 0; oi < 4; oi++) {
            kv *g = group(all, nS, 1, 0, c, offs[oi][0] * c / N, offs[oi][1] * c / N, offs[oi][2] * c);
            for (long s = 0; s < nS;) {
                long e = s; while (e < nS && g[e].key == g[s].key) e++;
                long k = e - s; nslabs++;
                if (k > maxocc) maxocc = k;
                if (k >= 2) {
                    nmulti++;
                    for (long u = s; u < e; u++) for (long v = u + 1; v < e; v++) if (!det0(&S[g[u].i], &S[g[v].i])) noncol++;
                    long nx2, nw2; line_xw(&S[g[s].i], &S[g[s + 1].i], &nx2, &nw2);
                    long mx2 = nx2 > nw2 ? nx2 : nw2;
                    double rl = (double)(k - 1) * (double)mx2 / (double)N;
                    if (rl > worst_line) worst_line = rl;
                    if (mx2 >= N) { if (k > occ_big_max) occ_big_max = k; }
                    int64_t mumin = INT64_MAX;
                    for (long u = s; u < e; u++) if (S[g[u].i].mu2 < mumin) mumin = S[g[u].i].mu2;
                    double rm = (double)(k - 1) * (double)mumin / (double)N; if (rm > worst_mu) worst_mu = rm;
                }
                /* per-layer occupancy */
                for (long u = s; u < e;) {
                    /* count points of each layer inside this slab (k is small) */
                    int lid = layer_id(&S[g[u].i]); long cntl = 0;
                    for (long v = s; v < e; v++) if (layer_id(&S[g[v].i]) == lid) cntl++;
                    if (cntl > lay_maxocc[lid]) lay_maxocc[lid] = cntl;
                    int lx = lid / 64, lw = lid % 64; double M = (double)(1L << (lx > lw ? lx : lw));
                    double rr = (double)(cntl - 1) / ((double)N / (M * M)); if (rr > lay_worst[lid]) lay_worst[lid] = rr;
                    u++;
                }
                s = e;
            }
            free(g);
        }
        printf("SLAB c=%.2f: slabs(4 offsets)=%ld multi=%ld maxocc=%ld noncollinear_pairs=%ld  max (occ-1)*mu_min^2/N=%.4f  "
               "max (occ-1)*max(|x'|,|w'|)^2/N=%.4f  max occ when max(|x'|,|w'|)^2>=N: %ld\n",
               c, nslabs, nmulti, maxocc, noncol, worst_mu, worst_line, occ_big_max);
        printf("SLAB c=%.2f per-layer: ", c);
        for (int lx = 0; lx <= maxl; lx++) for (int lw = 0; lw <= maxl; lw++) {
            int lid = lx * 64 + lw; if (!lcount[lid]) continue;
            double M = (double)(1L << (lx > lw ? lx : lw));
            printf("(%d,%d):occ=%ld bound1+N/M^2=%.1f r=%.3f ", 1 << lx, 1 << lw, lay_maxocc[lid], 1 + N / (M * M), lay_worst[lid]);
        }
        printf("\n");
        (void)worst_line_big;
    }

    /* cap counts at K = s*M^2 boxes: distinct canonical lines, distinct [x], distinct [w] */
    long *lidx = malloc(nS * sizeof(long));
    printf("CAPS (box side s/M^2, 4 offsets; max distinct canonical lines / directions per box)\n");
    for (int lx = 0; lx <= maxl; lx++) for (int lw = 0; lw <= maxl; lw++) {
        int lid = lx * 64 + lw; if (!lcount[lid]) continue;
        long n = 0; for (long i = 0; i < nS; i++) if (layer_id(&S[i]) == lid) lidx[n++] = i;
        double X = 1L << lx, Wd = 1L << lw, M = X > Wd ? X : Wd;
        printf("  layer (%g,%g) n=%ld XW/N=%.3f M^2/N=%.3f |P|/(N X W)=%.3f :", X, Wd, n, X * Wd / N, M * M / N, n / (N * X * Wd));
        for (int si = 0; si < 3; si++) {
            double sfac = (si == 0) ? 1 : (si == 1 ? 2 : 4);
            double K = M * M / sfac;
            long maxlines = 0, maxdx = 0, maxdw = 0;
            for (int oi = 0; oi < 4; oi++) {
                kv *g = group(lidx, n, 0, K, 0, offs[oi][0] / K, offs[oi][1] / K, 0);
                for (long s = 0; s < n;) {
                    long e = s; while (e < n && g[e].key == g[s].key) e++;
                    /* distinct lines (x,w) up to overall sign; distinct [x]; distinct [w] */
                    long nl = 0, ndx = 0, ndw = 0;
                    for (long u = s; u < e; u++) {
                        const mat *A = &S[g[u].i]; int newl = 1, newx = 1, neww = 1;
                        for (long v = s; v < u; v++) {
                            const mat *B = &S[g[v].i];
                            int sx = (A->x0 == B->x0 && A->x1 == B->x1), sxm = (A->x0 == -B->x0 && A->x1 == -B->x1);
                            int sw = (A->w0 == B->w0 && A->w1 == B->w1), swm = (A->w0 == -B->w0 && A->w1 == -B->w1);
                            if ((sx && sw) || (sxm && swm)) newl = 0;
                            if (sx || sxm) newx = 0;
                            if (sw || swm) neww = 0;
                        }
                        nl += newl; ndx += newx; ndw += neww;
                    }
                    if (nl > maxlines) maxlines = nl; if (ndx > maxdx) maxdx = ndx; if (ndw > maxdw) maxdw = ndw;
                    s = e;
                }
                free(g);
            }
            printf(" s=%g:lines=%ld,[x]=%ld,[w]=%ld", sfac, maxlines, maxdx, maxdw);
        }
        printf("  (ALT bound per direction: 4X^2/M^2+52XW/N+1=%.1f, 4W^2/M^2+52XW/N+1=%.1f)\n",
               4 * X * X / (M * M) + 52 * X * Wd / N + 1, 4 * Wd * Wd / (M * M) + 52 * X * Wd / N + 1);
    }
    fflush(stdout);
}

/* canonical-line statistics of a layer: number of distinct lines and sum of cubes of points per line */
static int cmp_line(const void *p, const void *q) {
    const long *a = p, *b = q;
    for (int k = 0; k < 4; k++) { if (a[k] < b[k]) return -1; if (a[k] > b[k]) return 1; }
    return 0;
}
static void line_stats(const long *idx, long n, long *nlines, double *cube, long *maxpts) {
    long *t = malloc(n * 4 * sizeof(long));
    for (long i = 0; i < n; i++) {
        const mat *A = &S[idx[i]];
        long x0 = A->x0, x1 = A->x1, w0 = A->w0, w1 = A->w1;
        if (x0 < 0 || (x0 == 0 && x1 < 0)) { x0 = -x0; x1 = -x1; w0 = -w0; w1 = -w1; }
        t[4 * i] = x0; t[4 * i + 1] = x1; t[4 * i + 2] = w0; t[4 * i + 3] = w1;
    }
    qsort(t, n, 4 * sizeof(long), cmp_line);
    long nl = 0, mp = 0; double cb = 0;
    for (long s = 0; s < n;) {
        long e = s; while (e < n && cmp_line(&t[4 * e], &t[4 * s]) == 0) e++;
        nl++; double k = (double)(e - s); cb += k * k * k; if (e - s > mp) mp = e - s;
        s = e;
    }
    *nlines = nl; *cube = cb; *maxpts = mp;
    free(t);
}

static void mode_energy(int nthr) {
    enumerate(1); prepare(nthr);
    printf("N=%ld shell=%ld rule=%d\n", N, nS, RULE);
    int maxl = 0; for (long i = 0; i < nS; i++) { if (S[i].lx > maxl) maxl = S[i].lx; if (S[i].lw > maxl) maxl = S[i].lw; }
    long *lidx = malloc(nS * sizeof(long));
    double N4 = pow((double)N, 4);
    uint64_t Esum = 0;
    for (int lx = 0; lx <= maxl; lx++) for (int lw = 0; lw <= maxl; lw++) {
        long n = 0; for (long i = 0; i < nS; i++) if (S[i].lx == lx && S[i].lw == lw) lidx[n++] = i;
        if (!n) continue;
        double X = 1L << lx, Wd = 1L << lw, M = X > Wd ? X : Wd;
        double t0 = omp_get_wtime();
        uint64_t E = energy_set(lidx, n, nthr);
        Esum += E;
        double K1 = M * M, K2 = 2 * M * M, K3 = N / 2.0, K4 = N;
        uint64_t s1 = boxsum_energy(lidx, n, K1, nthr), s2 = boxsum_energy(lidx, n, K2, nthr);
        uint64_t s3 = boxsum_energy(lidx, n, K3, nthr), s4 = boxsum_energy(lidx, n, K4, nthr);
        /* slab sums, c = 0.1: sum |P cap slab|^3 and sum E(P cap slab), max occupancy */
        double c = 0.1;
        kv *g = group(lidx, n, 1, 0, c, 0, 0, 0);
        double cube = 0; long maxocc = 0; uint64_t sE = 0;
        long *tmp = malloc(n * sizeof(long));
        for (long s = 0; s < n;) {
            long e = s; while (e < n && g[e].key == g[s].key) e++;
            double k = (double)(e - s); cube += k * k * k; if (e - s > maxocc) maxocc = e - s;
            for (long u = s; u < e; u++) tmp[u - s] = g[u].i;
            sE += energy_set(tmp, e - s, 1);
            s = e;
        }
        free(g); free(tmp);
        long nlines, maxpts; double lcube; line_stats(lidx, n, &nlines, &lcube, &maxpts);
        double occb = 1 + N / (M * M);
        double a_alt = (double)N * N * occb * occb * (double)n;                 /* N^2 (1+N/M^2)^2 |P| */
        double b_alt = pow(M, 4) * pow((double)N, 3) / (X * Wd);                 /* N^3 M^4/(XW) */
        double a_nat = (double)N * N * cube;                                     /* N^2 sum_slabs |P cap slab|^3 */
        double b_nat = pow(M, 4) * lcube;                                        /* M^4 sum_lines |l cap P|^3 */
        printf("LAYER (%g,%g) n=%ld E=%llu E/N^4=%.5f E/n^2=%.4f lines=%ld (X^2W^2=%g) maxpts/line=%ld (3N/XW=%.1f) "
               "slab_maxocc=%ld (1+N/M^2=%.2f)\n", X, Wd, n, (unsigned long long)E, E / N4, (double)E / ((double)n * n),
               nlines, X * X * Wd * Wd, maxpts, 3.0 * N / (X * Wd), maxocc, occb);
        printf("   R(M^2)=%.4f R(2M^2)=%.4f R(N/2)=%.4f R(N)=%.4f  E/(N^2*sum_slab E)=%.4f\n",
               E / (K1 * K1 * (double)s1), E / (K2 * K2 * (double)s2), E / (K3 * K3 * (double)s3), E / (K4 * K4 * (double)s4),
               E / ((double)N * N * (double)sE));
        printf("   E/a_nat=%.3g E/b_nat=%.3g  E/a_alt=%.3g E/b_alt=%.3g  a_alt/N^4=%.3g b_alt/N^4=%.3g min/N^4=%.3g  "
               "sqrt(a_alt*b_alt)/N^4=%.3g  [%.1fs]\n",
               E / a_nat, E / b_nat, E / a_alt, E / b_alt, a_alt / N4, b_alt / N4, fmin(a_alt, b_alt) / N4,
               sqrt(a_alt * b_alt) / N4, omp_get_wtime() - t0);
        fflush(stdout);
    }
    printf("SUM over layers of E = %llu (sum/N^4 = %.4f)\n", (unsigned long long)Esum, Esum / N4);
    long *all = malloc(nS * sizeof(long)); for (long i = 0; i < nS; i++) all[i] = i;
    double t0 = omp_get_wtime();
    uint64_t Esh = energy_set(all, nS, nthr);
    printf("SHELL E=%llu E/N^4=%.4f E/n^2=%.4f [%.1fs]\n", (unsigned long long)Esh, Esh / N4, (double)Esh / ((double)nS * nS), omp_get_wtime() - t0);
}

static void mode_sweep(int nthr, int lx, int lw) {
    enumerate(1); prepare(nthr);
    long *lidx = malloc(nS * sizeof(long)); long n = 0;
    for (long i = 0; i < nS; i++) if (S[i].lx == lx && S[i].lw == lw) lidx[n++] = i;
    uint64_t E = energy_set(lidx, n, nthr);
    printf("N=%ld layer (%d,%d) n=%ld E=%llu\n", N, 1 << lx, 1 << lw, n, (unsigned long long)E);
    for (double K = 1; K <= 2 * N; K *= 2) {
        uint64_t s = boxsum_energy(lidx, n, K, nthr);
        printf("  K=%g sumE=%llu R(K)=E/(K^2 sumE)=%.4f  E/sumE=%.4f\n", K, (unsigned long long)s, E / (K * K * (double)s), (double)E / s);
        fflush(stdout);
    }
}

/* Grid-free test of Lemma 4.  Every line l(x,w) = {C : Cx = w} with |x||w| < 2N (x up to sign); its points
 * C_k = C_0 + k w (Jx)^T in Sh_N, split into runs of consecutive k.  Lines are bucketed by
 * rho = |q|/N = max(|x|,|w|)/(min(|x|,|w|) N): bucket 0 is ALT's non-trivial case rho < 1/100, bucket 1 is
 * 1/100 <= rho < 1/10, bucket 2 is rho >= 1/10 (ALT's trivial case is buckets 1-2: <= 201 points per line).
 *   - step ratio: min over consecutive pairs of |dphi| N^2/|w|^2 (|w| >= |x|) or |dtheta| N^2/|x|^2 (|x| > |w|);
 *     ALT step 4 claims >= 0.94 in bucket 0, and no sign change of dphi (dtheta) inside a run;
 *   - exact maximal number of consecutive run points in a window c/N x c/N x c (theta, phi, t), all placements;
 *     ALT step 5 claims (count-1) max(|x|,|w|)^2/N <= 1.064 c in bucket 0. */
#define NB 3
static void mode_lines(int nthr) {
    const double cs[4] = {0.05, 0.1, 0.2, 0.45};
    long R0 = 2 * N;
    double gmin_step[NB]; long arg_step[NB][4];
    double gmax_win[NB][4]; long arg_win[NB][4][4];
    long gsignchg[NB], nlines[NB], nruns[NB], maxpts[NB];
    for (int b = 0; b < NB; b++) { gmin_step[b] = 1e300; gsignchg[b] = nlines[b] = nruns[b] = maxpts[b] = 0; for (int ci = 0; ci < 4; ci++) gmax_win[b][ci] = 0; }
    memset(arg_step, 0, sizeof(arg_step)); memset(arg_win, 0, sizeof(arg_win));
    #pragma omp parallel num_threads(nthr)
    {
        double lmin_step[NB]; long larg_step[NB][4];
        double lmax_win[NB][4]; long larg_win[NB][4][4];
        long lsign[NB], lnl[NB], lnr[NB], lmaxp[NB];
        for (int b = 0; b < NB; b++) { lmin_step[b] = 1e300; lsign[b] = lnl[b] = lnr[b] = lmaxp[b] = 0; for (int ci = 0; ci < 4; ci++) lmax_win[b][ci] = 0; }
        memset(larg_step, 0, sizeof(larg_step)); memset(larg_win, 0, sizeof(larg_win));
        int cap = 8 * (int)N + 16;
        double *th = malloc(cap * sizeof(double)), *ph = malloc(cap * sizeof(double)), *tt = malloc(cap * sizeof(double));
        double *al = malloc(cap * sizeof(double)), *be = malloc(cap * sizeof(double));
        long *kk = malloc(cap * sizeof(long));
        #pragma omp for schedule(dynamic, 1)
        for (long x0 = 0; x0 < R0; x0++) {
            for (long x1 = -R0; x1 < R0; x1++) {
                if (x0 == 0 && x1 <= 0) continue;
                long nx = x0 * x0 + x1 * x1;
                if (nx >= R0 * R0) continue;
                long y0, y1;
                if (egcd(x0, x1, &y1, &y0) != 1) continue;     /* x0*y1 + x1*y0 = 1 */
                y0 = -y0;                                        /* x0*y1 - x1*y0 = 1 */
                double Rw = (double)R0 / sqrt((double)nx);
                long Wi = (long)Rw + 1;
                for (long w0 = -Wi; w0 <= Wi; w0++) for (long w1 = -Wi; w1 <= Wi; w1++) {
                    long nw = w0 * w0 + w1 * w1;
                    if (nw == 0 || nx * nw >= R0 * R0) continue;
                    long z0, z1;
                    if (egcd(w0, w1, &z1, &z0) != 1) continue;   /* w0*z1 + w1*z0 = 1 */
                    z0 = -z0;                                    /* w0*z1 - w1*z0 = 1 */
                    long c11 = w0 * y1 - z0 * x1, c12 = -w0 * y0 + z0 * x0;
                    long c21 = w1 * y1 - z1 * x1, c22 = -w1 * y0 + z1 * x0;
                    long d11 = -w0 * x1, d12 = w0 * x0, d21 = -w1 * x1, d22 = w1 * x0;
                    double A2 = (double)(d11 * d11 + d12 * d12 + d21 * d21 + d22 * d22);
                    double B1 = (double)(c11 * d11 + c12 * d12 + c21 * d21 + c22 * d22);
                    double C2 = (double)(c11 * c11 + c12 * c12 + c21 * c21 + c22 * c22);
                    double disc = B1 * B1 - A2 * (C2 - (double)N * N);
                    if (disc < 0) continue;
                    double kc = -B1 / A2, kr = sqrt(disc) / A2;
                    long klo = (long)floor(kc - kr) - 1, khi = (long)ceil(kc + kr) + 1;
                    int np = 0;
                    for (long k = klo; k <= khi; k++) {
                        long a = c11 + k * d11, b = c12 + k * d12, c = c21 + k * d21, d = c22 + k * d22;
                        long f2 = a * a + b * b + c * c + d * d;
                        if (f2 >= N * N || 4 * f2 < N * N) continue;
                        if (np >= cap) { fprintf(stderr, "cap\n"); exit(9); }
                        al[np] = atan2((double)(b - c), (double)(a + d));
                        be[np] = atan2((double)(b + c), (double)(a - d));
                        tt[np] = 0.5 * acosh((double)f2 / 2.0);
                        kk[np] = k; np++;
                    }
                    if (np == 0) continue;
                    double mx2 = (double)(nx > nw ? nx : nw), mn2 = (double)(nx > nw ? nw : nx);
                    double rho = sqrt(mx2 / mn2) / (double)N;
                    int bk = rho < 0.01 ? 0 : (rho < 0.1 ? 1 : 2);
                    lnl[bk]++; if (np > lmaxp[bk]) lmaxp[bk] = np;
                    int s = 0;
                    while (s < np) {
                        int e = s;
                        while (e + 1 < np && kk[e + 1] == kk[e] + 1) e++;
                        int len = e - s + 1;
                        if (len >= 2) {
                            lnr[bk]++;
                            th[s] = 0; ph[s] = 0;
                            for (int i = s + 1; i <= e; i++) {
                                double da = al[i] - al[i - 1], db = be[i] - be[i - 1];
                                while (da > M_PI) da -= 2 * M_PI; while (da <= -M_PI) da += 2 * M_PI;
                                while (db > M_PI) db -= 2 * M_PI; while (db <= -M_PI) db += 2 * M_PI;
                                th[i] = th[i - 1] + 0.5 * (da - db);
                                ph[i] = ph[i - 1] + 0.5 * (da + db);
                            }
                            double *use = (nw >= nx) ? ph : th;
                            double scale = (double)N * N / mx2;
                            int sg0 = 0;
                            for (int i = s + 1; i <= e; i++) {
                                double dd = use[i] - use[i - 1];
                                double r = fabs(dd) * scale;
                                if (r < lmin_step[bk]) { lmin_step[bk] = r; larg_step[bk][0] = x0; larg_step[bk][1] = x1; larg_step[bk][2] = w0; larg_step[bk][3] = w1; }
                                int sg = dd > 0 ? 1 : (dd < 0 ? -1 : 0);
                                if (sg0 && sg && sg != sg0) lsign[bk]++;
                                if (sg) sg0 = sg;
                            }
                            for (int ci = 0; ci < 4; ci++) {
                                double wa = cs[ci] / (double)N, wt = cs[ci];
                                for (int i = s; i <= e; i++) {
                                    double thl = th[i], thh = th[i], phl = ph[i], phh = ph[i], tl = tt[i], th_ = tt[i];
                                    int j = i;
                                    while (j + 1 <= e) {
                                        double a1 = fmin(thl, th[j + 1]), a2 = fmax(thh, th[j + 1]);
                                        double b1 = fmin(phl, ph[j + 1]), b2 = fmax(phh, ph[j + 1]);
                                        double t1 = fmin(tl, tt[j + 1]), t2 = fmax(th_, tt[j + 1]);
                                        if (a2 - a1 > wa || b2 - b1 > wa || t2 - t1 > wt) break;
                                        thl = a1; thh = a2; phl = b1; phh = b2; tl = t1; th_ = t2; j++;
                                    }
                                    double v = (double)(j - i) * mx2 / (double)N;
                                    if (v > lmax_win[bk][ci]) { lmax_win[bk][ci] = v; larg_win[bk][ci][0] = x0; larg_win[bk][ci][1] = x1; larg_win[bk][ci][2] = w0; larg_win[bk][ci][3] = w1; }
                                }
                            }
                        }
                        s = e + 1;
                    }
                }
            }
        }
        #pragma omp critical
        {
            for (int b = 0; b < NB; b++) {
                if (lmin_step[b] < gmin_step[b]) { gmin_step[b] = lmin_step[b]; memcpy(arg_step[b], larg_step[b], sizeof(arg_step[b])); }
                for (int ci = 0; ci < 4; ci++) if (lmax_win[b][ci] > gmax_win[b][ci]) { gmax_win[b][ci] = lmax_win[b][ci]; memcpy(arg_win[b][ci], larg_win[b][ci], sizeof(arg_win[b][ci])); }
                gsignchg[b] += lsign[b]; nlines[b] += lnl[b]; nruns[b] += lnr[b]; if (lmaxp[b] > maxpts[b]) maxpts[b] = lmaxp[b];
            }
        }
        free(th); free(ph); free(tt); free(al); free(be); free(kk);
    }
    const char *bname[NB] = {"rho<0.01 (ALT non-trivial case)", "0.01<=rho<0.1", "rho>=0.1"};
    printf("LINES N=%ld (lines l(x,w) with |x||w| < 2N meeting Sh_N; rho = max(|x|,|w|)/(min(|x|,|w|) N))\n", N);
    for (int b = 0; b < NB; b++) {
        printf(" bucket %s: lines=%ld runs(len>=2)=%ld max points per line=%ld\n", bname[b], nlines[b], nruns[b], maxpts[b]);
        if (nruns[b] == 0) continue;
        printf("   step ratio min |dphi or dtheta| N^2/max(|x|,|w|)^2 = %.5f (ALT step 4, bucket 0: >= 0.94) at x=(%ld,%ld) w=(%ld,%ld)\n",
               gmin_step[b], arg_step[b][0], arg_step[b][1], arg_step[b][2], arg_step[b][3]);
        printf("   sign changes of dphi/dtheta inside runs = %ld (ALT: 0)\n", gsignchg[b]);
        for (int ci = 0; ci < 4; ci++)
            printf("   c=%.2f: max over window placements of (count-1) max(|x|,|w|)^2/N = %.4f (ALT bucket 0: <= 1.064c = %.4f) at x=(%ld,%ld) w=(%ld,%ld)\n",
                   cs[ci], gmax_win[b][ci], 1.064 * cs[ci], arg_win[b][ci][0], arg_win[b][ci][1], arg_win[b][ci][2], arg_win[b][ci][3]);
    }
}

static void mode_full(int nthr) {
    enumerate(0);
    long *all = malloc(nS * sizeof(long)); for (long i = 0; i < nS; i++) all[i] = i;
    uint64_t E = energy_set(all, nS, nthr);
    printf("FULL N=%ld |S_N|=%ld E=%llu E/|S|^2=%.4f\n", N, nS, (unsigned long long)E, (double)E / ((double)nS * nS));
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    N = atol(argv[2]);
    if (!strcmp(argv[1], "full")) { mode_full(argc > 3 ? atoi(argv[3]) : 8); return 0; }
    RULE = atoi(argv[3]); int nthr = atoi(argv[4]);
    if (!strcmp(argv[1], "geom")) mode_geom(nthr);
    else if (!strcmp(argv[1], "energy")) mode_energy(nthr);
    else if (!strcmp(argv[1], "sweep")) mode_sweep(nthr, atoi(argv[5]), atoi(argv[6]));
    else if (!strcmp(argv[1], "lines")) mode_lines(nthr);
    else { fprintf(stderr, "unknown mode\n"); return 1; }
    return 0;
}
