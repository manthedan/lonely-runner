// Verify the finite potentials for arbitrary powers of primes from 11 up.
// Input is one or more rows of weights.txt, without any further parameters.
#ifdef NDEBUG
#error "The checker requires assertions."
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using std::max;
using std::min;
using std::vector;

struct Table {
    int P, h, n, k, t, m, plane, size;
    vector<int> coefficient;
    struct Row {
        int loss, ceiling, corner;
    };
    vector<Row> row;

    int index(int a, int b, int f, int g) const {
        return (2*f+g)*plane+a*m+b;
    }
    int swap_inputs(int j) const {
        return index(j%m, (j%plane)/m, (j/plane)%2, j/(2*plane));
    }

    // A nonzero coefficient gives a bound at the smallest qualifying
    // input sizes. Take maxima over lower rectangles at the end.
    void polynomial() {
        const int q=P*P, K=(k*q+n-1)/n;
        assert(0<K && K<q);
        vector<int> c(q+K+1);
        c[0]=1;
        for (int j=1; j<=K; ++j)
            for (int i=j; i>0; --i)
                c[i]=(c[i]+c[i-1])%P;
        auto first = [&](int i) { return 1+(i*n+q-1)/q; };
        auto record = [&](int i, int j, int d) {
            int a=first(i), b=first(j);
            if (a>n || b>n) return;
            int &v=coefficient[a*m+b];
            v=max(v, d*n/q);
        };
        for (int d=0; d<q; ++d) {
            for (int i=0; i<=K+d; ++i) if (c[i]) {
                int j=K+d-i;
                record(i,j,d);
                record(i+1,j,d+1);
                record(i,j+1,d+1);
            }
            for (int i=K+d+1; i>0; --i)
                c[i]=(c[i]+P-c[i-1])%P;
        }
        for (int a=1; a<=n; ++a) for (int b=1; b<=n; ++b) {
            int i=a*m+b;
            coefficient[i]=max({coefficient[i],coefficient[i-1],coefficient[i-m]});
        }
    }

    Table(int base, int grid, int forbidden, int weight)
          : P(base), h(grid), n(P*h), k(forbidden), t(weight),
            m(n+1), plane(m*m), size(4*plane), coefficient(plane), row(size) {
        if (P<31) polynomial();
        for (int a=0; a<=n; ++a) for (int b=0; b<=n; ++b) {
            int u=b>k ? a : max(0, a-min(k,k+h+1-b));
            int v=(a+b>n+k);
            int d=v ? n : max({0,a-k-1,b-k-1,a+b-k-2*h-1,coefficient[a*m+b]});
            assert(0<=u && u<=n && 0<=d && d<=n);
            for (int f=0; f<2; ++f) for (int g=0; g<2; ++g) {
                int z=(b>k ? f : 0);
                row[index(a,b,f,g)]={a+b-n+(f+g-1)*t, min({a+t*f,b+t*g,d+t*v}),
                                     index(n-u,n-d,1-z,1-v)};
            }
        }
    }

    void verify() const {
        vector<int> p(size), work(size);
        // Find a candidate. No correctness claim depends on convergence.
        for (int pass=0; pass<80; ++pass) {
            std::fill(work.begin(),work.end(),0);
            for (int i=0; i<size; ++i) {
                int j=row[i].corner, l=swap_inputs(j);
                work[j]=max(work[j],p[i]);
                work[l]=max(work[l],p[i]);
            }
            bool changed=false;
            for (int i=size-1; i>=0; --i) {
                int &x=work[i];
                if (i%m<n) x=max(x,work[i+1]);
                if ((i%plane)/m<n) x=max(x,work[i+m]);
                if ((i/plane)%2==0) x=max(x,work[i+plane]);
                if (i<2*plane) x=max(x,work[i+2*plane]);
                int y=max(0,x+row[i].loss);
                changed|=(y!=p[i]);
                p[i]=y;
            }
            if (!changed) break;
        }
        // Verify directly. Compute the minimum slack over each lower box.
        for (int i=0; i<size; ++i) {
            assert(p[i]==p[swap_inputs(i)]);
            assert(max(0,row[i].loss)<=p[i] && p[i]<=row[i].ceiling);
            int &x=work[i];
            x=p[i]-row[i].loss;
            if (i%m>0) x=min(x,work[i-1]);
            if ((i%plane)/m>0) x=min(x,work[i-m]);
            if ((i/plane)%2) x=min(x,work[i-plane]);
            if (i>=2*plane) x=min(x,work[i-2*plane]);
        }
        for (int i=0; i<size; ++i) {
            int j=row[i].corner;
            assert(p[i]<=work[j] && p[i]<=work[swap_inputs(j)]);
        }
    }
};

int main() {
    int count=0;
    std::string line;
    while (std::getline(std::cin,line)) {
        std::istringstream in(line);
        int P,h,step,t;
        assert(in>>P>>h>>step);
        assert(11<=P && P<=67 && 1<=h && h<=20 && 0<step && step<10);
        for (int a=2; a*a<=P; ++a) assert(P%a);
        int n=P*h, k=h;
        assert(n<=250);
        while (in>>t) {
            k+=step;
            assert(h<k && k<n && 0<t && t<n);
            Table(P,h,k,t).verify();
            ++count;
        }
        assert(in.eof() && k>h);
        std::cout<<"P="<<P<<"  grid="<<n<<"  checked "<<(k-h)/step<<" potentials\n";
    }
    std::cout<<"Verified "<<count<<" potentials.\n";
}
