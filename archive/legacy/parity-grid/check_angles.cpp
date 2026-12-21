// g++ -O3 -std=c++17 check_angles.cpp -o check_angles
// ./check_angles < angles.txt
#ifdef NDEBUG
#error Assertions must be enabled
#endif

#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>

using namespace std;
using I = long long;
using Wide = __int128;

constexpr I X = 16384, F = 100000000, W = 10000000, P = 10000000000LL;
constexpr I TAIL = 240;

I ceil_div(I a, I b) {
    assert(a >= 0 && b > 0);
    return (a+b-1)/b;
}

struct Test {
    I n, j, a, f, g, weight;

    // Rounded contribution of copies * integral ds/s on [u/F,v/F].
    I price(I q, I copies, I u, I v) const {
        if (v <= u || !copies) return 0;
        assert(0 < u && v <= F && 1 <= copies && copies <= q);
        Wide top = Wide(3) * copies * price_scale() * (v-u) * (v+u);
        Wide bottom = Wide(2) * W * q * (g-f) * u * v;
        Wide answer = (top+bottom-1)/bottom;
        assert(answer >= 0 && answer <= P*10);
        return I(answer);
    }

    Wide price_scale() const { return Wide(weight) * P; }

    // Upper envelope of one row at parity i, on [x/X,y/X].
    I bound(I x, I y, I i) const {
        I lo = ceil_div((a-2*j-2)*x - (j+1)*X, n*X);
        I hi = ((a-2*j)*y + (j+1)*X)/(n*X);
        lo = max(1LL,lo);
        hi = min(hi,x/X);
        I answer = 0;
        for (I q=lo+(lo+i)%2; q<=hi; q+=2) {
            I u = max(F*j/n, F*max(0LL,a*x-q*n*X)/(n*(2*x+X)));
            I v = min(ceil_div(F*(j+1),n),
                      ceil_div(F*max(0LL,a*y-q*n*X),n*(2*y-X)));
            if (v<=u) continue;
            I h=q*(g-f), r=h%3;
            if (r && q<=12) {
                answer += price(q,h/3,u,v);
                // Add the fractional period. Only nonnegative horizontal
                // shifts can contribute to this term.
                I c=3*F*(x-q*X), d=3*F*(y-q*X);
                I m=max(q*f,c/(v*X)-r);
                m+= (q*f-m%3+3)%3;
                for (; m*u*X<d; m+=3) {
                    I l=max(u,c/((m+r)*X));
                    I b=m ? min(v,ceil_div(d,m*X)) : v;
                    answer+=price(q,1,l,b);
                }
            } else {
                answer+=price(q,ceil_div(h,3),u,v);
            }
        }
        return answer;
    }
};

struct Proof {
    I n, upper, lambda, lower, sum=0, cells=0, leaves=0;
    vector<Test> tests;
    void read() {
        I count;
        assert(cin >> n >> upper >> lambda >> lower >> count);
        assert(n==36 || n==48);
        n*=2;
        assert(0<upper && upper<=n/2 && 0<lambda && lambda<300);
        assert(0<lower && lower*n<=upper*96);
        assert(1<=count && count<=240);
        vector<I> load(upper);
        for (I r=0;r<count;r++) {
            I k,j,a,f,g,w;
            assert(cin >> k >> j >> a >> f >> g >> w);
            assert((k==1 || k==2) && 1<=j && k*(j+1)<=upper);
            assert(0<=f && f<g && g<=3 && 0<w && w<=W);
            assert(0<a && a<=2*n);
            assert((k+1)*(a-2*j-2)>=n && k*(a-2*j)<=n);
            // g/3 <= (1/s-1)(1/a(s)-1) at both ends.
            for (I z=j;z<=j+1;z++)
                assert((a-2*z)*(3*(n-z)+g*z)<=3*n*(n-z));
            load[j]+=2*w;
            if (k==2) {
                load[2*j]+=w;
                load[2*j+1]+=w;
            }
            sum+=w;
            tests.push_back({n,j,a,f,g,w});
        }
        assert(*max_element(load.begin(),load.end())<=2*W);
        // x >= TAIL, count/(q*width) <= 1 + 3/(TAIL/3-1).
        I D=2*TAIL-1, E=TAIL/3-1;
        assert(Wide(sum)*(D+2*n)*(E+3)*1000*TAIL
           <= Wide(W)*n*D*E*((1000-lambda)*TAIL-2000));
    }

    Wide excess(I x,I y,I m,I i) {
        cells++;
        I w=P;
        if (2*(m-1)*(m*X-y)<m*X && (i==0 || m%2==1))
            w-=ceil_div(P*(m%2 ? 1 : 2),m);
        I z=lambda*(P/1000)-w;
        for (auto t:tests) z+=t.bound(x,y,i);
        if (z<=0) return 0;
        if (y-x==1) {leaves++; return z;}
        I mid=(x+y)/2;
        return excess(x,mid,m,i)+excess(mid,y,m,i);
    }

    void run() {
        Wide err=0;
        for (I m=2;m<=TAIL;m++)
            for (I i=(m==2);i<=1;i++)
                err+=excess((m-1)*X,m*X,m,i);
        // upper/n - sum/(nW) + err/(PX) < lambda*lower/96000.
        assert(err <= Wide(P)*X);
        Wide delta=Wide(lambda)*lower*P*X*n*W
                  -96000*(err*n*W+Wide(P)*X*(upper*W-sum));
        assert(delta>0);
        cout << tests.size() << " tests, " << cells << " cells, " << leaves
             << " positive leaves, integral <= " << I((err+X-1)/X)
             << " / " << P << ", margin >= "
             << I(delta*1000000/(Wide(P)*X*n*W*96000))
             << " / 1000000" << endl;
    }
};

int main() {
    I old=1, den=2;
    for(int j=0;j<3;j++){
        Proof proof;
        proof.read();
        assert(proof.upper*den>=old*proof.n);
        old=proof.lower;
        den=96;
        proof.run();
    }
    assert(old*4<=den);
    assert((cin>>ws).eof());
}
