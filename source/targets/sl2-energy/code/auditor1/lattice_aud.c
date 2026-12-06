/* AUDITOR1 independent checks for CONSTRUCTOR.md (sl2-energy). Exact 64-bit integer arithmetic throughout.
 * S_N = {A=(a b; c d) in SL_2(Z): a^2+b^2+c^2+d^2 < N^2} (strict Frobenius ball, as in CONSTRUCTOR.md).
 * sigma(A)^2 = min over primitive u != 0 of |u|^2 |Au|^2  (spacing function of Definition 3.1).
 *
 * Modes:
 *   ./lattice_aud xcount N L
 *       X''  = {A in S_N : sigma(A) < L}            (found by direct search over u with |u|^2 < N L)
 *       X_BK = {A in S_N : exists k, 0<|k|<L, |k| |k.(a,b)| <= L or |k| |k.(a,c)| <= L}   (BK (6.22), L=N^{1-kappa_1})
 *       prints #X'', #X_BK, #(X'' \ X_BK) (must be 0), and Lemma 3.3's bound 4352 N L (1+log2 N).
 *   ./lattice_aud spacing N
 *       all unordered pairs A != B in S_N with det(A-B) = 0: checks |A-B|_F^2 >= max(sigma(A)^2, sigma(B)^2)
 *       (Lemma 3.4 / F2), and |A-B|_F^2 >= sigma'(A)^2 with sigma' the transposed spacing function.
 *   ./lattice_aud energy N
 *       E(S_N) = sum_M r(M)^2 and max_{M != 0} r(M) via sorting all ordered sums; for every M with
 *       det M notin {0,4}: no two distinct g1,g2 in X_M = {g : g, M-g in S_N} with det(g1-g2) = 0
 *       (C3a, strong form; implies no collinear triples). For det M in {0,4}: counts such pairs.
 *       Also checks Lemma 5.1's bound r(M) <= 4N T + 6N, T = max_{n<=13N^4} tau(n) (divisor sieve), and prints max r / N.
 * Compile: gcc -O2 -o lattice_aud lattice_aud.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

typedef struct { long a, b, c, d; } Mat;

static long gcdl(long x, long y) { if (x < 0) x = -x; if (y < 0) y = -y; while (y) { long t = x % y; x = y; y = t; } return x; }

static Mat *S; static long nS;

static void build(long N) {
  S = malloc(sizeof(Mat) * (size_t)(40 * N * N + 1000)); nS = 0;
  long N2 = N * N;
  for (long a = -N; a <= N; a++) for (long b = -N; b <= N; b++) {
    long ab = a * a + b * b; if (ab >= N2) continue;
    for (long c = -N; c <= N; c++) {
      long abc = ab + c * c; if (abc >= N2) continue;
      if (a == 0) { /* then -bc = 1 */
        if (!((b == 1 && c == -1) || (b == -1 && c == 1))) continue;
        for (long d = -N; d <= N; d++) if (abc + d * d < N2) { Mat m = {a, b, c, d}; S[nS++] = m; }
      } else {
        long num = 1 + b * c; if (num % a) continue; long d = num / a;
        if (abc + d * d < N2) { Mat m = {a, b, c, d}; S[nS++] = m; }
      }
    }
  }
}

/* exact sigma(A)^2 if below 'cap' (else returns cap); uses |u|^2|Au|^2 >= |u|^4/|A|_F^2 */
static long sigma2(const Mat *A, long cap, int transpose) {
  long a = A->a, b = A->b, c = A->c, d = A->d;
  if (transpose) { long t = b; b = c; c = t; }
  long F2 = a * a + b * b + c * c + d * d;
  long best = cap;
  /* u = (x,y) up to sign: y>0, or y==0 && x==1 */
  for (long y = 0; ; y++) {
    if (y * y * y * y >= best * F2) break; /* |u|^4 >= best*F2 => |u|^2|Au|^2 >= best */
    long xmax = (long)floor(sqrt(sqrt((double)best * (double)F2))) + 1;
    for (long x = -xmax; x <= xmax; x++) {
      if (y == 0 && x != 1) continue;
      long u2 = x * x + y * y;
      if (u2 * u2 >= best * F2) continue;
      if (gcdl(x, y) != 1) continue;
      long p = a * x + b * y, q = c * x + d * y;
      long v = u2 * (p * p + q * q);
      if (v < best) best = v;
    }
  }
  return best;
}

static int inBK(const Mat *A, long L) {
  long L2 = L * L;
  for (long k1 = -L; k1 <= L; k1++) for (long k2 = -L; k2 <= L; k2++) {
    long kk = k1 * k1 + k2 * k2; if (kk == 0 || kk >= L2) continue;
    long r = k1 * A->a + k2 * A->b, cc = k1 * A->a + k2 * A->c;
    if (kk * r * r <= L2 || kk * cc * cc <= L2) return 1;
  }
  return 0;
}

static int cmpu64(const void *x, const void *y) { uint64_t p = *(const uint64_t *)x, q = *(const uint64_t *)y; return (p > q) - (p < q); }

static long tau(long n) { if (n < 0) n = -n; long t = 0; for (long i = 1; i * i <= n; i++) if (n % i == 0) t += (i * i == n) ? 1 : 2; return t; }

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: %s xcount N L | spacing N | energy N\n", argv[0]); return 1; }
  long N = atol(argv[2]);
  build(N);
  if (!strcmp(argv[1], "xcount")) {
    long L = atol(argv[3]);
    long nX2 = 0, nBK = 0, bad = 0;
    for (long i = 0; i < nS; i++) {
      int x2 = sigma2(&S[i], L * L, 0) < L * L;
      int bk = inBK(&S[i], L);
      nX2 += x2; nBK += bk; if (x2 && !bk) bad++;
    }
    double bound = 4352.0 * N * L * (1 + log2((double)N));
    double kap = 1 - log((double)L) / log((double)N);
    printf("N=%ld L=%ld (kappa=%.4f) #S_N=%ld #X''=%ld #X_BK=%ld #(X''\\X_BK)=%ld  Lemma3.3 bound=%.3e  #X''/(N L log2 N)=%.4f\n",
           N, L, kap, nS, nX2, nBK, bad, bound, nX2 / ((double)N * L * log2((double)N)));
  } else if (!strcmp(argv[1], "spacing")) {
    long *s2 = malloc(sizeof(long) * nS), *s2t = malloc(sizeof(long) * nS);
    for (long i = 0; i < nS; i++) { s2[i] = sigma2(&S[i], 4 * N * N * N * N, 0); s2t[i] = sigma2(&S[i], 4 * N * N * N * N, 1); }
    long pairs = 0, viol = 0, violt = 0, eq = 0; double minratio = 1e18;
    for (long i = 0; i < nS; i++) for (long j = i + 1; j < nS; j++) {
      long p = S[i].a - S[j].a, q = S[i].b - S[j].b, r = S[i].c - S[j].c, t = S[i].d - S[j].d;
      if (p * t - q * r != 0) continue;
      pairs++;
      long d2 = p * p + q * q + r * r + t * t;
      long m = s2[i] > s2[j] ? s2[i] : s2[j];
      long mt = s2t[i] > s2t[j] ? s2t[i] : s2t[j];
      if (d2 < m) viol++;
      if (d2 < mt) violt++;
      if (d2 == m) eq++;
      double rr = (double)d2 / (double)m; if (rr < minratio) minratio = rr;
    }
    printf("N=%ld #S_N=%ld pairs with det(A-B)=0: %ld; violations of |A-B|^2>=max sigma^2: %ld; of transposed form: %ld; "
           "equality cases: %ld; min |A-B|^2/max(sigma^2) = %.4f\n", N, nS, pairs, viol, violt, eq, minratio);
  } else if (!strcmp(argv[1], "energy")) {
    long W = 4 * N + 1; /* entries of M in (-2N, 2N) */
    size_t P = (size_t)nS * (size_t)nS;
    uint64_t *key = malloc(sizeof(uint64_t) * P);
    if (!key) { fprintf(stderr, "alloc\n"); return 1; }
    size_t k = 0;
    for (long i = 0; i < nS; i++) for (long j = 0; j < nS; j++) {
      long p = S[i].a + S[j].a + 2 * N, q = S[i].b + S[j].b + 2 * N, r = S[i].c + S[j].c + 2 * N, t = S[i].d + S[j].d + 2 * N;
      uint64_t mk = (uint64_t)(((p * W + q) * W + r) * W + t);
      key[k++] = (mk << 24) | (uint64_t)i; /* i < 2^24 */
    }
    qsort(key, P, sizeof(uint64_t), cmpu64);
    long double E = 0; long maxr = 0; long Mmax[4] = {0, 0, 0, 0};
    long generic_viol = 0, generic_pairs = 0, special_pairs0 = 0, special_pairs4 = 0;
    long rmax_generic = 0;
    size_t g0 = 0;
    while (g0 < P) {
      uint64_t mk = key[g0] >> 24; size_t g1 = g0;
      while (g1 < P && (key[g1] >> 24) == mk) g1++;
      long r = (long)(g1 - g0);
      E += (long double)r * r;
      long t = (long)(mk % W) - 2 * N; long rest = (long)(mk / W);
      long rr = rest % W - 2 * N; rest /= W; long q = rest % W - 2 * N; long p = rest / W - 2 * N;
      int Mzero = (p == 0 && q == 0 && rr == 0 && t == 0);
      long D = p * t - q * rr;
      if (!Mzero && r > maxr) { maxr = r; Mmax[0] = p; Mmax[1] = q; Mmax[2] = rr; Mmax[3] = t; }
      if (!Mzero && r >= 2) {
        for (size_t x = g0; x < g1; x++) for (size_t y = x + 1; y < g1; y++) {
          const Mat *A = &S[key[x] & 0xFFFFFF], *B = &S[key[y] & 0xFFFFFF];
          long dp = A->a - B->a, dq = A->b - B->b, dr = A->c - B->c, dt = A->d - B->d;
          int z = (dp * dt - dq * dr == 0);
          if (D != 0 && D != 4) { generic_pairs++; if (z) generic_viol++; }
          else if (D == 0) special_pairs0 += z; else special_pairs4 += z;
        }
        if (D != 0 && D != 4 && r > rmax_generic) rmax_generic = r;
      }
      g0 = g1;
    }
    /* Lemma 5.1: r(M) <= 4N T + 6N with T = max_{n <= 13 N^4} tau(n) (divisor sieve) */
    long lim = 13 * N * N * N * N;
    uint16_t *tv = calloc((size_t)lim + 1, sizeof(uint16_t));
    for (long i = 1; i <= lim; i++) for (long j = i; j <= lim; j += i) tv[j]++;
    long tmax = 0; for (long n = 1; n <= lim; n++) if (tv[n] > tmax) tmax = tv[n];
    if (tau(lim) != tv[lim]) { fprintf(stderr, "sieve mismatch\n"); return 1; }
    printf("N=%ld #S_N=%ld E(S_N)=%.0Lf E/#S^2=%.4Lf  max_{M!=0} r(M)=%ld (=%.3f N) at M=(%ld,%ld,%ld,%ld) det=%ld; "
           "max r over det M notin{0,4}: %ld (=%.3f N)\n",
           N, nS, E, E / ((long double)nS * nS), maxr, maxr / (double)N, Mmax[0], Mmax[1], Mmax[2], Mmax[3],
           Mmax[0] * Mmax[3] - Mmax[1] * Mmax[2], rmax_generic, rmax_generic / (double)N);
    printf("  generic M (det notin {0,4}): pairs checked=%ld, pairs with det(g1-g2)=0: %ld (must be 0)\n", generic_pairs, generic_viol);
    printf("  det M = 0 (M!=0): pairs with det(g1-g2)=0: %ld;  det M = 4: %ld\n", special_pairs0, special_pairs4);
    printf("  Lemma 5.1: max r(M) = %ld <= 4N*T+6N = %ld with T = max_{n<=13N^4} tau(n) = %ld: %s\n",
           maxr, 4 * N * tmax + 6 * N, tmax, maxr <= 4 * N * tmax + 6 * N ? "OK" : "FAIL");
  }
  return 0;
}
