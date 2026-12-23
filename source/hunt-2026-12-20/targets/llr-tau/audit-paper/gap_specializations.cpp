// Sanity check for Proposition 14 on the group of Remark 20:
// Gamma = <u(1), v(b), diag(a,1/a)>, S_1 = {1, u(+-1), v(+-b), g^(+-1)}, k = 7.
// For (a,b) in F_p^* x F_p^* we compute the image and the norm of the averaging operator on l^2_0(SL(2,F_p)).
#include <cstdio>
#include <vector>
#include <cmath>
#include <random>
#include <algorithm>
#include <cstdlib>
using namespace std;
typedef vector<double> VD;
int p, N;
vector<int> A, B, C, D, idx;
int key(int a, int b, int c, int d) { return ((a * p + b) * p + c) * p + d; }
int id(int a, int b, int c, int d) { return idx[key(((a % p) + p) % p, ((b % p) + p) % p, ((c % p) + p) % p, ((d % p) + p) % p)]; }
int inv(int a) { int r = 1, e = p - 2; long b = a; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; }
double normT(const vector<vector<int>>& perm, int k, mt19937& rng, double& lo) {
    // Lanczos on the space of functions with sum zero; identity element of S_1 included with weight 1/k
    normal_distribution<double> nd;
    VD v(N), w(N), u(N, 0.0);
    double m = 0;
    for (auto& x : v) { x = nd(rng); m += x; }
    m /= N;
    double n = 0;
    for (auto& x : v) { x -= m; n += x * x; }
    n = sqrt(n);
    for (auto& x : v) x /= n;
    vector<double> al, be;
    double beta = 0;
    int steps = 120;
    for (int s = 0; s < steps; s++) {
        for (int i = 0; i < N; i++) {
            double t = v[i];
            for (auto& P : perm) t += v[P[i]];
            w[i] = t / k - beta * u[i];
        }
        double a = 0;
        for (int i = 0; i < N; i++) a += w[i] * v[i];
        al.push_back(a);
        double b = 0, mean = 0;
        for (int i = 0; i < N; i++) { w[i] -= a * v[i]; mean += w[i]; }
        mean /= N;
        for (int i = 0; i < N; i++) { w[i] -= mean; b += w[i] * w[i]; }
        beta = sqrt(b);
        if (beta < 1e-12) break;
        be.push_back(beta);
        u = v;
        for (int i = 0; i < N; i++) v[i] = w[i] / beta;
    }
    // extreme eigenvalues of the tridiagonal matrix by bisection (Sturm sequences)
    int n0 = al.size();
    auto count = [&](double x) { int c = 0; double q = 1; for (int i = 0; i < n0; i++) { q = al[i] - x - (i ? be[i - 1] * be[i - 1] / q : 0); if (q == 0) q = 1e-300; if (q < 0) c++; } return c; };
    double l = -1.01, h = 1.01;
    for (int i = 0; i < 60; i++) { double md = (l + h) / 2; if (count(md) >= n0) h = md; else l = md; }
    double top = h;
    l = -1.01; h = 1.01;
    for (int i = 0; i < 60; i++) { double md = (l + h) / 2; if (count(md) >= 1) h = md; else l = md; }
    lo = h;
    return top;
}
int main(int argc, char** argv) {
    p = atoi(argv[1]);
    int sample = argc > 2 ? atoi(argv[2]) : 0;
    idx.assign(p * p * p * p, -1);
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) for (int c = 0; c < p; c++) for (int d = 0; d < p; d++)
        if (((a * d - b * c) % p + p) % p == 1) { idx[key(a, b, c, d)] = A.size(); A.push_back(a); B.push_back(b); C.push_back(c); D.push_back(d); }
    N = A.size();
    mt19937 rng(12345);
    vector<pair<int, int>> par;
    for (int a = 1; a < p; a++) for (int b = 1; b < p; b++) par.push_back({a, b});
    if (sample && sample < (int)par.size()) { shuffle(par.begin(), par.end(), rng); par.resize(sample); }
    vector<double> norms;
    int notonto = 0;
    double worst = 0; pair<int, int> wp;
    for (auto [a, b] : par) {
        int ai = inv(a);
        vector<vector<int>> perm(6, vector<int>(N));
        for (int i = 0; i < N; i++) {
            perm[0][i] = id(A[i] + C[i], B[i] + D[i], C[i], D[i]);
            perm[1][i] = id(A[i] - C[i], B[i] - D[i], C[i], D[i]);
            perm[2][i] = id(A[i], B[i], C[i] + b * A[i], D[i] + b * B[i]);
            perm[3][i] = id(A[i], B[i], C[i] - b * A[i], D[i] - b * B[i]);
            perm[4][i] = id(a * A[i], a * B[i], ai * C[i], ai * D[i]);
            perm[5][i] = id(ai * A[i], ai * B[i], a * C[i], a * D[i]);
        }
        double lo, hi = normT(perm, 7, rng, lo), nn = max(hi, -lo);
        if (nn > 1 - 1e-9) notonto++;
        norms.push_back(nn);
        if (nn > worst) { worst = nn; wp = {a, b}; }
    }
    sort(norms.begin(), norms.end());
    printf("p=%d |H|=%d parameters=%zu not onto=%d  ||T||_0: min %.4f median %.4f 99%% %.4f max %.4f at (a,b)=(%d,%d)\n", p, N, norms.size(), notonto, norms[0], norms[norms.size() / 2], norms[(size_t)(0.99 * (norms.size() - 1))], worst, wp.first, wp.second);
}
