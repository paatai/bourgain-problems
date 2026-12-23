/* Auditor A. Lyapunov exponent at real phase, W orbits at once (vectorised), exact phases mod 1 in uint64. */
#include <math.h>
#include <stdint.h>
#define W 16
#define TW 5.4210108624275221700e-20
/* n sites per orbit, nb blocks; blocks[b*W+w] = mean log growth per site of block b of orbit w */
void lyap8(uint64_t a, const uint64_t *th0, const uint64_t *d0, long n, double E, double lam, int nb, double *blocks) {
    uint64_t th[W], d[W]; double u[W], v[W], l[W]; long per = (n / nb) & ~63L;
    for (int w = 0; w < W; w++) { th[w] = th0[w]; d[w] = d0[w]; u[w] = 1; v[w] = 0.3; }
    for (int b = 0; b < nb; b++) {
        for (int w = 0; w < W; w++) l[w] = 0;
        for (long i = 0; i < per; i += 64) {
            for (int k = 0; k < 64; k++)
                #pragma omp simd
                for (int w = 0; w < W; w++) {
                    double t = 6.283185307179586477 * ((double)(int64_t)th[w] * TW), c = cos(t), x = (E - lam * c) * u[w] - v[w];
                    v[w] = u[w]; u[w] = x; th[w] += d[w]; d[w] += a;
                }
            #pragma omp simd
            for (int w = 0; w < W; w++) { double r2 = u[w] * u[w] + v[w] * v[w], r = 1 / sqrt(r2); u[w] *= r; v[w] *= r; l[w] += 0.5 * log(r2); }
        }
        for (int w = 0; w < W; w++) blocks[b * W + w] = l[w] / per;
    }
}
