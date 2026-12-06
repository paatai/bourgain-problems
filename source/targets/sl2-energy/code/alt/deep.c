/*
 * Exact additive energy of the "deep" (line-rich) part of S_N = {g in SL_2(Z) : ||g|| < N}.
 *
 * Every line in SL_2(R) through A in SL_2(Z) carrying >= 2 integer points is
 *   l(x,w) = {A : A x = w} = {A_0 + t w (Jx)^T},  x, w primitive, step |x||w|  (Jx = (-x2, x1)).
 * s(A) := min over such lines through A of |x||w|  (we store s2 = |x|^2 |w|^2, exact).
 * D(S) := {A in S_N : s(A) <= S}.  BK's slab occupancy of A is <= 1 + O(N/s(A)).
 *
 * Usage: ./deep N F|S Smax threads  S_1 S_2 ...   (computes E(D(S_i)) for each S_i <= Smax)
 *        S_i = 0 means: the full S_N (sanity check against energy.c).
 * Norm F: a^2+b^2+c^2+d^2 < N^2.  Norm S: max|entry| <= N.
 * Output: key=value lines.  All counts exact (64-bit integers).
 *
 * Build: gcc -O3 -march=native -fopenmp -o deep deep.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>

typedef struct { int a, b, c, d; } mat;

static long egcd(long a, long b, long *x, long *y) {
    if (b == 0) { *x = (a >= 0) ? 1 : -1; *y = 0; return labs(a); }
    long x1, y1; long g = egcd(b, a % b, &x1, &y1);
    *x = y1; *y = x1 - (a / b) * y1; return g;
}
static long gcdl(long a, long b) { a = labs(a); b = labs(b); while (b) { long t = a % b; a = b; b = t; } return a; }

static long N; static char nt; static long L;
static int inball(long a, long b, long c, long d) {
    if (nt == 'F') return a*a + b*b + c*c + d*d < N*N;
    return labs(a) <= N && labs(b) <= N && labs(c) <= N && labs(d) <= N;
}

/* S_N stored fiber by fiber: first row (a,b) -> contiguous block, second rows (c0+t a, d0+t b), t = tlo..thi */
static mat *S; static long nS, capS;
static long *fstart; static long *fc0, *fd0, *ftlo; static int *fcnt;  /* indexed by (a+L)*(2L+1)+(b+L) */
static long FW;
static void push(int a, int b, int c, int d) {
    if (nS == capS) { capS = capS ? 2*capS : 1 << 16; S = realloc(S, capS*sizeof(mat)); }
    S[nS++] = (mat){a, b, c, d};
}
static long lookup(long a, long b, long c, long d) {   /* index of (a,b,c,d) in S, or -1 */
    if (labs(a) > L || labs(b) > L) return -1;
    long f = (a + L)*FW + (b + L);
    if (fcnt[f] == 0) return -1;
    long t;
    if (a != 0) { if ((c - fc0[f]) % a) return -1; t = (c - fc0[f]) / a; }
    else { if ((d - fd0[f]) % b) return -1; t = (d - fd0[f]) / b; }
    long k = t - ftlo[f];
    if (k < 0 || k >= fcnt[f]) return -1;
    long idx = fstart[f] + k;
    if (S[idx].c != c || S[idx].d != d) return -1;
    return idx;
}

static void enumerate(void) {
    FW = 2*L + 1;
    long NF = FW*FW;
    fstart = calloc(NF, sizeof(long)); fc0 = calloc(NF, sizeof(long)); fd0 = calloc(NF, sizeof(long));
    ftlo = calloc(NF, sizeof(long)); fcnt = calloc(NF, sizeof(int));
    for (long a = -L; a <= L; a++) for (long b = -L; b <= L; b++) {
        if (nt == 'F' && a*a + b*b >= N*N) continue;
        long x, y; long g = egcd(a, b, &x, &y);
        if (g != 1) continue;
        long d0 = x, c0 = -y;                    /* a*d0 - b*c0 = 1 */
        long n2 = a*a + b*b;
        double ts = -(double)(c0*a + d0*b) / (double)n2;
        double rad = (nt == 'F') ? sqrt((double)N*N / n2) + 2 : sqrt(2.0*N*N / n2) + 2;
        long t0 = (long)floor(ts - rad), t1 = (long)ceil(ts + rad);
        long f = (a + L)*FW + (b + L);
        fstart[f] = nS; fc0[f] = c0; fd0[f] = d0; fcnt[f] = 0; ftlo[f] = 0;
        int first = 1;
        for (long t = t0; t <= t1; t++) {
            long c = c0 + t*a, d = d0 + t*b;
            if (inball(a, b, c, d)) {
                if (first) { ftlo[f] = t; first = 0; }
                else if (t != ftlo[f] + fcnt[f]) { fprintf(stderr, "nonconvex fiber\n"); exit(5); }
                push((int)a, (int)b, (int)c, (int)d); fcnt[f]++;
            }
        }
    }
}

/* s2[i] = min |x|^2|w|^2 over lines l(x,w) through S[i] with |x||w| <= Smax; UINT64_MAX if none */
static uint64_t *s2;
static void compute_s2(long Smax) {
    s2 = malloc(nS * sizeof(uint64_t));
    for (long i = 0; i < nS; i++) s2[i] = UINT64_MAX;
    long Sm2 = Smax*Smax;
    for (long x1 = 0; x1 <= Smax; x1++) for (long x2 = -Smax; x2 <= Smax; x2++) {
        if (x1 == 0 && x2 <= 0) continue;       /* x up to sign */
        long nx = x1*x1 + x2*x2; if (nx > Sm2) continue;
        if (gcdl(x1, x2) != 1) continue;
        long y1, y2; { long p, q; egcd(x1, x2, &p, &q); /* p x1 + q x2 = 1 */ y2 = p; y1 = -q; } /* x1 y2 - x2 y1 = 1 */
        long wmax = (long)sqrt((double)Sm2 / nx) + 1;
        for (long w1 = -wmax; w1 <= wmax; w1++) for (long w2 = -wmax; w2 <= wmax; w2++) {
            long nw = w1*w1 + w2*w2; if (nw == 0 || nx*nw > Sm2) continue;
            if (gcdl(w1, w2) != 1) continue;
            long p, q; egcd(w1, w2, &p, &q);      /* p w1 + q w2 = 1 ; W = [[w1, -q],[w2, p]] det = 1 */
            long v1 = -q, v2 = p;
            /* A0 = W X^{-1}, X^{-1} = [[y2, -y1],[-x2, x1]] */
            long A = w1*y2 - v1*x2, B = -w1*y1 + v1*x1, C = w2*y2 - v2*x2, D = -w2*y1 + v2*x1;
            /* direction w (Jx)^T, Jx = (-x2, x1) */
            long dA = -w1*x2, dB = w1*x1, dC = -w2*x2, dD = w2*x1;
            double den = (double)(dA*dA + dB*dB + dC*dC + dD*dD);
            double tc = -(double)(A*dA + B*dB + C*dC + D*dD) / den;
            double rad = (nt == 'F') ? (double)N / sqrt(den) + 2 : 2.0*N / sqrt(den) + 2;
            long t0 = (long)floor(tc - rad), t1 = (long)ceil(tc + rad);
            uint64_t val = (uint64_t)nx * (uint64_t)nw;
            for (long t = t0; t <= t1; t++) {
                long a = A + t*dA, b = B + t*dB, c = C + t*dC, d = D + t*dD;
                if (!inball(a, b, c, d)) continue;
                long idx = lookup(a, b, c, d);
                if (idx < 0) { fprintf(stderr, "lookup fail (%ld %ld %ld %ld)\n", a, b, c, d); exit(6); }
                if (val < s2[idx]) s2[idx] = val;
            }
        }
    }
}

/* energy of subset given by mask, via slices on the (1,1) entry of M = g1 + g2 (M -> -M symmetry) */
static unsigned long long energy_subset(const unsigned char *mask, int nthr, const char *tag) {
    long nsub = 0; for (long i = 0; i < nS; i++) nsub += mask[i];
    mat *T = malloc((nsub + 1) * sizeof(mat));
    long *bstart = calloc(2*L + 2, sizeof(long));
    for (long i = 0; i < nS; i++) if (mask[i]) bstart[S[i].a + L + 1]++;
    for (long i = 1; i <= 2*L + 1; i++) bstart[i] += bstart[i-1];
    long *fill = calloc(2*L + 1, sizeof(long));
    for (long i = 0; i < nS; i++) if (mask[i]) { long k = S[i].a + L; T[bstart[k] + fill[k]++] = S[i]; }
    long W = 4*L + 1, off = 2*L;
    unsigned long long E = 0, SR = 0, maxr = 0; mat argmax = {0,0,0,0};
    unsigned long long cls_r2[4] = {0,0,0,0};       /* M=0, det0, det4, generic */
    unsigned long long hist[40]; memset(hist, 0, sizeof hist);
    omp_set_num_threads(nthr);
    #pragma omp parallel
    {
        uint16_t *cnt = calloc((size_t)W*W*W, sizeof(uint16_t));
        if (!cnt) { fprintf(stderr, "alloc fail\n"); exit(2); }
        size_t tcap = 1 << 20, tn = 0; uint32_t *touched = malloc(tcap * sizeof(uint32_t));
        unsigned long long lE = 0, lSR = 0, lmax = 0; mat larg = {0,0,0,0};
        unsigned long long lcls[4] = {0,0,0,0}, lh[40]; memset(lh, 0, sizeof lh);
        const size_t idx0 = ((size_t)off*W + off)*W + off;
        #pragma omp for schedule(dynamic,1)
        for (long A = 0; A <= 2*L; A++) {
            unsigned long long w = (A == 0) ? 1 : 2, r0 = 0;
            tn = 0;
            for (long a1 = A - L; a1 <= L; a1++) {
                long a2 = A - a1; if (a2 < -L || a2 > L) continue;
                long s1 = bstart[a1 + L], e1 = bstart[a1 + L + 1], s2_ = bstart[a2 + L], e2 = bstart[a2 + L + 1];
                for (long i = s1; i < e1; i++) {
                    long bi = T[i].b + off, ci = T[i].c + off, di = T[i].d + off;
                    for (long j = s2_; j < e2; j++) {
                        size_t idx = ((size_t)(bi + T[j].b)*W + (ci + T[j].c))*W + (di + T[j].d);
                        if (A == 0 && idx == idx0) { r0++; continue; }
                        uint16_t v = cnt[idx]++;
                        if (v == 0) {
                            if (tn == tcap) { tcap *= 2; touched = realloc(touched, tcap*sizeof(uint32_t)); }
                            touched[tn++] = (uint32_t)idx;
                        } else if (v == 65534) { fprintf(stderr, "overflow\n"); exit(3); }
                    }
                }
            }
            if (A == 0 && r0) { lE += r0*r0; lSR += r0; lcls[0] += r0*r0; }
            for (size_t k = 0; k < tn; k++) {
                size_t idx = touched[k]; unsigned long long r = cnt[idx]; cnt[idx] = 0;
                long Dd = (long)(idx % W) - off, C = (long)((idx / W) % W) - off, B = (long)(idx / ((size_t)W*W)) - off;
                long det = A*Dd - B*C;
                int cls = (det == 0) ? 1 : (det == 4 ? 2 : 3);
                lE += w*r*r; lSR += w*r; lcls[cls] += w*r*r;
                if (r > lmax) { lmax = r; larg = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                lh[63 - __builtin_clzll(r)] += w;
            }
        }
        #pragma omp critical
        {
            E += lE; SR += lSR; for (int c = 0; c < 4; c++) cls_r2[c] += lcls[c];
            for (int k = 0; k < 40; k++) hist[k] += lh[k];
            if (lmax > maxr) { maxr = lmax; argmax = larg; }
        }
        free(cnt); free(touched);
    }
    double s = (double)nsub;
    printf("[%s] size=%ld E=%llu sum_r_ok=%d E/size^2=%.6f E/N^4=%.6g maxr=%llu at (%d,%d,%d,%d)\n", tag, nsub, E,
           SR == (unsigned long long)(nsub*nsub), E/(s*s), E/pow((double)N, 4), maxr, argmax.a, argmax.b, argmax.c, argmax.d);
    printf("[%s] cls_r2: M0=%llu det0=%llu det4=%llu generic=%llu\n", tag, cls_r2[0], cls_r2[1], cls_r2[2], cls_r2[3]);
    printf("[%s] hist(log2 r):", tag); for (int k = 0; k < 40; k++) if (hist[k]) printf(" %d:%llu", k, hist[k]); printf("\n");
    fflush(stdout);
    free(T); free(bstart); free(fill);
    return E;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: %s N F|S Smax threads S_1 [S_2 ...]\n", argv[0]); return 1; }
    N = atol(argv[1]); nt = argv[2][0]; long Smax = atol(argv[3]); int nthr = atoi(argv[4]);
    L = (nt == 'F') ? N - 1 : N;
    enumerate();
    printf("N=%ld norm=%c size=%ld\n", N, nt, nS); fflush(stdout);
    compute_s2(Smax);
    /* distribution of s(A): counts with s2 <= 4^j */
    printf("s_cumulative:");
    for (int j = 0; j <= 2*(int)ceil(log2((double)Smax)) ; j++) {
        uint64_t th = (uint64_t)1 << (2*j); if (th > (uint64_t)Smax*Smax) break;
        long c = 0; for (long i = 0; i < nS; i++) if (s2[i] <= th) c++;
        printf(" s<=%llu:%ld", (unsigned long long)1 << j, c);
    }
    printf("\n"); fflush(stdout);
    unsigned char *mask = malloc(nS);
    for (int q = 5; q < argc; q++) {
        long Sv = atol(argv[q]);
        char tag[64];
        if (Sv == 0) { memset(mask, 1, nS); snprintf(tag, sizeof tag, "full"); }
        else { uint64_t th = (uint64_t)Sv*Sv; for (long i = 0; i < nS; i++) mask[i] = (s2[i] <= th); snprintf(tag, sizeof tag, "D(%ld)", Sv); }
        energy_subset(mask, nthr, tag);
    }
    return 0;
}
