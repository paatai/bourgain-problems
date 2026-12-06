/*
 * Numerical core for the monotone-PNT target (NUMERICAL evidence only).
 *
 * Conventions.  x in [0, 2^n) has binary digits x_0 (least significant) .. x_{n-1}.  A test function f is
 * supported on odd x and is stored on the odd subcube: f[v] for v in [0, 2^d), d = n - 1, x = 2v + 1,
 * digit x_j (j >= 1) = bit (j - 1) of v.  A monotone f supported on [x_0 = 1] is exactly an up-set of the
 * d-cube in this representation.
 *
 * Build: gcc -O3 -march=native -fopenmp -shared -fPIC mpnt.c -o libmpnt.so -lm
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef int64_t i64;

/* ------------------------------------------------------------------------------------------------ */
/* Segmented odd-only sieve: writes the odd primes 3 <= p < 2^n to out (ascending). Returns count, or  */
/* -1 if cap is too small.                                                                            */
/* ------------------------------------------------------------------------------------------------ */
i64 sieve_odd(int n, uint32_t *out, i64 cap)
{
    uint64_t N = 1ULL << n;
    uint64_t Mi = N >> 1;                       /* odd index i <-> number 2i+1 */
    uint64_t lim = (uint64_t)sqrt((double)N) + 2;
    uint8_t *bs = calloc(lim + 1, 1);
    uint32_t *bp = malloc(sizeof(uint32_t) * (lim + 1));
    int nb = 0;
    for (uint64_t i = 2; i <= lim; i++) {
        if (bs[i]) continue;
        if (i > 2) bp[nb++] = (uint32_t)i;
        for (uint64_t j = i * i; j <= lim; j += i) bs[j] = 1;
    }
    uint64_t *nxt = malloc(sizeof(uint64_t) * (nb + 1));
    for (int k = 0; k < nb; k++) nxt[k] = ((uint64_t)bp[k] * bp[k] - 1) / 2;
    const uint64_t S = 1ULL << 18;
    uint8_t *seg = malloc(S);
    i64 cnt = 0;
    for (uint64_t lo = 0; lo < Mi; lo += S) {
        uint64_t hi = lo + S < Mi ? lo + S : Mi;
        memset(seg, 0, hi - lo);
        for (int k = 0; k < nb; k++) {
            uint64_t p = bp[k], j = nxt[k];
            for (; j < hi; j += p) seg[j - lo] = 1;
            nxt[k] = j;
        }
        for (uint64_t i = lo; i < hi; i++) {
            if (seg[i - lo] || i == 0) continue;
            if (cnt >= cap) { cnt = -1; goto done; }
            out[cnt++] = (uint32_t)(2 * i + 1);
        }
    }
done:
    free(bs); free(bp); free(nxt); free(seg);
    return cnt;
}

/* ------------------------------------------------------------------------------------------------ */
/* Prime pass over the support of Lambda restricted to odd y (entries X[k] odd, weight L[k]=Lambda).   */
/* out[0] = sum_y L f(y)                       out[1] = sum_y L |y| f(y)                               */
/* out[2] = sum_y L (n-|y|) f(y)               out[3] = sum_y L N^-_f(y)   (N^- = # lower nbrs in f)    */
/* out[4] = sum_y L N^+_f(y) (N^+ = # upper nbrs in f; digits j>=1 only)                                */
/* out[5] = #{k < cnt_primes : f(X[k]) = 1}  (true primes only; entries beyond cnt_primes are powers)   */
/* out[6] = sum_{y not in f} L N^+_f(y)        (slack of the reverse comparison S2)                     */
/* Here |y| counts all digits including y_0 = 1.                                                         */
/* ------------------------------------------------------------------------------------------------ */
void prime_pass(int n, const uint8_t *f, const uint32_t *X, const double *L, i64 cnt, i64 cnt_primes,
                double *out)
{
    int d = n - 1;
    double s0 = 0, s1 = 0, s2 = 0, s3 = 0, s4 = 0, s6 = 0;
    i64 s5 = 0;
#pragma omp parallel for reduction(+ : s0, s1, s2, s3, s4, s5, s6) schedule(static)
    for (i64 k = 0; k < cnt; k++) {
        uint32_t y = X[k];
        uint32_t v = y >> 1;
        double l = L[k];
        int pc = __builtin_popcount(y);
        int in = f[v];
        int nm = 0, np = 0;
        for (int b = 0; b < d; b++) {
            uint32_t bit = 1u << b;
            if (v & bit) nm += f[v ^ bit];
            else np += f[v | bit];
        }
        if (in) {
            s0 += l; s1 += l * pc; s2 += l * (n - pc);
            if (k < cnt_primes) s5 += 1;
        } else {
            s6 += l * np;
        }
        s3 += l * nm; s4 += l * np;
    }
    out[0] = s0; out[1] = s1; out[2] = s2; out[3] = s3; out[4] = s4; out[5] = (double)s5; out[6] = s6;
}

/* ------------------------------------------------------------------------------------------------ */
/* Full pass over the d-cube: out[0] = |f|, out[1] = sum_v f(v) popcount(v), out[2] = number of        */
/* boundary edges (v, v|bit) with f(v)=0, f(v|bit)=1, out[3] = number of monotonicity violations        */
/* (f(v)=1, f(v|bit)=0).                                                                                 */
/* ------------------------------------------------------------------------------------------------ */
void full_pass(int d, const uint8_t *f, double *out)
{
    i64 M = (i64)1 << d;
    i64 c = 0, sp = 0, bb = 0, vv = 0;
#pragma omp parallel for reduction(+ : c, sp, bb, vv) schedule(static)
    for (i64 v = 0; v < M; v++) {
        int fv = f[v];
        if (fv) { c++; sp += __builtin_popcountll((uint64_t)v); }
        for (int b = 0; b < d; b++) {
            i64 bit = (i64)1 << b;
            if (v & bit) continue;
            int fu = f[v | bit];
            bb += (fu & !fv);
            vv += (fv & !fu);
        }
    }
    out[0] = (double)c; out[1] = (double)sp; out[2] = (double)bb; out[3] = (double)vv;
}

/* In-place superset closure (smallest up-set containing the support of f). */
void upclose(int d, uint8_t *f)
{
    i64 M = (i64)1 << d;
    for (int b = 0; b < d; b++) {
        i64 bit = (i64)1 << b;
#pragma omp parallel for schedule(static)
        for (i64 v = 0; v < M; v++)
            if (!(v & bit)) f[v | bit] |= f[v];
    }
}

/* In-place subset closure (smallest down-set containing the support of f). */
void downclose(int d, uint8_t *f)
{
    i64 M = (i64)1 << d;
    for (int b = 0; b < d; b++) {
        i64 bit = (i64)1 << b;
#pragma omp parallel for schedule(static)
        for (i64 v = 0; v < M; v++)
            if (!(v & bit)) f[v] |= f[v | bit];
    }
}

/* f[v] = [sum_b w[b] v_b >= theta], w >= 0 (monotone by monotonicity of rounding). */
void wthresh(int d, const double *w, double theta, uint8_t *f)
{
    int h = d / 2;
    i64 nl = (i64)1 << h, nh = (i64)1 << (d - h);
    double *lo = malloc(sizeof(double) * nl), *hi = malloc(sizeof(double) * nh);
    lo[0] = 0;
    for (i64 v = 1; v < nl; v++) { int b = 63 - __builtin_clzll((uint64_t)v); lo[v] = lo[v ^ ((i64)1 << b)] + w[b]; }
    hi[0] = 0;
    for (i64 v = 1; v < nh; v++) { int b = 63 - __builtin_clzll((uint64_t)v); hi[v] = hi[v ^ ((i64)1 << b)] + w[h + b]; }
#pragma omp parallel for schedule(static)
    for (i64 a = 0; a < nh; a++) {
        uint8_t *row = f + a * nl;
        double ha = hi[a];
        for (i64 c = 0; c < nl; c++) row[c] = (ha + lo[c] >= theta);
    }
    free(lo); free(hi);
}

/* ------------------------------------------------------------------------------------------------ */
/* Exact maximum-weight up-set of the d-cube: maximize sum_{v in U} w[v] over up-sets U.                */
/* Max-closure / min-cut: s->v cap w[v]^+, v->t cap w[v]^-, v->v|bit cap infinity (cover edges).         */
/* Highest-label push-relabel (phase 1, maximum preflow) with periodic global relabelling, on the        */
/* implicit hypercube graph.  The returned U is certified: U is an up-set, the preflow is valid, and the  */
/* cut capacity equals the flow into t (LP duality), so U is optimal for the integer weights w.          */
/* info[0] = flow into t, info[1] = relabels, info[2] = global relabels, info[3] = pushes,                */
/* info[4] = certificate flags (bit0 up-set ok, bit1 preflow ok, bit2 cut == flow, bit3 int32 overflow:  */
/* result invalid, rerun with smaller weights), info[5] = |U|, info[6] = max edge flow, info[7] = max   */
/* leftover excess.  Edge flows are stored as int32 (checked), excess/residuals as int64.               */
/* ------------------------------------------------------------------------------------------------ */
typedef int32_t fl_t;
#define FCAP ((i64)INT32_MAX) /* cover-edge capacity; harmless iff the final cut crosses no cover edge (checked) */

static inline uint64_t eidx(uint64_t v, int b, uint64_t half)
{
    uint64_t lo = v & ((1ULL << b) - 1);
    uint64_t hi = (v >> (b + 1)) << b;
    return (uint64_t)b * half + (hi | lo);
}

static void global_relabel(int d, uint64_t M, uint64_t half, const i64 *rt, const fl_t *F, int32_t *h,
                           int32_t *queue, int32_t Ntot)
{
    for (uint64_t v = 0; v < M; v++) h[v] = Ntot;
    uint64_t qh = 0, qt = 0;
    for (uint64_t v = 0; v < M; v++)
        if (rt[v] > 0) { h[v] = 1; queue[qt++] = (int32_t)v; }
    while (qh < qt) {
        uint64_t u = (uint64_t)queue[qh++];
        int32_t hu = h[u] + 1;
        for (int b = 0; b < d; b++) {
            uint64_t bit = 1ULL << b;
            if (u & bit) {
                uint64_t v = u ^ bit;              /* v -> u is a cover edge: residual FCAP - F */
                if (h[v] == Ntot && (i64)F[eidx(v, b, half)] < FCAP) { h[v] = hu; queue[qt++] = (int32_t)v; }
            } else {
                uint64_t v = u | bit;              /* v -> u is the reverse of u -> v: residual F */
                if (h[v] == Ntot && F[eidx(u, b, half)] > 0) { h[v] = hu; queue[qt++] = (int32_t)v; }
            }
        }
    }
}

i64 closure_upset(int d, const i64 *w, uint8_t *inU, i64 *info, double gr_factor, int verbose)
{
    uint64_t M = 1ULL << d, half = M >> 1;
    int32_t Ntot = (int32_t)(M + 2);
    i64 *ex = calloc(M, sizeof(i64));
    i64 *rt = malloc(M * sizeof(i64));
    fl_t *F = calloc((size_t)d * half + 1, sizeof(fl_t));
    int32_t *h = malloc(M * sizeof(int32_t));
    int32_t *anext = malloc(M * sizeof(int32_t));                 /* active lists (LIFO) per height */
    int32_t *inext = malloc(M * sizeof(int32_t));                 /* inactive lists (doubly linked) */
    int32_t *iprev = malloc(M * sizeof(int32_t));
    int32_t *ahead = malloc(((size_t)Ntot + 1) * sizeof(int32_t));
    int32_t *ihead = malloc(((size_t)Ntot + 1) * sizeof(int32_t));
    int32_t *queue = malloc(M * sizeof(int32_t));
    uint8_t *cur = calloc(M, 1);
    if (!ex || !rt || !F || !h || !anext || !inext || !iprev || !ahead || !ihead || !queue || !cur) {
        fprintf(stderr, "closure_upset: allocation failed\n");
        return INT64_MIN;
    }
    i64 supply = 0;
    for (uint64_t v = 0; v < M; v++) {
        if (w[v] > 0) { ex[v] = w[v]; supply += w[v]; rt[v] = 0; }
        else rt[v] = -w[v];
    }
    i64 flow_t = 0, nrel = 0, ngr = 0, npush = 0, rel_since = 0, ngap = 0;
    int ovf = 0;
    i64 gr_every = (i64)(gr_factor * (double)M) + 1;
    int32_t amax = -1, dmax = -1;
    clock_t t0 = clock();

#define I_INSERT(u)                                                                     \
    do {                                                                                \
        int32_t hh_ = h[u];                                                             \
        inext[u] = ihead[hh_]; iprev[u] = -1;                                           \
        if (ihead[hh_] >= 0) iprev[ihead[hh_]] = (int32_t)(u);                          \
        ihead[hh_] = (int32_t)(u);                                                      \
    } while (0)
#define I_REMOVE(u)                                                                     \
    do {                                                                                \
        int32_t hh_ = h[u];                                                             \
        if (iprev[u] >= 0) inext[iprev[u]] = inext[u]; else ihead[hh_] = inext[u];      \
        if (inext[u] >= 0) iprev[inext[u]] = iprev[u];                                  \
    } while (0)
#define A_INSERT(u)                                                                     \
    do {                                                                                \
        int32_t hh_ = h[u];                                                             \
        anext[u] = ahead[hh_]; ahead[hh_] = (int32_t)(u);                               \
        if (hh_ > amax) amax = hh_;                                                     \
    } while (0)
#define REBUILD()                                                                       \
    do {                                                                                \
        global_relabel(d, M, half, rt, F, h, queue, Ntot);                              \
        ngr++; rel_since = 0;                                                           \
        for (int32_t q = 0; q <= Ntot; q++) { ahead[q] = -1; ihead[q] = -1; }           \
        amax = -1; dmax = -1;                                                           \
        for (uint64_t v = 0; v < M; v++) {                                              \
            cur[v] = 0;                                                                 \
            if (h[v] >= Ntot) continue;                                                 \
            if (h[v] > dmax) dmax = h[v];                                               \
            if (ex[v] > 0) A_INSERT(v); else I_INSERT(v);                               \
        }                                                                               \
    } while (0)
#define ACTIVATE(u)                                                                     \
    do {                                                                                \
        if (ex[u] == 0) { I_REMOVE(u); A_INSERT(u); }                                   \
    } while (0)

    REBUILD();
    while (1) {
        while (amax >= 0 && ahead[amax] == -1) amax--;
        if (amax < 0) break;
        uint64_t v = (uint64_t)ahead[amax];
        ahead[amax] = anext[v];
        int32_t hv = h[v];
        int dead = 0;
        while (ex[v] > 0) {
            int a = cur[v];
            if (a > 2 * d) {
                /* gap check: v (removed from lists) was the only node at height hv */
                if (ahead[hv] == -1 && ihead[hv] == -1) {
                    for (int32_t q = hv + 1; q <= dmax; q++) {
                        for (int32_t u = ahead[q]; u >= 0; u = anext[u]) h[u] = Ntot;
                        for (int32_t u = ihead[q]; u >= 0; u = inext[u]) h[u] = Ntot;
                        ahead[q] = -1; ihead[q] = -1;
                    }
                    dmax = hv - 1;
                    if (amax > dmax) amax = dmax;
                    h[v] = Ntot; dead = 1; ngap++;
                    break;
                }
                int32_t nh = Ntot;
                if (rt[v] > 0) nh = 1;
                for (int b = 0; b < d; b++) {
                    uint64_t bit = 1ULL << b;
                    if (v & bit) {
                        uint64_t u = v ^ bit;
                        if (F[eidx(u, b, half)] > 0 && h[u] + 1 < nh) nh = h[u] + 1;
                    } else {
                        uint64_t u = v | bit;
                        if (h[u] + 1 < nh && (i64)F[eidx(v, b, half)] < FCAP) nh = h[u] + 1;
                    }
                }
                nrel++; rel_since++;
                if (nh >= Ntot) { h[v] = Ntot; dead = 1; break; }
                h[v] = hv = nh; cur[v] = 0;
                if (nh > dmax) dmax = nh;
                continue;
            }
            if (a == 0) {
                if (hv == 1 && rt[v] > 0) {
                    i64 dl = ex[v] < rt[v] ? ex[v] : rt[v];
                    rt[v] -= dl; ex[v] -= dl; flow_t += dl; npush++;
                    if (ex[v] == 0) break;
                }
                cur[v] = 1;
                continue;
            }
            if (a <= d) {
                int b = a - 1;
                uint64_t bit = 1ULL << b;
                if (!(v & bit)) {
                    uint64_t u = v | bit;
                    uint64_t e = eidx(v, b, half);
                    i64 res = FCAP - (i64)F[e];
                    if (h[u] == hv - 1 && res > 0) {
                        i64 dl = ex[v] < res ? ex[v] : res;
                        F[e] += (fl_t)dl;
                        ACTIVATE(u);
                        ex[u] += dl; ex[v] -= dl; npush++;
                        if (ex[v] == 0) break;
                    }
                }
                cur[v]++;
                continue;
            }
            {
                int b = a - d - 1;
                uint64_t bit = 1ULL << b;
                if (v & bit) {
                    uint64_t u = v ^ bit;
                    uint64_t e = eidx(u, b, half);
                    if (F[e] > 0 && h[u] == hv - 1) {
                        i64 dl = ex[v] < (i64)F[e] ? ex[v] : (i64)F[e];
                        F[e] -= (fl_t)dl;
                        ACTIVATE(u);
                        ex[u] += dl; ex[v] -= dl; npush++;
                        if (ex[v] == 0) break;
                    }
                }
                cur[v]++;
            }
        }
        if (ovf) break;
        if (!dead) I_INSERT(v);
        if (rel_since > gr_every) {
            REBUILD();
            if (verbose)
                fprintf(stderr, "  [closure d=%d] global relabel %lld  relabels=%lld gaps=%lld pushes=%lld flow=%.6g/%.6g  %.1fs\n",
                        d, (long long)ngr, (long long)nrel, (long long)ngap, (long long)npush, (double)flow_t,
                        (double)supply, (double)(clock() - t0) / CLOCKS_PER_SEC);
        }
    }
    /* final labelling: h < Ntot <=> v reaches t in the residual graph (sink side) */
    global_relabel(d, M, half, rt, F, h, queue, Ntot);
    i64 val = 0, sz = 0;
    for (uint64_t v = 0; v < M; v++) {
        inU[v] = (h[v] == Ntot);
        if (inU[v]) { val += w[v]; sz++; }
    }
    /* certificate */
    int ok_up = 1, ok_pre = 1;
    for (uint64_t v = 0; v < M && ok_up; v++) {
        if (!inU[v]) continue;
        for (int b = 0; b < d; b++)
            if (!(v & (1ULL << b)) && !inU[v | (1ULL << b)]) { ok_up = 0; break; }
    }
    i64 cutcap = 0;
    for (uint64_t v = 0; v < M; v++) {
        i64 wp = w[v] > 0 ? w[v] : 0, wm = w[v] < 0 ? -w[v] : 0;
        if (!inU[v]) cutcap += wp; else cutcap += wm;
        if (rt[v] < 0 || rt[v] > wm || ex[v] < 0) ok_pre = 0;
        i64 bal = wp - (wm - rt[v]);
        for (int b = 0; b < d; b++) {
            uint64_t bit = 1ULL << b;
            if (v & bit) bal += F[eidx(v ^ bit, b, half)];
            else { i64 fe = (i64)F[eidx(v, b, half)]; if (fe < 0 || fe > FCAP) ok_pre = 0; bal -= fe; }
        }
        if (bal != ex[v]) ok_pre = 0;
    }
    int ok_cut = (cutcap == flow_t) && (val == supply - flow_t);
    i64 fmax = 0, exmax = 0;
    for (uint64_t e = 0; e < (uint64_t)d * half; e++) if (F[e] > fmax) fmax = F[e];
    for (uint64_t v = 0; v < M; v++) if (ex[v] > exmax) exmax = ex[v];
    if (info) {
        info[0] = flow_t; info[1] = nrel; info[2] = ngr; info[3] = npush;
        info[4] = ok_up | (ok_pre << 1) | (ok_cut << 2) | (ovf << 3); info[5] = sz; info[6] = fmax; info[7] = exmax;
    }
    if (verbose)
        fprintf(stderr, "  [closure d=%d] done: val=%lld |U|=%lld flags up=%d pre=%d cut=%d  %.1fs\n", d,
                (long long)val, (long long)sz, ok_up, ok_pre, ok_cut, (double)(clock() - t0) / CLOCKS_PER_SEC);
    free(ex); free(rt); free(F); free(h); free(anext); free(inext); free(iprev); free(ahead); free(ihead);
    free(queue); free(cur);
    return val;
#undef REBUILD
#undef I_INSERT
#undef I_REMOVE
#undef A_INSERT
#undef ACTIVATE
}
