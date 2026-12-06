/* NUMERICAL sanity checks for CONSTRUCTOR.md, Lemmas F1/F2 (exact integer arithmetic).
 *
 * S_N = {A in SL_2(Z): a^2+b^2+c^2+d^2 < N^2}, L = N^{1-kappa}.
 * BK set (6.22):  A in X(kappa)  iff  exists k in Z^2, 0<|k|<L, |k|*|k.(a,b)| <= L  or  |k|*|k.(a,c)| <= L.
 * Intrinsic set:  A in X2(kappa) iff  exists primitive u with |u|*|A u| < L  (sigma(A) < L).
 * Checks: (i) #X, #X2 versus N^{2-kappa} log^2 N; (ii) X2 subset of X (this is exactly the spacing
 * claim F2: A notin X => every B != A in SL_2(Z) with det(B-A)=0 has |B-A| >= L).
 *
 * Usage: ./xcount N kappa
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static long gcdl(long x, long y){ if(x<0)x=-x; if(y<0)y=-y; while(y){long t=x%y;x=y;y=t;} return x; }

/* extended gcd: returns g, sets x,y with a x + b y = g */
static long egcd(long a, long b, long *x, long *y){
  if(b==0){ *x=(a>=0)?1:-1; *y=0; return a>=0?a:-a; }
  long x1,y1; long g=egcd(b, a%b, &x1, &y1); *x=y1; *y=x1-(a/b)*y1; return g;
}

int main(int argc, char **argv){
  if(argc<3){ fprintf(stderr,"usage: %s N kappa\n",argv[0]); return 1; }
  long N=atol(argv[1]); double kap=atof(argv[2]);
  double L=pow((double)N,1.0-kap);
  long R=N; /* rows/cols have |.|<N, entries in (-N,N) */
  long W=2*R+1;
  /* bad[(x+R)*W+(y+R)] = 1 if vector (x,y) satisfies the BK condition */
  unsigned char *bad=calloc((size_t)W*W,1);
  long Lk=(long)ceil(L);
  for(long k1=-Lk;k1<=Lk;k1++) for(long k2=-Lk;k2<=Lk;k2++){
    if(k1==0&&k2==0) continue;
    double nk=sqrt((double)(k1*k1+k2*k2));
    if(!(nk<L)) continue;
    /* all (x,y), |x|,|y|<N with |k1 x + k2 y| <= L/nk  (k not nec. primitive: harmless) */
    for(long x=-R+1;x<=R-1;x++){
      /* solve for y range: |k1 x + k2 y| <= L/nk */
      if(k2==0){ if(fabs((double)(k1*x))<=L/nk+1e-12) for(long y=-R+1;y<=R-1;y++) bad[(x+R)*W+(y+R)]=1; continue; }
      double lo=(-L/nk - k1*x)/(double)k2, hi=( L/nk - k1*x)/(double)k2;
      if(lo>hi){double t=lo;lo=hi;hi=t;}
      long ylo=(long)ceil(lo-1e-12), yhi=(long)floor(hi+1e-12);
      if(ylo< -R+1) ylo=-R+1; if(yhi>R-1) yhi=R-1;
      for(long y=ylo;y<=yhi;y++){
        double val=fabs((double)(k1*x+k2*y))*nk; if(val<=L+1e-9) bad[(x+R)*W+(y+R)]=1; }
    }
  }
  long nS=0,nX=0,nX2=0,viol=0; double N2=(double)N*N;
  /* enumerate S_N: primitive first row (a,b), |(a,b)|<N; second row (c,d)=(c0,d0)+t(a,b) */
  for(long a=-R+1;a<=R-1;a++) for(long b=-R+1;b<=R-1;b++){
    if(a*a+b*b>=N*N) continue; if(gcdl(a,b)!=1) continue;
    long x,y; egcd(a,b,&x,&y); /* a x + b y = 1 -> d=x, c=-y gives ad-bc=1 */
    long d0=x, c0=-y;
    /* minimise |(c0,d0)+t(a,b)|: t* = -(c0 a + d0 b)/(a^2+b^2) */
    double n2=(double)(a*a+b*b); double ts=-(c0*(double)a+d0*(double)b)/n2;
    long t0=(long)floor(ts);
    for(int dir=0;dir<2;dir++){
      for(long tt=(dir==0?t0:t0+1);;tt+=(dir==0?-1:1)){
        long c=c0+tt*a, d=d0+tt*b;
        if((double)(a*a+b*b+c*c+d*d)>=N2) break;
        nS++;
        int inX = bad[(a+R)*W+(b+R)] || bad[(a+R)*W+(c+R)];
        /* sigma(A) < L ?  search primitive u with |u| < sqrt(L*N)+1 and |u||Au|<L */
        int inX2=0; long U=(long)ceil(sqrt(L*(double)N))+1;
        for(long u1=-U;u1<=U && !inX2;u1++) for(long u2=0;u2<=U && !inX2;u2++){
          if(u2==0 && u1<=0) continue;
          if(gcdl(u1,u2)!=1) continue;
          double nu=sqrt((double)(u1*u1+u2*u2)); if(nu>=L) continue;
          long w1=a*u1+b*u2, w2=c*u1+d*u2;
          if(nu*sqrt((double)(w1*w1+w2*w2))<L) inX2=1;
        }
        nX+=inX; nX2+=inX2; if(inX2 && !inX) viol++;
      }
    }
  }
  double lg=log((double)N);
  printf("N=%ld kappa=%.4f L=%.3f #S=%ld #X=%ld #X2=%ld  #X/(N^{2-k}) = %.4f  #X/(N^{2-k}log^2N)=%.4f  #X2/(N^{2-k}logN)=%.4f  X2-not-in-X=%ld\n",
    N,kap,L,nS,nX,nX2,nX/pow(N,2-kap),nX/(pow(N,2-kap)*lg*lg),nX2/(pow(N,2-kap)*lg),viol);
  free(bad); return 0;
}
