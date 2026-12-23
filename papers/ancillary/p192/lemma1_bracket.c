/* Second, independent proof of the computer-assisted Proposition 3 of the paper.  (No code, library or method of
   verify_lemma1.py is used: no Taylor integration of the ODE, no Arb/FLINT, no decaying solution, no Riccati tail.)

   CLAIM checked here:  for every real phi the operator  h = -d^2/ds^2 + v,  v(s) = mu cos(s^2+phi),  mu = 9/2, on L^2(R)
   has at least two eigenvalues < Em and at most two eigenvalues <= Ep     (Em < Ep < 0 are command line parameters),
   so exactly two below Em and no spectrum in [Em,Ep].

   METHOD: min-max principle with explicitly solvable comparison operators.
   Mesh on [0,S]: cells [t_j,t_j+H], H = 2^-LH, midpoint m_j.  On a cell put  vb_j = mean of v over the cell and
   W(s) = int_{t_j}^s (v - vb_j).  W vanishes at both ends of the cell, W'' = v', so |W| <= (H^2/8) max|v'| <= w_j := mu (t_j+H) H^2/4.
   For f in H^1:  | int_cell (v-vb_j)|f|^2 | = | int_cell W 2 Re(conj f f') | <= int_cell ( del |f'|^2 + (w_j^2/del) |f|^2 ).     (*)
   For |phi-phi_i| <= d the potential changes by at most mu d.  So with  X_j = w_j^2/del + mu d + (error of the formula for vb_j)
       (1-del) (-d^2/ds^2) + vb_j - X_j   <=   h   <=   (1+del) (-d^2/ds^2) + vb_j + X_j      on every cell, as forms.           (**)
   UPPER operator: domain H^1_0(-S,S).           N(h, <Em) >= N(upper, <Em).
   LOWER operator: Neumann decoupling at +-S.    N(h, <=Ep) <= N(lower on (-S,S), <=Ep) + N(outer parts, <=Ep), and the outer parts
   have no spectrum below -4 sg^2, sg = mu/(2S)+mu/(2S^3):  v = Sig' on [S,oo) with |Sig| <= sg, and
   | int_S^oo v|f|^2 | <= sg |f(S)|^2 + 2 sg |f||f'| <= 4 sg |f| |f'| ,  |f'|^2 - 4 sg |f||f'| >= -4 sg^2 |f|^2.
   All comparison potentials are even, so both operators on (-S,S) split into an even part (Neumann at 0) and an odd part (Dirichlet at 0).
   On each cell the solution of u'' = q_j u is explicit.  Pruefer angle: u = r sin th, u' = r cos th, th(0) = pi/2 (even), 0 (odd).
     Dirichlet at S: number of eigenvalues <  E  = #{n >= 1: n pi < th(S)};
     Neumann  at S:  number of eigenvalues <= E  = #{n >= 0: pi/2 + n pi <= th(S)}.
   The angle map of a cell is increasing (matrix with determinant 1).  So a lower bound for th(S) (upper operator) and an upper
   bound for th(S) (lower operator) are obtained by propagating ONE vector (u,u') with double entries and replacing, after every
   cell, the small box that contains the exact image by its corner with the smallest (largest) angle.  No interval wrapping occurs.
   Inside one cell |th'| <= max(1,|q|) and H is small, so |change of th| < 0.1; a change of the sign of u is the passage through n pi.

   mean of v over a cell:  vb = v(m) + (H^2/24) v''(m) + R,  |R| <= (H^4/1920) max|v''''|,
     v'' = mu( -2 sin - 4 m^2 cos ),   |v''''| <= mu (16 s^4 + 48 s^2 + 12).
   cos, sin: own Taylor series in binary128 with argument reduction; the total error is far below the 1e-20 that is added.

   usage: lemma1_bracket Em Ep LD [LH LDEL S iphi0 iphi1]    d = 2^-LD, phases phi_i = (2i+1) 2^-LD, H = 2^-LH, del = 2^-LDEL
   Em, Ep are given in units 1e-6 (integers).                                                                              */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fenv.h>
#include <time.h>
typedef __float128 Q;

/* interval [-n, h]; all operations need rounding mode UPWARD */
typedef struct { double n, h; } I;
static inline double mx(double a, double b) { return a > b ? a : b; }
static inline I add(I a, I b) { I r = { a.n + b.n, a.h + b.h }; return r; }
static inline I neg(I a) { I r = { a.h, a.n }; return r; }
static inline I mul(I a, I b) {
  double al = -a.n, bl = -b.n; I r;
  r.h = mx(mx(al * bl, al * b.h), mx(a.h * bl, a.h * b.h));
  r.n = mx(mx(a.n * bl, a.n * b.h), mx(a.h * b.n, (-a.h) * b.h));
  return r;
}
static inline I pt(double x) { I r = { -x, x }; return r; }
static inline I mk(double lo, double hi) { I r = { -lo, hi }; return r; }

/* corner of the box U x P (it does not contain 0) with the smallest (side 0) or largest (side 1) angle th, u = r sin th, p = r cos th */
static inline int corner(int side, I U, I P, double *u, double *p) {
  double ul = -U.n, uh = U.h, pl = -P.n, ph = P.h, a, b;
  if (side) { double t = ul; ul = -uh; uh = -t; }                  /* reflection th -> -th */
  if (pl > 0) { a = ul; b = a >= 0 ? ph : pl; }                    /* th = atan(u/p) */
  else if (ph < 0) { a = uh; b = a >= 0 ? ph : pl; }               /* th = pi + atan(u/p) */
  else if (ul > 0) { b = ph; a = ul; }                             /* p-box contains 0, u > 0: th = pi/2 - atan(p/u) */
  else if (uh < 0) { b = pl; a = uh; }                             /* p-box contains 0, u < 0 */
  else return 1;
  *u = side ? -a : a; *p = b; return 0;
}

/* ---------- cos and sin in binary128 ---------- */
static const Q PI_Q = 3.14159265358979323846264338327950288419716939937510Q;
static void cossin(Q x, Q *c, Q *s) {              /* 0 <= x <= 1000 ; absolute error < 1e-28 (compared with libquadmath: at most 1.2e-31); encl() adds 1e-20 */
  long k = (long)(double)(x / (PI_Q / 2) + 0.5Q);
  Q r = x - (Q)k * (PI_Q / 2), C = 0, S = 0, t = 1; int n;
  if (!(r < 0.8Q && r > -0.8Q)) { fprintf(stderr, "reduction\n"); exit(2); }
  for (n = 0; n <= 16; n++) {                      /* terms r^(2n)/(2n)! and r^(2n+1)/(2n+1)!, remainder < 0.8^34/34! < 2e-42 */
    C += t; t = t * r / (Q)(2 * n + 1); S += t; t = -t * r / (Q)(2 * n + 2); }
  switch (((k % 4) + 4) % 4) { case 0: *c = C; *s = S; break; case 1: *c = -S; *s = C; break;
    case 2: *c = -C; *s = -S; break; default: *c = S; *s = -C; }
}
static I encl(Q x) {                               /* double interval that contains [x-1e-20, x+1e-20] */
  double d = (double)x;                            /* faithful in every rounding mode */
  double e = nextafter(fabs(d) * 2.3e-16 + 1.1e-20, INFINITY);
  return mk(nextafter(d - e, -INFINITY), nextafter(d + e, INFINITY));
}
static void test_pi(void) {                        /* Machin: pi = 16 atan(1/5) - 4 atan(1/239) */
  Q a = 0, b = 0, p = 1 / (Q)5, q = 1 / (Q)239; int n;
  for (n = 0; n < 60; n++) { Q sg = (n % 2) ? -1 : 1; a += sg * p / (2 * n + 1); b += sg * q / (2 * n + 1); p /= 25; q /= (Q)57121; }
  Q e = 16 * a - 4 * b - PI_Q; if (e < 0) e = -e;
  if (!(e < 1e-31Q)) { fprintf(stderr, "pi wrong\n"); exit(2); }
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
  long em = atol(argv[1]), ep = atol(argv[2]); int LD = atoi(argv[3]);
  int LH = argc > 4 ? atoi(argv[4]) : 8, LDEL = argc > 5 ? atoi(argv[5]) : 13; int S = argc > 6 ? atoi(argv[6]) : 20;
  const Q mu = 4.5Q; long j, i, N = (long)S << LH;
  double H = ldexp(1.0, -LH), H2 = ldexp(1.0, -2 * LH), del = ldexp(1.0, -LDEL), d = ldexp(1.0, -LD);
  test_pi();
  /* phases phi_i = (2i+1) d, i = 0..M-1, intervals [2 i d, 2(i+1) d]; need 2 M d >= 2 pi */
  long M = (long)ceil(3.1415926535897935 / d) + 1; while ((Q)(2 * (M - 1)) * d > 2 * PI_Q + 1e-20Q) M--;
  if (!((Q)(2 * M) * (Q)d > 2 * PI_Q + 1e-20Q)) { fprintf(stderr, "covering\n"); return 2; }
  long i0 = argc > 8 ? atol(argv[7]) : 0, i1 = argc > 8 ? atol(argv[8]) : M;

  /* tables: v-mean on cell j is  A_j cos(phi) + B_j sin(phi) + R_j ;  E_j = |R_j| + w_j^2/del + mu d */
  I *A = malloc(N * sizeof(I)), *B = malloc(N * sizeof(I)); double *X = malloc(N * sizeof(double));
  for (j = 0; j < N; j++) {
    Q m = ((Q)(2 * j + 1)) * (Q)H / 2, t = (Q)(j + 1) * (Q)H, C, Sn; cossin(m * m, &C, &Sn);
    Q k1 = (Q)H2 * m * m / 6, k2 = (Q)H2 / 12;
    A[j] = encl(mu * ((1 - k1) * C - k2 * Sn)); B[j] = encl(-mu * ((1 - k1) * Sn + k2 * C));
    Q R = (Q)H2 * (Q)H2 / 1920 * mu * (16 * t * t * t * t + 48 * t * t + 12), w = mu * t * (Q)H2 / 4;
    X[j] = encl(R + w * w / (Q)del + mu * (Q)d).h;
  }
  /* outer parts: 4 sg^2 < |Ep| */
  { Q sg = mu / (2 * (Q)S) + mu / (2 * (Q)S * S * S); if (!(4 * sg * sg * 1000000 < (Q)(-ep) - 1e-6Q)) { fprintf(stderr, "outer part\n"); return 2; } }

  fesetround(FE_UPWARD);
  { volatile double one = 1, three = 3; volatile double u = one / three; volatile double l = -((-one) / three);
    if (!(u > l)) { fprintf(stderr, "rounding mode\n"); return 2; } }
  { /* self test of the interval operations against exact binary128 products and sums of doubles */
    unsigned long r = 88172645463325252UL; int t; double a[4]; int kk;
    for (t = 0; t < 2000000; t++) {
      for (kk = 0; kk < 4; kk++) { r ^= r << 13; r ^= r >> 7; r ^= r << 17; a[kk] = ((double)(long)r) * 0x1p-62; }
      I x = mk(a[0] < a[1] ? a[0] : a[1], a[0] < a[1] ? a[1] : a[0]), y = mk(a[2] < a[3] ? a[2] : a[3], a[2] < a[3] ? a[3] : a[2]);
      I m = mul(x, y), w = add(x, y); int e, f;
      for (e = 0; e < 2; e++) for (f = 0; f < 2; f++) { Q pr = (Q)(e ? x.h : -x.n) * (Q)(f ? y.h : -y.n);
        if (!((Q)(-m.n) <= pr && pr <= (Q)m.h)) { fprintf(stderr, "interval mul\n"); return 2; } }
      if (!((Q)(-w.n) <= (Q)(-x.n) + (Q)(-y.n) && (Q)x.h + (Q)y.h <= (Q)w.h)) { fprintf(stderr, "interval add\n"); return 2; }
      double qd = a[0] / 1.0001220703125; if (!((Q)qd * (Q)1.0001220703125 >= (Q)a[0])) { fprintf(stderr, "division\n"); return 2; }
    } }
  I c12 = mk(0.5, 0.5), c24 = encl(1 / (Q)24), c720 = encl(1 / (Q)720), s6 = encl(1 / (Q)6), s120 = encl(1 / (Q)120), s5040 = encl(1 / (Q)5040);
  c720.h += 1e-8; c720.n += 1e-8; s5040.h += 1e-9; s5040.n += 1e-9;   /* tails of the series for |z| <= 1e-3, see below */
  /* cosh sqrt z = 1 + z/2 + z^2/24 + z^3 (1/720 + z/8! + z^2/10! + ...), |z/8!+...| <= 1.01|z|/40320 < 1e-8 if |z| <= 3e-4  */
  /* sinh sqrt z / sqrt z = 1 + z/6 + z^2/120 + z^3 (1/5040 + z/9! + ...), |z/9!+...| < 1e-9 if |z| <= 3e-4                    */
  I eI[2] = { encl((Q)em / 1000000), encl((Q)ep / 1000000) };
  double opd = 1 + del, omd = 1 - del;             /* exact */
  double Qmax = 0; long bad = 0, minZ = 99, maxN = 0; double tstart = (double)clock() / CLOCKS_PER_SEC;
  for (i = i0; i < i1; i++) {
    Q ph = (Q)(2 * i + 1) * (Q)d, cq, sq; cossin(ph, &cq, &sq); I c = encl(cq), s = encl(sq); int side; long cnt[2];
    for (side = 0; side < 2; side++) {             /* side 0: upper operator at Em, Dirichlet at S;  side 1: lower operator at Ep, Neumann at S */
      double u[2] = { 1, 0 }, p[2] = { 0, 1 };     /* 0: even solution (th = pi/2), 1: odd solution (th = 0) */
      long nz[2] = { 0, 0 }; int k;                /* nz = floor(th/pi) */
      for (j = 0; j < N; j++) {
        I vb = add(mul(A[j], c), mul(B[j], s)); double q;
        /* rounding is upward.  side 0: x >= vb + X - Em, q >= (vb + X - Em)/(1+del).
           side 1: x >= -vb + X + Ep, x/omd is rounded up, so q = -(x/omd) <= (vb - X - Ep)/(1-del).   q is then used as an exact double */
        if (side == 0) { double x = (vb.h + X[j]) + eI[0].n; q = x / opd; }
        else { double x = (vb.n + X[j]) + eI[1].h; double y = x / omd; q = -y; }
        if (-q > Qmax) Qmax = -q;
        double z = q * H2; if (!(z < 3e-4 && z > -3e-4)) { fprintf(stderr, "z\n"); return 2; }   /* exact product (power of 2) */
        I zi = pt(z), Ch = add(pt(1), mul(zi, add(c12, mul(zi, add(c24, mul(zi, c720))))));
        I Sh = add(pt(1), mul(zi, add(s6, mul(zi, add(s120, mul(zi, s5040))))));
        I hS = mul(pt(H), Sh), qS = mul(pt(q), hS);
        for (k = 0; k < 2; k++) {
          I un = add(mul(Ch, pt(u[k])), mul(hS, pt(p[k]))), pn = add(mul(qS, pt(u[k])), mul(Ch, pt(p[k])));
          int old = u[k] < 0 || (u[k] == 0 && p[k] < 0), now;      /* old = parity of nz */
          if (corner(side, un, pn, &u[k], &p[k])) { fprintf(stderr, "box contains 0\n"); return 2; }
          now = u[k] < 0 || (u[k] == 0 && p[k] < 0);
          if (now != old) nz[k] += ((p[k] > 0) == (now == 0)) ? 1 : -1;   /* th passes n pi upward if u changes to the sign of p */
        }
      }
      cnt[side] = 0;
      for (k = 0; k < 2; k++) {
        if ((nz[k] & 1) != (u[k] < 0 || (u[k] == 0 && p[k] < 0))) { fprintf(stderr, "parity\n"); return 2; }
        if (side == 0) cnt[0] += (u[k] == 0) ? nz[k] - 1 : nz[k];                   /* #{n>=1: n pi < th},  th >= computed angle */
        else cnt[1] += nz[k] + ((nz[k] & 1) ? p[k] >= 0 : p[k] <= 0);               /* #{n>=0: pi/2+n pi <= th},  th <= computed angle */
      }
    }
    if (cnt[0] < minZ) minZ = cnt[0];
    if (cnt[1] > maxN) maxN = cnt[1];
    if (!(cnt[0] >= 2 && cnt[1] <= 2)) { bad++; if (bad < 20 || argc > 8) printf("NOT certified: i=%ld phi=%.6f at least %ld below Em, at most %ld up to Ep\n", i, (double)ph, cnt[0], cnt[1]); }
    if ((i - i0) % 2000 == 1999) { printf("  i=%ld phi=%.5f  not certified so far: %ld  (%.0f s)\n", i, (double)ph, bad, (double)clock() / CLOCKS_PER_SEC - tstart); fflush(stdout); }
  }
  printf("Em=%ld e-6 Ep=%ld e-6 S=%d H=2^-%d del=2^-%d d=2^-%d: phases i=%ld..%ld of %ld (cover [0,%.9f], 2pi=6.283185307)\n", em, ep, S, LH, LDEL, LD, i0, i1 - 1, M, 2 * M * d);
  printf("not certified: %ld; min number below Em: %ld; max number up to Ep: %ld; max(-q)=%.4f; %.0f s\n",
         bad, minZ, maxN, Qmax, (double)clock() / CLOCKS_PER_SEC - tstart);
  if (!bad && i0 == 0 && i1 == M) printf("CERTIFIED for every real phi: exactly two eigenvalues below Em, no spectrum in [Em,Ep]\n");
  return bad ? 1 : 0;
}
