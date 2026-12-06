/*
 * Extra numerical kernels for the monotone-PNT target (NUMERICAL evidence only).
 * Same conventions as mpnt.c (odd subcube of dimension d = n - 1; up-sets = admissible monotone f).
 * Build: gcc -O3 -march=native -fopenmp -shared -fPIC extra.c -o libextra.so -lm
 */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

/* In-place unnormalised Walsh-Hadamard transform: a(S) <- sum_x a(x) (-1)^{|S & x|}, length 2^n. */
void fwht(double *a, int n)
{
    i64 N = (i64)1 << n;
    for (int s = 0; s < n; s++) {
        i64 h = (i64)1 << s;
#pragma omp parallel for schedule(static)
        for (i64 idx = 0; idx < N / 2; idx++) {
            i64 i = ((idx >> s) << (s + 1)) | (idx & (h - 1));
            double x = a[i], y = a[i + h];
            a[i] = x + y;
            a[i + h] = x - y;
        }
    }
}

/*
 * Single-flip local search over up-sets U of the d-cube for the objective sum_{v in U} w[v]:
 *   add v    if v not in U, every upper neighbour of v is in U, and w[v] > 0;
 *   remove v if v in U, no lower neighbour of v is in U, and w[v] < 0.
 * Each move keeps U an up-set and strictly increases the objective; sweeps alternate (descending order for
 * additions, ascending for removals) until no move applies.  Returns the number of moves.
 */
i64 local_flip(int d, const double *w, uint8_t *U, int max_sweeps)
{
    i64 M = (i64)1 << d, moves = 0;
    for (int sw = 0; sw < max_sweeps; sw++) {
        i64 changed = 0;
        for (i64 v = M - 1; v >= 0; v--) {
            if (U[v] || !(w[v] > 0)) continue;
            int ok = 1;
            for (int b = 0; b < d; b++) {
                i64 bit = (i64)1 << b;
                if (!(v & bit) && !U[v | bit]) { ok = 0; break; }
            }
            if (ok) { U[v] = 1; changed++; }
        }
        for (i64 v = 0; v < M; v++) {
            if (!U[v] || !(w[v] < 0)) continue;
            int ok = 1;
            for (int b = 0; b < d; b++) {
                i64 bit = (i64)1 << b;
                if ((v & bit) && U[v ^ bit]) { ok = 0; break; }
            }
            if (ok) { U[v] = 0; changed++; }
        }
        moves += changed;
        if (!changed) break;
    }
    return moves;
}

/* G[v] <- sum_{x superset of v} G[x] (in place, float). */
static void superset_sum(int d, float *G)
{
    i64 M = (i64)1 << d;
    for (int b = 0; b < d; b++) {
        i64 bit = (i64)1 << b;
#pragma omp parallel for schedule(static)
        for (i64 v = 0; v < M; v++)
            if (!(v & bit)) G[v] += G[v | bit];
    }
}

/*
 * Layer-synchronous greedy up-closure of positive-weight points ("primes"): for layers l = d, d-1, ..., lmin,
 * compute the gain G(v) = sum_{x superset of v, x not in U} w[x] for all v, then add up(v) for every v in layer l
 * with w[v] > 0 and G(v) > 0 (all such v of the layer at once).  U (in/out) must be an up-set on entry.
 * work (size d) is scratch; returns the number of generators added.
 */
i64 greedy_upclose(int d, const float *w, uint8_t *U, int lmin, float *G)
{
    i64 M = (i64)1 << d, added = 0;
    for (int l = d; l >= lmin; l--) {
#pragma omp parallel for schedule(static)
        for (i64 v = 0; v < M; v++) G[v] = U[v] ? 0.0f : w[v];
        superset_sum(d, G);
        i64 add_l = 0;
#pragma omp parallel for reduction(+ : add_l) schedule(static)
        for (i64 v = 0; v < M; v++) {
            if (__builtin_popcountll((uint64_t)v) == l && !U[v] && w[v] > 0 && G[v] > 0) { U[v] = 2; add_l++; }
        }
        added += add_l;
        /* close upward from the new generators (marked 2) */
        for (int b = 0; b < d; b++) {
            i64 bit = (i64)1 << b;
#pragma omp parallel for schedule(static)
            for (i64 v = 0; v < M; v++)
                if (!(v & bit) && U[v] == 2 && U[v | bit] == 0) U[v | bit] = 2;
        }
#pragma omp parallel for schedule(static)
        for (i64 v = 0; v < M; v++) if (U[v]) U[v] = 1;
    }
    return added;
}
