/* Auditor A: number of sign changes of the solution psi over n sites, 16 orbits, exact phases (multiples of 2^-64) */
#include <math.h>
#include <stdint.h>
#define W 16
#define TW 5.4210108624275221700e-20
void rot(uint64_t a, const uint64_t *th0, const uint64_t *d0, long n, double E, double lam, double *out) {
    uint64_t th[W], d[W]; double u[W], v[W], c[W];
    for (int w = 0; w < W; w++) { th[w] = th0[w]; d[w] = d0[w]; u[w] = 1; v[w] = 0; c[w] = 0; }
    for (long i = 0; i < n; i += 64) {
        for (int k = 0; k < 64; k++)
            #pragma omp simd
            for (int w = 0; w < W; w++) {
                double t = 6.283185307179586477 * ((double)(int64_t)th[w] * TW), x = (E - lam * cos(t)) * u[w] - v[w];
                c[w] += (x * u[w] < 0) ? 1.0 : 0.0; v[w] = u[w]; u[w] = x; th[w] += d[w]; d[w] += a;
            }
        #pragma omp simd
        for (int w = 0; w < W; w++) { double r = 1 / sqrt(u[w] * u[w] + v[w] * v[w]); u[w] *= r; v[w] *= r; }
    }
    for (int w = 0; w < W; w++) out[w] = c[w];
}
