/* Audit of CONSTRUCTOR-frozen-1528.md, section 5 (Lemma 6, Lemma 8, (R0)-(R2) as identities).
 *
 * The chain (alpha_j, beta_j, M_j) is evaluated at a random point modulo the prime P = 2^61-1.
 * For all integer vectors e = (e_l), l in {0,(1,1),(1,2),...,(J,1),(J,2)}, this program tests
 *   (a) sum e = 1, sum|e| <= 4q-1:  (sum e f)^2 = sum e f^2      only for unit vectors e;
 *   (b) sum e = 0, sum|e| <= 2q, 0 <= j <= J:
 *           (M_j + sum e f)^2 = M_j^2 + sum e f^2                only for the vectors listed in Lemma 8(b),
 *       and all listed vectors with 2|i-j| <= q occur;
 *   (0) sum e = 1, sum|e| <= 2q+1:  M_J != sum e f.
 * A non-zero rational function of low degree vanishes at a random point mod P with probability < 1e-15.
 * Usage: lemma8_modp q J seed
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;
typedef uint64_t u64;
typedef int64_t i64;
static const u64 P = ((u64)1 << 61) - 1;

static u64 add(u64 a, u64 b) { u64 c = a + b; return c >= P ? c - P : c; }
static u64 sub(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static u64 mul(u64 a, u64 b) { return (u64)(((u128)a * b) % P); }
static u64 pw(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mul(r, a); a = mul(a, a); e >>= 1; } return r; }
static u64 inv(u64 a) { return pw(a, P - 2); }
static u64 smul(i64 e, u64 a) { return e >= 0 ? mul((u64)e, a) : sub(0, mul((u64)(-e), a)); }

static u64 rng_state;
static u64 rnd(void) { /* splitmix64 */
    u64 z = (rng_state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

#define MAXL 41
static int q, J, L;
static u64 f[MAXL], f2[MAXL], M[MAXL];
static int e[MAXL];
static u64 cnt, bad, hits;
static int hit_i[MAXL];

/* what = 0: (a); 1: (b) with fixed j; 2: (0) */
static int what, jj;

static int is_unit(void) {
    int ones = 0;
    for (int l = 0; l < L; l++) { if (e[l] == 1) ones++; else if (e[l] != 0) return 0; }
    return ones == 1;
}
static int lemma8b_index(void) { /* returns i if e is the vector of Lemma 8(b) for (jj,i), else -1 */
    for (int i = 0; i <= J; i++) {
        int ok = 1, want0;
        if (i > jj) want0 = -2 * (i - jj); else want0 = 2 * (jj - i);
        if (e[0] != want0) continue;
        for (int r = 1; r <= J && ok; r++) {
            int w = 0;
            if (jj < r && r <= i) w = 1;
            if (i < r && r <= jj) w = -1;
            if (e[2 * r - 1] != w || e[2 * r] != w) ok = 0;
        }
        if (ok) return i;
    }
    return -1;
}
static void print_e(void) { for (int l = 0; l < L; l++) printf(" %d", e[l]); printf("\n"); }

static void leaf(u64 s1, u64 s2) {
    cnt++;
    if (what == 0) {
        if (mul(s1, s1) == s2) {
            hits++;
            if (!is_unit()) { bad++; printf("VIOLATION (a):"); print_e(); }
        }
    } else if (what == 1) {
        u64 t = add(M[jj], s1);
        if (mul(t, t) == add(mul(M[jj], M[jj]), s2)) {
            int i = lemma8b_index();
            hits++;
            if (i < 0 || t != M[i]) { bad++; printf("VIOLATION (b) j=%d:", jj); print_e(); }
            else hit_i[i]++;
        }
    } else {
        if (s1 == M[J]) { bad++; printf("VIOLATION (0):"); print_e(); }
    }
}

/* choose e_l for l = 1..L-1 with remaining budget; e_0 is determined by the sum */
static void rec(int l, int budget, int sum, int target, u64 s1, u64 s2) {
    if (l == L) {
        int e0 = target - sum;
        if (abs(e0) <= budget) { e[0] = e0; leaf(s1, s2); } /* f_0 = 0 */
        return;
    }
    for (int v = -budget; v <= budget; v++) {
        e[l] = v;
        rec(l + 1, budget - abs(v), sum + v, target, add(s1, smul(v, f[l])), add(s2, smul(v, f2[l])));
    }
    e[l] = 0;
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    q = atoi(argv[1]); J = atoi(argv[2]); rng_state = strtoull(argv[3], 0, 10);
    L = 2 * J + 1;
    f[0] = 0; f2[0] = 0; M[0] = 1;
    for (int j = 1; j <= J; j++) {
        u64 xi = rnd() % P;
        u64 a = mul(M[j - 1], inv(sub(xi, 1))), b = sub(0, mul(M[j - 1], inv(xi)));
        f[2 * j - 1] = a; f[2 * j] = b;
        M[j] = add(M[j - 1], add(a, b));
        if (mul(M[j], M[j]) != add(mul(M[j - 1], M[j - 1]), add(mul(a, a), mul(b, b)))) { printf("(5.1) wrong\n"); return 1; }
        if (mul(a, b) != sub(0, mul(M[j - 1], add(a, b)))) { printf("(5.1) wrong\n"); return 1; }
    }
    for (int l = 0; l < L; l++) f2[l] = mul(f[l], f[l]);

    what = 0; cnt = bad = hits = 0; memset(e, 0, sizeof e);
    rec(1, 4 * q - 1, 0, 1, 0, 0);
    printf("q=%d J=%d (a): %llu vectors, identities %llu (expected %d), violations %llu\n", q, J,
           (unsigned long long)cnt, (unsigned long long)hits, L, (unsigned long long)bad);
    int fail = bad != 0 || hits != (u64)L;

    u64 totb = 0;
    for (jj = 0; jj <= J; jj++) {
        what = 1; cnt = bad = hits = 0; memset(hit_i, 0, sizeof hit_i); memset(e, 0, sizeof e);
        rec(1, 2 * q, 0, 0, 0, 0);
        int expct = 0;
        for (int i = 0; i <= J; i++) {
            int w = 2 * abs(i - jj) <= q;
            expct += w;
            if (hit_i[i] != w) { printf("COUNT WRONG j=%d i=%d: %d\n", jj, i, hit_i[i]); fail = 1; }
        }
        if (bad || hits != (u64)expct) fail = 1;
        totb += cnt;
    }
    printf("q=%d J=%d (b): %llu vectors (all j), exactly the vectors of Lemma 8(b): %s\n", q, J,
           (unsigned long long)totb, fail ? "NO" : "yes");

    what = 2; cnt = bad = 0; memset(e, 0, sizeof e);
    rec(1, 2 * q + 1, 0, 1, 0, 0);
    printf("q=%d J=%d (0): %llu vectors, violations %llu\n", q, J, (unsigned long long)cnt, (unsigned long long)bad);
    if (bad) fail = 1;
    printf("%s\n", fail ? "FAIL" : "PASS");
    return fail;
}
