/* Audit of P192, second result (many gaps), Proposition 5.  Independent rigorous verification.
   Written by the auditor before he opened the author's program.  No Taylor integration of the ODE, no Arb/FLINT.

   CLAIM checked here, for given mu, S, beta, gamma.  Let v(s) = mu cos(s^2+phi), nu = sqrt(mu^2/8-1/4), theta = S^2+phi,
     w   = mu sin(theta)/(2S) - mu cos(theta)/(4S^3) + mu^2 sin(2 theta)/(32 S^3),
     Phi = - int_S^oo w,   |Phi + mu cos(theta)/(4S^2)| <= c2/S^4,   c2 = 3mu/4 + mu^2/64      (Lemma 3(b)).
   Let y solve y'' = v y with (y,y')(0) = (1,0) [even] or (0,1) [odd], and let psi be the angle with
     (sin psi, cos psi)  ~  ( nu e^{-Phi} y ,  S e^{Phi} (y'-w y) - e^{-Phi} y/2 )   at s = S.
   Then  dist(psi - beta, pi Z) > gamma   for every real phi and both solutions.

   METHOD.  Mesh on [0,S]: cells [t,t+H], H = 2^-LH.  Let phi0 be the centre and d the half-length of an interval of phases, vb the
   mean of v_phi0 over the cell, W(s) = int_t^s (v_phi0 - vb).  W = 0 at both ends of the cell and |W| <= w0 := mu (t+H) H^2/4.
   For p = y' - W y we get   y' = p + W y,   p' = (v - v_phi0 + vb - W^2) y - W p,   |v - v_phi0| <= mu d.
   With y = r sin tau, p = r cos tau:   tau' = cos^2 tau + 2 W sin tau cos tau - (vb + (v-v_phi0) - W^2) sin^2 tau.  So for each b > 0
      a- cos^2 tau - q+ sin^2 tau  <=  tau'  <=  a+ cos^2 tau - q- sin^2 tau ,
      a-+ = 1 -+ b w0,   q+ = vb + mu d + w0/b,   q- = vb - mu d - w0/b - w0^2 .
   The comparison theorem for scalar equations gives  tau_low <= tau <= tau_up  for ALL phases of the interval, where tau_low and
   tau_up are the angles of the systems  y' = a p, p' = q y  with constant coefficients on each cell; these are solved explicitly.
   At s = S we have p = y'.  The map of the angle through a cell is increasing (determinant 1).  So one vector per bound is enough:
   after every cell the box that contains the exact image is replaced by its corner with the smallest (largest) angle.
   If tau_up - tau_low < pi, then (y,y')(S) is a combination of the two computed vectors with coefficients >= 0.  With
      L+- (y,y') = X1 cos(beta+-gamma) - X2 sin(beta+-gamma),  X1 = nu y,  X2 = S e^{2 Phi}(y' - w y) - y/2     (common factor e^Phi)
   the claim holds if L+ and L- have the same strict sign, at both vectors, for all values of w and Phi that belong to the interval.

   usage: free_arc_bracket mu2 S beta gamma LD [LH LB i0 i1]
     mu = mu2/2;  beta, gamma in units 1e-6;  d = 2^-LD, phases phi_i = (2i+1)d;  H = 2^-LH;  b = 2^LB                                     */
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
static inline int sgn(I a) { return -a.n > 0 ? 1 : a.h < 0 ? -1 : 0; }

/* corner of the box U x P (it does not contain 0) with the smallest (side 0) or largest (side 1) angle, u = r sin, p = r cos */
static inline int corner(int side, I U, I P, double *u, double *p) {
  double ul = -U.n, uh = U.h, pl = -P.n, ph = P.h, a, b;
  if (side) { double t = ul; ul = -uh; uh = -t; }
  if (pl > 0) { a = ul; b = a >= 0 ? ph : pl; }
  else if (ph < 0) { a = uh; b = a >= 0 ? ph : pl; }
  else if (ul > 0) { b = ph; a = ul; }
  else if (uh < 0) { b = pl; a = uh; }
  else return 1;
  *u = side ? -a : a; *p = b; return 0;
}

static const Q PI_Q = 3.14159265358979323846264338327950288419716939937510Q;
static void cossin(Q x, Q *c, Q *s) {              /* 0 <= x <= 1000; error far below the 1e-20 that is added in encl() */
  long k = (long)(double)(x / (PI_Q / 2) + 0.5Q);
  Q r = x - (Q)k * (PI_Q / 2), C = 0, S = 0, t = 1; int n;
  if (!(r < 0.8Q && r > -0.8Q)) { fprintf(stderr, "reduction\n"); exit(2); }
  for (n = 0; n <= 16; n++) { C += t; t = t * r / (Q)(2 * n + 1); S += t; t = -t * r / (Q)(2 * n + 2); }
  switch (((k % 4) + 4) % 4) { case 0: *c = C; *s = S; break; case 1: *c = -S; *s = C; break;
    case 2: *c = -C; *s = -S; break; default: *c = S; *s = -C; }
}
static I encl(Q x) {                               /* double interval that contains [x-1e-20, x+1e-20] */
  double d = (double)x, e = nextafter(fabs(d) * 2.3e-16 + 1.1e-20, INFINITY);
  return mk(nextafter(d - e, -INFINITY), nextafter(d + e, INFINITY));
}
static I wide(I a, double e) { I r = { nextafter(a.n + e, INFINITY), nextafter(a.h + e, INFINITY) }; return r; }

int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage\n"); return 2; }
  long mu2 = atol(argv[1]); int S = atoi(argv[2]); long be = atol(argv[3]), ga = atol(argv[4]); int LD = atoi(argv[5]);
  int LH = argc > 6 ? atoi(argv[6]) : 9, LB = argc > 7 ? atoi(argv[7]) : 3;
  const Q mu = (Q)mu2 / 2; long i, j, N = (long)S << LH;
  double H = ldexp(1.0, -LH), H2 = ldexp(1.0, -2 * LH), d = ldexp(1.0, -LD); Q b = (Q)ldexp(1.0, LB);
  if (S > 25 || H > 0.05 || d > 0.01 || ga <= 0 || ga >= 1570000 || be - ga < 0) { fprintf(stderr, "parameters\n"); return 2; }
  long M = (long)ceil(3.1415926535897935 / d) + 1; while ((Q)(2 * (M - 1)) * d > 2 * PI_Q + 1e-20Q) M--;
  if (!((Q)(2 * M) * (Q)d > 2 * PI_Q + 1e-20Q)) { fprintf(stderr, "covering\n"); return 2; }
  long i0 = argc > 9 ? atol(argv[8]) : 0, i1 = argc > 9 ? atol(argv[9]) : M;

  /* vb on cell j is A_j cos phi0 + B_j sin phi0 + R_j;  (H^2/24) v'' correction, |R_j| <= (H^4/1920) max|v''''| */
  I *A = malloc(N * sizeof(I)), *B = malloc(N * sizeof(I)), *am = malloc(N * sizeof(I)), *ap = malloc(N * sizeof(I));
  double *Xp = malloc(N * sizeof(double)), *Xm = malloc(N * sizeof(double));
  for (j = 0; j < N; j++) {
    Q m = ((Q)(2 * j + 1)) * (Q)H / 2, t = (Q)(j + 1) * (Q)H, C, Sn; cossin(m * m, &C, &Sn);
    Q k1 = (Q)H2 * m * m / 6, k2 = (Q)H2 / 12;
    A[j] = encl(mu * ((1 - k1) * C - k2 * Sn)); B[j] = encl(-mu * ((1 - k1) * Sn + k2 * C));
    Q R = (Q)H2 * (Q)H2 / 1920 * mu * (16 * t * t * t * t + 48 * t * t + 12), w0 = mu * t * (Q)H2 / 4;
    Xp[j] = encl(R + mu * (Q)d + w0 / b).h; Xm[j] = encl(R + mu * (Q)d + w0 / b + w0 * w0).h;
    am[j] = encl(1 - b * w0); ap[j] = encl(1 + b * w0);
    if (!(b * w0 < 0.5Q)) { fprintf(stderr, "b w0 too large\n"); return 2; }
  }
  Q cbp, sbp, cbm, sbm; cossin((Q)(be + ga) / 1000000, &cbp, &sbp); cossin((Q)(be - ga) / 1000000, &cbm, &sbm);
  I cb[2] = { encl(cbp), encl(cbm) }, sb[2] = { encl(sbp), encl(sbm) };
  Q nu2 = mu * mu / 8 - 0.25Q; double nd = sqrt((double)nu2); I nu = mk(nd * (1 - 1e-14), nd * (1 + 1e-14));
  if (!((Q)(-nu.n) * (Q)(-nu.n) < nu2 && nu2 < (Q)nu.h * (Q)nu.h)) { fprintf(stderr, "nu\n"); return 2; }
  Q SS = S, c2 = 3 * mu / 4 + mu * mu / 64;
  I f1 = encl(mu / (2 * SS)), f2 = encl(-mu / (4 * SS * SS * SS)), f3 = encl(mu * mu / (32 * SS * SS * SS)), f4 = encl(-mu / (4 * SS * SS));
  double c2S = encl(c2 / (SS * SS * SS * SS)).h;

  fesetround(FE_UPWARD);
  { volatile double one = 1, three = 3; volatile double u = one / three; volatile double l = -((-one) / three);
    if (!(u > l)) { fprintf(stderr, "rounding mode\n"); return 2; } }
  { unsigned long r = 88172645463325252UL; int t; double a[4]; int kk;   /* self test of the interval operations */
    for (t = 0; t < 1000000; t++) {
      for (kk = 0; kk < 4; kk++) { r ^= r << 13; r ^= r >> 7; r ^= r << 17; a[kk] = ((double)(long)r) * 0x1p-62; }
      I x = mk(a[0] < a[1] ? a[0] : a[1], a[0] < a[1] ? a[1] : a[0]), y = mk(a[2] < a[3] ? a[2] : a[3], a[2] < a[3] ? a[3] : a[2]);
      I m = mul(x, y), w = add(x, y); int e, f;
      for (e = 0; e < 2; e++) for (f = 0; f < 2; f++) { Q pr = (Q)(e ? x.h : -x.n) * (Q)(f ? y.h : -y.n);
        if (!((Q)(-m.n) <= pr && pr <= (Q)m.h)) { fprintf(stderr, "interval mul\n"); return 2; } }
      if (!((Q)(-w.n) <= (Q)(-x.n) + (Q)(-y.n) && (Q)x.h + (Q)y.h <= (Q)w.h)) { fprintf(stderr, "interval add\n"); return 2; }
    } }
  I c12 = mk(0.5, 0.5), c24 = encl(1 / (Q)24), c720 = encl(1 / (Q)720), s6 = encl(1 / (Q)6), s120 = encl(1 / (Q)120), s5040 = encl(1 / (Q)5040);
  c720 = wide(c720, 1e-7); s5040 = wide(s5040, 1e-8);   /* tails of cosh sqrt z and sinh sqrt z/sqrt z for |z| <= 3e-3: 1.01|z|/8! < 1e-7, 1.01|z|/9! < 1e-8 */
  long bad = 0; double tstart = (double)clock() / CLOCKS_PER_SEC, spread = 0, zmax = 0, mindist = 9; int side, k, e;
  for (i = i0; i < i1; i++) {
    Q ph = (Q)(2 * i + 1) * (Q)d, cq, sq; cossin(ph, &cq, &sq); I c = encl(cq), s = encl(sq);
    double u[2][2] = { { 1, 0 }, { 1, 0 } }, p[2][2] = { { 0, 1 }, { 0, 1 } }; long nz[2][2] = { { 0, 0 }, { 0, 0 } };
    for (side = 0; side < 2; side++)                 /* side 0: lower bound of tau, side 1: upper bound */
      for (j = 0; j < N; j++) {
        I vb = add(mul(A[j], c), mul(B[j], s)); double q, a;
        if (side == 0) { q = vb.h + Xp[j]; a = -am[j].n; }          /* q rounded up, a rounded down */
        else { q = -(vb.n + Xm[j]); a = ap[j].h; }                   /* q rounded down, a rounded up */
        I zi = mul(mul(pt(a), pt(q)), pt(H2)); double za = mx(zi.n, zi.h); if (za > zmax) zmax = za;
        if (!(za <= 3e-3)) { fprintf(stderr, "z\n"); return 2; }
        I Ch = add(pt(1), mul(zi, add(c12, mul(zi, add(c24, mul(zi, c720))))));
        I Sh = add(pt(1), mul(zi, add(s6, mul(zi, add(s120, mul(zi, s5040))))));
        I hS = mul(pt(H), Sh), aS = mul(pt(a), hS), qS = mul(pt(q), hS);
        for (k = 0; k < 2; k++) {
          double *uu = &u[side][k], *pp = &p[side][k];
          I un = add(mul(Ch, pt(*uu)), mul(aS, pt(*pp))), pn = add(mul(qS, pt(*uu)), mul(Ch, pt(*pp)));
          int old = *uu < 0 || (*uu == 0 && *pp < 0), now;
          if (corner(side, un, pn, uu, pp)) { fprintf(stderr, "box contains 0\n"); return 2; }
          now = *uu < 0 || (*uu == 0 && *pp < 0);
          if (now != old) nz[side][k] += ((*pp > 0) == (now == 0)) ? 1 : -1;
        }
      }
    /* data at s = S for all phases of the interval */
    Q C, Sn, C2, S2; Q x = SS * SS + ph; 
    fesetround(FE_TONEAREST); cossin(x, &C, &Sn); cossin(2 * x, &C2, &S2); fesetround(FE_UPWARD);
    I ct = wide(encl(C), d), st = wide(encl(Sn), d), s2t = wide(encl(S2), 2 * d);
    I w = add(add(mul(f1, st), mul(f2, ct)), mul(f3, s2t));
    I F2 = mul(pt(2), wide(mul(f4, ct), c2S));                      /* 2 Phi */
    double fa = mx(F2.n, F2.h); if (!(fa < 0.1)) { fprintf(stderr, "Phi\n"); return 2; }
    I ex = add(pt(1), mul(F2, add(pt(1), mul(F2, add(c12, mul(F2, s6)))))); ex = wide(ex, fa * fa * fa * fa / 20);  /* |rest| <= x^4 e^|x|/24 */
    I Se = mul(pt((double)S), ex);
    for (k = 0; k < 2; k++) {
      int ok = 1, sg[4], cnt = 0;
      if (nz[1][k] < nz[0][k] || nz[1][k] > nz[0][k] + 1) ok = 0;
      if (nz[1][k] == nz[0][k] + 1) { I cr = add(mul(pt(u[1][k]), pt(p[0][k])), neg(mul(pt(p[1][k]), pt(u[0][k])))); if (sgn(cr) != 1) ok = 0; }
      double ang[2];
      for (side = 0; side < 2; side++) {
        I Y = pt(u[side][k]), Yp = pt(p[side][k]);
        I X1 = mul(nu, Y), X2 = add(mul(Se, add(Yp, neg(mul(w, Y)))), mul(mk(-0.5, -0.5), Y));
        for (e = 0; e < 2; e++) sg[cnt++] = sgn(add(mul(X1, cb[e]), neg(mul(X2, sb[e]))));
        double psi = atan2(0.5 * (X1.h - X1.n), 0.5 * (X2.h - X2.n)), y = (psi - be * 1e-6) / M_PI; y -= rint(y); ang[side] = y * M_PI;   /* only for the report */
        if (fabs(ang[side]) < mindist) mindist = fabs(ang[side]);
      }
      if (fabs(ang[1] - ang[0]) < 1.5 && fabs(ang[1] - ang[0]) > spread) spread = fabs(ang[1] - ang[0]);
      if (!(sg[0] != 0 && sg[0] == sg[1] && sg[0] == sg[2] && sg[0] == sg[3])) ok = 0;
      if (!ok) { bad++; if (bad <= 5) printf("  NOT certified: phi=%.6f %s  angles minus beta: %.5f %.5f\n", (double)ph, k ? "odd" : "even", ang[0], ang[1]); }
    }
  }
  fesetround(FE_TONEAREST);
  printf("mu=%ld/2 S=%d beta=%ld gamma=%ld (1e-6)  H=2^-%d b=2^%d d=2^-%d: phases i=%ld..%ld of %ld, cover [0,%.9f], 2pi=6.283185307\n",
         mu2, S, be, ga, LH, LB, LD, i0, i1 - 1, M, 2 * M * d);
  printf("  not certified: %ld;  largest tau_up-tau_low seen in psi: %.5f;  smallest distance of a bound to beta: %.5f;  max|z|=%.2e;  %.0f s\n",
         bad, spread, mindist, zmax, (double)clock() / CLOCKS_PER_SEC - tstart);
  if (!bad && i0 == 0 && i1 == M) printf("CERTIFIED for every real phi and both solutions: dist(psi(S)-beta, pi Z) > gamma\n");
  return bad ? 1 : 0;
}
