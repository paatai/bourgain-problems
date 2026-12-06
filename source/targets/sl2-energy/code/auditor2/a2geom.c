/*
 * AUDITOR2 independent check of the elementary geometry in ALT.md (no code shared with code/alt/).
 *
 * Mode "shell N c":  enumerate Sh_N = {A in SL_2(Z) : N/2 <= ||A||_F < N} and check, for every A:
 *   - Lemma 5:  mu(A) = min_{x primitive} max(|x|, |Ax|) <= 1.2 sqrt(N)   (Gauss reduction + local search;
 *               cross-checked by brute force when N <= 200)
 *   - Lemma 2:  |sin<([v1],[J x_A])| * N |x_A| / |w_A| <= 2.05 and |sin<([u1],[w_A])| * N |w_A| / |x_A| <= 2.05
 *   - cap count (Prop. 7(b)): on each layer P_{X,W} with XW <= N, boxes of side 1/M^2 in the KAK angles
 *               (theta, phi): number of distinct canonical lines, distinct [x_A], distinct [w_A] per box
 *   - slab occupancy (Prop. 7(a)): BK slabs (theta, phi windows c/N, t window c): max occupancy per layer,
 *               compared with N/M^2; collinearity (det(A-B) = 0 for every pair in a slab) over the whole shell
 * Mode "lines N c nsamp seed": Lemma 4 directly on random lines l(x,w) at large N (phi- and theta-windows).
 *
 * KAK convention (BK): A = k_theta a_t k_phi, k_z = [[cos z, sin z], [-sin z, cos z]].  Then v1 = (cos phi, sin phi)
 * is the top right singular vector, u1 = (cos theta, -sin theta) the top left one.  We fix phi in [0, pi).
 *
 * Build: gcc -O3 -march=native -fopenmp -o a2geom a2geom.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef long long ll;
typedef struct { int a, b, c, d; double th, ph, t; int x1, x2, w1, w2; unsigned char px, pw; } rec;

static ll gcdll(ll a, ll b) { a = llabs(a); b = llabs(b); while (b) { ll t = a % b; a = b; b = t; } return a; }
static ll egcd(ll a, ll b, ll *x, ll *y) {
    if (b == 0) { *x = (a >= 0) ? 1 : -1; *y = 0; return llabs(a); }
    ll x1, y1, g = egcd(b, a % b, &x1, &y1); *x = y1; *y = x1 - (a / b) * y1; return g;
}

static void kak(ll a, ll b, ll c, ll d, double *th, double *ph, double *t) {
    double A11 = (double)(a*a + c*c), A12 = (double)(a*b + c*d), A22 = (double)(b*b + d*d);
    double p = 0.5 * atan2(2.0 * A12, A11 - A22);          /* top eigenvector of A^T A */
    if (p < 0) p += M_PI;
    double v0 = cos(p), v1 = sin(p);
    double u0 = a*v0 + b*v1, u1 = c*v0 + d*v1, s = hypot(u0, u1);
    *ph = p; *th = atan2(-u1 / s, u0 / s); *t = log(s);
}

/* mu-minimiser by Lagrange reduction of Q(x) = |x|^2 + |Ax|^2 and search over i u + j v, |i|,|j| <= 3 */
static ll mu_min(ll a, ll b, ll c, ll d, ll *bx0, ll *bx1) {
    ll q11 = 1 + a*a + c*c, q12 = a*b + c*d, q22 = 1 + b*b + d*d;
#define QF(p0, p1) (q11*(p0)*(p0) + 2*q12*(p0)*(p1) + q22*(p1)*(p1))
#define BF(p0, p1, r0, r1) (q11*(p0)*(r0) + q12*((p0)*(r1) + (p1)*(r0)) + q22*(p1)*(r1))
    ll u0 = 1, u1 = 0, v0 = 0, v1 = 1, tt;
    for (;;) {
        if (QF(u0, u1) > QF(v0, v1)) { tt = u0; u0 = v0; v0 = tt; tt = u1; u1 = v1; v1 = tt; }
        ll qu = QF(u0, u1), bb = BF(u0, u1, v0, v1);
        ll m = (ll)floor((double)bb / (double)qu + 0.5);
        if (m == 0) break;
        v0 -= m*u0; v1 -= m*u1;
    }
    ll best = -1;
    for (ll i = -3; i <= 3; i++) for (ll j = -3; j <= 3; j++) {
        ll x0 = i*u0 + j*v0, x1 = i*u1 + j*v1;
        if ((x0 == 0 && x1 == 0) || gcdll(x0, x1) != 1) continue;
        ll y0 = a*x0 + b*x1, y1 = c*x0 + d*x1;
        ll nx = x0*x0 + x1*x1, ny = y0*y0 + y1*y1, m2 = nx > ny ? nx : ny;
        /* deterministic tie-break: smaller m2, then smaller |x|^2, then lexicographic */
        if (best < 0 || m2 < best || (m2 == best && (nx < (*bx0)*(*bx0) + (*bx1)*(*bx1) ||
            (nx == (*bx0)*(*bx0) + (*bx1)*(*bx1) && (x0 < *bx0 || (x0 == *bx0 && x1 < *bx1)))))) {
            best = m2; *bx0 = x0; *bx1 = x1;
        }
    }
#undef QF
#undef BF
    return best;
}

static ll mu_brute(ll a, ll b, ll c, ll d, ll R) {
    ll best = -1;
    for (ll x0 = -R; x0 <= R; x0++) for (ll x1 = -R; x1 <= R; x1++) {
        if ((x0 == 0 && x1 == 0) || gcdll(x0, x1) != 1) continue;
        ll y0 = a*x0 + b*x1, y1 = c*x0 + d*x1;
        ll nx = x0*x0 + x1*x1, ny = y0*y0 + y1*y1, m2 = nx > ny ? nx : ny;
        if (best < 0 || m2 < best) best = m2;
    }
    return best;
}

static int lg4(ll n2) { int k = 0; while (n2 >= 4) { n2 >>= 2; k++; } return k; }

typedef struct { uint64_t key; uint64_t val; } kv;
static int cmpkv(const void *p, const void *q) {
    const kv *x = p, *y = q;
    if (x->key != y->key) return (x->key > y->key) - (x->key < y->key);
    return (x->val > y->val) - (x->val < y->val);
}
static int cmpu64(const void *p, const void *q) {
    uint64_t a = *(const uint64_t *)p, b = *(const uint64_t *)q; return (a > b) - (a < b);
}

/* normalise (x,w) up to the joint sign (x,w) ~ (-x,-w) */
static void norm_line(int *x1, int *x2, int *w1, int *w2) {
    if (*x1 < 0 || (*x1 == 0 && *x2 < 0)) { *x1 = -*x1; *x2 = -*x2; *w1 = -*w1; *w2 = -*w2; }
}
static uint64_t pack4(int p, int q, int r, int s) {
    return ((uint64_t)(p + 32768) << 48) | ((uint64_t)(q + 32768) << 32) | ((uint64_t)(r + 32768) << 16) | (uint64_t)(s + 32768);
}
static uint64_t dirkey(int p, int q) {            /* direction up to sign */
    if (p < 0 || (p == 0 && q < 0)) { p = -p; q = -q; }
    return ((uint64_t)(p + 32768) << 16) | (uint64_t)(q + 32768);
}

static int shell_mode(ll N, double cslab) {
    rec *R = NULL; size_t n = 0, cap = 0;
    ll N2 = N*N;
    for (ll a = -(N-1); a <= N-1; a++) for (ll b = -(N-1); b <= N-1; b++) {
        if (a*a + b*b >= N2) continue;
        ll x, y; if (egcd(a, b, &x, &y) != 1) continue;
        ll d0 = x, c0 = -y;                                   /* a d0 - b c0 = 1 */
        ll n2 = a*a + b*b;
        double ts = -(double)(c0*a + d0*b) / (double)n2, rad = sqrt((double)N2 / n2) + 2;
        for (ll t = (ll)floor(ts - rad); t <= (ll)ceil(ts + rad); t++) {
            ll c = c0 + t*a, d = d0 + t*b, f = a*a + b*b + c*c + d*d;
            if (f >= N2 || 4*f < N2) continue;
            if (n == cap) { cap = cap ? 2*cap : 1 << 20; R = realloc(R, cap * sizeof(rec)); }
            R[n].a = a; R[n].b = b; R[n].c = c; R[n].d = d; n++;
        }
    }
    printf("N=%lld shell_size=%zu c=%.3f\n", N, n, cslab);
    double maxmu = 0, maxL2r = 0, maxL2c = 0; long brute_bad = 0, brute_n = 0;
    int KM = 0;
    #pragma omp parallel for schedule(dynamic, 4096) reduction(max:maxmu, maxL2r, maxL2c) reduction(+:brute_bad, brute_n)
    for (size_t i = 0; i < n; i++) {
        ll a = R[i].a, b = R[i].b, c = R[i].c, d = R[i].d;
        kak(a, b, c, d, &R[i].th, &R[i].ph, &R[i].t);
        ll x0 = 0, x1 = 0, m2 = mu_min(a, b, c, d, &x0, &x1);
        if (N <= 200 && (i % 7 == 0)) {
            ll mb = mu_brute(a, b, c, d, (ll)ceil(1.2 * sqrt((double)N)) + 1);
            brute_n++; if (mb != m2) brute_bad++;
        }
        ll w0 = a*x0 + b*x1, w1 = c*x0 + d*x1;
        R[i].x1 = x0; R[i].x2 = x1; R[i].w1 = w0; R[i].w2 = w1;
        double mu = sqrt((double)m2) / sqrt((double)N); if (mu > maxmu) maxmu = mu;
        double nx = sqrt((double)(x0*x0 + x1*x1)), nw = sqrt((double)(w0*w0 + w1*w1));
        /* Lemma 2 row: |sin<([v1],[Jx])| = |v1 . x| / |x| */
        double v0 = cos(R[i].ph), v1 = sin(R[i].ph);
        double sr = fabs(v0*x0 + v1*x1) / nx, rr = sr * N * nx / nw;
        double u0 = cos(R[i].th), u1 = -sin(R[i].th);
        double sc = fabs(u0*w1 - u1*w0) / nw, rc = sc * N * nw / nx;   /* |sin<(u1, w)| = |u1 ^ w|/|w| */
        if (rr > maxL2r) maxL2r = rr;
        if (rc > maxL2c) maxL2c = rc;
        R[i].px = lg4(x0*x0 + x1*x1); R[i].pw = lg4(w0*w0 + w1*w1);
    }
    for (size_t i = 0; i < n; i++) { if (R[i].px > KM) KM = R[i].px; if (R[i].pw > KM) KM = R[i].pw; }
    printf("Lemma5: max mu/sqrt(N) = %.4f (claim <= 1.2)\n", maxmu);
    if (brute_n) printf("Lemma5: Gauss-vs-brute mu mismatches = %ld / %ld\n", brute_bad, brute_n);
    printf("Lemma2: max ratio row = %.4f, col = %.4f (claim <= 2.05)\n", maxL2r, maxL2c);

    /* slab keys and collinearity over the whole shell */
    kv *S = malloc(n * sizeof(kv));
    for (size_t i = 0; i < n; i++) {
        uint64_t it = (uint64_t)floor((R[i].th + M_PI) * N / cslab), ip = (uint64_t)floor(R[i].ph * N / cslab),
                 itt = (uint64_t)floor(R[i].t / cslab);
        S[i].key = (it << 40) | (ip << 16) | itt; S[i].val = i;
    }
    qsort(S, n, sizeof(kv), cmpkv);
    long noncol = 0, pairs = 0; size_t maxocc = 0;
    for (size_t s = 0; s < n; ) {
        size_t e = s; while (e < n && S[e].key == S[s].key) e++;
        if (e - s > maxocc) maxocc = e - s;
        for (size_t p = s; p < e; p++) for (size_t q = p + 1; q < e; q++) {
            rec *A = &R[S[p].val], *B = &R[S[q].val];
            ll det = (ll)(A->a - B->a) * (A->d - B->d) - (ll)(A->b - B->b) * (A->c - B->c);
            pairs++; if (det != 0) noncol++;
        }
        s = e;
    }
    printf("F1: slab pairs = %ld, pairs with det(A-B) != 0 = %ld, max slab occupancy (shell) = %zu\n", pairs, noncol, maxocc);

    /* per layer: slab occupancy vs N/M^2, and cap count at boxes of side 1/M^2 */
    printf("layer X W  size  M^2  maxslab  (maxslab-1)/(N/M^2) | XW<=N?  maxlines/box  max[x]/box  max[w]/box  bound57\n");
    kv *T = malloc(n * sizeof(kv)), *U = malloc(n * sizeof(kv)), *V = malloc(n * sizeof(kv));
    double worst_occ = 0; int worst_lines = 0, worst_dx = 0, worst_dw = 0;
    for (int p = 0; p <= KM; p++) for (int q = 0; q <= KM; q++) {
        size_t m = 0;
        double X = (double)(1 << p), W = (double)(1 << q), M = X > W ? X : W, K = M*M;
        for (size_t i = 0; i < n; i++) if (R[i].px == p && R[i].pw == q) {
            uint64_t it = (uint64_t)floor((R[i].th + M_PI) * N / cslab), ip = (uint64_t)floor(R[i].ph * N / cslab),
                     itt = (uint64_t)floor(R[i].t / cslab);
            T[m].key = (it << 40) | (ip << 16) | itt; T[m].val = i;
            uint64_t bt = (uint64_t)floor((R[i].th + M_PI) * K), bp = (uint64_t)floor(R[i].ph * K);
            int x1 = R[i].x1, x2 = R[i].x2, w1 = R[i].w1, w2 = R[i].w2; norm_line(&x1, &x2, &w1, &w2);
            U[m].key = (bt << 32) | bp; U[m].val = pack4(x1, x2, w1, w2);
            V[m].key = U[m].key; V[m].val = (dirkey(x1, x2) << 32) | dirkey(w1, w2);
            m++;
        }
        if (!m) continue;
        qsort(T, m, sizeof(kv), cmpkv);
        size_t mo = 0;
        for (size_t s = 0; s < m; ) { size_t e = s; while (e < m && T[e].key == T[s].key) e++; if (e - s > mo) mo = e - s; s = e; }
        double occn = ((double)mo - 1) / (N / K);
        qsort(U, m, sizeof(kv), cmpkv);
        int ml = 0;
        for (size_t s = 0; s < m; ) {
            size_t e = s; int cnt = 0;
            while (e < m && U[e].key == U[s].key) { if (e == s || U[e].val != U[e-1].val) cnt++; e++; }
            if (cnt > ml) ml = cnt;
            s = e;
        }
        /* distinct [x] and [w] directions per box */
        int mdx = 0, mdw = 0;
        qsort(V, m, sizeof(kv), cmpkv);
        for (size_t s = 0; s < m; ) {
            size_t e = s; while (e < m && V[e].key == V[s].key) e++;
            size_t len = e - s; uint64_t *dx = malloc(len * 8), *dw = malloc(len * 8);
            for (size_t r = 0; r < len; r++) { dx[r] = V[s + r].val >> 32; dw[r] = V[s + r].val & 0xffffffffULL; }
            qsort(dx, len, 8, cmpu64); qsort(dw, len, 8, cmpu64);
            int cx = 0, cw = 0;
            for (size_t r = 0; r < len; r++) { if (r == 0 || dx[r] != dx[r-1]) cx++; if (r == 0 || dw[r] != dw[r-1]) cw++; }
            if (cx > mdx) mdx = cx;
            if (cw > mdw) mdw = cw;
            free(dx); free(dw); s = e;
        }
        int xwok = (X * W <= N);
        printf("layer %4d %4d %8zu %7.0f %6zu %8.4f | %d %6d %6d %6d\n", 1 << p, 1 << q, m, K, mo, occn, xwok, ml, mdx, mdw);
        if (occn > worst_occ) worst_occ = occn;
        if (xwok) { if (ml > worst_lines) worst_lines = ml; if (mdx > worst_dx) worst_dx = mdx; if (mdw > worst_dw) worst_dw = mdw; }
    }
    printf("SUMMARY N=%lld: max (slabocc-1)/(N/M^2) = %.4f; on layers with XW<=N: max lines/box = %d, max [x]/box = %d, "
           "max [w]/box = %d (ALT bounds: 2*57^2 = 6498 lines, 57 directions)\n", N, worst_occ, worst_lines, worst_dx, worst_dw);
    free(R); free(S); free(T); free(U); free(V);
    return 0;
}

/* xorshift */
static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static int rand_prim(double rmin, double rmax, ll *p, ll *q) {
    for (int tries = 0; tries < 1000; tries++) {
        double r = exp(log(rmin) + (log(rmax) - log(rmin)) * urand()), ang = 2 * M_PI * urand();
        ll a = llround(r * cos(ang)), b = llround(r * sin(ang));
        if ((a || b) && gcdll(a, b) == 1) { *p = a; *q = b; return 1; }
    }
    return 0;
}

typedef struct { double th, ph, t; ll k; } lp;
static int cmplp(const void *p, const void *q) { double a = ((const lp *)p)->ph, b = ((const lp *)q)->ph; return (a > b) - (a < b); }

static int lines_mode(ll N, double c, long nsamp, uint64_t seed) {
    rs ^= seed * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 20; i++) rnd();
    double worst = 0, worst_drift = 1e9, worst_long = 0, worst_r1 = 0; long nl = 0, viol = 0, nonmono = 0, nlong = 0;
    ll wx1 = 0, wx2 = 0, ww1 = 0, ww2 = 0;
    for (long s = 0; s < nsamp; s++) {
        ll x1, x2, w1, w2;
        double wmax = pow((double)N, 0.8);
        if (!rand_prim(1, wmax, &w1, &w2)) continue;
        double nw = hypot((double)w1, (double)w2);
        if (!rand_prim(1, nw, &x1, &x2)) continue;
        double nx = hypot((double)x1, (double)x2);
        if (nx > nw) { ll t; t = x1; x1 = w1; w1 = t; t = x2; x2 = w2; w2 = t; double u = nx; nx = nw; nw = u; }
        double step = nx * nw;
        if (2.0 * N / step > 2e6) continue;
        /* A0 with A0 x = w, det A0 = 1 */
        ll p, q; egcd(x1, x2, &p, &q);               /* p x1 + q x2 = 1;  X = [[x1, -q],[x2, p]] */
        ll r, s2; egcd(w1, w2, &r, &s2);              /* W = [[w1, -s2],[w2, r]] */
        /* X^{-1} = [[p, q],[-x2, x1]] */
        ll A = w1*p + (-s2)*(-x2), B = w1*q + (-s2)*x1, C = w2*p + r*(-x2), D = w2*q + r*x1;
        if (A*D - B*C != 1 || A*x1 + B*x2 != w1 || C*x1 + D*x2 != w2) { fprintf(stderr, "construction error\n"); return 1; }
        ll dA = -w1*x2, dB = w1*x1, dC = -w2*x2, dD = w2*x1;   /* w (Jx)^T, Jx = (-x2, x1) */
        double den = (double)(dA*dA + dB*dB + dC*dC + dD*dD);
        double kc = -((double)A*dA + (double)B*dB + (double)C*dC + (double)D*dD) / den, rad = N / sqrt(den) + 2;
        ll k0 = (ll)floor(kc - rad), k1 = (ll)ceil(kc + rad);
        size_t cnt = 0, capp = (size_t)(k1 - k0 + 1);
        lp *P = malloc(capp * sizeof(lp));
        for (ll k = k0; k <= k1; k++) {
            ll a = A + k*dA, b = B + k*dB, cc = C + k*dC, d = D + k*dD;
            double f = (double)a*a + (double)b*b + (double)cc*cc + (double)d*d;
            if (f >= (double)N*N || 4*f < (double)N*N) continue;
            kak(a, b, cc, d, &P[cnt].th, &P[cnt].ph, &P[cnt].t); P[cnt].k = k; cnt++;
        }
        if (cnt < 2) { free(P); continue; }
        nl++;
        int bigq = (nw / nx >= N / 100.0);
        /* drift and monotonicity along runs (consecutive k), on the projective phi-circle; Lemma 4 case |q| < N/100 */
        for (size_t i = 0; !bigq && i + 1 < cnt; i++) {
            if (P[i+1].k != P[i].k + 1) continue;
            double dphi = fabs(P[i+1].ph - P[i].ph); if (dphi > M_PI/2) dphi = M_PI - dphi;
            double ratio = dphi / (nw*nw / ((double)N*N));
            if (ratio < worst_drift) worst_drift = ratio;
            if (i + 2 < cnt && P[i+2].k == P[i].k + 2) {
                double e1 = P[i+1].ph - P[i].ph, e2 = P[i+2].ph - P[i+1].ph;
                if (fabs(e1) < M_PI/2 && fabs(e2) < M_PI/2 && e1 * e2 <= 0) nonmono++;
            }
        }
        /* max number of points in a phi-window of width c/N (sliding window on sorted phi, circle mod pi) */
        qsort(P, cnt, sizeof(lp), cmplp);
        size_t best = 1, j = 0; double wdt = c / N;
        for (size_t i = 0; i < cnt; i++) {
            if (j < i) j = i;
            while (j + 1 < cnt && P[j+1].ph - P[i].ph < wdt) j++;
            if (j - i + 1 > best) best = j - i + 1;
        }
        /* wrap-around (phi near 0 and near pi) */
        for (size_t i = 0; i < cnt && P[i].ph < wdt; i++) {
            size_t cw = 0; for (size_t r = 0; r < cnt; r++) if (P[r].ph >= P[i].ph + M_PI - wdt || (P[r].ph >= P[i].ph && P[r].ph < P[i].ph + wdt)) cw++;
            if (cw > best) best = cw;
        }
        double bound = 1 + N / (nw*nw);
        double ratio = (double)best / bound;
        if (ratio > worst) { worst = ratio; wx1 = x1; wx2 = x2; ww1 = w1; ww2 = w2; }
        if (!bigq && c * N / (nw*nw) >= 3) {
            double rr = (double)best / (2 * (1 + 1.1 * c * N / (nw*nw))), r1 = ((double)best - 1) / (c * N / (nw*nw));
            nlong++; if (rr > worst_long) worst_long = rr; if (r1 > worst_r1) worst_r1 = r1;
        }
        if (bigq ? (best > 201) : ((double)best > 2 * (1 + 1.1 * c * N / (nw*nw)))) viol++;
        free(P);
    }
    printf("lines N=%lld c=%.3f: %ld lines; max occ_phi/(1+N/|w|^2) = %.4f at x=(%lld,%lld) w=(%lld,%lld); "
           "min |dphi|/(|w|^2/N^2) per step = %.4f (claim >= 0.94); non-monotone triples = %ld; violations of "
           "Lemma 4 run bound [2(1+1.1cN/|w|^2) if |q|<N/100, else 201] = %ld\n",
           N, c, nl, worst, wx1, wx2, ww1, ww2, worst_drift, nonmono, viol);
    printf("   long-window lines (|q|<N/100, cN/|w|^2 >= 3): %ld; max occ/(2(1+1.1cN/|w|^2)) = %.4f; "
           "max (occ-1)/(cN/|w|^2) = %.4f (one run alone allows <= 1.064)\n", nlong, worst_long, worst_r1);
    return 0;
}

int main(int argc, char **argv) {
    if (argc >= 4 && !strcmp(argv[1], "shell")) return shell_mode(atoll(argv[2]), atof(argv[3]));
    if (argc >= 6 && !strcmp(argv[1], "lines")) return lines_mode(atoll(argv[2]), atof(argv[3]), atol(argv[4]), strtoull(argv[5], 0, 10));
    fprintf(stderr, "usage: %s shell N c | lines N c nsamp seed\n", argv[0]);
    return 1;
}
