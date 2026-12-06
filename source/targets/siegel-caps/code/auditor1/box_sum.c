// AUDITOR1: exhaustive sums over the box T(lam,L) of CONSTRUCTOR.md Sec. 3, exact integer arithmetic.
//
//   T = [[lam,-a2,-a3,-a4],[-a2,2a2,G23,G24],[-a3,G23,2a3,G34],[-a4,G24,G34,2a4]],
//   1 <= a_i < L, |G_ij| < 2L, T positive definite.
//
// For every T in the box it computes g1(T), g3(T) (gcd of the entries of adj T), and for the three flags
// A = {1,2,3},{1,2,4},{1,3,4} (missing index k) the special-plane test (adj T)_{1k} != 0, the quantity
// g^(A)(T) = gcd of column k of adj T, and g1(M_A).  It also checks the Cramer identity
// det(M_A) (M_A^{-1} u_A)_1 = +-(adj T)_{1k} directly.
//
// Output (one line): #T, S13 = sum g1 g3, F = sum_A sum_{T off-plane for A} g1(M_A) g^(A),
//   W = sum_T min_{A off-plane} g1(M_A) g^(A), Lemma 5.1 violations, Cramer mismatches, max g1 g3,
//   and the same three sums restricted to the sub-box E (a_i + a_j - G_ij < L), which is exactly the set of
//   reduced Gram matrices of cap 4-tuples when L = lam^{1/4}/2.
//
// Build: gcc -O3 -march=native -fopenmp box_sum.c -o box_sum
// Run:   ./box_sum lam L          (L may be fractional, e.g. 5.62)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

typedef long long ll;

static inline ll gcdll(ll a, ll b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b) { ll t = a % b; a = b; b = t; }
    return a;
}

static inline ll det3(ll a, ll b, ll c, ll d, ll e, ll f, ll g, ll h, ll i) {
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g);
}

// cofactor C_{rc} of 4x4 matrix T (0-based r,c)
static inline ll cof4(const ll T[4][4], int r, int c) {
    ll m[9];
    int t = 0;
    for (int i = 0; i < 4; i++) {
        if (i == r) continue;
        for (int j = 0; j < 4; j++) {
            if (j == c) continue;
            m[t++] = T[i][j];
        }
    }
    ll d = det3(m[0], m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8]);
    return ((r + c) & 1) ? -d : d;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s lam L\n", argv[0]); return 1; }
    ll lam = atoll(argv[1]);
    double L = atof(argv[2]);
    ll amax = (ll)ceil(L) - 1;          // a < L
    ll gmax = (ll)ceil(2 * L) - 1;      // |G| < 2L
    if (amax < 1) { printf("empty\n"); return 0; }

    ll cnt = 0, viol = 0, cramer_bad = 0, divbad = 0;
    unsigned __int128 S13 = 0, F = 0, W = 0, S13e = 0, Fe = 0, We = 0;
    ll cnte = 0, maxg = 0;

#pragma omp parallel for collapse(2) schedule(dynamic) reduction(+:cnt,viol,cramer_bad,divbad,cnte) reduction(max:maxg)
    for (ll a2 = 1; a2 <= amax; a2++)
    for (ll G23 = -gmax; G23 <= gmax; G23++) {
        unsigned __int128 lS13 = 0, lF = 0, lW = 0, lS13e = 0, lFe = 0, lWe = 0;
        for (ll a3 = 1; a3 <= amax; a3++) {
            if (4 * a2 * a3 - G23 * G23 <= 0) continue;
            for (ll a4 = 1; a4 <= amax; a4++)
            for (ll G24 = -gmax; G24 <= gmax; G24++)
            for (ll G34 = -gmax; G34 <= gmax; G34++) {
                ll detG = det3(2 * a2, G23, G24, G23, 2 * a3, G34, G24, G34, 2 * a4);
                if (detG <= 0) continue;
                ll T[4][4] = {{lam, -a2, -a3, -a4}, {-a2, 2 * a2, G23, G24},
                              {-a3, G23, 2 * a3, G34}, {-a4, G24, G34, 2 * a4}};
                ll adj[4][4];
                for (int i = 0; i < 4; i++)
                    for (int j = i; j < 4; j++) {
                        adj[j][i] = cof4(T, i, j);   // adj = cofactor matrix transposed
                        adj[i][j] = adj[j][i];
                    }
                ll detT = 0;
                for (int j = 0; j < 4; j++) detT += T[0][j] * adj[j][0];
                if (detT <= 0) continue;
                cnt++;
                ll g1 = gcdll(gcdll(gcdll(lam, a2), gcdll(a3, a4)), gcdll(gcdll(G23, G24), G34));
                ll g3 = 0;
                for (int i = 0; i < 4; i++)
                    for (int j = i; j < 4; j++) g3 = gcdll(g3, adj[i][j]);
                ll p13 = g1 * g3;
                if (p13 > maxg) maxg = p13;
                int ex = (a2 + a3 - G23 < L) && (a2 + a4 - G24 < L) && (a3 + a4 - G34 < L);
                // flags: k = 3 (A={0,1,2}), k = 2 (A={0,1,3}), k = 1 (A={0,2,3})
                ll Fl = 0, Wl = -1;
                int anyoff = 0;
                for (int k = 1; k <= 3; k++) {
                    int A[3], t = 0;
                    for (int i = 0; i < 4; i++) if (i != k) A[t++] = i;
                    ll gA = 0;
                    for (int c = 0; c < 4; c++) gA = gcdll(gA, adj[c][k]);
                    ll g1M = 0;
                    for (int i = 0; i < 3; i++)
                        for (int j = 0; j < 3; j++) g1M = gcdll(g1M, T[A[i]][A[j]]);
                    // direct Cramer check: det(M_A) * (M_A^{-1} u_A)_1 = (adj(M_A) u_A)_1
                    ll M[3][3], u[3];
                    for (int i = 0; i < 3; i++) {
                        u[i] = T[A[i]][k];
                        for (int j = 0; j < 3; j++) M[i][j] = T[A[i]][A[j]];
                    }
                    ll ad0[3] = {M[1][1] * M[2][2] - M[1][2] * M[2][1],
                                 M[0][2] * M[2][1] - M[0][1] * M[2][2],
                                 M[0][1] * M[1][2] - M[0][2] * M[1][1]};
                    ll first = ad0[0] * u[0] + ad0[1] * u[1] + ad0[2] * u[2];
                    if (first != adj[0][k] && first != -adj[0][k]) cramer_bad++;
                    if (g1M % g1 != 0 || gA % g3 != 0) divbad++;
                    if (adj[0][k] != 0) {
                        anyoff = 1;
                        ll v = g1M * gA;
                        Fl += v;
                        if (Wl < 0 || v < Wl) Wl = v;
                    }
                }
                if (!anyoff) viol++;
                lS13 += p13;
                lF += Fl;
                if (Wl > 0) lW += Wl;
                if (ex) { cnte++; lS13e += p13; lFe += Fl; if (Wl > 0) lWe += Wl; }
            }
        }
#pragma omp critical
        { S13 += lS13; F += lF; W += lW; S13e += lS13e; Fe += lFe; We += lWe; }
    }
    double L6 = pow(L, 6);
    printf("lam=%lld L=%.4g amax=%lld gmax=%lld #T=%lld S13=%.6e S13/#T=%.4f S13/L^6=%.4f F/L^6=%.4f "
           "W/L^6=%.4f viol51=%lld cramer_bad=%lld divbad=%lld max_g1g3=%lld | #E=%lld S13e/#E=%.4f "
           "S13e=%.6e Fe=%.6e We=%.6e\n",
           lam, L, amax, gmax, cnt, (double)S13, cnt ? (double)S13 / cnt : 0.0, (double)S13 / L6,
           (double)F / L6, (double)W / L6, viol, cramer_bad, divbad, maxg, cnte,
           cnte ? (double)S13e / cnte : 0.0, (double)S13e, (double)Fe, (double)We);
    return 0;
}
