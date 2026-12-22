/* decaying solution of y''=(mu cos(s^2+phi)+k^2)y, integrated from L=14/k down to S (order-4 Magnus, floating point); prints y,y' at S */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){ double mu=atof(v[1]),S=atof(v[2]),k=atof(v[3]); int nph=atoi(v[4]); double k2=k*k,L=14/k; if(L<S+20)L=S+20;
  for(int ip=0;ip<nph;ip++){ double ph=2*M_PI*ip/nph,s=L,y=1,p=-k+mu*sin(L*L+ph)/(2*L);
    while(s>S+1e-13){ double H=0.10/(1+s); if(s-H<S) H=s-S; double g=sqrt(3)/6,s1=s-H*(0.5-g),s2=s-H*(0.5+g);
      double q1=mu*cos(s1*s1+ph)+k2,q2=mu*cos(s2*s2+ph)+k2,b=-H*(q1+q2)/2,a=-H,d=sqrt(3)*H*H/12*(q1-q2),D=d*d+a*b,C=1+D/2*(1+D/12*(1+D/30)),Sh=1+D/6*(1+D/20*(1+D/42));
      double yn=(C+Sh*d)*y+Sh*a*p,pn=Sh*b*y+(C-Sh*d)*p,m=fabs(yn)+fabs(pn); y=yn;p=pn; if(m>1e100){y/=m;p/=m;} s-=H; }
    double m=fabs(y)+fabs(p); printf("%.17g %.17g %.17g\n",ph,y/m,p/m);} }
