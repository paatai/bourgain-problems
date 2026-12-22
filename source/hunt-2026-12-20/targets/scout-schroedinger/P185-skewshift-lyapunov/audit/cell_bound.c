/* AI-generated (Cursor agent, audit of P185).  Deterministic upper bound for the zero-energy Lyapunov exponent of the model of
   arXiv:1206.1362 with r = 2,   V_j = g (cos 2 pi x_j - cos 2 pi x_{j+1}) = 2 g sin(pi y_j) sin(pi s_j),
        y_j = y + j w,   s_j = x_j + x_{j+1} = 2x + (2j+1) y + j^2 w,
   valid for ALL w with |w - w0| <= delta, w0 = (sqrt5-1)/2 (or another w0 given on the command line).  No random numbers.

   L_w(g) <= (1/n) int int log||M_n|| dx dy  for every n (subadditivity), M_n = A_{n-1}...A_0, A_j = [[-V_j,-1],[1,0]].
   The integrand has period 1/2 in x (symmetry (2) of the claim).  [0,1/2) x [0,1) is cut into NX x NY cells with half widths a, b.
   In a cell (and for |w-w0|<=delta) |s_j - s_j^c| <= S_j = 2a+(2j+1)b+j^2 delta and |y_j - y_j^c| <= H_j = b+j delta, hence
        |V_j - V_j^c| <= d_j = 2g [ |sin pi y_j^c| (pi S_j |cos pi s_j^c| + (pi S_j)^2/2) + pi H_j ].
   Let Q_{k,j} = A_{k-1}...A_j at the centre and P~_k the product at an arbitrary point of the cell.  Duhamel:
        P~_k = Q_{k,0} + sum_{j<k} Q_{k,j+1} D_j P~_j,   ||D_j|| <= d_j,
   so ||P~_k|| <= T_k with T_k = q_{k,0} + sum_{j<k} q_{k,j+1} d_j T_j,  q = operator norms.   sup over the cell of log||M_n|| <= log T_n.

   Rounding.  Computed products satisfy Q'_{k+1,j} = A_k Q'_{k,j} + R, ||R|| <= EPS ||Q'_{k,j}|| with EPS = 1e-14 (true value about 2e-15).
   With m = max of all computed norms and EPS n m <= 1/2, the exact norms are <= 2m and q_{k,j} <= q'_{k,j} + 2 EPS n m^2 =: q'_{k,j} + RHO.
   (If EPS n m > 1/2 the cell is treated with the trivial bound sum arcsinh((|V_j|+d_j)/2); such cells are counted.)
   1e-13 is added to every d_j for errors of the centre values, and the final T_n is multiplied by 1+1e-10.
   The result is a proof if the double precision arithmetic of the machine and sin, cos, log, asinh, sqrt are accurate to 1e-15 relative/absolute.

   usage: cell_bound g n NX NY delta w0 [stride [dump]]   (stride > 1: only every stride-th row, a preview, NOT a bound; "dump" prints the
   bound of every cell for the test in cell_bound_test.py)                                                                                    */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NM 160
static inline double opnorm(double a,double b,double c,double d){ double p=a+d,q=b-c,r=a-d,s=b+c; return 0.5*(sqrt(p*p+q*q)+sqrt(r*r+s*s))*(1+1e-14); }
int main(int ac,char**av){
  double g=atof(av[1]); int n=atoi(av[2]); long NX=atol(av[3]),NY=atol(av[4]); double delta=atof(av[5]);
  long double w0 = av[6][0]=='g' ? (sqrtl(5.0L)-1)/2 : strtold(av[6],0); long stride= ac>7?atol(av[7]):1; int dump=ac>8;
  if(n>=NM) return 1;
  const double pi=M_PI, EPS=1e-14; double a=0.25/NX, b=0.5/NY;          /* half widths: x-cell 1/(2NX) wide, y-cell 1/NY wide */
  static double sy[NM],S[NM],H[NM],s0[NM],c0[NM],V[NM],d[NM],q[NM+1][NM+1],T[NM+1];
  double *CI=malloc(NX*sizeof(double)),*SI=malloc(NX*sizeof(double));
  for(long i=0;i<NX;i++){ long double t=2*(i+0.5L)/(2.0L*NX); CI[i]=(double)cosl(M_PIl*t); SI[i]=(double)sinl(M_PIl*t); }   /* angle pi*2x, x=(i+1/2)/(2NX) */
  for(int j=0;j<n;j++){ S[j]=2*a+(2*j+1)*b+(double)j*j*delta; H[j]=b+j*delta; }
  double sum=0,sumc=0,mmax=0; long cells=0,triv=0; double err=0;
  for(long k=0;k<NY;k+=stride){
    long double y=(k+0.5L)/NY; double rowsum=0,rowc=0;
    for(int j=0;j<n;j++){ long double yj=y+j*w0; yj-=floorl(yj); sy[j]=(double)sinl(M_PIl*yj);
      long double t=(2*j+1)*y+(long double)j*j*w0; t-=2*floorl(t/2); s0[j]=(double)sinl(M_PIl*t); c0[j]=(double)cosl(M_PIl*t); 
      /* y_j is reduced mod 1: this may flip the sign of sin(pi y_j); compensate so that V_j is right */
      long double full=y+j*w0; if(((long)floorl(full))&1) sy[j]=-sy[j]; }
    for(long i=0;i<NX;i++){
      double m=1;
      for(int j=0;j<n;j++){ double sn=s0[j]*CI[i]+c0[j]*SI[i], cs=c0[j]*CI[i]-s0[j]*SI[i]; V[j]=2*g*sy[j]*sn;
        d[j]=2*g*(fabs(sy[j])*(pi*S[j]*fabs(cs)+0.5*pi*pi*S[j]*S[j])+pi*H[j])+1e-13; }
      for(int j=0;j<=n;j++){ double A=1,B=0,C=0,D=1; q[j][j]=1;
        for(int l=j;l<n;l++){ double A1=-V[l]*A-C,B1=-V[l]*B-D; C=A;D=B;A=A1;B=B1; double z=opnorm(A,B,C,D); q[l+1][j]=z; if(z>m) m=z; } }
      if(m>mmax) mmax=m;
      double lt;
      if(EPS*n*m>0.5){ lt=0; for(int j=0;j<n;j++) lt+=asinh(0.5*(fabs(V[j])+d[j])); triv++; }
      else { double rho=2*EPS*n*m*m; T[0]=1;
        for(int l=1;l<=n;l++){ double t=q[l][0]+rho; for(int j=0;j<l;j++) t+=(q[l][j+1]+rho)*d[j]*T[j]; T[l]=t; }
        lt=log(T[n]*(1+1e-10)); }
      if(dump) printf("cell %ld %ld %.17g %.17g\n",i,k,lt,log(q[n][0]));
      rowsum+=lt; rowc+=log(q[n][0]); cells++; }
    { double yk=rowsum-err, t=sum+yk; err=(t-sum)-yk; sum=t; } sumc+=rowc; }
  double q4=0.25*log1p(g*g);
  printf("g=%g n=%d NX=%ld NY=%ld delta=%g w0=%.12Lf stride=%ld cells=%ld | centre average %.6f | %s %.6f | 1/4 log(1+g^2)=%.6f, 1/2 log(1+g^2)=%.6f | max norm %.2e, trivial cells %ld\n",
    g,n,NX,NY,delta,w0,stride,cells,sumc/cells/n,stride==1?"UPPER BOUND for L:":"preview",sum/cells/n*(1+1e-12),q4,2*q4,mmax,triv);
  return 0; }
