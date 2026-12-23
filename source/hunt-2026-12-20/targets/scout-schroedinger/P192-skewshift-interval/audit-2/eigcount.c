/* number of eigenvalues of h_{mu,phi} below -k^2 (floating point): zeros of the even/odd solution on (0,L], fixed step Numerov-free RK via
   piecewise constant cells with the W-correction (second order symplectic: y'=p+Wy, exact on cells to O(H^4))                        */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
/* order 4 Magnus integrator for y''=q(s)y: Omega = (H/2)(A1+A2)+ (sqrt3 H^2/12)[A2,A1] */
int main(int c,char**v){ double mu=atof(v[1]); int nph=atoi(v[2]); double kmin=atof(v[3]),kmax=atof(v[4]); int nk=atoi(v[5]); double Lf=c>6?atof(v[6]):12;
  for(int ik=0;ik<nk;ik++){ double k=kmin*pow(kmax/kmin,nk>1?(double)ik/(nk-1):0),k2=k*k,L=Lf/k+10; long emin=1000,emax=-1,omin=1000,omax=-1;
    for(int ip=0;ip<nph;ip++){ double ph=2*M_PI*ip/nph; double y[2]={1,0},p[2]={0,1}; long z[2]={0,0}; double s=0;
      while(s<L){ double H=0.12/(1+s); if(H>0.02) H=0.02; double g=sqrt(3)/6; double s1=s+H*(0.5-g),s2=s+H*(0.5+g);
        double q1=mu*cos(s1*s1+ph)+k2,q2=mu*cos(s2*s2+ph)+k2; double b=H*(q1+q2)/2,a=H,d=sqrt(3)*H*H/12*(q1-q2); /* Omega=[[d,a],[b,-d]] sign: [A2,A1]=diag(q1-q2, q2-q1) */
        double D=d*d+a*b,C,Sh; C=1+D/2*(1+D/12*(1+D/30)); Sh=1+D/6*(1+D/20*(1+D/42));
        for(int j=0;j<2;j++){ double yn=(C+Sh*d)*y[j]+Sh*a*p[j],pn=Sh*b*y[j]+(C-Sh*d)*p[j]; if((yn<0)!=(y[j]<0)&&y[j]!=0) z[j]++; y[j]=yn;p[j]=pn; double m=fabs(yn)+fabs(pn); if(m>1e100){y[j]/=m;p[j]/=m;} }
        s+=H; }
      if(z[0]<emin)emin=z[0]; if(z[0]>emax)emax=z[0]; if(z[1]<omin)omin=z[1]; if(z[1]>omax)omax=z[1]; }
    printf("mu=%.3f k=%.6e E=-%.6e: even %ld..%ld odd %ld..%ld  %s\n",mu,k,k2,emin,emax,omin,omax,(emin==emax&&omin==omax)?"GAP for all phases":""); fflush(stdout);} }
