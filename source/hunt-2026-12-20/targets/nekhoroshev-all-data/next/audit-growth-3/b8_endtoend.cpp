// End-to-end test of section 4 (resonant part): same evaluation as b6_transport.cpp, plus nsp spectators.
// Resonant system (2.2), mu=1, on a chain with J links, any q<=6, nu=1,2, evaluated with a TRANSFER MATRIX (own method):
//   E exp(h w + h conj w) = Phi(a;h), one copy;  P=q+1;  R(a)_l = (P!)^2/P [h^{2P}] dPhi/d conj(a_l)          (nu=1)
//                                               R(a)_l = (P!)^2/P [h^{2P}] Phi dPhi/d conj(a_l)               (nu=2, eps=+-1)
// state S_r = sum_{j>=r} (net number of factors with angle theta_{M_j}); link r carries B_{-S}(alpha)B_{-S}(beta)B_{2S}(g),
// B_s(a;h) = sum_{k-k'=s} (ha)^k (h conj a)^{k'}/(k!k'!),  dB_s/d conj(a) = h B_{s+1}.
// usage: b8 q nu sigma A c dtau links     N, R, J from the proof; links = number of links that are followed (the wave must not reach the last one)
//        b8 cmp q nu Jfull c dtau links tau     sum j|z_j|^2/eta^2 at time tau, to compare followed links with the full chain
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <cstring>
#include <algorithm>
using namespace std;
typedef complex<double> cd;
static int q,P,D,Smax,J,nu; static double fac[40]; static long nsp=0; static cd asp=1, Rsp=0;
struct Pol{ cd c[15]; };
static inline void zero(Pol&a){ for(int i=0;i<=D;i++) a.c[i]=0; }
static inline void addmul(Pol&r,const Pol&a,const Pol&b){ for(int i=0;i<=D;i++){ double ar=a.c[i].real(),ai=a.c[i].imag(); if(ar==0&&ai==0) continue;
    for(int j=0;i+j<=D;j++){ double br=b.c[j].real(),bi=b.c[j].imag(); r.c[i+j]+=cd(ar*br-ai*bi,ar*bi+ai*br); } } }
static inline Pol mul(const Pol&a,const Pol&b){ Pol r; zero(r); addmul(r,a,b); return r; }
static inline cd top(const Pol&a,const Pol&b,int d){ cd s=0; for(int i=0;i<=d;i++) s+=a.c[i]*b.c[d-i]; return s; }
static Pol B(int s,cd a){ Pol r; zero(r); int t=abs(s); cd b=s>=0?a:conj(a); cd pw=1; for(int i=0;i<t;i++) pw*=b; double I=norm(a),x=1; for(int m=0;t+2*m<=D;m++){ r.c[t+2*m]=pw*x/(fac[m]*fac[m+t]); x*=I; } return r; }
static vector<Pol> Bt; static int bw; // Bt[l*bw+(s+off)]
static const int off=6;
static inline Pol& BB(int l,int s){ return Bt[l*bw+s+off]; }
static inline int Lz(int j){ return j; } static inline int La(int r){ return J+1+3*(r-1);} // r=1..J: alpha,beta,g
static vector<Pol> U,Dd,Gg,LL;
#define AT(X,j,S) X[(j)*(2*Smax+1)+(S)+Smax]
static void rhsR(const vector<cd>&a,vector<cd>&R){
  int n=4*J+1,w=2*Smax+1; bw=2*off+1; Bt.resize((size_t)n*bw); U.resize((size_t)(J+2)*w); Dd.resize((size_t)(J+2)*w); Gg.resize((size_t)(J+2)*w); LL.resize((size_t)(J+2)*w); R.assign(n,0);
  for(int l=0;l<n;l++){ int sm=(l<=J)?2*Smax+1:2*Smax+1; for(int s=-2*Smax;s<=sm;s++) BB(l,s)=B(s,a[l]); }
  for(int r=1;r<=J;r++) for(int S=-Smax;S<=Smax;S++){ int l=La(r); AT(LL,r,S)=mul(mul(BB(l,-S),BB(l+1,-S)),BB(l+2,2*S)); }
  for(int S=-Smax;S<=Smax;S++) AT(U,J,S)=BB(J,S);
  for(int j=J-1;j>=0;j--){ Pol V[7]; for(int T=-Smax;T<=Smax;T++) V[T+Smax]=mul(AT(LL,j+1,T),AT(U,j+1,T));
    for(int S=-Smax;S<=Smax;S++){ Pol x; zero(x); for(int T=-Smax;T<=Smax;T++) addmul(x,BB(j,S-T),V[T+Smax]); AT(U,j,S)=x; } }
  for(int S=-Smax;S<=Smax;S++) zero(AT(Dd,0,S)); AT(Dd,0,0).c[0]=1;
  for(int j=0;j<J;j++) for(int T=-Smax;T<=Smax;T++){ Pol x; zero(x); for(int S=-Smax;S<=Smax;S++) addmul(x,AT(Dd,j,S),BB(j,S-T)); AT(Gg,j,T)=x; AT(Dd,j+1,T)=mul(x,AT(LL,j+1,T)); }
  const Pol&Phi=AT(U,0,0); double c=fac[P]*fac[P]/P; Pol one; zero(one); one.c[0]=1; Pol b0=B(0,asp),b1=B(1,asp),pw=one; { Pol x=b0; long e=nsp>0?nsp-1:0; while(e){ if(e&1) pw=mul(pw,x); x=mul(x,x); e>>=1; } } Pol Sp=nsp>0?mul(pw,b0):one, dSp=mul(b1,pw);
  Pol W=nu==2?mul(Phi,mul(Sp,Sp)):Sp; { Pol V=nu==2?mul(mul(Phi,Phi),Sp):Phi; Rsp=nsp>0?c*top(dSp,V,D-1):cd(0); }
  for(int j=0;j<=J;j++){ Pol g; zero(g);
    for(int T=-Smax;T<=Smax;T++){ if(j==J&&T) continue; Pol V; if(j==J) V=one; else V=mul(AT(LL,j+1,T),AT(U,j+1,T)); Pol x; zero(x); for(int S=-Smax;S<=Smax;S++) addmul(x,AT(Dd,j,S),BB(j,S-T+1)); addmul(g,x,V); }
    R[j]=c*top(g,W,D-1); }
  for(int r=1;r<=J;r++){ int l=La(r); Pol ga,gb,gg; zero(ga);zero(gb);zero(gg);
    for(int S=-Smax;S<=Smax;S++){ Pol K=mul(AT(Gg,r-1,S),AT(U,r,S)); Pol Kg=mul(K,BB(l+2,2*S)); addmul(ga,mul(Kg,BB(l+1,-S)),BB(l,-S+1)); addmul(gb,mul(Kg,BB(l,-S)),BB(l+1,-S+1)); addmul(gg,mul(mul(K,BB(l,-S)),BB(l+1,-S)),BB(l+2,2*S+1)); }
    R[l]=c*top(ga,W,D-1); R[l+1]=c*top(gb,W,D-1); R[l+2]=c*top(gg,W,D-1); }
}

static double gammaq(){ vector<cd> a(4*J+1,1.0),R; for(int j=0;j<=J;j++) a[j]=0; double e=1e-7; a[0]=e; asp=1; rhsR(a,R); return R[1].real()/e; }
static void setq(int qq){ q=qq; P=q+1; D=2*P; Smax=max(1,P/3); fac[0]=1; for(int i=1;i<40;i++) fac[i]=fac[i-1]*i; }
static double gam,om1,om2;
static double maxcorr=0;
// Rounding: for J=5760, q=3 the common frequency of the low modes is 1e8 in the time tau, so rounding errors 1e-16 change the total mass, and then the frequency, systematically
// (a first version without the two measures below gave nan). (1) The common phase of the low modes and that of the high modes are removed with the CURRENT state (both are symmetries).
// (2) After every step the moduli of the low modes are set to the values (2.8); the largest correction is recorded.
static void evolve(vector<cd>&a,double T,double dt){ int n=a.size(); vector<cd> k1(n+1),k2(n+1),k3(n+1),k4(n+1),x(n),R; cd s0=asp;
  auto F=[&](const vector<cd>&x,cd s,vector<cd>&y){ asp=s; rhsR(x,R); double o1=nsp>0?(Rsp*conj(s)).real()/norm(s):(R[La(J)]*conj(x[La(J)])).real()/norm(x[La(J)]),u=0,v=0; for(int j=0;j<=J;j++){ u+=(R[j]*conj(x[j])).real(); v+=norm(x[j]); } double o2=u/v; for(int i=0;i<n;i++) y[i]=cd(0,-1)*(R[i]-(i<=J?o2:o1)*x[i])/gam; y[n]=cd(0,-1)*(Rsp-o1*s)/gam; };
  long N=lround(ceil(T/dt)); dt=T/N;
  for(long st=0;st<N;st++){ F(a,s0,k1); for(int i=0;i<n;i++) x[i]=a[i]+0.5*dt*k1[i]; F(x,s0+0.5*dt*k1[n],k2); for(int i=0;i<n;i++) x[i]=a[i]+0.5*dt*k2[i]; F(x,s0+0.5*dt*k2[n],k3); for(int i=0;i<n;i++) x[i]=a[i]+dt*k3[i]; F(x,s0+dt*k3[n],k4);
    for(int i=0;i<n;i++) a[i]+=dt/6*(k1[i]+2.0*k2[i]+2.0*k3[i]+k4[i]); s0+=dt/6*(k1[n]+2.0*k2[n]+2.0*k3[n]+k4[n]);
    double Tr=0; auto fix=[&](cd&z,double I){ double f=sqrt(I)/abs(z); maxcorr=max(maxcorr,fabs(f-1)); z*=f; }; for(int r=J;r>=1;r--){ Tr+=norm(a[r]); int l=La(r); fix(a[l],1-Tr); fix(a[l+1],1-Tr); fix(a[l+2],1+2*Tr); } if(nsp>0) fix(s0,1); } asp=s0; }
static vector<cd> start(double eta){ gam=gammaq(); vector<cd> a(4*J+1,1.0),R; for(int j=0;j<=J;j++) a[j]=0; a[0]=eta; asp=1; rhsR(a,R); om1=(R[La(J)]/a[La(J)]).real(); om2=(R[0]/a[0]).real(); return a; }
int main(int argc,char**argv){
  if(!strcmp(argv[1],"cmp")){ setq(atoi(argv[2])); nu=atoi(argv[3]); long Jf=atol(argv[4]); double c=atof(argv[5]),dt=atof(argv[6]); J=atoi(argv[7]); double tau=atof(argv[8]); nsp=3*(Jf-J); double eta=c/Jf; auto a=start(eta); evolve(a,tau,dt); double X=0,m=0; for(int j=0;j<=J;j++){ X+=j*norm(a[j]); m+=norm(a[j]); }
    printf("q=%d nu=%d J=%ld links followed %d eta=%g/J tau=%g gamma=%.10g: sum j|z_j|^2/eta^2 = %.10f, mass defect %.1e, |z_last|^2/eta^2 = %.1e, largest correction/eta^2 %.1e\n",q,nu,Jf,J,c,tau,gam,X/eta/eta,m/eta/eta-1,norm(a[J])/eta/eta,maxcorr/eta/eta); return 0; }
  setq(atoi(argv[1])); nu=atoi(argv[2]); double sig=atof(argv[3]),A=atof(argv[4]),c=atof(argv[5]),dt=atof(argv[6]); J=atoi(argv[7]);
  long N=1; while(sig*log(1.0+N)<(sig+2)*log(2.0)+2*log(A)) N++; long R=1,Jf; double lhs,rhs; for(;;R++){ Jf=320*N*R*R; lhs=log(3.0*Jf)+2*sig*log(2.0/R); rhs=2*log(c/Jf); if(lhs<=rhs) break; }
  nsp=3*(Jf-J); double eta=c/Jf; auto a=start(eta); double T=Jf/40.0; evolve(a,T,dt);
  vector<double> M(J+1); M[0]=1; for(int r=1;r<=J;r++) M[r]=M[r-1]+1.0/(R*(R*M[r-1]+1)); bool ok=true; for(int j=0;j<=J;j++) ok&=M[j]*M[j]>=1+j/(2.0*R*R);
  double m=0,X=0,Y=0,Mm=0,low=0; for(int j=0;j<=J;j++){ double w=norm(a[j])/eta/eta; m+=w; X+=j*w; Y+=w*pow(M[j],2*sig); Mm+=w*M[j]*M[j]; } double Tj=0,lawd=0; for(int r=J;r>=1;r--){ Tj+=norm(a[r]); int l=La(r); lawd=max(lawd,max(fabs(norm(a[l])-1+Tj),max(fabs(norm(a[l+1])-1+Tj),fabs(norm(a[l+2])-1-2*Tj)))/eta/eta); }
  double Mr=1; low=0; for(int r=1;r<=J;r++){ double al=1.0/R,be=-M[r-1]/(R*M[r-1]+1); low+=pow(al,2*sig)+pow(-be,2*sig); } low+=(Jf-J)*2*pow(1.0/R,2*sig);
  printf("q=%d nu=%d sigma=%g A=%g: N=%ld R=%ld J=%ld eta=%g/J, (4.2): log lhs %.2f <= log rhs %.2f, (1.7) %s, links followed %d, tau_*=%g\n  X(t*)/(J eta^2/160) = %.3f; mean of M_j^2 = %.4f (bound 1+N = %ld); (4.3): sum M_j^(2sigma)|z_j|^2/eta^2 = %.4g >= (1+N)^sigma = %.4g; growth factor of the H^sigma norm for k->infinity, base point: %.4g (needed %g); sum of low modes at t=0 (base point) %.1e eta^2\n  mass defect %.1e, largest correction of a low modulus in one step / eta^2 %.1e, |z_last|^2/eta^2 %.1e, |a_spectator|-1 = %.1e\n",
    q,nu,sig,A,N,R,Jf,c,lhs,rhs,ok?"ok":"VIOLATED",J,T,X/(Jf/160.0),Mm,N+1,Y,pow(1.0+N,sig),sqrt((Y+low/eta/eta)/(1+low/eta/eta)),A,low/eta/eta,m-1,maxcorr/eta/eta,norm(a[J])/eta/eta,abs(asp)-1); (void)Mr; }
