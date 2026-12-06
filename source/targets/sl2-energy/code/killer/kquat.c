// kquat.c -- KILLER checks for claim C2 (cocompact analogue), exact integer arithmetic.
// Gamma = O^1, O = Z<1,i,j,ij> in the division algebra B = (-1,3)_Q (ramified at 2,3; split at infinity),
// embedded by i -> (0 -1; 1 0), j -> diag(sqrt3,-sqrt3):
//   x = (x0,x1,x2,x3) -> A(x) = (x0+sqrt3 x2, -x1+sqrt3 x3; x1+sqrt3 x3, x0-sqrt3 x2),
//   det A = nrd x = x0^2+x1^2-3x2^2-3x3^2,  ||A||_F^2 = 2(x0^2+x1^2+3x2^2+3x3^2).
// Ball B_N: ||A||_F < N  <=>  2(x0^2+x1^2+3x2^2+3x3^2) < N^2.
// Build: gcc -O3 -march=native -fopenmp -o kquat kquat.c -lm
// Usage: ./kquat energy N thr     ./kquat slab N c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
typedef long long ll; typedef unsigned long long ull;
typedef struct { int x[4]; } Q4;
static int N, R01, R23;

static int cmpq(const void *p, const void *q) {
    const Q4 *a = p, *b = q;
    for (int k = 0; k < 4; k++) if (a->x[k] != b->x[k]) return a->x[k] < b->x[k] ? -1 : 1;
    return 0;
}
static long enumerate(Q4 **out) {
    long cap = 1 << 16, n = 0; Q4 *P = malloc(cap*sizeof(Q4));
    R01 = (int)ceil(N/sqrt(2.0)) + 1; R23 = (int)ceil(N/sqrt(6.0)) + 1;
    for (int x2 = -R23; x2 <= R23; x2++) for (int x3 = -R23; x3 <= R23; x3++) {
        ll m = (ll)x2*x2 + (ll)x3*x3, R = 1 + 3*m;     // x0^2 + x1^2 = R
        if (2*(R + 3*m) >= (ll)N*N) continue;
        for (ll x0 = -(ll)sqrt((double)R) - 1; x0 <= (ll)sqrt((double)R) + 1; x0++) {
            ll rem = R - x0*x0; if (rem < 0) continue;
            ll s = (ll)llround(sqrt((double)rem)); while (s*s > rem) s--; while ((s + 1)*(s + 1) <= rem) s++;
            if (s*s != rem) continue;
            for (int sg = -1; sg <= 1; sg += 2) {
                if (s == 0 && sg == 1) continue;
                ll x1 = sg*s;
                if (n == cap) { cap *= 2; P = realloc(P, cap*sizeof(Q4)); }
                P[n].x[0] = (int)x0; P[n].x[1] = (int)x1; P[n].x[2] = x2; P[n].x[3] = x3;
                if (x0*x0 + x1*x1 - 3*m != 1 || 2*(x0*x0 + x1*x1 + 3*m) >= (ll)N*N) { fprintf(stderr, "bug\n"); exit(1); }
                n++;
            }
        }
    }
    qsort(P, n, sizeof(Q4), cmpq);
    *out = P; return n;
}
static inline int slice_weight(int s1, int s2) {   // dihedral symmetry of order 8 on (x0,x1)
    if (s1 < 0 || s2 < 0 || s2 > s1) return 0;
    if (s1 == 0) return 1;
    if (s2 == 0 || s2 == s1) return 4;
    return 8;
}
int main(int argc, char **argv) {
    const char *mode = argv[1]; N = atoi(argv[2]);
    Q4 *P; long n = enumerate(&P);
    if (!strcmp(mode, "energy")) {
        int thr = argc > 3 ? atoi(argv[3]) : 4;
        int W1 = 2*R01 + 1, W2 = 4*R23 + 1;
        long *start = calloc((size_t)W1*W1, sizeof(long)); int *cnt = calloc((size_t)W1*W1, sizeof(int)); int *key = malloc(n*sizeof(int));
        for (long i = 0; i < n; i++) {
            long id = (long)(P[i].x[0] + R01)*W1 + (P[i].x[1] + R01);
            if (!cnt[id]) start[id] = i; cnt[id]++;
            key[i] = (P[i].x[2] + R23)*W2 + (P[i].x[3] + R23);
        }
        ull E = 0, sumr = 0, maxr = 0, cls4 = 0, cls4r = 0, maxr_prim = 0, r0 = 0; int am[4] = {0}, amp[4] = {0};
        ull hist[24] = {0};
        double t0 = omp_get_wtime();
        #pragma omp parallel num_threads(thr) reduction(+:E,sumr,cls4,cls4r)
        {
            uint32_t *acc = calloc((size_t)W2*W2, 4); int *touched = malloc((size_t)W2*W2*sizeof(int));
            ull lmax = 0, lmaxp = 0, lhist[24] = {0}; int lam[4] = {0}, lamp[4] = {0}; ull lr0 = 0;
            #pragma omp for schedule(dynamic,1)
            for (int s1 = 0; s1 <= 2*R01; s1++) for (int s2 = 0; s2 <= s1; s2++) {
                ull w = slice_weight(s1, s2); int nt = 0;
                int alo = s1 - R01 > -R01 ? s1 - R01 : -R01, ahi = s1 + R01 < R01 ? s1 + R01 : R01;
                int blo = s2 - R01 > -R01 ? s2 - R01 : -R01, bhi = s2 + R01 < R01 ? s2 + R01 : R01;
                for (int a = alo; a <= ahi; a++) for (int b = blo; b <= bhi; b++) {
                    int n1 = cnt[(long)(a + R01)*W1 + b + R01]; if (!n1) continue;
                    int n2 = cnt[(long)(s1 - a + R01)*W1 + s2 - b + R01]; if (!n2) continue;
                    long i0 = start[(long)(a + R01)*W1 + b + R01], j0 = start[(long)(s1 - a + R01)*W1 + s2 - b + R01];
                    for (long i = i0; i < i0 + n1; i++) { int ki = key[i]; for (long j = j0; j < j0 + n2; j++) { int idx = ki + key[j]; if (acc[idx]++ == 0) touched[nt++] = idx; } }
                }
                for (int t = 0; t < nt; t++) {
                    int idx = touched[t]; ull r = acc[idx]; acc[idx] = 0;
                    int m2 = idx / W2 - 2*R23, m3 = idx % W2 - 2*R23;
                    E += w*r*r; sumr += w*r;
                    if (s1 == 0 && s2 == 0 && m2 == 0 && m3 == 0) { lr0 = r; continue; }
                    ll nrd = (ll)s1*s1 + (ll)s2*s2 - 3LL*m2*m2 - 3LL*m3*m3;
                    if (nrd == 0) { fprintf(stderr, "isotropic sum?!\n"); exit(1); }
                    if (nrd == 4) { cls4 += w*r*r; cls4r += w*r; }
                    if (r > lmax) { lmax = r; lam[0] = s1; lam[1] = s2; lam[2] = m2; lam[3] = m3; }
                    ll g = s1; ll v[3] = {s2, m2, m3}; for (int k = 0; k < 3; k++) { ll a = llabs(g), b = llabs(v[k]); while (b) { ll tt = a % b; a = b; b = tt; } g = a; }
                    if (g == 1 && r > lmaxp) { lmaxp = r; lamp[0] = s1; lamp[1] = s2; lamp[2] = m2; lamp[3] = m3; }
                    int j = 0; while ((2ULL << j) <= r) j++; lhist[j] += w;
                }
            }
            #pragma omp critical
            {
                if (lmax > maxr) { maxr = lmax; memcpy(am, lam, sizeof am); }
                if (lmaxp > maxr_prim) { maxr_prim = lmaxp; memcpy(amp, lamp, sizeof amp); }
                for (int k = 0; k < 24; k++) hist[k] += lhist[k];
                if (lr0) r0 = lr0;
            }
            free(acc); free(touched);
        }
        printf("[quat] N=%d  #=%ld  #/N^2=%.4f  E=%llu  E/#^2=%.6f  E/N^4=%.4f  sum r=%llu (%s)  r(0)=%llu  time=%.1fs\n", N, n, (double)n/((double)N*N), E,
            (double)E/((double)n*n), E/pow(N, 4), sumr, sumr == (ull)n*n ? "ok" : "MISMATCH", r0, omp_get_wtime() - t0);
        printf("[quat]   nrd(M)=4 class: sum r^2=%llu (/#=%.4f)  sum r=%llu;  max_{M!=0} r=%llu (=%.3f N) at x=(%d,%d,%d,%d) nrd=%lld;  max r primitive=%llu at (%d,%d,%d,%d)\n",
            cls4, (double)cls4/n, cls4r, maxr, (double)maxr/N, am[0], am[1], am[2], am[3],
            (ll)am[0]*am[0] + (ll)am[1]*am[1] - 3LL*am[2]*am[2] - 3LL*am[3]*am[3], maxr_prim, amp[0], amp[1], amp[2], amp[3]);
        printf("[quat]   histogram (j: #M!=0 with r in [2^j,2^j+1)):"); for (int k = 0; k < 24; k++) if (hist[k]) printf(" %d:%llu", k, hist[k]); printf("\n");
    } else {
        double c = atof(argv[3]);
        // KAK coordinates via (X,Y,Z,W) = ((a+d)/2,(a-d)/2,(b-c)/2,(b+c)/2) = (x0, sqrt3 x2, -x1, sqrt3 x3)
        ull pairs1 = 0, pairs2 = 0, pairs4 = 0; ll minnrd2 = 1LL << 62; double maxreal_det1 = 0;
        // brute force over pairs restricted by a coarse alpha-bucket to keep it fast
        double s3 = sqrt(3.0);
        double *al = malloc(n*sizeof(double)), *be = malloc(n*sizeof(double)), *tt = malloc(n*sizeof(double));
        for (long i = 0; i < n; i++) {
            double X = P[i].x[0], Y = s3*P[i].x[2], Z = -P[i].x[1], W = s3*P[i].x[3];
            al[i] = atan2(Z, X); be[i] = atan2(W, Y); tt[i] = asinh(sqrt(Y*Y + W*W));
        }
        int nb = (int)ceil(2*M_PI*N/(4*c)); double bw = 2*M_PI/nb;
        long *bc = calloc(nb + 1, sizeof(long)); long *ord = malloc(n*sizeof(long)); int *bi = malloc(n*sizeof(int));
        for (long i = 0; i < n; i++) { int b = (int)floor((al[i] + M_PI)/bw); if (b >= nb) b = nb - 1; if (b < 0) b = 0; bi[i] = b; bc[b + 1]++; }
        for (int b = 0; b < nb; b++) bc[b + 1] += bc[b];
        long *pos = malloc((nb + 1)*sizeof(long)); memcpy(pos, bc, (nb + 1)*sizeof(long));
        for (long i = 0; i < n; i++) ord[pos[bi[i]]++] = i;
        for (long i = 0; i < n; i++) for (int db = -2; db <= 2; db++) {
            int b = ((bi[i] + db) % nb + nb) % nb;
            for (long q = bc[b]; q < bc[b + 1]; q++) {
                long j = ord[q]; if (j == i) continue;
                double dal = al[j] - al[i], dbe = be[j] - be[i];
                while (dal > M_PI) dal -= 2*M_PI; while (dal <= -M_PI) dal += 2*M_PI;
                while (dbe > M_PI) dbe -= 2*M_PI; while (dbe <= -M_PI) dbe += 2*M_PI;
                double th = 0.5*(dal - dbe), ph = 0.5*(dal + dbe), dt = fabs(tt[j] - tt[i]);
                ll e0 = P[j].x[0] - P[i].x[0], e1 = P[j].x[1] - P[i].x[1], e2 = P[j].x[2] - P[i].x[2], e3 = P[j].x[3] - P[i].x[3];
                ll nrd = e0*e0 + e1*e1 - 3*e2*e2 - 3*e3*e3;
                if (fabs(th) < c/N && fabs(ph) < c/N && dt < c) { pairs1++; if (fabs((double)nrd) > maxreal_det1) maxreal_det1 = fabs((double)nrd); }
                if (fabs(th) < 2*c/N && fabs(ph) < 2*c/N && dt < 2*c) { pairs2++; if (llabs(nrd) < minnrd2) minnrd2 = llabs(nrd); }
                if (fabs(th) < 4*c/N && fabs(ph) < 4*c/N && dt < 4*c) pairs4++;
            }
        }
        printf("[quat-slab] N=%d #=%ld c=%.3f: pairs in window (c/N,c,c/N)=%llu (max|nrd|=%.0f);  window x2: pairs=%llu min|nrd|=%lld;  window x4: pairs=%llu\n",
            N, n, c, pairs1, maxreal_det1, pairs2, pairs2 ? minnrd2 : 0, pairs4);
    }
    return 0;
}
