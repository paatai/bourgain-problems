/* Audit 2: direct integration of  i u_t + u_xx = s |u|^4 u  on the circle (split step, one core).
 * No resonant system, no normal form is used here.
 *
 * usage: ./pde_split N dt order s rho tau_end nout nmodes  n_1 re_1 im_1 ... n_k re_k im_k
 *   u(0) = rho * sum_k (re_k + i im_k) exp(i n_k x);  integration up to t = tau_end / rho^4 (after rescaling mu=s).
 *   order 2 (Strang) or 4 (Yoshida composition).
 * output lines:  tau  |u_{n_1}|^2/rho^2 ... |u_{n_k}|^2/rho^2  outside/rho^2  mass_err  energy_err
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef double fftw_complex[2];
typedef struct fftw_plan_s *fftw_plan;
extern fftw_plan fftw_plan_dft_1d(int, fftw_complex *, fftw_complex *, int, unsigned);
extern void fftw_execute(const fftw_plan);
extern void *fftw_malloc(size_t);

static int N; static fftw_complex *u, *v; static fftw_plan fw, bw; static double *lr[3], *li[3];
static double s;

static void linear(int which) { double *a = lr[which], *b = li[which];
    for (int k = 0; k < N; k++) { double x = v[k][0], y = v[k][1]; v[k][0] = a[k] * x - b[k] * y; v[k][1] = a[k] * y + b[k] * x; } }
static void nonlinear(double dt) { /* v (Fourier) -> u (physical, unnormalised sum) -> v */
    fftw_execute(bw); double in = 1.0 / N;
    for (int j = 0; j < N; j++) { double x = u[j][0], y = u[j][1], q = x * x + y * y, th = -s * dt * q * q, t2 = th * th;
        double c = 1 - t2 * (0.5 - t2 * (1.0 / 24 - t2 / 720)), d = th * (1 - t2 * (1.0 / 6 - t2 * (1.0 / 120 - t2 / 5040)));
        u[j][0] = (c * x - d * y) * in; u[j][1] = (c * y + d * x) * in; }
    fftw_execute(fw); }
static double mass(void) { double m = 0; for (int k = 0; k < N; k++) m += v[k][0] * v[k][0] + v[k][1] * v[k][1]; return m; }
static int freq(int k) { return k <= N / 2 ? k : k - N; }
static double energy(void) { double e = 0; for (int k = 0; k < N; k++) { double n = freq(k); e += n * n * (v[k][0] * v[k][0] + v[k][1] * v[k][1]); }
    fftw_execute(bw); double p = 0; for (int j = 0; j < N; j++) { double q = u[j][0] * u[j][0] + u[j][1] * u[j][1]; p += q * q * q; } return e + s * p / (3.0 * N); }

int main(int argc, char **argv) {
    N = atoi(argv[1]); double dt = atof(argv[2]); int order = atoi(argv[3]); s = atof(argv[4]); double rho = atof(argv[5]), tend = atof(argv[6]) / pow(rho, 4);
    int nout = atoi(argv[7]), nm = atoi(argv[8]); int *md = malloc(nm * sizeof(int));
    u = fftw_malloc(sizeof(fftw_complex) * N); v = fftw_malloc(sizeof(fftw_complex) * N);
    fw = fftw_plan_dft_1d(N, u, v, -1, 0); bw = fftw_plan_dft_1d(N, v, u, 1, 0);
    memset(v, 0, sizeof(fftw_complex) * N);
    for (int i = 0; i < nm; i++) { md[i] = atoi(argv[9 + 3 * i]); int k = ((md[i] % N) + N) % N; v[k][0] = rho * atof(argv[10 + 3 * i]); v[k][1] = rho * atof(argv[11 + 3 * i]); }
    long nst = (long)ceil(tend / dt / nout); dt = tend / ((double)nst * nout);
    double w1 = 1.0 / (2.0 - cbrt(2.0)), w0 = 1.0 - 2.0 * w1;
    double steps[3]; if (order == 2) { steps[0] = dt / 2; steps[1] = dt; steps[2] = 0; } else { steps[0] = w1 * dt / 2; steps[1] = (w0 + w1) * dt / 2; steps[2] = w1 * dt; }
    for (int i = 0; i < 3; i++) { lr[i] = malloc(N * sizeof(double)); li[i] = malloc(N * sizeof(double)); for (int k = 0; k < N; k++) { long double ph = -(long double)freq(k) * freq(k) * steps[i]; lr[i][k] = cosl(ph); li[i][k] = sinl(ph); } }
    double m0 = mass(), e0 = energy();
    fprintf(stderr, "N=%d dt=%.3e order=%d steps=%ld kmax^2*dt=%.2f T=%.1f\n", N, dt, order, nst * nout, 0.25 * N * N * dt, tend);
    for (int o = 0; o <= nout; o++) {
        if (o) { if (order == 2) { linear(0); for (long i = 0; i < nst; i++) { nonlinear(dt); if (i < nst - 1) linear(1); } linear(0); }
            else { linear(0); for (long i = 0; i < nst; i++) { nonlinear(w1 * dt); linear(1); nonlinear(w0 * dt); linear(1); nonlinear(w1 * dt); if (i < nst - 1) linear(2); } linear(0); } }
        double in = 0; printf("%.6f", o * tend / nout * pow(rho, 4));
        for (int i = 0; i < nm; i++) { int k = ((md[i] % N) + N) % N; double a = v[k][0] * v[k][0] + v[k][1] * v[k][1]; in += a; printf(" %.8f", a / rho / rho); }
        double m = mass(); printf(" %.3e %.1e %.1e\n", (m - in) / rho / rho, m / m0 - 1, energy() / e0 - 1); fflush(stdout); }
    return 0; }
