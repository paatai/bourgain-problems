// KILLER item (e): exact count of the Bourgain-Demeter cap-tuple quantity
//   N_n(lam) = #{(x^1..x^{n-1}) in (Z^n)^{n-1}: |x^i|^2 = lam, |x^i-x^j| < lam^{1/(2(n-1))}}
// for n = 4 and n = 5, plus breakdown (n=5): rank-4 tuples, tuples with a coincidence,
// rank-3 distinct, rank<=2 distinct; triples T_3 and pairs P_2 (n=5 sphere, same threshold);
// r_n(lam); max cap occupancy.
// Method: sum over orbit representatives x (0<=x_1<=...<=x_n) of |orbit| * f(x), where
// f(x) = #{(y_2..y_{n-1}) in Nb(x)^{n-2} pairwise close}, Nb(x) = {y on sphere: |y-x|^2 < thr}
// (includes x).  Threshold: s=|x-y|^2 integer, s < lam^{1/(n-1)}  <=>  s^(n-1) < lam.
// Build: gcc -O3 -march=native -fopenmp ncount.c -o ncount -lm
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

typedef long long ll;
typedef __int128 i128;
static int N;           // dimension n (4 or 5)
static ll LAM;
static int SMAX;        // max allowed |v|^2 (s^(n-1) < lam)
static int nshort;      // short vectors v with |v|^2 <= SMAX, |v|^2 even, v != 0
static int *SV;         // nshort * N
static int *SVn;        // norms
// two-square table: for M <= lam, list of (a,b) with a<=b, a^2+b^2=M
static int *off2, *pa, *pb;

static ll ipow(ll b, int e){ ll r=1; while(e--) r*=b; return r; }

static void build_two_squares(ll lam){
    off2 = calloc(lam+2, sizeof(int));
    ll cnt=0;
    for(ll a=0; 2*a*a<=lam; a++) for(ll b=a; a*a+b*b<=lam; b++){ off2[a*a+b*b+1]++; cnt++; }
    for(ll M=1; M<=lam+1; M++) off2[M]+=off2[M-1];
    pa = malloc(cnt*sizeof(int)); pb = malloc(cnt*sizeof(int));
    int *fill = calloc(lam+1, sizeof(int));
    for(ll a=0; 2*a*a<=lam; a++) for(ll b=a; a*a+b*b<=lam; b++){ ll M=a*a+b*b; int k=off2[M]+fill[M]++; pa[k]=a; pb[k]=b; }
    free(fill);
}

static void build_short(void){
    int R = (int)floor(sqrt((double)SMAX))+1;
    int cap = 1; for(int i=0;i<N;i++) cap *= (2*R+1);
    SV = malloc((size_t)cap*N*sizeof(int)); SVn = malloc((size_t)cap*sizeof(int));
    nshort=0;
    int v[8];
    for(int i=0;i<N;i++) v[i]=-R;
    while(1){
        int s=0; for(int i=0;i<N;i++) s+=v[i]*v[i];
        if(s>0 && s<=SMAX && (s%2==0)){ memcpy(SV+(size_t)nshort*N, v, N*sizeof(int)); SVn[nshort]=s; nshort++; }
        int i=0; while(i<N && v[i]==R){ v[i]=-R; i++; } if(i==N) break; v[i]++;
    }
}

static ll orbit_size(const int *x){
    // x sorted nondecreasing, nonneg
    static const ll fact[9]={1,1,2,6,24,120,720,5040,40320};
    ll o=fact[N]; int i=0;
    while(i<N){ int j=i; while(j<N && x[j]==x[i]) j++; o/=fact[j-i]; i=j; }
    for(i=0;i<N;i++) if(x[i]) o*=2;
    return o;
}

static inline int d2(const int *a, const int *b){ int s=0; for(int i=0;i<N;i++){ int t=a[i]-b[i]; s+=t*t; } return s; }
static inline int close_(int s){ return s<=SMAX; }   // SMAX already encodes s^(n-1) < lam

static i128 det4(i128 m[4][4]){
    i128 d=0;
    for(int c=0;c<4;c++){
        i128 sub[3][3]; for(int r=1;r<4;r++){ int cc=0; for(int k=0;k<4;k++) if(k!=c) sub[r-1][cc++]=m[r][k]; }
        i128 s3 = sub[0][0]*(sub[1][1]*sub[2][2]-sub[1][2]*sub[2][1]) - sub[0][1]*(sub[1][0]*sub[2][2]-sub[1][2]*sub[2][0]) + sub[0][2]*(sub[1][0]*sub[2][1]-sub[1][1]*sub[2][0]);
        d += ((c%2)?-1:1)*m[0][c]*s3;
    }
    return d;
}
static i128 det3(i128 a[3][3]){
    return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
}
static ll dotv(const int *a,const int *b){ ll s=0; for(int i=0;i<N;i++) s+=(ll)a[i]*b[i]; return s; }

// rank of vectors (n=5 case) via Gram of differences: returns rank (1..4)
static int rank_tuple(const int *p[4]){
    i128 G[4][4];
    for(int i=0;i<4;i++) for(int j=0;j<4;j++) G[i][j]=dotv(p[i],p[j]);
    if(det4(G)!=0) return 4;
    // any 3x3 principal minor nonzero -> rank 3 (Gram matrix is PSD: rank = max size of nonzero principal minor)
    for(int s=0;s<4;s++){ i128 a[3][3]; int ii=0; for(int i=0;i<4;i++){ if(i==s) continue; int jj=0; for(int j=0;j<4;j++){ if(j==s) continue; a[ii][jj++]=G[i][j]; } ii++; } if(det3(a)!=0) return 3; }
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++){ if(G[i][i]*G[j][j]-G[i][j]*G[j][i]!=0) return 2; }
    return 1;
}

typedef struct { double Nn, r, T3, P2, R4, Cc, R3d, R2d; ll maxocc; ll maxf; } acc_t;

int main(int argc, char **argv){
    if(argc<3){ fprintf(stderr,"usage: %s n lam [lam...]\n", argv[0]); return 1; }
    N = atoi(argv[1]);
    for(int ai=2; ai<argc; ai++){
        LAM = atoll(argv[ai]);
        // SMAX = max s with s^(N-1) < LAM
        SMAX=0; while(ipow(SMAX+1, N-1) < LAM) SMAX++; if(getenv("SMAX")) SMAX=atoi(getenv("SMAX"));
        double t0=omp_get_wtime();
        build_two_squares(LAM);
        build_short();
        int nthr = omp_get_max_threads();
        acc_t *acc = calloc(nthr, sizeof(acc_t));
        ll x1max = (ll)floor(sqrt((double)LAM/N));
        #pragma omp parallel for schedule(dynamic,1)
        for(ll x1=0; x1<=x1max; x1++){
            int tid=omp_get_thread_num(); acc_t *A=&acc[tid];
            int x[8]; int nb[4096*8]; int nnb;
            // enumerate sorted reps with this x1
            // N=5: x1<=x2<=x3, then (x4,x5) from table with x4>=x3 ; N=4: x1<=x2, then (x3,x4) with x3>=x2
            ll x2lo=x1;
            for(ll x2=x2lo; (N==5? 4*x2*x2 : 3*x2*x2) + x1*x1 <= LAM; x2++){
                ll x3lo = (N==5)? x2 : -1;
                ll x3hi = (N==5)? (ll)1e18 : -1;
                for(ll x3=(N==5? x3lo : 0); (N==5)? (x1*x1+x2*x2+3*x3*x3<=LAM) : (x3==0); x3++){
                    ll rem = (N==5)? LAM - x1*x1 - x2*x2 - x3*x3 : LAM - x1*x1 - x2*x2;
                    ll lo = (N==5)? x3 : x2;
                    if(rem<0) break;
                    for(int k=off2[rem]; k<off2[rem+1]; k++){
                        if(pa[k] < lo) continue;
                        if(N==5){ x[0]=x1;x[1]=x2;x[2]=x3;x[3]=pa[k];x[4]=pb[k]; }
                        else { x[0]=x1;x[1]=x2;x[2]=pa[k];x[3]=pb[k]; }
                        ll orb = orbit_size(x);
                        // neighbours
                        nnb=0; memcpy(nb, x, N*sizeof(int)); nnb=1;
                        for(int t=0;t<nshort;t++){
                            const int *v=SV+(size_t)t*N; ll dp=0; for(int i=0;i<N;i++) dp+=(ll)x[i]*v[i];
                            if(2*dp == -SVn[t]){ for(int i=0;i<N;i++) nb[nnb*N+i]=x[i]+v[i]; nnb++; if(nnb>=4096){fprintf(stderr,"overflow nb\n"); exit(2);} }
                        }
                        A->r += orb;
                        if(nnb > A->maxocc) A->maxocc=nnb;
                        if(N==4){
                            ll f=0;
                            for(int a=0;a<nnb;a++) for(int b=0;b<nnb;b++) if(close_(d2(nb+a*N,nb+b*N))) f++;
                            A->Nn += (double)orb*f; if(f>A->maxf) A->maxf=f;
                        } else {
                            ll f=0, t3=0;
                            #define CL(a,b) close_(d2(nb+(a)*N, nb+(b)*N))
                            A->P2 += (double)orb*nnb;
                            for(int a=0;a<nnb;a++) for(int b=0;b<nnb;b++){
                                if(!CL(a,b)) continue;
                                t3++;
                                for(int c=0;c<nnb;c++){
                                    if(!CL(a,c) || !CL(b,c)) continue;
                                    f++;
                                    const int *p[4]={x, nb+a*N, nb+b*N, nb+c*N};
                                    int coinc = (a==0||b==0||c==0||a==b||a==c||b==c);
                                    if(coinc){ A->Cc += orb; }
                                    else { int rk=rank_tuple(p); if(rk==4){ A->R4+=orb; if(getenv("DUMP")){ const int *q[4]={x,nb+a*N,nb+b*N,nb+c*N}; int y[3][8]; for(int r=1;r<4;r++) for(int i=0;i<N;i++) y[r-1][i]=q[r][i]-x[i]; _Pragma("omp critical") { printf("T %d %d %d %lld %lld %lld %lld\n", (int)(dotv(y[0],y[0])/2),(int)(dotv(y[1],y[1])/2),(int)(dotv(y[2],y[2])/2), dotv(y[0],y[1]),dotv(y[0],y[2]),dotv(y[1],y[2]), orb); } } } else if(rk==3) A->R3d+=orb; else A->R2d+=orb; }
                                }
                            }
                            A->Nn += (double)orb*f; A->T3 += (double)orb*t3; if(f>A->maxf) A->maxf=f;
                        }
                    }
                    if(N==4) break;
                }
            }
        }
        acc_t T={0};
        for(int i=0;i<nthr;i++){ T.Nn+=acc[i].Nn; T.r+=acc[i].r; T.T3+=acc[i].T3; T.P2+=acc[i].P2; T.R4+=acc[i].R4; T.Cc+=acc[i].Cc; T.R3d+=acc[i].R3d; T.R2d+=acc[i].R2d; if(acc[i].maxocc>T.maxocc)T.maxocc=acc[i].maxocc; if(acc[i].maxf>T.maxf)T.maxf=acc[i].maxf; }
        double ex = (N-2)/2.0;
        if(N==5)
          printf("n=5 lam=%lld smax=%d r5=%.0f N5=%.0f N5/lam^1.5=%.4f N5/r5=%.4f T3/r5=%.4f P2/r5=%.4f rank4=%.0f coinc=%.0f rank3dist=%.0f rank<=2dist=%.0f rank4/lam^1.5=%.5f maxocc=%lld maxf=%lld nshort=%d time=%.1fs\n",
               LAM, SMAX, T.r, T.Nn, T.Nn/pow((double)LAM,ex), T.Nn/T.r, T.T3/T.r, T.P2/T.r, T.R4, T.Cc, T.R3d, T.R2d, T.R4/pow((double)LAM,ex), T.maxocc, T.maxf, nshort, omp_get_wtime()-t0);
        else
          printf("n=4 lam=%lld smax=%d r4=%.0f N4=%.0f N4/lam=%.4f N4/r4=%.4f maxocc=%lld maxf=%lld nshort=%d time=%.1fs\n",
               LAM, SMAX, T.r, T.Nn, T.Nn/pow((double)LAM,ex), T.Nn/T.r, T.maxocc, T.maxf, nshort, omp_get_wtime()-t0);
        fflush(stdout);
        free(off2); free(pa); free(pb); free(SV); free(SVn); free(acc);
    }
    return 0;
}
