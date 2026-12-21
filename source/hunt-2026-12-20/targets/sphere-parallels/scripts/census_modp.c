/* Exact modular census of the zeros of Q_{l,r} at y0 = b/c.

   P_l^{(r)}(x) = 2^{-l} x^delta Q_{l,r}(x^2), n = l - r = 2M + delta.  From the recurrence
   (l-r+1) P_{l+1}^{(r)} = (2l+1) x P_l^{(r)} - (l+r) P_{l-1}^{(r)}   (l >= r, P_{r-1}^{(r)} = 0)
   one gets, for fixed r,
       (n+1) Q_{l+1,r} = 2(2l+1) y^{[n odd]} Q_{l,r} - 4(l+r) Q_{l-1,r},   n = l - r,
   with Q_{r-1,r} = 0 and Q_{r,r} = (2r)!/r! != 0.  Scaling the sequence of a fixed r by a nonzero
   constant does not change its zeros, so we start from Q_{r,r} = 1.

   Arithmetic is in F_p, p = 2^61 - 1 (prime), with y = b/c mod p.  The reduction map from the
   ring Z[1/(c (L+1)!)] to F_p is a ring homomorphism because p > L+1 and p does not divide c, so
   Q_{l,r}(b/c) = 0 implies that the computed residue is 0.  Contrapositive: a nonzero residue
   proves Q_{l,r}(b/c) != 0.  Every pair (l,r) with residue 0 is printed; such pairs must then be
   examined exactly (they include the true zeros).

   Usage: census_modp b c L [dump [r]]
     prints "ZERO l r n" for every 0 <= r <= l <= L with residue 0 (n = l - r >= 1);
     with dump > 0 prints "VAL l r residue" for all l <= dump (used for cross-checking);
     with dump = -1 and a fifth argument r prints "VAL l r residue" for r <= l <= L (spot checks).
   Compile: gcc -O2 -fopenmp -o census_modp census_modp.c
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unsigned long long u64;
typedef unsigned __int128 u128;
static const u64 P = (((u64)1) << 61) - 1;

static inline u64 red(u128 z) {
    u64 lo = (u64)(z & P), hi = (u64)(z >> 61);
    u64 s = lo + hi;                 /* < 2^62 */
    s = (s & P) + (s >> 61);
    if (s >= P) s -= P;
    return s;
}
static inline u64 mulm(u64 a, u64 b) { return red((u128)a * b); }
static inline u64 subm(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static u64 powm(u64 a, u64 e) {
    u64 r = 1;
    while (e) { if (e & 1) r = mulm(r, a); a = mulm(a, a); e >>= 1; }
    return r;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s b c L [dump]\n", argv[0]); return 1; }
    long b = atol(argv[1]), c = atol(argv[2]), L = atol(argv[3]);
    long dump = argc > 4 ? atol(argv[4]) : 0;
    if (L + 2 >= (long)P) return 1;
    u64 *inv = malloc((L + 3) * sizeof(u64));
    inv[1] = 1;
    for (long i = 2; i <= L + 2; i++) inv[i] = subm(0, mulm((u64)(P / i), inv[P % i]));
    for (long i = 1; i <= L + 2; i++)
        if (mulm(inv[i], (u64)i) != 1) { fprintf(stderr, "inverse table error at %ld\n", i); return 2; }
    u64 y = mulm((u64)b % P, powm((u64)c % P, P - 2));
    long nzero = 0;
    if (dump == -1 && argc > 5) {
        long r = atol(argv[5]);
        u64 q0 = 0, q1 = 1;
        printf("VAL %ld %ld %llu\n", r, r, q1);
        for (long l = r; l < L; l++) {
            long n = l - r;
            u64 A = mulm((u64)(2 * (2 * l + 1)) % P, (n & 1) ? y : 1);
            u64 B = (u64)(4 * (l + r)) % P;
            u64 q2 = mulm(subm(mulm(A, q1), mulm(B, q0)), inv[n + 1]);
            printf("VAL %ld %ld %llu\n", l + 1, r, q2);
            q0 = q1; q1 = q2;
        }
        return 0;
    }
    if (dump > 0) {
        for (long r = 0; r <= dump; r++) {
            u64 q0 = 0, q1 = 1;
            printf("VAL %ld %ld %llu\n", r, r, q1);
            for (long l = r; l < dump; l++) {
                long n = l - r;
                u64 A = mulm((u64)(2 * (2 * l + 1)) % P, (n & 1) ? y : 1);
                u64 B = (u64)(4 * (l + r)) % P;
                u64 q2 = mulm(subm(mulm(A, q1), mulm(B, q0)), inv[n + 1]);
                printf("VAL %ld %ld %llu\n", l + 1, r, q2);
                q0 = q1; q1 = q2;
            }
        }
        return 0;
    }
#pragma omp parallel for schedule(dynamic, 64) reduction(+:nzero)
    for (long r = 0; r <= L; r++) {
        u64 q0 = 0, q1 = 1;
        for (long l = r; l < L; l++) {
            long n = l - r;
            u64 A = mulm((u64)(2 * (2 * l + 1)) % P, (n & 1) ? y : 1);
            u64 B = (u64)(4 * (l + r)) % P;
            u64 q2 = mulm(subm(mulm(A, q1), mulm(B, q0)), inv[n + 1]);
            if (q2 == 0) {
#pragma omp critical
                { printf("ZERO %ld %ld %ld\n", l + 1, r, n + 1); fflush(stdout); }
                nzero++;
            }
            q0 = q1; q1 = q2;
        }
    }
    printf("# completed: b=%ld c=%ld L=%ld, all 0<=r<=l<=L checked, residues zero: %ld\n", b, c, L, nzero);
    free(inv);
    return 0;
}
