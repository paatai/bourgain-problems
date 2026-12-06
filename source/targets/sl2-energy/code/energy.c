/*
 * Exact additive energy E(S_N) = sum_M r(M)^2 of S_N = {g in SL_2(Z) : ||g|| < N}
 * (norm F: Frobenius, a^2+b^2+c^2+d^2 < N^2;  norm S: sup norm, max|entry| <= N).
 * r(M) = #{(g,g') in S_N^2 : g + g' = M}.  Slices on the top-left entry A of M
 * (A >= 0 only; M -> -M symmetry), dense count array on (B,C,D) per slice.
 * Output: one key=value line per statistic.
 *
 * Build: gcc -O3 -march=native -fopenmp -o energy energy.c -lm
 * Run:   ./energy N F|S [threads]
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

static mat *S; static long nS; static long capS;
static void push(int a, int b, int c, int d) {
    if (nS == capS) { capS = capS ? 2 * capS : 1 << 16; S = realloc(S, capS * sizeof(mat)); }
    S[nS].a = a; S[nS].b = b; S[nS].c = c; S[nS].d = d; nS++;
}
static int inball(long a, long b, long c, long d, long N, char nt) {
    if (nt == 'F') return a*a + b*b + c*c + d*d < N*N;
    return labs(a) <= N && labs(b) <= N && labs(c) <= N && labs(d) <= N;
}

#define NCLS 4   /* 0: M=0, 1: det M = 0 (M != 0), 2: det M = 4, 3: other */
#define NRB 24   /* radial bins of ||M||_F / N, width 0.1 */
#define NHB 40   /* log2 histogram of r */
typedef struct {
    unsigned long long sr2[NCLS], sr[NCLS], nM[NCLS], maxr[NCLS];
    mat argmax[NCLS];
    unsigned long long rb_r2[NRB], rb_r[NRB], rb_n[NRB];
    unsigned long long hist[NHB];
    unsigned long long maxr_big; mat arg_big;      /* generic, ||M||_F >= N */
    double maxscaled; unsigned long long r_scaled; mat arg_scaled; /* generic: r*||M||_F/N */
    unsigned long long sr2_dneg, sr2_dsmall, sr2_dbig; /* generic split: D<0, 0<D<4, D>4 */
    /* content diagnostics, generic class; cont(M) = gcd of entries, M0 = M/cont(M) */
    unsigned long long sr2_prim, nM_prim, maxr_prim, maxr_prim_big; mat arg_prim, arg_prim_big;
    double maxq; unsigned long long r_q; mat arg_q;  /* q = r / (1 + N/||M0||) */
    double fm;                                       /* sum r * N/||M0|| */
} stats;

static long gcdl(long a, long b) {
    a = labs(a); b = labs(b);
    if (!a) return b; if (!b) return a;
    int s = __builtin_ctzl(a | b); a >>= __builtin_ctzl(a);
    do { b >>= __builtin_ctzl(b); if (a > b) { long t = a; a = b; b = t; } b -= a; } while (b);
    return a << s;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s N F|S [threads]\n", argv[0]); return 1; }
    long N = atol(argv[1]); char nt = argv[2][0];
    int nthr = argc > 3 ? atoi(argv[3]) : 4;
    long L = (nt == 'F') ? N - 1 : N;          /* max |entry| */
    /* enumerate S_N */
    for (long a = -L; a <= L; a++) for (long b = -L; b <= L; b++) {
        if (nt == 'F' && a*a + b*b >= N*N) continue;
        long x, y; long g = egcd(a, b, &x, &y);
        if (g != 1) continue;
        long d0 = x, c0 = -y;                    /* a*d0 - b*c0 = 1 */
        long n2 = a*a + b*b;
        double ts = -(double)(c0*a + d0*b) / (double)n2;
        double rad = (nt == 'F') ? sqrt((double)N*N / n2) + 2 : sqrt(2.0*N*N / n2) + 2;
        long t0 = (long)floor(ts - rad), t1 = (long)ceil(ts + rad);
        for (long t = t0; t <= t1; t++) {
            long c = c0 + t*a, d = d0 + t*b;
            if (inball(a, b, c, d, N, nt)) push((int)a, (int)b, (int)c, (int)d);
        }
    }
    /* bucket by a */
    long W = 4*L + 1, off2L = 2*L;
    long *bstart = calloc(2*L + 2, sizeof(long));
    for (long i = 0; i < nS; i++) bstart[S[i].a + L + 1]++;
    for (long i = 1; i <= 2*L + 1; i++) bstart[i] += bstart[i-1];
    mat *T = malloc(nS * sizeof(mat)); long *fill = calloc(2*L + 1, sizeof(long));
    for (long i = 0; i < nS; i++) { long k = S[i].a + L; T[bstart[k] + fill[k]++] = S[i]; }
    printf("N=%ld\nnorm=%c\nsize=%ld\n", N, nt, nS); fflush(stdout);

    stats tot; memset(&tot, 0, sizeof tot);
    omp_set_num_threads(nthr);
    #pragma omp parallel
    {
        /* 16-bit counts: r(M) <= N^{1+o(1)} for M != 0; the M = 0 cell (r = |S_N|) is counted separately */
        uint16_t *cnt = calloc((size_t)W*W*W, sizeof(uint16_t));
        size_t tcap = 1 << 20, tn = 0; uint32_t *touched = malloc(tcap * sizeof(uint32_t));
        stats st; memset(&st, 0, sizeof st);
        if (!cnt) { fprintf(stderr, "alloc fail\n"); exit(2); }
        const size_t idx0 = ((size_t)off2L * W + off2L) * W + off2L;
        #pragma omp for schedule(dynamic,1)
        for (long A = 0; A <= 2*L; A++) {
            unsigned long long w = (A == 0) ? 1 : 2;
            unsigned long long r0 = 0;
            tn = 0;
            for (long a1 = A - L; a1 <= L; a1++) {
                long a2 = A - a1; if (a2 < -L || a2 > L) continue;
                long s1 = bstart[a1 + L], e1 = bstart[a1 + L + 1];
                long s2 = bstart[a2 + L], e2 = bstart[a2 + L + 1];
                for (long i = s1; i < e1; i++) {
                    long bi = T[i].b + off2L, ci = T[i].c + off2L, di = T[i].d + off2L;
                    for (long j = s2; j < e2; j++) {
                        size_t idx = ((size_t)(bi + T[j].b) * W + (ci + T[j].c)) * W + (di + T[j].d);
                        if (A == 0 && idx == idx0) { r0++; continue; }
                        uint16_t v = cnt[idx]++;
                        if (v == 0) {
                            if (tn == tcap) { tcap *= 2; touched = realloc(touched, tcap * sizeof(uint32_t)); }
                            touched[tn++] = (uint32_t)idx;
                        } else if (v == 65534) { fprintf(stderr, "uint16 overflow at A=%ld\n", A); exit(3); }
                    }
                }
            }
            if (A == 0 && r0) {
                st.sr2[0] += r0*r0; st.sr[0] += r0; st.nM[0] += 1; st.maxr[0] = r0; st.argmax[0] = (mat){0,0,0,0};
            }
            for (size_t k = 0; k < tn; k++) {
                size_t idx = touched[k]; unsigned long long r = cnt[idx]; cnt[idx] = 0;
                long Dd = (long)(idx % W) - off2L; long C = (long)((idx / W) % W) - off2L;
                long B = (long)(idx / ((size_t)W * W)) - off2L;
                long det = A*Dd - B*C;
                int cls = (A == 0 && B == 0 && C == 0 && Dd == 0) ? 0 : (det == 0 ? 1 : (det == 4 ? 2 : 3));
                st.sr2[cls] += w*r*r; st.sr[cls] += w*r; st.nM[cls] += w;
                if (r > st.maxr[cls]) { st.maxr[cls] = r; st.argmax[cls] = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                if (cls == 3) {
                    double nm = sqrt((double)(A*A + B*B + C*C + Dd*Dd));
                    int rbin = (int)(10.0 * nm / N); if (rbin >= NRB) rbin = NRB - 1;
                    st.rb_r2[rbin] += w*r*r; st.rb_r[rbin] += w*r; st.rb_n[rbin] += w;
                    int hb = 63 - __builtin_clzll(r); st.hist[hb] += w;
                    if (nm >= N && r > st.maxr_big) { st.maxr_big = r; st.arg_big = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                    double sc = r * nm / N;
                    if (sc > st.maxscaled) { st.maxscaled = sc; st.r_scaled = r; st.arg_scaled = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                    if (det < 0) st.sr2_dneg += w*r*r; else if (det < 4) st.sr2_dsmall += w*r*r; else st.sr2_dbig += w*r*r;
                    long ct = gcdl(gcdl(A, B), gcdl(C, Dd));
                    double nm0 = nm / ct, q = r / (1.0 + N / nm0);
                    st.fm += w * r * (N / nm0);
                    if (q > st.maxq) { st.maxq = q; st.r_q = r; st.arg_q = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                    if (ct == 1) {
                        st.sr2_prim += w*r*r; st.nM_prim += w;
                        if (r > st.maxr_prim) { st.maxr_prim = r; st.arg_prim = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                        if (nm >= N && r > st.maxr_prim_big) { st.maxr_prim_big = r; st.arg_prim_big = (mat){(int)A,(int)B,(int)C,(int)Dd}; }
                    }
                }
            }
        }
        #pragma omp critical
        {
            for (int c = 0; c < NCLS; c++) {
                tot.sr2[c] += st.sr2[c]; tot.sr[c] += st.sr[c]; tot.nM[c] += st.nM[c];
                if (st.maxr[c] > tot.maxr[c]) { tot.maxr[c] = st.maxr[c]; tot.argmax[c] = st.argmax[c]; }
            }
            for (int k = 0; k < NRB; k++) { tot.rb_r2[k] += st.rb_r2[k]; tot.rb_r[k] += st.rb_r[k]; tot.rb_n[k] += st.rb_n[k]; }
            for (int k = 0; k < NHB; k++) tot.hist[k] += st.hist[k];
            if (st.maxr_big > tot.maxr_big) { tot.maxr_big = st.maxr_big; tot.arg_big = st.arg_big; }
            if (st.maxscaled > tot.maxscaled) { tot.maxscaled = st.maxscaled; tot.r_scaled = st.r_scaled; tot.arg_scaled = st.arg_scaled; }
            tot.sr2_dneg += st.sr2_dneg; tot.sr2_dsmall += st.sr2_dsmall; tot.sr2_dbig += st.sr2_dbig;
            tot.sr2_prim += st.sr2_prim; tot.nM_prim += st.nM_prim; tot.fm += st.fm;
            if (st.maxr_prim > tot.maxr_prim) { tot.maxr_prim = st.maxr_prim; tot.arg_prim = st.arg_prim; }
            if (st.maxr_prim_big > tot.maxr_prim_big) { tot.maxr_prim_big = st.maxr_prim_big; tot.arg_prim_big = st.arg_prim_big; }
            if (st.maxq > tot.maxq) { tot.maxq = st.maxq; tot.r_q = st.r_q; tot.arg_q = st.arg_q; }
        }
        free(cnt); free(touched);
    }
    unsigned long long E = 0, SR = 0;
    for (int c = 0; c < NCLS; c++) { E += tot.sr2[c]; SR += tot.sr[c]; }
    double s = (double)nS;
    printf("E=%llu\nsum_r=%llu\ncheck_sum_r_eq_size2=%d\n", E, SR, SR == (unsigned long long)(nS*nS));
    printf("E_over_size2=%.6f\nE_over_N4=%.6f\n", E / (s*s), E / pow((double)N, 4));
    printf("E_nontrivial=%lld\n", (long long)E - 3LL*nS*nS + 3LL*nS);
    const char *nm[NCLS] = {"M0", "det0", "det4", "generic"};
    for (int c = 0; c < NCLS; c++)
        printf("cls_%s: sum_r2=%llu sum_r=%llu nM=%llu maxr=%llu argmax=(%d,%d,%d,%d)\n", nm[c], tot.sr2[c], tot.sr[c], tot.nM[c],
               tot.maxr[c], tot.argmax[c].a, tot.argmax[c].b, tot.argmax[c].c, tot.argmax[c].d);
    printf("generic_split: Dneg_r2=%llu D123_r2=%llu Dgt4_r2=%llu\n", tot.sr2_dneg, tot.sr2_dsmall, tot.sr2_dbig);
    printf("generic_maxr_normM_ge_N=%llu arg=(%d,%d,%d,%d)\n", tot.maxr_big, tot.arg_big.a, tot.arg_big.b, tot.arg_big.c, tot.arg_big.d);
    printf("generic_max_r_normM_over_N=%.4f r=%llu arg=(%d,%d,%d,%d)\n", tot.maxscaled, tot.r_scaled,
           tot.arg_scaled.a, tot.arg_scaled.b, tot.arg_scaled.c, tot.arg_scaled.d);
    printf("generic_prim: sum_r2=%llu nM=%llu maxr=%llu arg=(%d,%d,%d,%d) maxr_normM_ge_N=%llu arg=(%d,%d,%d,%d)\n",
           tot.sr2_prim, tot.nM_prim, tot.maxr_prim, tot.arg_prim.a, tot.arg_prim.b, tot.arg_prim.c, tot.arg_prim.d,
           tot.maxr_prim_big, tot.arg_prim_big.a, tot.arg_prim_big.b, tot.arg_prim_big.c, tot.arg_prim_big.d);
    printf("generic_max_q(r/(1+N/||M0||))=%.4f r=%llu arg=(%d,%d,%d,%d)\n", tot.maxq, tot.r_q,
           tot.arg_q.a, tot.arg_q.b, tot.arg_q.c, tot.arg_q.d);
    printf("generic_first_moment(sum r*N/||M0||)/N^4=%.6f\n", tot.fm / pow((double)N, 4));
    printf("radial_bins(||M||/N in [k/10,(k+1)/10)): k sum_r2 sum_r nM\n");
    for (int k = 0; k < NRB; k++) if (tot.rb_n[k]) printf("  rb %d %llu %llu %llu\n", k, tot.rb_r2[k], tot.rb_r[k], tot.rb_n[k]);
    printf("hist_generic(log2 r): j count\n");
    for (int k = 0; k < NHB; k++) if (tot.hist[k]) printf("  h %d %llu\n", k, tot.hist[k]);
    return 0;
}
