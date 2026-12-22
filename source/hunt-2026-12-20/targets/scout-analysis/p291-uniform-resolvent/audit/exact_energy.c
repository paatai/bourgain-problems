/* Auditor's own code.  Exact integer values of || K_k ||_p^p, K_k(x) = sum_{|m|^2 = k} e(m.x), for even p, by counting additive tuples:
 *
 *   mode 4:  n = 4, p = 4:   E = sum_v #{(a,b)   : a + b = v}^2        (a, b on the sphere |a|^2 = k in Z^4)
 *   mode 3:  n = 3, p = 6:   E = sum_v #{(a,b,c) : a + b + c = v}^2    (a, b, c on the sphere |a|^2 = k in Z^3)
 *
 * usage: exact_energy mode k1 k2 ...      output: k  r_n(k)  E
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned long long u64;

static void four(int k) {
    int R = 0;
    while ((R + 1) * (R + 1) <= k) R++;
    int S = 4 * R + 1;
    int *first = calloc(2 * R + 2, sizeof(int)), *pt = NULL;
    long cnt = 0, cap = 0;
    for (int a = -R; a <= R; a++) {
        first[a + R] = cnt;
        for (int b = -R; b <= R; b++)
            for (int c = -R; c <= R; c++) {
                int t = k - a * a - b * b - c * c;
                if (t < 0) continue;
                int d = 0;
                while (d * d < t) d++;
                if (d * d != t) continue;
                for (int sg = -1; sg <= 1; sg += 2) {
                    if (d == 0 && sg == 1) continue;
                    if (cnt == cap) { cap = cap ? 2 * cap : 1024; pt = realloc(pt, cap * sizeof(int)); }
                    pt[cnt++] = ((b + R) * S + (c + R)) * S + (sg * d + R);
                }
            }
    }
    first[2 * R + 1] = cnt;
    unsigned *h = malloc(sizeof(unsigned) * (size_t)S * S * S);
    u64 E = 0;
    for (int v = 0; v <= 2 * R; v++) {
        memset(h, 0, sizeof(unsigned) * (size_t)S * S * S);
        for (int a = v - R; a <= R; a++) {
            int b = v - a;
            for (int i = first[a + R]; i < first[a + R + 1]; i++)
                for (int j = first[b + R]; j < first[b + R + 1]; j++) h[pt[i] + pt[j]]++;
        }
        u64 e = 0;
        for (long i = 0; i < (long)S * S * S; i++) e += (u64)h[i] * h[i];
        E += v ? 2 * e : e;
    }
    printf("%d %ld %llu\n", k, cnt, E);
    fflush(stdout);
    free(h); free(pt); free(first);
}

static void three(int k) {
    int R = 0;
    while ((R + 1) * (R + 1) <= k) R++;
    int (*pt)[3] = malloc(sizeof(int[3]) * 200000);
    long cnt = 0;
    for (int a = -R; a <= R; a++)
        for (int b = -R; b <= R; b++)
            for (int c = -R; c <= R; c++)
                if (a * a + b * b + c * c == k) { pt[cnt][0] = a; pt[cnt][1] = b; pt[cnt][2] = c; cnt++; }
    int S = 4 * R + 1, O = 2 * R;
    unsigned *h = calloc((size_t)S * S * S, sizeof(unsigned));
    for (long i = 0; i < cnt; i++)
        for (long j = 0; j < cnt; j++)
            h[((size_t)(pt[i][0] + pt[j][0] + O) * S + (pt[i][1] + pt[j][1] + O)) * S + (pt[i][2] + pt[j][2] + O)]++;
    u64 E = 0;
    for (int x = 0; x <= 3 * R; x++)
        for (int y = 0; y <= x; y++)
            for (int z = 0; z <= y; z++) {
                u64 T = 0;
                for (long i = 0; i < cnt; i++) {
                    int u = x - pt[i][0], v = y - pt[i][1], w = z - pt[i][2];
                    if (u > O || v > O || w > O || u < -O || v < -O || w < -O) continue;
                    T += h[((size_t)(u + O) * S + (v + O)) * S + (w + O)];
                }
                int perm = (x == y && y == z) ? 1 : (x == y || y == z) ? 3 : 6;
                int sgn = (x ? 2 : 1) * (y ? 2 : 1) * (z ? 2 : 1);
                E += T * T * perm * sgn;
            }
    printf("%d %ld %llu\n", k, cnt, E);
    fflush(stdout);
    free(h); free(pt);
}

int main(int argc, char **argv) {
    int mode = atoi(argv[1]);
    for (int i = 2; i < argc; i++) mode == 4 ? four(atoi(argv[i])) : three(atoi(argv[i]));
    return 0;
}
