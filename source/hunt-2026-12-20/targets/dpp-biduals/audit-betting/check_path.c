/* Audit of MODEL-2, Sections 3-5: path-wise test with the EXACT parameters.
 *
 * The bound |F| <= C and the core of Lemma 6 concern one path from a root to a leaf and use only
 *   |x_i| <= 1,  (3.1),  |w*| <= 3 C0 at bad children,  w* = w at good children,  and
 *   (H)  pi_{j0}{i : e_i > t} >= rho_{j0}  for the last active index j0 of J.
 * So arbitrary (not martingale) sequences with these properties are allowed as test data. This is more general
 * than a path in a forest, and it lets an adversary choose the values.
 *
 * Uniform pi_j on n_j = ceil(a_j / gamma_j) labels: (3.1) holds if at most a_j labels of I_j have |x_i| > kappa_j/2 at a node.
 * Only labels that are active at some time are stored; the others are identically 0.
 *
 * usage: ./check_path C0 j0 runs seed mode
 *   mode 0: phase 2 (labels of Lambda after the last activity of J) with exactly the mass rho_{j0} required by (H)
 *   mode 1: no phase 2 (control: (H) violated; the conclusion of Lemma 6 should fail often)
 */
#include <complex.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef double complex cd;
#define QMAX 8
#define OMAX 64

static unsigned long long st;
static double U(void) { /* splitmix64 */
    unsigned long long z = (st += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return (double)((z ^ (z >> 31)) >> 11) / 9007199254740992.0;
}
static cd disc(double r) { return r * sqrt(U()) * cexp(2 * M_PI * I * U()); }
static cd circ(double r) { return r * cexp(2 * M_PI * I * U()); }

static int q;
static double C0, eps, T0, Cb, kap[QMAX + 1], rho[QMAX + 1], S_[QMAX + 1], gam[QMAX + 1], nj[QMAX + 1], stake[QMAX + 1];
static int aj[QMAX + 1];

/* state */
static cd F;
static int b;
static int nO, Olab[OMAX], Oj[OMAX];
static cd Oc[OMAX], Ox[OMAX];
/* currently nonzero labels outside J ("slots") */
#define SLOTS 32
static int slab[SLOTS], sj[SLOTS], nslot;
static cd sx[SLOTS];

static double maxF, maxG, maxP, maxStake, maxVlate;
static long opens;

static cd Psum(void) { cd P = 0; for (int k = 0; k < nO; k++) P += Oc[k] * Ox[k]; return P; }

static int isopen(int lab) { for (int k = 0; k < nO; k++) if (Olab[k] == lab) return 1; return 0; }

static void work(cd S) {
    for (int k = 0; k < nO;) {
        if (cabs(Ox[k]) <= kap[Oj[k]] / 2) { nO--; Olab[k] = Olab[nO]; Oj[k] = Oj[nO]; Oc[k] = Oc[nO]; Ox[k] = Ox[nO]; }
        else k++;
    }
    for (int guard = 0;; guard++) {
        if (guard > 100000) { printf("work does not end\n"); exit(1); }
        cd P = Psum(), G = F - P, V = G - S;
        if (cabs(G) > maxG) maxG = cabs(G);
        if (cabs(P) > maxP) maxP = cabs(P);
        double so = 0; for (int k = 0; k < nO; k++) so += stake[Oj[k]];
        if (so > maxStake) maxStake = so;
        if (b == 1 && (cabs(S) > 2 || cabs(V) > 4)) { b = 0; continue; }
        if (b == 0 && cabs(S) <= 2 && cabs(G) <= 1) { b = 1; continue; }
        cd D = b ? V : G; double th = b ? eps : 1.0;
        if (cabs(D) > th) {
            int best = -1;
            for (int s = 0; s < nslot; s++)
                if (cabs(sx[s]) >= kap[sj[s]] && !isopen(slab[s]) && (best < 0 || slab[s] < slab[best])) best = s;
            if (best >= 0) {
                cd p = sx[best];
                if (nO >= OMAX) { printf("OMAX\n"); exit(1); }
                Olab[nO] = slab[best]; Oj[nO] = sj[best]; Ox[nO] = p;
                Oc[nO] = stake[sj[best]] * (D / cabs(D)) * conj(p) / cabs(p); nO++; opens++;
                continue;
            }
        }
        break;
    }
}

/* one move: new values of J (xJ), new slots; good/bad child; w* for bad children from an adversary */
static void move(cd *xJ, cd *yJ, int nns, int *nl, int *nsj, cd *nx, int adversary) {
    double sum = 0; cd dS = 0, S = 0;
    for (int j = 1; j <= q; j++) { sum += cabs(yJ[j] - xJ[j]); dS += yJ[j] - xJ[j]; S += xJ[j]; }
    cd w = dS;
    if (sum > 3) {
        cd G = F - Psum();
        if (adversary == 0) w = disc(3 * C0);
        else if (adversary == 1) w = (cabs(G) > 0 ? G / cabs(G) : 1) * 3 * C0;
        else w = (cabs(G) > 0 ? -G / cabs(G) : 1) * 3 * C0;
    }
    cd dP = 0;
    for (int k = 0; k < nO; k++) {
        cd v = 0;
        for (int s = 0; s < nns; s++) if (nl[s] == Olab[k]) v = nx[s];
        dP += Oc[k] * (v - Ox[k]); Ox[k] = v;
    }
    F += b * w + dP;
    if (cabs(F) > maxF) maxF = cabs(F);
    for (int j = 1; j <= q; j++) xJ[j] = yJ[j];
    nslot = nns; memcpy(slab, nl, sizeof(int) * nns); memcpy(sj, nsj, sizeof(int) * nns); memcpy(sx, nx, sizeof(cd) * nns);
}

int main(int argc, char **argv) {
    C0 = atof(argv[1]); int j0 = atoi(argv[2]); int runs = atoi(argv[3]); st = strtoull(argv[4], 0, 10); int mode = atoi(argv[5]);
    q = 6; eps = 1.0 / 8; T0 = 6 + 3 * C0; Cb = T0 + 2;
    for (int j = 1; j <= q; j++) {
        kap[j] = rho[j] = ldexp(eps, -j);
        S_[j] = 2 * (3 * T0 + 14) / (rho[j] * kap[j]);
        gam[j] = fmin(rho[j], ldexp(eps, -j) / S_[j]);
        aj[j] = 1 + (j % 2);
        nj[j] = ceil(aj[j] / gam[j]);
        stake[j] = S_[j] / nj[j];
    }
    long mass = (long)ceil(rho[j0] * nj[j0]);
    printf("C0=%g T0=%g C=%g eps=%g q=%d j0=%d  |I_j0|=%.0f  labels in Lambda=%ld  stake=%.3e  mode %d\n", C0, T0, Cb, eps, q, j0, nj[j0], mass, stake[j0], mode);
    long bad = 0, viol = 0, nz = 0, stage1big = 0, mode0start = 0; double worst = 0, wF = 0, wG = 0, wP = 0, wSt = 0, meanV = 0; long totopen = 0, badmoves = 0;
    for (int run = 0; run < runs; run++) {
        int k = 1 + (int)(U() * q); if (k == j0) k = (k % q) + 1; /* x_l is the k-th element of J */
        int adversary = (int)(U() * 3), style = (int)(U() * 4);
        cd xJ[QMAX + 1] = {0}, yJ[QMAX + 1] = {0};
        maxF = maxG = maxP = maxStake = 0; opens = 0; nO = 0; nslot = 0;
        int next = 1000;
        for (int j = 1; j <= q; j++) xJ[j] = (U() < 0.5) ? disc(1) : 0;
        cd S = 0; for (int j = 1; j <= q; j++) S += xJ[j];
        if (cabs(S) <= 2) { F = S; b = 1; } else { F = 0; b = 0; }
        maxF = cabs(F); work(S);
        /* phase 1: J is active, jumps of any size; some other labels are active too */
        int n1 = 5 + (int)(U() * 60);
        int nl[SLOTS], nsj[SLOTS]; cd nx[SLOTS];
        cd dir = circ(1);
        for (int r = 0; r < n1; r++) {
            for (int j = 1; j <= q; j++) {
                double u = U();
                if (style == 0) yJ[j] = (u < 0.6) ? xJ[j] : disc(1);
                else if (style == 1) yJ[j] = (u < 0.5) ? dir : ((u < 0.8) ? -dir * U() : disc(1));
                else if (style == 2) { yJ[j] = xJ[j] + disc(0.4); if (cabs(yJ[j]) > 1) yJ[j] /= cabs(yJ[j]); }
                else yJ[j] = (r % 2) ? dir * (0.3 + 0.03 * j) : 0; /* small steps up, back in one jump of size < 3 */
            }
            int nn = 0;
            for (int j = 1; j <= q; j++) for (int a = 0; a < aj[j]; a++) if (U() < 0.3) {
                nl[nn] = (U() < 0.5 && nslot > nn && sj[nn] == j) ? slab[nn] : next++;
                nsj[nn] = j; nx[nn] = circ(kap[j] + (1 - kap[j]) * U()); nn++;
            }
            double sum = 0; for (int j = 1; j <= q; j++) sum += cabs(yJ[j] - xJ[j]);
            if (sum > 3) badmoves++;
            move(xJ, yJ, nn, nl, nsj, nx, adversary);
            S = 0; for (int j = 1; j <= q; j++) S += xJ[j];
            work(S);
        }
        /* last activity of J: at time t the label i_{j0} is active, from t+1 on all labels j != k are < kappa_j */
        for (int j = 1; j <= q; j++) yJ[j] = (j == k) ? disc(1) : ((j == j0) ? circ(kap[j] + (1 - kap[j]) * U()) : disc(1));
        move(xJ, yJ, 0, nl, nsj, nx, adversary);
        S = 0; for (int j = 1; j <= q; j++) S += xJ[j];
        work(S);
        for (int j = 1; j <= q; j++) yJ[j] = (j == k) ? disc(1) : disc(0.999 * kap[j]);
        move(xJ, yJ, 0, nl, nsj, nx, adversary);
        S = 0; for (int j = 1; j <= q; j++) S += xJ[j];
        cd V0 = F - Psum() - S;
        work(S);
        meanV += cabs(V0); if (cabs(V0) > 1) stage1big++; if (b == 0) mode0start++;
        /* phase 2: the labels of Lambda, at most a_{j0} at a time, each reaches modulus >= kappa once; worst closing value */
        if (mode == 0) {
            long done = 0; int first = next; next += mass; int A = aj[j0];
            int act[SLOTS]; cd pv[SLOTS]; int na = 0;
            while (done < mass || na > 0) {
                int nn = 0;
                /* closing: value of modulus kappa/2 in the direction that increases |D| (opposite to the opening value) */
                for (int s = 0; s < na; s++) { nl[nn] = act[s]; nsj[nn] = j0; nx[nn] = -(kap[j0] / 2) * (1 - 1e-9) * pv[s] / cabs(pv[s]); nn++; }
                na = 0;
                for (int s = 0; s < A && done < mass; s++) {
                    act[na] = first + (int)done; done++;
                    pv[na] = (U() < 0.9) ? circ(kap[j0] * (1 + 1e-12)) : circ(kap[j0] + (1 - kap[j0]) * U());
                    nl[nn] = act[na]; nsj[nn] = j0; nx[nn] = pv[na]; nn++; na++;
                }
                for (int j = 1; j <= q; j++) {
                    if (j == k) yJ[j] = (U() < 0.7) ? xJ[j] : disc(1); /* x_l moves freely */
                    else yJ[j] = (U() < 0.9) ? xJ[j] : disc(0.999 * kap[j]);
                }
                move(xJ, yJ, nn, nl, nsj, nx, adversary);
                S = 0; for (int j = 1; j <= q; j++) S += xJ[j];
                work(S);
            }
        }
        double err = cabs(F - xJ[k]);
        if (err > 4 * eps) bad++;
        if (err > worst) worst = err;
        if (maxF > Cb || maxG > T0 + 1 || maxP > eps + 1e-12 || maxStake > eps + 1e-12) viol++;
        if (maxF > wF) wF = maxF; if (maxG > wG) wG = maxG; if (maxP > wP) wP = maxP; if (maxStake > wSt) wSt = maxStake;
        totopen += opens; (void)nz;
    }
    printf("runs %d  bad children in phase 1: %ld  mean |V| at the arrival after time t: %.3f  runs with |V|>1 there: %ld  mode 0 there: %ld\n", runs, badmoves, meanV / runs, stage1big, mode0start);
    printf("max|F| %.4f (C=%g)  max|G| %.4f (T0+1=%g)  max|P| %.4f  max open stake %.4f (eps=%g)  violations %ld\n", wF, Cb, wG, T0 + 1, wP, wSt, eps, viol);
    printf("max |F-x_l| at the leaf %.4f (4 eps=%g)  runs above 4 eps: %ld   openings per run %.0f\n\n", worst, 4 * eps, bad, (double)totopen / runs);
    return 0;
}
