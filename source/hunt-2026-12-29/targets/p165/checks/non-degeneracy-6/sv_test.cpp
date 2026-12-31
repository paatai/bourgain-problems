// b_{kl} = sum_{k1+k2=l-k} alpha_{k1} beta_{k2} int_0^T A-hat ... ; A = sum_q A_q e^{i q x - i omega_q t}
#include <cstdio>
#include <cstdlib>
#include <complex>
#include <vector>
#include <random>
#include <cmath>
using namespace std; typedef complex<double> cd;
int main(int argc,char**argv){
  int M=atoi(argv[1]); int W=atoi(argv[2]); int C=atoi(argv[3]); double T=atof(argv[4]); int seed=atoi(argv[5]);
  int h=C*M; // spacing 1/h
  int w=W*h; // window half width in units 1/h
  mt19937_64 g(seed); normal_distribution<double> N(0,1);
  auto win=[&](int half){vector<cd> v(2*half+1); double s=sqrt(0.5/(2*half+1)); for(auto&z:v) z=cd(s*N(g),s*N(g)); return v;};
  int w1=w/2, w2=w/2;
  vector<cd> al=win(w1), be=win(w2);
  // slow coefficient A(x,t)=1+0.7 e^{i q x - i q^2 t}+... few slow modes
  const int nq=3; double qs[nq]={0,1,-1}; cd Aq[nq]={cd(1,0),cd(0.5,0.3),cd(-0.4,0.5)};
  int nk=2*w+1, nl=2*(2*w)+1; double ih=1.0/h;
  vector<cd> b((size_t)nk*nl);
  #pragma omp parallel for schedule(dynamic,4)
  for(int a=0;a<nk;a++){ double k=3.0*M+(a-w)*ih;
    for(int c=0;c<nl;c++){ double l=7.0*M+(c-2*w)*ih; cd s=0;
      for(int q=0;q<nq;q++){ int nq_=(int)(qs[q]*h);
        int n=(c-2*w)-(a-w)-nq_; // k1'+k2' = n (offsets)
        int lo=max(-w1,n-w2), hi=min(w1,n+w2);
        double base=l*l-k*k-qs[q]*qs[q];
        for(int i=lo;i<=hi;i++){ int j=n-i; double k1=6.0*M+i*ih, k2=-2.0*M+j*ih; double om=base-k1*k1-k2*k2; 
          double th=om*T/2; double si=fabs(th)<1e-9?1.0:sin(th)/th; cd D=T*si*cd(cos(th),sin(th)); s+=Aq[q]*al[i+w1]*be[j+w2]*D; }
      }
      b[(size_t)a*nl+c]=s; } }
  char fn[200]; sprintf(fn,"sv_%d_%d_%d_%d.bin",M,W,C,seed); FILE*f=fopen(fn,"wb"); int d[2]={nk,nl}; fwrite(d,4,2,f); fwrite(b.data(),sizeof(cd),b.size(),f); fclose(f); printf("%s %d %d\n",fn,nk,nl);
}
