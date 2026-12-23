/* Audit of MODEL-2: a genuine system of bounded martingales on a binary tree (p = 1/2, C0 = 1) with nested activities,
 * where |S| > 2 occurs for EVERY choice of J, and a path (leaf) on which all labels except x_l return to 0.
 *
 * Label l: x_l = 1 at all nodes. Three blocks A, B, C with n labels each. A label starts 0 -> +-1/2 and ends 1/2 -> 0 or 1.
 * On the path: A_1 up, B_1 up, C_1 up, C_1 down, ..., C_n down, B_1 down, B_2 up, ..., A_1 down, A_2 up, ...
 * So for each J = (l, a, b, c) there are times with S = 1 + 3/2 > 2; at the end S = x_l = 1. At each node at most one label per block is active:
 * pi_j{active} = 1/n, uniform pi_j. Relaxed parameters: kappa = 1/2, stakes eps/3 (sum of the open stakes <= eps), eps = 1/8.
 * Printed: how often |F_J(leaf) - x_l(leaf)| <= 4 eps, with bets and (control) without bets; max|F| (C = 11).
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double S, F, P, eps = 0.125, stake;
static int b, bets, openlab[3];
static double coef[3], maxF;
static long bigS;

static void work(int blk, int active, int inJ) {
    /* blk: block of the label that has just moved; active: its new value is 1/2 (else 0) */
    if (!active && openlab[blk]) { openlab[blk] = 0; coef[blk] = 0; }
    static int act[3], isJ[3];
    act[blk] = active; isJ[blk] = inJ;
    if (fabs(S) > 2) bigS++;
    for (;;) {
        P = 0;
        for (int k = 0; k < 3; k++) if (openlab[k]) P += coef[k] * 0.5;
        double G = F - P, V = G - S;
        if (b == 1 && (fabs(S) > 2 || fabs(V) > 4)) { b = 0; continue; }
        if (b == 0 && fabs(S) <= 2 && fabs(G) <= 1) { b = 1; continue; }
        double D = b ? V : G, th = b ? eps : 1;
        int done = 1;
        if (bets && fabs(D) > th)
            for (int k = 0; k < 3; k++)
                if (act[k] && !isJ[k] && !openlab[k]) { openlab[k] = 1; coef[k] = stake * (D > 0 ? 1 : -1); done = 0; break; }
        if (done) break;
    }
}

static void move(int blk, double dx, int inJ) {
    F += (inJ ? b * dx : 0) + (openlab[blk] ? coef[blk] * dx : 0);
    if (inJ) S += dx;
    if (fabs(F) > maxF) maxF = fabs(F);
    work(blk, dx > 0, inJ);
}

int main(int argc, char **argv) {
    int n = atoi(argv[1]), runs = atoi(argv[2]);
    srand48(7);
    stake = eps / 3;
    for (bets = 1; bets >= 0; bets--) {
        long good = 0; double mF = 0, worst = 0; long never = 0, big = 0;
        srand48(7);
        for (int r = 0; r < runs; r++) {
            int a = drand48() * n, bb = drand48() * n, c = drand48() * n;
            S = 1; F = 1; b = 1; P = 0; maxF = 1; bigS = 0;
            for (int k = 0; k < 3; k++) { openlab[k] = 0; coef[k] = 0; }
            for (int i = 0; i < n; i++) {
                move(0, .5, i == a);
                for (int j = 0; j < n; j++) {
                    move(1, .5, j == bb);
                    for (int k = 0; k < n; k++) { move(2, .5, k == c); move(2, -.5, k == c); }
                    move(1, -.5, j == bb);
                }
                move(0, -.5, i == a);
            }
            double e = fabs(F - 1);
            good += e <= 4 * eps; if (e > worst) worst = e; if (maxF > mF) mF = maxF; if (bigS == 0) never++; big += bigS;
        }
        printf("n=%d, path length %.2e, %d random J, bets %s: |F_J-x_l|<=1/2 at the leaf for %ld, worst error %.3f, max|F| %.3f, J without |S|>2: %ld, nodes with |S|>2 per J %.0f\n",
               n, 2. * n + 2. * n * n + 2. * n * n * (double)n, runs, bets ? "on " : "off", good, worst, mF, never, (double)big / runs);
    }
    return 0;
}
