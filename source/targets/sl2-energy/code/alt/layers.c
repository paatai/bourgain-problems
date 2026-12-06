/*
 * Exact additive energy of the mu-layers P_{X,W} of the shell N/2 <= ||A||_F < N (see ALT.md).
 *
 * mu(A) = min over primitive x of max(|x|, |Ax|), attained at x_A (Gauss reduction of |x|^2+|Ax|^2);
 * w_A = A x_A.  P_{X,W} = {A in shell : |x_A| in [X,2X), |w_A| in [W,2W)}, X, W powers of 2.
 * Prints E(P_{X,W}) for every nonempty layer, plus E(shell).
 *
 * Build: gcc -O3 -march=native -fopenmp -o layers layers.c -lm      (includes deep.c)
 * Usage: ./layers N threads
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

static int lg4(long n2) { int k = 0; while (n2 >= 4) { n2 >>= 2; k++; } return k; }  /* floor(log2 sqrt(n2)) */

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s N threads\n", argv[0]); return 1; }
    N = atol(argv[1]); nt = 'F'; int nthr = atoi(argv[2]);
    L = N - 1;
    enumerate();
    int *kx = malloc(nS*sizeof(int)), *kw = malloc(nS*sizeof(int));
    unsigned char *shell = malloc(nS);
    long nshell = 0; int KM = 0;
    for (long i = 0; i < nS; i++) {
        long f2 = (long)S[i].a*S[i].a + (long)S[i].b*S[i].b + (long)S[i].c*S[i].c + (long)S[i].d*S[i].d;
        shell[i] = (4*f2 >= N*N);
        nshell += shell[i];
        long x0, x1, w0, w1; mu_x(&S[i], &x0, &x1, &w0, &w1);
        kx[i] = lg4(x0*x0 + x1*x1); kw[i] = lg4(w0*w0 + w1*w1);
        if (kx[i] > KM) KM = kx[i];
        if (kw[i] > KM) KM = kw[i];
    }
    printf("N=%ld size=%ld shell=%ld\n", N, nS, nshell); fflush(stdout);
    unsigned char *mask = malloc(nS);
    char tag[64];
    for (int p = 0; p <= KM; p++) for (int q = 0; q <= KM; q++) {
        long cnt = 0;
        for (long i = 0; i < nS; i++) { mask[i] = shell[i] && kx[i] == p && kw[i] == q; cnt += mask[i]; }
        if (!cnt) continue;
        snprintf(tag, sizeof tag, "X=%d,W=%d", 1 << p, 1 << q);
        energy_subset(mask, nthr, tag);
    }
    snprintf(tag, sizeof tag, "shell");
    energy_subset(shell, nthr, tag);
    return 0;
}
