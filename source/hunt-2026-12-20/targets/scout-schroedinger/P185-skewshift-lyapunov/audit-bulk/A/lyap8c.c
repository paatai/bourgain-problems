/* Auditor A. As lyap8.c, complex phase: V = lam (cos t cosh tau - i sin t sinh tau). */
#include <math.h>
#include <stdint.h>
#define W 16
#define TW 5.4210108624275221700e-20
void lyap8c(uint64_t a, const uint64_t *th0, const uint64_t *d0, long n, double E, double lam, double tau, int nb, double *blocks) {
    uint64_t th[W], d[W]; double ur[W], ui[W], vr[W], vi[W], l[W], ch = cosh(tau), sh = sinh(tau); long per = (n / nb) & ~31L;
    for (int w = 0; w < W; w++) { th[w] = th0[w]; d[w] = d0[w]; ur[w] = 1; ui[w] = 0.2; vr[w] = 0.3; vi[w] = -0.4; }
    for (int b = 0; b < nb; b++) {
        for (int w = 0; w < W; w++) l[w] = 0;
        for (long i = 0; i < per; i += 32) {
            for (int k = 0; k < 32; k++) {
                double c[W], s[W], t[W];
                #pragma omp simd
                for (int w = 0; w < W; w++) t[w] = 6.283185307179586477 * ((double)(int64_t)th[w] * TW);
                #pragma omp simd
                for (int w = 0; w < W; w++) c[w] = cos(t[w]);
                #pragma omp simd
                for (int w = 0; w < W; w++) s[w] = sin(t[w]);
                #pragma omp simd
                for (int w = 0; w < W; w++) {
                    double zr = E - lam * c[w] * ch, zi = lam * s[w] * sh, xr = zr * ur[w] - zi * ui[w] - vr[w], xi = zr * ui[w] + zi * ur[w] - vi[w];
                    vr[w] = ur[w]; vi[w] = ui[w]; ur[w] = xr; ui[w] = xi; th[w] += d[w]; d[w] += a;
                }
            }
            #pragma omp simd
            for (int w = 0; w < W; w++) { double r2 = ur[w]*ur[w]+ui[w]*ui[w]+vr[w]*vr[w]+vi[w]*vi[w], r = 1 / sqrt(r2); ur[w] *= r; ui[w] *= r; vr[w] *= r; vi[w] *= r; l[w] += 0.5 * log(r2); }
        }
        for (int w = 0; w < W; w++) blocks[b * W + w] = l[w] / per;
    }
}
