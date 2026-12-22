/* Audit P192: test of cossin() of lemma1_bracket.c against libquadmath sinq/cosq (independent library) in all rounding modes used. */
#define main main_unused
#include "lemma1_bracket.c"
#undef main
#include <quadmath.h>
int main(void) {
  int r; Q worst = 0; long n = 0;
  for (r = 0; r < 2; r++) { fesetround(FE_TONEAREST);
    long j; for (j = 0; j < 400000; j++) { Q x = (Q)(2 * j + 1) * (Q)(2 * j + 1) / 1048576.0Q; if (x > 700) x = (Q)j / 65536; Q c, s;
      Q c0 = cosq(x), s0 = sinq(x); if (r) fesetround(FE_UPWARD); cossin(x, &c, &s); fesetround(FE_TONEAREST);
      Q e = fabsq(c - c0) + fabsq(s - s0); if (e > worst) worst = e; n++; } }
  printf("cossin versus libquadmath: %ld arguments in [0,700], two rounding modes, largest |error| = %.3e (1e-20 is added in the proof program)\n", n, (double)worst); return 0; }
