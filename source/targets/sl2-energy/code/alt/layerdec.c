/*
 * Numerical test of the two decoupling scales used in ALT.md, layer by layer.
 *
 * For each mu-layer P = P_{X,W} of the shell N/2 <= ||A||_F < N (definitions as in layers.c), M = max(X,W):
 *   R(K) = E(P) / (K^2 * sum_beta E(P_beta)),  P_beta = points of P whose angle pair lies in a box of side 1/K.
 * Angles: alpha = atan2(b-c, a+d), beta = atan2(b+c, a-d)  (alpha = theta+phi, beta = phi-theta up to signs),
 * so boxes of side 1/K in (alpha, beta) are comparable to decoupling caps of angular size 1/K.
 * Lemma D predicts R(K) <= C_eps K^eps for every K <= 2N; printed for K = M^2 and K = N.
 *
 * Build: gcc -O3 -march=native -fopenmp -o layerdec layerdec.c -lm      (includes deep.c)
 * Usage: ./layerdec N threads
 */
#define main deep_main
#include "deep.c"
#undef main

static void mu_x(const mat *A, long *bx0, long *bx1, long *bw0, long *bw1) {
    long a = A->a, b = A->b, c = A->c, d = A->d;
    long q11 = 1 + a*a + c*c, q12 = a*b + c*d, q22 = 1 + b*b + d*d;
#define QF(p0,p1) (q11*(p0)*(p0) + 2*q12*(p0)*(p1) + q22*(p1)*(p1))
#define BF(p0,p1,r0,r1) (q11*(p0)*(r0) + q12*((p0)*(r1) + (p1)*(r0)) + q22*(p1)*(r1))
    long u0 = 1, u1 = 0, v0 = 0, v1 = 1, t;
    if (QF(u0,u1) > QF(v0,v1)) { t = u0; u0 = v0; v0 = t; t = u1; u1 = v1; v1 = t; }
    for (;;) {
        long m = llround((double)BF(u0,u1,v0,v1) / (double)QF(u0,u1));
        v0 -= m*u0; v1 -= m*u1;
        if (QF(v0,v1) >= QF(u0,u1)) break;
        t = u0; u0 = v0; v0 = t; t = u1; u1 = v1; v1 = t;
    }
    long lam = QF(u0,u1), best = -1;
    for (long i = -3; i <= 3; i++) for (long j = -3; j <= 3; j++) {
        long x0 = i*u0 + j*v0, x1 = i*u1 + j*v1;
        if ((x0 == 0 && x1 == 0) || gcdl(x0, x1) != 1) continue;
        if (QF(x0,x1) > 2*lam + 1) continue;
        long y0 = a*x0 + b*x1, y1 = c*x0 + d*x1;
        long nx = x0*x0 + x1*x1, ny = y0*y0 + y1*y1, m2 = nx > ny ? nx : ny;
        if (best < 0 || m2 < best) { best = m2; *bx0 = x0; *bx1 = x1; *bw0 = y0; *bw1 = y1; }
    }
#undef QF
#undef BF
}

static int lg4(long n2) { int k = 0; while (n2 >= 4) { n2 >>= 2; k++; } return k; }

typedef struct { long key; long idx; } kv;
static int cmp_kv(const void *p, const void *q) {
    long a = ((const kv *)p)->key, b = ((const kv *)q)->key; return (a > b) - (a < b);
}
static int cmp_u64(const void *p, const void *q) {
    uint64_t a = *(const uint64_t *)p, b = *(const uint64_t *)q; return (a > b) - (a < b);
}

/* sum over boxes of side 1/K (in alpha, beta) of E(P_beta), exact */
static unsigned long long boxsum(const long *idx, long n, double K) {
    kv *a = malloc(n * sizeof(kv));
    long nb = (long)ceil(2*M_PI*K) + 2;
    for (long i = 0; i < n; i++) {
        const mat *A = &S[idx[i]];
        double al = atan2((double)(A->b - A->c), (double)(A->a + A->d));
        double be = atan2((double)(A->b + A->c), (double)(A->a - A->d));
        long ia = (long)floor((al + M_PI) * K), ib = (long)floor((be + M_PI) * K);
        a[i].key = ia * nb + ib; a[i].idx = idx[i];
    }
    qsort(a, n, sizeof(kv), cmp_kv);
    unsigned long long tot = 0;
    long off = 2*N + 1, Wd = 4*N + 3;
    for (long s = 0; s < n; ) {
        long e = s; while (e < n && a[e].key == a[s].key) e++;
        long m = e - s;
        uint64_t *sums = malloc((size_t)m * m * sizeof(uint64_t));
        size_t ns = 0;
        for (long i = s; i < e; i++) for (long j = s; j < e; j++) {
            const mat *P1 = &S[a[i].idx], *P2 = &S[a[j].idx];
            uint64_t k = (uint64_t)(P1->a + P2->a + off);
            k = k * Wd + (uint64_t)(P1->b + P2->b + off);
            k = k * Wd + (uint64_t)(P1->c + P2->c + off);
            k = k * Wd + (uint64_t)(P1->d + P2->d + off);
            sums[ns++] = k;
        }
        qsort(sums, ns, sizeof(uint64_t), cmp_u64);
        for (size_t u = 0; u < ns; ) {
            size_t v = u; while (v < ns && sums[v] == sums[u]) v++;
            unsigned long long r = v - u; tot += r * r; u = v;
        }
        free(sums);
        s = e;
    }
    free(a);
    return tot;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s N threads\n", argv[0]); return 1; }
    N = atol(argv[1]); nt = 'F'; int nthr = atoi(argv[2]);
    L = N - 1;
    enumerate();
    int *kx = malloc(nS*sizeof(int)), *kw = malloc(nS*sizeof(int));
    unsigned char *shell = malloc(nS);
    int KM = 0;
    for (long i = 0; i < nS; i++) {
        long f2 = (long)S[i].a*S[i].a + (long)S[i].b*S[i].b + (long)S[i].c*S[i].c + (long)S[i].d*S[i].d;
        shell[i] = (4*f2 >= N*N);
        long x0, x1, w0, w1; mu_x(&S[i], &x0, &x1, &w0, &w1);
        kx[i] = lg4(x0*x0 + x1*x1); kw[i] = lg4(w0*w0 + w1*w1);
        if (kx[i] > KM) KM = kx[i];
        if (kw[i] > KM) KM = kw[i];
    }
    unsigned char *mask = malloc(nS);
    long *idx = malloc(nS * sizeof(long));
    char tag[64];
    printf("N=%ld\n", N);
    for (int p = 0; p <= KM; p++) for (int q = 0; q <= KM; q++) {
        long cnt = 0;
        for (long i = 0; i < nS; i++) { mask[i] = shell[i] && kx[i] == p && kw[i] == q; if (mask[i]) idx[cnt++] = i; }
        if (!cnt) continue;
        snprintf(tag, sizeof tag, "X=%d,W=%d", 1 << p, 1 << q);
        unsigned long long E = energy_subset(mask, nthr, tag);
        double Mx = (double)(1 << (p > q ? p : q));
        double K1 = Mx * Mx, K2 = (double)N;
        unsigned long long s1 = boxsum(idx, cnt, K1), s2 = boxsum(idx, cnt, K2);
        printf("DEC %s size=%ld E=%llu  K=M^2=%.0f: sumE=%llu R=%.4f   K=N: sumE=%llu R=%.4f\n", tag, cnt, E,
               K1, s1, (double)E / (K1*K1*(double)s1), s2, (double)E / (K2*K2*(double)s2));
        fflush(stdout);
    }
    return 0;
}
