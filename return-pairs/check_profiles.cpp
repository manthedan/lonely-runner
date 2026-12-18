// Verify the unbounded profile inequality (17) over every parameter box.
// Build with g++ -std=c++17 -O3 check_profiles.cpp -o check_profiles.
// All signs governing acceptance use directed integer bounds. Floating-point
// values select possible witnesses and the order of subdivision only.
#include <algorithm>
#include <cctype>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;
namespace {
using Int = __int128_t;
using I64 = int64_t;
constexpr I64 D=100000000, B=100000000000;
constexpr int nv=19;
void insist(bool y,const char* msg) { if(!y)throw runtime_error(msg); }
Int mult(Int a,Int b){
    Int c;
    insist(!__builtin_mul_overflow(a,b,&c),"integer product overflow");
    return c;
}
Int down(Int n,Int d){return n/d-(n%d<0);}
Int up(Int n,Int d){return n/d+(n%d>0);}
// Each endpoint is an integer in units 1/B. Reject large intermediate
// endpoints to leave ample safety margin under negation and addition.
struct R {
    Int l,h;
    R(int x=0):l(Int(x)*B),h(l){}
    R(Int x,Int y):l(x),h(y){
        constexpr Int M=Int(1)<<110;
        insist(-M<x && x<=y && y<M,"interval exceeds arithmetic range");
    }
    static R read(I64 n){Int w=Int(n)*(B/D);return R(w,w);}
    static R frac(int n,int d){return R(n)/d;}
    double mid() const {return double(l+h)/(2.*B);}
    friend R operator+(R a,R b){return {a.l+b.l,a.h+b.h};}
    friend R operator-(R a,R b){return {a.l-b.h,a.h-b.l};}
    friend R operator-(R a){return {-a.h,-a.l};}
    friend R operator/(R a,int d){insist(d>0,"division");return {down(a.l,d),up(a.h,d)};}
    friend R operator*(R a,R b){
        Int ll=mult(a.l,b.l),lh=mult(a.l,b.h),hl=mult(a.h,b.l),hh=mult(a.h,b.h);
        return {down(min({ll,lh,hl,hh}),B),up(max({ll,lh,hl,hh}),B)};
    }
};
R fraction(int a,int b){return R::frac(a,b);}
double center(double x){return x;}
double center(R x){return x.mid();}
template<class T>struct Poly {
    T a,b,c,d,h;
    // Minimum on all probability measures supported in [0,1].
    // Only used for choosing a tangent and ranking candidate selectors.
    pair<double,double> estimate()const{
        double x0=center(a),x1=center(b),x2=center(c),x3=center(d),z=center(h);
        double left=x3<0?clamp((-x2/x3-1)*.5,0.,1.):double(x2>=0);
        auto f=[&](double x){return x0+x*(x1+x*(x2+z+x*x3));};
        pair<double,double> q={x0,0.};
        for(double x:{left,1.})q=min(q,{f(x),x});
        double e=x2+z;
        if(x1<0&&x1+left*(2*e+3*x3*left)>0){
            double den=e+sqrt(max(0.,e*e-3*x1*x3));
            if(den>0){double x=clamp(-x1/den,0.,left);q=min(q,{f(x),x});}
        }
        if(left<1&&z>0){
            double slope=x1+x2*(1+left)+x3*(1+left+left*left);
            double x=clamp(-slope/(2*z),left,1.);
            q=min(q,{f(left)+(x-left)*(slope+z*(x+left)),x});
        }
        return q;
    }
};
// Cubic Bernstein subdivision on the unit interval. Midpoint rounding
// downward preserves a lower bound in both children.
bool cubic(Int a,Int b,Int c,Int d,int depth=0){
    if(min(a,d)<0)return false;
    if(min(b,c)>=0)return true;
    if(depth>=48)return false;
    Int e=down(a+b,2),f=down(b+c,2),g=down(c+d,2);
    Int h=down(e+f,2),i=down(f+g,2),j=down(h+i,2);
    if(j<0)return false;
    return cubic(a,e,h,j,depth+1)&&cubic(j,i,g,d,depth+1);
}
// Accept via a tangent to H(E x)^2 at an explicit rational point when
// H>=0. When H<0 use H E[x^2] as a lower bound.
bool positive(const Poly<R>&u){
    Int a=u.a.l,b=u.b.l,c=u.c.l,d=u.d.l,h=u.h.l;
    if(h>0){
        double t=clamp(u.estimate().second,0.,1.);
        if(!isfinite(t))return false;
        Int t0=llround(t*D);
        R x=R::read(I64(t0)),y(h,h);
        a-=(y*x*x).h;
        b+=2*(y*x).l;
    }else c+=h;
    return cubic(3*a,3*a+b,3*a+2*b+c,3*(a+b+c+d));
}
bool positive(const Poly<double>&u){return u.estimate().first>=-1.e-12;}
template<class T>struct Powers { T a,x,xx,xxx,xxxx; };
template<class T>Powers<T> point(T x){return {1,x,x*x,x*x*x,x*x*x*x};}
// Bernstein controls of the first powers on an interval [a,b]. The
// reciprocal chart uses u=1/r and includes a common multiplier u^2.
template<class T>Powers<T> powers(T a,T b,int d,int i,bool reverse){
    T w=b-a,x=a+w*i/d;
    T xx=a*a+2*a*w*i/d+w*w*(i*(i-1))/(d*(d-1));
    if(reverse)return {xx,x,1,0,0};
    T xxx=0,xxxx=0;
    if(d>=3)xxx=a*a*a+3*a*a*w*i/d+3*a*w*w*(i*(i-1))/(d*(d-1))
           +w*w*w*(i*(i-1)*(i-2))/(d*(d-1)*(d-2));
    if(d>=4){xxxx=1;for(int j=0;j<4;j++)xxxx=xxxx*(j<i?b:a);}
    return {1,x,xx,xxx,xxxx};
}


template<class T>using Selector=array<T,nv>;
template<class T>struct Surface {
    T m,mm,b,t0;
    array<T,6> z;
};
template<class T>Poly<T> control(const Surface<T>&u,const Selector<T>&v,
                Powers<T>P,Powers<T>R0,bool by_p,T impulse){
    // The residual measure is scaled by p or by r. Both choices give
    // support contained in [0,1]. At a zero scale the contribution is zero.
    T m=u.m,t=u.t0,p=P.x,pp=P.xx,ppp=P.xxx,s=R0.a,r=R0.x,rr=R0.xx,rrr=R0.xxx;
    auto& z=u.z;
    T c0=s*(v[0]+m*v[1]+u.mm*v[2]+p*(v[8]+m*v[11])-z[0]-z[1]*p-z[3]*pp+z[4]*t*pp);
    T c1=r*(v[3]+m*v[6]+p*(v[9]+m*v[12])-z[1]-2*z[2]*p-z[4]*pp);
    T c2=rr*(v[4]+m*v[7]+p*v[10]-z[2]);
    T c=c0+c1+c2+rrr*v[5]+impulse;
    T a=-v[4]-m*v[7]+z[2]-z[3]+z[4]*t;
    T h=-v[10]-z[4],g=-3*v[5]-z[4];
    if(by_p)return {c,r*(a*p+h*pp-2*z[5]*ppp)+rr*g*p,
            r*(2*v[5]+z[4])*pp,r*z[5]*ppp,-rr*z[5]*pp};
    return {c,rr*(a+h*p-2*z[5]*pp)+rrr*g,
             rrr*(2*v[5]+z[4]),R0.xxxx*z[5],-R0.xxxx*z[5]};
}
R clipped(R p,int j){
    R cap=fraction(j==0?7:11,5);
    if(p.l>=B)return cap;
    Int lo=down(Int(B)*B,2*(B-p.l))+B/2;
    Int hi=p.h>=B?cap.h:up(Int(B)*B,2*(B-p.h))+B/2;
    return {min(lo,cap.l),min(hi,cap.h)};
}
double clipped(double p,int j){
    return min(j==0?1.4:2.2,.5+.5/max(1.e-14,1-p));
}
int active(double b,double p,double r){
    int res=0;
    for(int k=0;k<3;k++)if((1-p)*(1-r)>b*(k==0?1.:k==1?2./3.:.5))res|=1<<k;
    return res;
}
template<class T>T impulse(const Selector<T>&v,T b,T p,T r,int bits){
    T ans=0;
    for(int j=0;j<2;j++){
        T f=clipped(p,j);
        for(int k=0;k<3;k++)if(bits&(1<<k)){
            T loss=b*(k==0?6:k==1?4:3)/6;
            ans=ans+v[13+3*j+k]*f*b*((1-p)*(1-r)-loss);
        }
    }
    return ans;
}
template<class T>struct Box{T p,P,r,R;};
template<class T>bool check(const Selector<T>&v,const Surface<T>&u,
                         Box<T>a,bool by_p,int bits,bool reverse){
    int dp=by_p?3:2,dr=reverse?2:by_p?3:4;
    array<Powers<T>,4> ps;
    for(int i=0;i<=dp;i++)ps[i]=powers(a.p,a.P,dp,i,false);
    for(int j=0;j<=dr;j++){
        auto rs=powers(a.r,a.R,dr,j,reverse);
        T left=0,right=0;
        if(bits&&!reverse){
            // Both p endpoints are in a common clipping interval.
            // First interpolate linearly in p, then elevate the degree.
            left=impulse(v,u.b,a.p,rs.x,bits);
            right=impulse(v,u.b,a.P,rs.x,bits);
        }
        for(int i=0;i<=dp;i++){
            T imp=(left*(dp-i)+right*i)/dp;
            if(!positive(control(u,v,ps[i],rs,by_p,imp)))return false;
        }
    }
    return true;
}
template<class T>struct Model {
    array<Surface<T>,6> q;
    vector<Selector<T>> bank;
};
Model<double> approx(const Model<R>& m){
    Model<double> ans;
    for(int k=0;k<6;k++){
        const auto&p=m.q[k];auto&q=ans.q[k];
        q.m=p.m.mid();q.mm=p.mm.mid();q.t0=p.t0.mid();q.b=p.b.mid();
        for(int j=0;j<6;j++)q.z[j]=p.z[j].mid();
    }
    ans.bank.resize(m.bank.size());
    for(size_t i=0;i<m.bank.size();i++)
        for(int k=0;k<nv;k++)ans.bank[i][k]=m.bank[i][k].mid();
    return ans;
}
Box<double> approx(Box<R> q){
    return {q.p.mid(),q.P.mid(),q.r.mid(),q.R.mid()};
}
struct Atlas {
    Model<R> exact;
    Model<double> fast;
    int target=1;
    bool rigorous=true;
    int accepted=0,visited=0,depth=0;
    vector<array<double,3>> missing;
    vector<int> used;
    static double estimate(const Model<double>&m,int row,double p,double r,int k){
        auto&v=m.bank[row]; auto&u=m.q[k];
        double imp=impulse(v,u.b,p,r,active(u.b,p,r));
        return control(u,v,point(p),point(r),p<=r,imp).estimate().first;
    }
    void visit(Box<R> a,int d=0,bool reverse=false){
        if(int(missing.size())>=target)return;
        depth=max(depth,d);
        insist(++visited<=2000000,"excessive profile subdivision");
        auto af=approx(a);
        R pm=(a.p+a.P)/2,rm=(a.r+a.R)/2;
        double p=pm.mid(),r=rm.mid(),w=reverse?1/r:r;
        double best=-1.e100,second=best;
        int id=-1,id2=-1,bad=-1;
        for(int i=0;i<int(fast.bank.size());i++){
            if(reverse&&fast.bank[i][5]!=0)continue;
            double val=1.e100;int idx=0;
            for(int k=0;k<6;k++){
                double rating=estimate(fast,i,p,w,k);
                if(rating<val){val=rating;idx=k;}
                if(val<second)break;
            }
            if(val>best){second=best;id2=id;best=val;id=i;bad=idx;}
            else if(val>second){second=val;id2=i;}
        }
        if(id<0||best<-1.e-9||d>=36){
            missing.push_back({p,w,double(bad)});return;
        }
        for(int i:{id,id2})if(i>=0){
            for(int attempt=0;attempt<2;attempt++){
                bool by_p=attempt==0?(p<=w):(p>w);
                if(attempt&&(reverse||af.r>af.P||af.R<af.p))break;
                if(reverse&&(!by_p||exact.bank[i][5].l!=0||exact.bank[i][5].h!=0))continue;
                // Use a single subset of impulse lower bounds at both b
                // endpoints, preserving concavity in b throughout the box.
                int bits=reverse?0:active((fast.q[0].b+fast.q[1].b)/2,p,w);
                bool ok=true;
                for(int k=0;k<6&&ok;k++)
                    ok=check(fast.bank[i],fast.q[k],af,by_p,bits,reverse);
                if(rigorous)for(int k=0;k<6&&ok;k++)
                    ok=check(exact.bank[i],exact.q[k],a,by_p,bits,reverse);
                if(ok){
                    accepted++;used[i]++;return;
                }
            }
        }
        if(af.P-af.p>(af.R-af.r)*(reverse?25.:1./(1+r))){
            visit({a.p,pm,a.r,a.R},d+1,reverse);
            visit({pm,a.P,a.r,a.R},d+1,reverse);
        }else{
            visit({a.p,a.P,a.r,rm},d+1,reverse);
            visit({a.p,a.P,rm,a.R},d+1,reverse);
        }
    }
    void run(){
        used.assign(fast.bank.size(),0);
        // Exact endpoints 4/9 and 12/17 are the two clipping thresholds.
        R ps[]={0,fraction(1,4),fraction(4,9),fraction(1,2),fraction(12,17),fraction(3,4),1};
        R rs[]={0,fraction(1,4),fraction(1,2),fraction(3,4),1,fraction(3,2),
                2,3,4,6,8,12,16,24,32,48,64,96,128};
        for(int j=0;j<6;j++){
            for(int k=0;k<18;k++)visit({ps[j],ps[j+1],rs[k],rs[k+1]});
            visit({ps[j],ps[j+1],0,fraction(1,128)},0,true);
        }
    }
};


Model<R> build(const I64*par,const I64*z,int n,const I64*bank){
    Model<R> m;
    R x=R::read(par[0]),y=R::read(par[1]);
    for(int i=0;i<3;i++)for(int j=0;j<2;j++){
        int k=2*i+j;auto&u=m.q[k];
        u.m=(x*(2-i)+y*i)/2;
        u.mm=(i==0?x*x:i==1?x*y:y*y);
        u.b=R::read(par[2+j]);u.t0=R::read(par[8]);
        for(int l=0;l<6;l++)u.z[l]=R::read(z[6*k+l]);
    }
    m.bank.resize(n);
    for(int i=0;i<n;i++)for(int j=0;j<nv;j++){
        I64 v=bank[nv*i+j];
        insist(j<13||v>=0,"negative impulse multiplier");
        m.bank[i][j]=R::read(v);
    }
    return m;
}
I64 integer(istream&in){
    I64 x=0; insist(bool(in>>x),"expected signed decimal integer");
    int c=in.peek();
    insist(c==char_traits<char>::eof()||isspace(static_cast<unsigned char>(c)),"integer separator");
    return x;
}
int count(istream&in,int a=1,int b=1000000){
    I64 n=integer(in);insist(a<=n&&n<=b,"count or cap"); return int(n);
}
int verify(istream&in){
    int k=count(in,2);
    vector<I64> knots;
    for(int i=0;i<k;i++){
        I64 b=integer(in),s=integer(in);
        insist((i?b>knots.back():b==0)&&b<=s&&s>0&&s<D&&(i<k-1||b==s),"shift knots");
        knots.push_back(b);
    }
    int n=count(in);
    I64 total=0,selectors=0;
    for(int row=0;row<n;row++){
        count(in,3,256);count(in,4,256);int nvectors=count(in);
        I64 par[9],z[36];
        for(auto&v:par)v=integer(in);
        for(int j=0;j<8;j+=2)insist(par[j]<=par[j+1],"box faces");
        auto it=lower_bound(knots.begin()+1,knots.end(),par[3]);
        insist(it!=knots.end()&&par[2]>=*(it-1),"shift segment");
        for(auto&v:z)v=integer(in);
        for(int j=0;j<77;j++)integer(in);
        vector<I64> bank(nv*nvectors);
        for(auto&v:bank)v=integer(in);
        Atlas a;
        a.exact=build(par,z,nvectors,bank.data());
        a.fast=approx(a.exact);
        a.run();
        if(!a.missing.empty()){
            cerr<<"Uncovered profile at box "<<row+1<<", p="<<a.missing[0][0]<<", r="<<a.missing[0][1]<<'\n';
            return 1;
        }
        total+=a.accepted;selectors+=nvectors;
    }
    in>>ws;insist(in.eof(),"trailing data");
    cout<<n<<" boxes, "<<selectors<<" local selectors, "<<total<<" profile rectangles verified\n";
    return 0;
}
}
#ifndef SEARCH
int main(int argc,char**argv){
    try{
        insist(argc<=2,"supply at most one filename");
        ifstream in(argc==1?"certificate.txt":argv[1]);
        insist(in.good(),"cannot open certificate");
        return verify(in);
    }catch(const exception&e){
        cerr<<e.what()<<'\n';return 1;
    }
}
#else
extern "C" int test_profiles(I64*par,I64*z,int n,I64*bank,int budget,
                       double*out,int*stats,int*uses,int rigorous){
    try{
        Atlas a;
        a.exact=build(par,z,n,bank);
        a.fast=approx(a.exact);
        a.target=budget;
        a.rigorous=rigorous;
        a.run();
        int ptr=0;
        for(auto line:a.missing)for(double x:line)out[ptr++]=x;
        stats[0]=a.accepted;stats[1]=a.visited;stats[2]=a.depth;
        copy(a.used.begin(),a.used.end(),uses);
        return int(a.missing.size());
    }catch(const exception&e){cerr<<e.what()<<'\n';return -1;}
}
#endif
