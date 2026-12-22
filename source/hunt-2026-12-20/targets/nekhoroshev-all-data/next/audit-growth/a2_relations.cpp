// Audit script a2: exhaustive check of (C1) and (C2) of Lemma 4.
// Own code, written before the author's scripts were read.
//
// Mode "gen J S seed": S independent uniformly random points (xi,g) in F_p, p = 2^61-1.
//   For ALL unordered (left triple, right pair) of elements of L* (L* = {+f} or {+f,-f})
//   test  m := n1+n2+n3-n1'-n2',  m^2 == n1^2+n2^2+n3^2-n1'^2-n2'^2   at all S points.
//   If the function is not identically zero it vanishes at a random point with probability
//   < 10^-15 (Schwartz-Zippel), so the surviving list = the list of identities.
//   For every survivor: m must be +-f_l with the same signed label at all points (C1), and
//   the six-entry relation must be trivial or one of the chain relations (C2).
//   Counts of the non-trivial ones are compared with the count predicted by (C2).
// Mode "int file": reads integers of L (one line: J, then 4J+1 integers in the order
//   M_0..M_J, then alpha_r,beta_r,g_r for r=1..J), and tests the same with exact
//   integer arithmetic in __int128 (needs |n| < 2^60).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <random>
#include <algorithm>
#include <array>
#include <map>
#include <string>
#include <fstream>
#include <iostream>
using namespace std;
typedef unsigned __int128 u128;
typedef __int128 i128;
typedef uint64_t u64;
static const u64 P = (1ULL << 61) - 1;
static inline u64 mul(u64 a, u64 b) { u128 t = (u128)a * b; u64 lo = (u64)(t & P), hi = (u64)(t >> 61); u64 r = lo + hi; if (r >= P) r -= P; return r; }
static inline u64 add(u64 a, u64 b) { u64 r = a + b; if (r >= P) r -= P; return r; }
static inline u64 sub(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static u64 pw(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mul(r, a); a = mul(a, a); e >>= 1; } return r; }
static u64 inv(u64 a) { return pw(a, P - 2); }

int J, NL;
// label index: M_j -> j ; alpha_r -> J+1+3(r-1) ; beta_r -> +1 ; g_r -> +2
int idM(int j) { return j; }
int idA(int r) { return J + 1 + 3 * (r - 1); }
int idB(int r) { return idA(r) + 1; }
int idG(int r) { return idA(r) + 2; }
string nm(int s) { // signed label
  int l = s % NL; bool neg = s >= NL; string t = neg ? "-" : "";
  if (l <= J) return t + "M" + to_string(l);
  int q = l - J - 1; int r = q / 3 + 1; const char *c[3] = {"a", "b", "g"};
  return t + c[q % 3] + to_string(r);
}
// is {l0,l1,l2} -> {r0,r1,r2} trivial / chain relation?  signed labels
int classify(array<int,3> L, array<int,3> R) {
  sort(L.begin(), L.end()); sort(R.begin(), R.end());
  if (L == R) return 0;
  for (int th = 0; th < 2; th++) {
    int o = th * NL;
    for (int r = 1; r <= J; r++) {
      array<int,3> X = {o + idM(r), o + idG(r), o + idG(r)}, Y = {o + idM(r - 1), o + idA(r), o + idB(r)};
      sort(X.begin(), X.end()); sort(Y.begin(), Y.end());
      if ((L == X && R == Y) || (L == Y && R == X)) return r;
    }
  }
  return -1;
}
int main(int argc, char **argv) {
  string mode = argv[1];
  if (mode == "gen") {
    J = atoi(argv[2]); int S = atoi(argv[3]); u64 seed = atoll(argv[4]);
    NL = 4 * J + 1; mt19937_64 rng(seed);
    vector<vector<u64>> f(S, vector<u64>(2 * NL)), q(S, vector<u64>(2 * NL));
    for (int s = 0; s < S; s++) {
      u64 M = 1; f[s][idM(0)] = 1;
      for (int r = 1; r <= J; r++) {
        u64 x = rng() % (P - 3) + 2, g = rng() % P;
        u64 Pr = sub(M, g); u64 a = mul(Pr, inv(x - 1)), b = sub(0, mul(Pr, inv(x)));
        f[s][idA(r)] = add(g, a); f[s][idB(r)] = add(g, b); f[s][idG(r)] = g;
        M = add(M, add(a, b)); f[s][idM(r)] = M;
      }
      for (int l = 0; l < NL; l++) f[s][NL + l] = sub(0, f[s][l]);
      for (int l = 0; l < 2 * NL; l++) q[s][l] = mul(f[s][l], f[s][l]);
    }
    for (int sym = 0; sym < 2; sym++) {
      int n = sym ? 2 * NL : NL;
      long long tested = 0, zero = 0, triv = 0, bad1 = 0, bad2 = 0; map<int, long long> cnt;
      for (int i = 0; i < n; i++) for (int j = i; j < n; j++) for (int k = j; k < n; k++)
        for (int u = 0; u < n; u++) for (int v = u; v < n; v++) {
          tested++;
          bool z = true; u64 m0 = 0;
          for (int s = 0; s < S && z; s++) {
            auto &F = f[s]; auto &Q = q[s];
            u64 m = sub(sub(add(add(F[i], F[j]), F[k]), F[u]), F[v]);
            u64 mm = sub(sub(add(add(Q[i], Q[j]), Q[k]), Q[u]), Q[v]);
            if (mul(m, m) != mm) z = false; if (s == 0) m0 = m;
          }
          if (!z) continue;
          zero++;
          int w = -1; for (int l = 0; l < n; l++) if (f[0][l] == m0) { w = l; break; }
          bool ok = w >= 0;
          for (int s = 1; s < S && ok; s++) {
            auto &F = f[s]; u64 m = sub(sub(add(add(F[i], F[j]), F[k]), F[u]), F[v]);
            if (F[w] != m) ok = false;
          }
          if (!ok) { bad1++; if (bad1 < 10) printf("   (C1) FAILS: %s %s %s | %s %s\n", nm(i).c_str(), nm(j).c_str(), nm(k).c_str(), nm(u).c_str(), nm(v).c_str()); continue; }
          int c = classify({i, j, k}, {u, v, w});
          if (c < 0) { bad2++; if (bad2 < 10) printf("   (C2) FAILS: %s %s %s | %s %s %s\n", nm(i).c_str(), nm(j).c_str(), nm(k).c_str(), nm(u).c_str(), nm(v).c_str(), nm(w).c_str()); }
          else if (c == 0) triv++; else cnt[c]++;
        }
      // prediction: per r and per sign: left {M_r,g,g}: right pair = {M_{r-1},a},{M_{r-1},b},{a,b}: 3 ; left {M_{r-1},a,b}: right pair {M_r,g},{g,g}: 2 ; total 5
      long long pred = (sym ? 2 : 1) * 5, tot = 0; bool okc = true;
      for (int r = 1; r <= J; r++) { tot += cnt[r]; if (cnt[r] != pred) okc = false; }
      // trivial: right pair is a sub-multiset of the left triple: number of (multiset of size 3, sub-multiset of size 2)
      long long tpred = 0; long long N = n;
      tpred = N * (N - 1) * (N - 2) / 6 * 3 + N * (N - 1) * 2 + N; // {x,y,z}:3 ; {x,x,y}:2 ; {x,x,x}:1
      printf("gen J=%d %s: |L*|=%d tested=%lld identities=%lld trivial=%lld (pred %lld) nontrivial=%lld (pred %lld, each r equal: %s) C1-failures=%lld C2-failures=%lld\n",
             J, sym ? "L u -L" : "L     ", n, tested, zero, triv, tpred, tot, pred * J, okc ? "yes" : "NO", bad1, bad2);
      fflush(stdout);
    }
  } else if (mode == "int") {
    ifstream in(argv[2]); string line; int idx = 0;
    while (in >> J) {
      NL = 4 * J + 1; vector<i128> f(2 * NL); bool big = false;
      for (int l = 0; l < NL; l++) { long long x; in >> x; f[l] = x; f[NL + l] = -(i128)x; if (llabs(x) >= (1LL << 60)) big = true; }
      if (big) { printf("too big\n"); return 1; }
      idx++;
      for (int sym = 0; sym < 2; sym++) {
        int n = sym ? 2 * NL : NL; bool dist = true;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (f[a] == f[b]) dist = false;
        long long zero = 0, bad1 = 0, bad2 = 0, nt = 0;
        for (int i = 0; i < n; i++) for (int j = i; j < n; j++) for (int k = j; k < n; k++)
          for (int u = 0; u < n; u++) for (int v = u; v < n; v++) {
            i128 m = f[i] + f[j] + f[k] - f[u] - f[v];
            i128 mm = f[i] * f[i] + f[j] * f[j] + f[k] * f[k] - f[u] * f[u] - f[v] * f[v];
            if (m * m != mm) continue; // |m|<2^63 and m*m < 2^126 fits
            zero++; int w = -1; for (int l = 0; l < n; l++) if (f[l] == m) { w = l; break; }
            if (w < 0) { bad1++; if (bad1 < 4) printf("   (C1) fails: %s %s %s | %s %s -> %lld\n", nm(i).c_str(), nm(j).c_str(), nm(k).c_str(), nm(u).c_str(), nm(v).c_str(), (long long)m); continue; }
            int c = classify({i, j, k}, {u, v, w}); if (c < 0) { bad2++; if (bad2 < 4) printf("   (C2) fails: %s %s %s | %s %s %s\n", nm(i).c_str(), nm(j).c_str(), nm(k).c_str(), nm(u).c_str(), nm(v).c_str(), nm(w).c_str()); } else if (c > 0) nt++;
          }
        printf("int #%d J=%d %s: distinct=%s zeros=%lld nontrivial=%lld (pred %d) C1-failures=%lld C2-failures=%lld\n",
               idx, J, sym ? "L u -L" : "L     ", dist ? "yes" : "NO", zero, nt, 5 * J * (sym ? 2 : 1), bad1, bad2);
        fflush(stdout);
      }
    }
  }
  return 0;
}
