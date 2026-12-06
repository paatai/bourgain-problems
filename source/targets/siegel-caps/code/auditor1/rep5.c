// AUDITOR1: exact representation numbers A(I_5,T) = #{X in Z^{5 x n} : X^T X = T} for n = 2, 3, 4.
// Reads from stdin one matrix per line, upper triangle row by row:
//   n=4: t11 t12 t13 t14 t22 t23 t24 t33 t34 t44      n=3: t11 t12 t13 t22 t23 t33      n=2: t11 t12 t22
// and prints A(I_5,T) per line.  The first column runs over representatives 0 <= x_1 <= ... <= x_5 of the
// signed-permutation orbits (which fix I_5), weighted by orbit size; later columns are filtered successively.
// Build: gcc -O3 -march=native -fopenmp rep5.c -o rep5
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

typedef long long ll;
#define MAXN 400

static int *SP[MAXN + 1];
static int NSP[MAXN + 1];

static void build_spheres(int nmax) {
    int r = (int)floor(sqrt((double)nmax));
    int cap[MAXN + 1];
    memset(NSP, 0, sizeof NSP);
    for (int s = 0; s <= nmax; s++) { cap[s] = 1024; SP[s] = malloc(sizeof(int) * 5 * cap[s]); }
    int v[5];
    for (v[0] = -r; v[0] <= r; v[0]++)
    for (v[1] = -r; v[1] <= r; v[1]++)
    for (v[2] = -r; v[2] <= r; v[2]++)
    for (v[3] = -r; v[3] <= r; v[3]++)
    for (v[4] = -r; v[4] <= r; v[4]++) {
        int s = v[0] * v[0] + v[1] * v[1] + v[2] * v[2] + v[3] * v[3] + v[4] * v[4];
        if (s > nmax) continue;
        if (NSP[s] == cap[s]) { cap[s] *= 2; SP[s] = realloc(SP[s], sizeof(int) * 5 * cap[s]); }
        memcpy(SP[s] + 5 * NSP[s], v, sizeof v);
        NSP[s]++;
    }
}

static inline int dot(const int *a, const int *b) {
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3] + a[4] * b[4];
}

static ll orbit_weight(const int *x) {
    int a[5];
    for (int i = 0; i < 5; i++) a[i] = abs(x[i]);
    for (int i = 0; i < 5; i++)
        for (int j = i + 1; j < 5; j++)
            if (a[j] < a[i]) { int t = a[i]; a[i] = a[j]; a[j] = t; }
    static const ll fact[6] = {1, 1, 2, 6, 24, 120};
    ll o = 120;
    int i = 0;
    while (i < 5) { int j = i; while (j < 5 && a[j] == a[i]) j++; o /= fact[j - i]; i = j; }
    for (i = 0; i < 5; i++) if (a[i]) o *= 2;
    return o;
}

static int is_rep(const int *x) {
    for (int i = 0; i < 5; i++) if (x[i] < 0) return 0;
    for (int i = 0; i < 4; i++) if (x[i] > x[i + 1]) return 0;
    return 1;
}

static ll count(int n, int T[4][4]) {
    for (int i = 0; i < n; i++) if (T[i][i] < 0 || T[i][i] > MAXN) return -1;
    ll total = 0;
    const int *S0 = SP[T[0][0]];
    int n0 = NSP[T[0][0]];
#pragma omp parallel for schedule(dynamic) reduction(+:total)
    for (int i0 = 0; i0 < n0; i0++) {
        const int *x1 = S0 + 5 * i0;
        if (!is_rep(x1)) continue;
        ll w = orbit_weight(x1);
        if (n == 1) { total += w; continue; }
        // candidates for columns 2..n filtered by x1
        int *cand[4] = {0};
        int nc[4] = {0};
        for (int c = 1; c < n; c++) {
            const int *S = SP[T[c][c]];
            cand[c] = malloc(sizeof(int) * (NSP[T[c][c]] + 1));
            nc[c] = 0;
            for (int t = 0; t < NSP[T[c][c]]; t++)
                if (dot(x1, S + 5 * t) == T[0][c]) cand[c][nc[c]++] = t;
        }
        ll sub = 0;
        for (int a = 0; a < nc[1]; a++) {
            const int *x2 = SP[T[1][1]] + 5 * cand[1][a];
            if (n == 2) { sub++; continue; }
            int *c3 = malloc(sizeof(int) * (nc[2] + 1)), n3 = 0;
            for (int b = 0; b < nc[2]; b++)
                if (dot(x2, SP[T[2][2]] + 5 * cand[2][b]) == T[1][2]) c3[n3++] = cand[2][b];
            if (n == 3) { sub += n3; free(c3); continue; }
            int *c4 = malloc(sizeof(int) * (nc[3] + 1)), n4 = 0;
            for (int b = 0; b < nc[3]; b++)
                if (dot(x2, SP[T[3][3]] + 5 * cand[3][b]) == T[1][3]) c4[n4++] = cand[3][b];
            for (int b = 0; b < n3; b++) {
                const int *x3 = SP[T[2][2]] + 5 * c3[b];
                for (int d = 0; d < n4; d++)
                    if (dot(x3, SP[T[3][3]] + 5 * c4[d]) == T[2][3]) sub++;
            }
            free(c3);
            free(c4);
        }
        for (int c = 1; c < n; c++) free(cand[c]);
        total += w * sub;
    }
    return total;
}

int main(void) {
    build_spheres(MAXN);
    char line[1024];
    while (fgets(line, sizeof line, stdin)) {
        ll v[10];
        int k = 0;
        char *p = line, *e;
        while (k < 10) {
            ll t = strtoll(p, &e, 10);
            if (e == p) break;
            v[k++] = t;
            p = e;
        }
        int n = (k == 10) ? 4 : (k == 6) ? 3 : (k == 3) ? 2 : (k == 1) ? 1 : 0;
        if (!n) { printf("ERR\n"); continue; }
        int T[4][4];
        int t = 0;
        for (int i = 0; i < n; i++)
            for (int j = i; j < n; j++) { T[i][j] = T[j][i] = (int)v[t++]; }
        printf("%lld\n", count(n, T));
        fflush(stdout);
    }
    return 0;
}
