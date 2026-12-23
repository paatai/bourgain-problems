/* Test of the construction in BLIND-NOTE.md, Section 5 (own code, real scalars).
 *
 * Random binary tree of depth 4, probabilities p = a/20, random set A of nodes with the
 * condition c_I(f) = 0, NL labels x_i in X(Tr,P,A) with |x_i| <= 1, weights q_i, and
 * eta := max over the leaves of sum q_i |x_i|, al = eta/(8 NL).
 * The Brownian motion is replaced by a random walk with steps h = 1/n (20 | n), so that
 * the exits from (-p,1-p) are exact.
 *
 * Part 1 (pathwise): envelopes v_i of 5.2, Psi, R of 5.3, offset u_J of (5.7), and
 *    G_J = chi(u_J) phi(Z_J) M_J + u_J (1 + Psi)   against   G_J(0) + int sigma_J dB,
 *    for h -> 0 (the difference must tend to 0); the bounds (5.4), (5.5), -1/8 <= Psi <= 1,
 *    3/4 <= kap <= 17/8, |u_J| <= 26, |G_J| <= 55.
 * Part 2 (Monte Carlo): (5.3): for I in A the conditional expectations of the transform
 *    given I+ and I- agree; control: phi(Z_J) M_J alone violates the conditions.
 *
 * gcc -O2 -o check_blind check_blind.c -lm && ./check_blind
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define DEPTH 4
#define NN (1 << (DEPTH + 1))
#define NL 14
#define NJ 6

static uint64_t st = 20261222ULL;
static inline uint64_t rnd(void) {
    uint64_t z = (st += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static double U(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static double X[NN][NL], q[NL], eta, al;
static int a20[NN], inA[NN], Jset[NJ][NL];

/* phi = 1 on [0,2], 0 on [3,inf); chi = 1 on [-1,1], 0 outside (-26,26), |chi'| <= 1/24:
 * chi' is a trapezoid with height H and ramps of length r, H (25 - r) = 1. */
static double phi(double z) { if (z <= 2) return 1; if (z >= 3) return 0; double s = z - 2; return 1 - s * s * (3 - 2 * s); }
static double dphi(double z) { if (z <= 2 || z >= 3) return 0; double s = z - 2; return -6 * s * (1 - s); }
#define RR 0.9
#define HH (1 / (25 - RR))
static double chi(double u) {
    double s = fabs(u) - 1;
    if (s <= 0) return 1;
    if (s >= 25) return 0;
    if (s < RR) return 1 - HH * s * s / (2 * RR);
    if (s <= 25 - RR) return 1 - HH * (s - RR / 2);
    double t = 25 - s;
    return HH * t * t / (2 * RR);
}
static double dchi(double u) {
    double s = fabs(u) - 1, d;
    if (s <= 0 || s >= 25) return 0;
    if (s < RR) d = HH * s / RR; else if (s <= 25 - RR) d = HH; else d = HH * (25 - s) / RR;
    return u > 0 ? -d : d;
}

static void assign(int v) {
    if (v >= NN / 2) return;
    double p = a20[v] / 20.0, common = U();
    for (int i = 0; i < NL; i++) {
        double x = X[v][i];
        if (inA[v]) { X[2 * v][i] = X[2 * v + 1][i] = x; continue; }
        double lo = fmax((-1 - x) / (1 - p), (x - 1) / p), hi = fmin((1 - x) / (1 - p), (x + 1) / p);
        double t = U() < 0.7 ? common : U();
        t = fmin(1, fmax(0, 1.6 * t - 0.3));
        double c = lo + (hi - lo) * t;
        X[2 * v][i] = x + (1 - p) * c;
        X[2 * v + 1][i] = x - p * c;
    }
    assign(2 * v);
    assign(2 * v + 1);
}
static void newtree(double pA) {
    static const int as[8] = {1, 2, 5, 10, 10, 15, 18, 19};
    for (int v = 1; v < NN / 2; v++) { a20[v] = as[rnd() % 8]; inA[v] = v > 1 && U() < pA; }
    for (int i = 0; i < NL; i++) { X[1][i] = 0.6 * (U() - 0.5); q[i] = 0.1 + U(); }
    assign(1);
    eta = 0;
    for (int v = NN / 2; v < NN; v++) {
        double s = 0;
        for (int i = 0; i < NL; i++) s += q[i] * fabs(X[v][i]);
        eta = fmax(eta, s);
    }
    al = eta / (8 * NL);
    /* only the ratios q_i / eta enter; al must be small against 1, so scale both */
    double sc = 0.05 / eta;
    for (int i = 0; i < NL; i++) q[i] *= sc;
    eta = 0.05;
    al = eta / (8 * NL);
    for (int j = 0; j < NJ; j++)
        for (int i = 0; i < NL; i++) Jset[j][i] = j == 0 ? 1 : U() < 0.2 + 0.12 * j;
}

static double worst_env, minPsi = 9, maxPsi = -9, maxu, maxG, minkap = 9, maxkap, sumz;
static double errPsi, errG;             /* sup over the path for the present path */
static long crossings;

/* one path; returns the leaf; Gcl = closed form, Gtr = transform, G0 = phi(Z) M */
static int path(int n, double *Gcl, double *Gtr, double *Gph) {
    double h = 1.0 / n, x[NL], v[NL], s[NL], vn;
    int up[NL], node = 1;
    double Psi = 0, R = 0, PsiTr, u[NJ], Zj[NJ];
    for (int i = 0; i < NL; i++) {
        x[i] = X[1][i];
        v[i] = fmax(fabs(x[i]), al);
        up[i] = 1;
        double z = fmax(v[i] - 2 * al, 0);
        s[i] = x[i] >= 0 ? z : -z;
        Psi += q[i] * (s[i] * x[i] - 0.5 * fmax(v[i] * v[i] - 4 * al * al, 0));
    }
    Psi /= eta;
    PsiTr = Psi;
    for (int j = 0; j < NJ; j++) {
        u[j] = 0; Zj[j] = 0;
        double M = 0;
        for (int i = 0; i < NL; i++) if (Jset[j][i]) { Zj[j] += v[i]; M += x[i]; }
        Gtr[j] = phi(Zj[j]) * M;
    }
    errPsi = errG = 0;
    while (node < NN / 2) {
        if (inA[node]) { node = 2 * node + (U() * 20 < a20[node] ? 0 : 1); continue; }
        int k = a20[node] * (n / 20), nb = 0;
        uint64_t bits = 0;
        double c[NL];
        for (int i = 0; i < NL; i++) c[i] = X[2 * node][i] - X[2 * node + 1][i];
        while (k > 0 && k < n) {
            if (!nb) { bits = rnd(); nb = 64; }
            double dB = (bits & 1) ? h : -h;
            k += (bits & 1) ? 1 : -1;
            bits >>= 1; nb--;
            /* transform with the values before the step */
            double dPT = 0;
            for (int i = 0; i < NL; i++) dPT += q[i] * s[i] * c[i];
            dPT *= dB / eta;
            PsiTr += dPT;
            for (int j = 0; j < NJ; j++) {
                double sum = 0;
                for (int i = 0; i < NL; i++) if (Jset[j][i]) sum += c[i];
                Gtr[j] += chi(u[j]) * phi(Zj[j]) * sum * dB + u[j] * dPT;
            }
            /* new values */
            double dR = 0, dv[NL];
            sumz = 0;
            Psi = 0;
            for (int i = 0; i < NL; i++) {
                x[i] += c[i] * dB;
                double w = fmax(fabs(x[i]), al);
                vn = v[i];
                if (up[i]) {
                    if (w > vn) vn = w;
                    if (w <= vn / 2) { up[i] = 0; vn = 2 * w; }
                } else {
                    if (2 * w < vn) vn = 2 * w;
                    if (w >= vn) { up[i] = 1; vn = w; }
                }
                dv[i] = vn - v[i];
                if (dv[i] < 0 && v[i] > 2 * al) {
                    double lo = fmax(vn, 2 * al);
                    dR += q[i] * 0.25 * (v[i] * v[i] - lo * lo);
                }
                v[i] = vn;
                double e = fmax(w - vn, vn / 2 - w);
                if (e > worst_env) worst_env = e;
                double z = fmax(vn - 2 * al, 0);
                s[i] = x[i] >= 0 ? z : -z;
                sumz += q[i] * z;
                Psi += q[i] * (s[i] * x[i] - 0.5 * fmax(vn * vn - 4 * al * al, 0));
            }
            if (sumz > 2 * eta * (1 + 1e-9)) { printf("(5.5) violated\n"); exit(1); }
            Psi /= eta;
            dR /= eta;
            R += dR;
            if (Psi < minPsi) minPsi = Psi;
            if (Psi > maxPsi) maxPsi = Psi;
            errPsi = fmax(errPsi, fabs(Psi - PsiTr - R));
            for (int j = 0; j < NJ; j++) {
                double M = 0, dZ = 0, Zo = Zj[j];
                for (int i = 0; i < NL; i++) if (Jset[j][i]) { M += x[i]; dZ += dv[i]; }
                double kap = 1 + Psi + dchi(u[j]) * phi(Zo) * M;
                if (kap < minkap) minkap = kap;
                if (kap > maxkap) maxkap = kap;
                if (dZ != 0 || dR != 0) u[j] -= (chi(u[j]) * dphi(Zo + dZ / 2) * M * dZ + u[j] * dR) / kap;
                Zj[j] = Zo + dZ;
                if ((Zo - 2.5) * (Zj[j] - 2.5) < 0) crossings++;
                double G = chi(u[j]) * phi(Zj[j]) * M + u[j] * (1 + Psi);
                if (fabs(u[j]) > maxu) maxu = fabs(u[j]);
                if (fabs(G) > maxG) maxG = fabs(G);
                errG = fmax(errG, fabs(G - Gtr[j]));
            }
        }
        node = 2 * node + (k == n ? 0 : 1);
    }
    for (int j = 0; j < NJ; j++) {
        double M = 0;
        for (int i = 0; i < NL; i++) if (Jset[j][i]) M += X[node][i];
        Gcl[j] = chi(u[j]) * phi(Zj[j]) * M + u[j] * (1 + Psi);
        Gph[j] = phi(Zj[j]) * M;
    }
    return node;
}

int main(int argc, char **argv) {
    int ok = 1;
    double Gc[NJ], Gt[NJ], Gp[NJ];
    printf("Part 1: %d labels, %d sets J (one of them is the set of all labels), depth %d\n", NL, NJ, DEPTH);
    double last = 0;
    for (int n = 100; n <= 1600; n *= 4) {
        st = 777;
        double mP = 0, mG = 0;
        int np = 40;
        worst_env = maxu = maxG = maxkap = 0; minPsi = minkap = 9; maxPsi = -9; crossings = 0;
        for (int w = 0; w < np; w++) {
            newtree(0.25);
            path(n, Gc, Gt, Gp);
            mP += errPsi / np;
            mG += errG / np;
        }
        printf("h = 1/%-5d mean sup |Psi - transform - R| = %.5f, mean sup |G_J - transform| = %.5f; max(w-v, v/2-w) = %.1e\n", n, mP, mG, worst_env);
        printf("            Psi in [%.3f, %.3f], kap in [%.3f, %.3f], max |u_J| = %.3f, max |G_J| = %.3f, crossings of Z_J = 2.5: %ld\n",
               minPsi, maxPsi, minkap, maxkap, maxu, maxG, crossings);
        if (minPsi < -0.125 - 1e-9 || maxPsi > 1 + 1e-9 || minkap < 0.75 || maxkap > 2.125 || maxu > 26 || maxG > 55) ok = 0;
        if (n > 100 && mG > 0.45 * last) ok = 0;
        last = mG;
    }
    long paths = argc > 1 ? atol(argv[1]) : 60000;
    int trees = 8, n = 40, cn = 0, cc = 0;
    double chi2 = 0, zmax = 0, czmax = 0, dmax = 0, cdmax = 0;
    st = 4242;
    maxu = maxG = 0;
    for (int T = 0; T < trees; T++) {
        newtree(0.45);
        static double s1[NJ][NN], s2[NJ][NN], c1[NJ][NN], c2[NJ][NN];
        static long cnt[NN];
        memset(s1, 0, sizeof s1); memset(s2, 0, sizeof s2); memset(c1, 0, sizeof c1); memset(c2, 0, sizeof c2); memset(cnt, 0, sizeof cnt);
        for (long w = 0; w < paths; w++) {
            int leaf = path(n, Gc, Gt, Gp);
            for (int v = leaf; v >= 1; v /= 2) {
                cnt[v]++;
                for (int j = 0; j < NJ; j++) { s1[j][v] += Gt[j]; s2[j][v] += Gt[j] * Gt[j]; c1[j][v] += Gp[j]; c2[j][v] += Gp[j] * Gp[j]; }
            }
        }
        for (int v = 1; v < NN / 2; v++) {
            if (!inA[v] || cnt[2 * v] < 500 || cnt[2 * v + 1] < 500) continue;
            for (int j = 0; j < NJ; j++) {
                double m[2], se = 0, cm[2], cse = 0;
                for (int b = 0; b < 2; b++) {
                    int c = 2 * v + b;
                    m[b] = s1[j][c] / cnt[c]; se += (s2[j][c] / cnt[c] - m[b] * m[b]) / cnt[c];
                    cm[b] = c1[j][c] / cnt[c]; cse += (c2[j][c] / cnt[c] - cm[b] * cm[b]) / cnt[c];
                }
                if (se > 1e-12) { double z = fabs(m[0] - m[1]) / sqrt(se); chi2 += z * z; cn++; zmax = fmax(zmax, z); dmax = fmax(dmax, fabs(m[0] - m[1])); }
                if (cse > 1e-12) { double z = fabs(cm[0] - cm[1]) / sqrt(cse); cc++; czmax = fmax(czmax, z); cdmax = fmax(cdmax, fabs(cm[0] - cm[1])); }
            }
        }
    }
    printf("Part 2: %d trees, %ld paths each, h = 1/%d\n", trees, paths, n);
    printf("transform: %d conditions, max |E[G|I+]-E[G|I-]| = %.4f, max z-score = %.2f, mean z^2 = %.2f; max |u_J| = %.2f, max |G_J| = %.2f\n", cn, dmax, zmax, chi2 / cn, maxu, maxG);
    printf("control phi(Z_J) M_J: %d conditions, max violation %.3f, max z-score %.0f\n", cc, cdmax, czmax);
    if (zmax > 4.5 || czmax < 20) ok = 0;
    printf(ok ? "ALL CHECKS PASSED\n" : "SOME CHECK FAILED\n");
    return !ok;
}
