// AUDITOR1: the 2-adic count M_2(T) of CONSTRUCTOR.md Sec. 2.2 for (m,n) = (5,4):
//   M_2(T) = #{Y in M_{5x4}(Z/4) : (Y^T Y)_ij = T_ij mod 4 (i<j), (Y^T Y)_ii = T_ii mod 8}.
// (No primitivity restriction: when o_2(det T) <= 1 every such Y is primitive; see local54.py.)
// Then, by Lemma 2(a) (p = 2), alpha_2(T) = 2^{-rD} N_r(T) = 2^{n-2D} M_2(T) = M_2(T)/2^16 for r >= 3.
// Method: Y^T Y = sum of the five row contributions y y^T in G = (Z/8)^4 x (Z/4)^6; f2 = f1*f1, f3 = f2*f1
// (dense arrays over G, |G| = 2^24), M_2(T) = sum_s f2(s) f3(tau - s).
// Reads lines "t11 t12 t13 t14 t22 t23 t24 t33 t34 t44", prints M_2(T).
// Build: gcc -O3 -march=native alpha2_54.c -o alpha2_54
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned long long ull;
static const int PI[6] = {0, 0, 0, 1, 1, 2}, PJ[6] = {1, 2, 3, 2, 3, 3};

static inline uint32_t pack(const int d[4], const int o[6]) {
    uint32_t k = 0;
    for (int i = 0; i < 4; i++) k |= (uint32_t)(d[i] & 7) << (3 * i);
    for (int t = 0; t < 6; t++) k |= (uint32_t)(o[t] & 3) << (12 + 2 * t);
    return k;
}
static inline void unpack(uint32_t k, int d[4], int o[6]) {
    for (int i = 0; i < 4; i++) d[i] = (k >> (3 * i)) & 7;
    for (int t = 0; t < 6; t++) o[t] = (k >> (12 + 2 * t)) & 3;
}
static inline uint32_t add(uint32_t a, uint32_t b) {
    int da[4], oa[6], db[4], ob[6];
    unpack(a, da, oa);
    unpack(b, db, ob);
    for (int i = 0; i < 4; i++) da[i] = (da[i] + db[i]) & 7;
    for (int t = 0; t < 6; t++) oa[t] = (oa[t] + ob[t]) & 3;
    return pack(da, oa);
}
static inline uint32_t neg(uint32_t a) {
    int d[4], o[6];
    unpack(a, d, o);
    for (int i = 0; i < 4; i++) d[i] = (8 - d[i]) & 7;
    for (int t = 0; t < 6; t++) o[t] = (4 - o[t]) & 3;
    return pack(d, o);
}

int main(void) {
    const size_t G = (size_t)1 << 24;
    uint32_t rowkey[256];
    for (int r = 0; r < 256; r++) {
        int y[4] = {r & 3, (r >> 2) & 3, (r >> 4) & 3, (r >> 6) & 3};
        int d[4], o[6];
        for (int i = 0; i < 4; i++) d[i] = (y[i] * y[i]) & 7;
        for (int t = 0; t < 6; t++) o[t] = (y[PI[t]] * y[PJ[t]]) & 3;
        rowkey[r] = pack(d, o);
    }
    ull *f2 = calloc(G, sizeof(ull)), *f3 = calloc(G, sizeof(ull));
    for (int a = 0; a < 256; a++)
        for (int b = 0; b < 256; b++) f2[add(rowkey[a], rowkey[b])]++;
    uint32_t *supp = malloc(sizeof(uint32_t) * 65536);
    int ns = 0;
    for (size_t s = 0; s < G; s++) if (f2[s]) supp[ns++] = (uint32_t)s;
    for (int i = 0; i < ns; i++)
        for (int r = 0; r < 256; r++) f3[add(supp[i], rowkey[r])] += f2[supp[i]];
    ull tot = 0;
    for (size_t s = 0; s < G; s++) tot += f3[s];
    if (tot != (ull)1 << 24) { fprintf(stderr, "f3 total wrong\n"); return 1; }
    char line[1024];
    while (fgets(line, sizeof line, stdin)) {
        long long v[10];
        if (sscanf(line, "%lld %lld %lld %lld %lld %lld %lld %lld %lld %lld", &v[0], &v[1], &v[2], &v[3], &v[4],
                   &v[5], &v[6], &v[7], &v[8], &v[9]) != 10) { printf("ERR\n"); continue; }
        long long T[4][4];
        int t = 0;
        for (int i = 0; i < 4; i++) for (int j = i; j < 4; j++) { T[i][j] = T[j][i] = v[t++]; }
        int d[4], o[6];
        for (int i = 0; i < 4; i++) d[i] = (int)(((T[i][i] % 8) + 8) % 8);
        for (int q = 0; q < 6; q++) o[q] = (int)(((T[PI[q]][PJ[q]] % 4) + 4) % 4);
        uint32_t tau = pack(d, o);
        ull M = 0;
        for (int i = 0; i < ns; i++) M += f2[supp[i]] * f3[add(tau, neg(supp[i]))];
        printf("%llu\n", M);
        fflush(stdout);
    }
    return 0;
}
