// Verify the finite potentials for arbitrary powers of primes from 11 up.
// Input is one or more rows P h k t, without any further parameters.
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
        const int q=P*P*(P<17 ? P : 1), K=(k*q+n-1)/n;
        assert(0<K && K<q);
        vector<short> c(q+K+1);  // 0 <= c[i] < P < 67
        c[0]=1;
        for (int j=1; j<=K; ++j)
            for (int i=j; i>0; --i) {
                int v=c[i]+c[i-1];
                c[i]=v>=P ? v-P : v;
            }
        vector<int> first(q+K+1);
        for (int i=0; i<=q+K; ++i) first[i]=1+(i*n+q-1)/q;
        for (int d=0; d<q; ++d) {
            // Every nonzero at degree d+1 has a nonzero parent at d.
            // Its box is thus covered by a shifted parent. When the
            // rounded value stays flat the unshifted box already suffices.
            int value=(d+1)*n/q;
            if (value>d*n/q) {
                auto record = [&](int a, int b) {
                    if (a<=n && b<=n) coefficient[a*m+b]=value;
                };
                for (int i=0; i<=K+d; ++i) if (c[i]) {
                    int j=K+d-i;
                    record(first[i+1],first[j]);
                    record(first[i],first[j+1]);
                }
            }
            for (int i=K+d+1; i>0; --i) {
                int v=c[i]-c[i-1];
                c[i]=v<0 ? v+P : v;
            }
        }
        for (int a=1; a<=n; ++a) for (int b=1; b<=n; ++b) {
            int i=a*m+b;
            coefficient[i]=max({coefficient[i],coefficient[i-1],coefficient[i-m]});
        }
    }

    Table(int base, int grid, int forbidden, int weight)
          : P(base), h(grid), n(P*h), k(forbidden), t(weight),
            m(n+1), plane(m*m), size(4*plane), coefficient(plane), row(size) {
        if (P<67) polynomial();
        for (int a=0; a<=n; ++a) for (int b=0; b<=n; ++b) {
            int u=b>k ? a : max(0, a-min(k,k+h+1-b));
            int v=(a+b>n+k);
            int d=v ? n : max({0,a-k-1,b-k-1,a+b-k-2*h-1,coefficient[a*m+b]});
            if (P<67) {
                // Extra bounds when the prime equals the group base.
                if (a && b && !v)
                    d=max(d, h*((a-1)/h+(b-1)/h)-k);
                if (b<=k) {
                    int B=max(b-1,0);
                    int loss=min(k, max(k+(h+P-1)/P-B,h*((k-1)/h-B/h)));
                    u=max(0,a-loss);
                }
            }
            assert(0<=u && u<=n && 0<=d && d<=n);
            for (int f=0; f<2; ++f) for (int g=0; g<2; ++g) {
                int z=(b>k ? f : 0);
                row[index(a,b,f,g)]={a+b-n+(f+g-1)*t, min({a+t*f,b+t*g,d+t*v}),
                                     index(n-u,n-d,1-z,1-v)};
            }
        }
    }

    vector<int> candidate() const {
        // The corner scatter includes both orientations, so the closure
        // and candidate are symmetric. Store only a<=b, with flags adjacent.
        auto fold = [&](int j) {
            int a=j%plane/m, b=j%m;
            if (a>b) j=swap_inputs(j);
            return 4*(j%plane)+j/plane;
        };
        struct Corners { int direct[2], reverse[2]; };
        vector<Corners> dest(plane);
        for (int a=0; a<=n; ++a) for (int b=a; b<=n; ++b)
            for (int f=0; f<2; ++f) {
                // The destination does not depend on the second flag.
                dest[a*m+b].direct[f]=fold(row[index(a,b,f,0)].corner);
                dest[a*m+b].reverse[f]=fold(row[index(b,a,f,0)].corner);
            }
        vector<int> box(size);
        // Relax in place. Starting at zero, every update only increases
        // a lower bound; the full verification below is independent of
        // both update order and convergence.
        for (int pass=0; pass<80; ++pass) {
            bool changed=false;
            for (int a=n; a>=0; --a) for (int b=n; b>=a; --b) {
                int i=a*m+b;
                int *x=&box[4*i];
                for (int j=0; j<4; ++j) {
                    if (b<n) x[j]=max(x[j],x[4+j]);
                    if (a<b) x[j]=max(x[j],x[4*m+j]);
                }
                // Across the diagonal the two neighboring boxes are
                // transposes. A diagonal seed also implies its transpose.
                if (a==b) x[1]=x[2]=max(x[1],x[2]);
                x[2]=max(x[2],x[3]);
                x[1]=max(x[1],x[3]);
                x[0]=max({x[0],x[1],x[2]});
                int loss=a+b-n;
                int u=x[0]+loss-t, v=x[1]+loss, w=x[2]+loss, z=x[3]+loss+t;
                auto put = [&](int j, int value) {
                    assert(value<=n+t);
                    changed|=box[j]<value;
                    box[j]=max(box[j],value);
                };
                put(dest[i].direct[0],max(u,v));
                put(dest[i].direct[1],max(w,z));
                put(dest[i].reverse[0],max(u,w));
                put(dest[i].reverse[1],max(v,z));
            }
            if (!changed) break;
        }
        vector<int> p(size);
        for (int a=0; a<=n; ++a) for (int b=a; b<=n; ++b)
            for (int f=0; f<2; ++f) for (int g=0; g<2; ++g) {
                int i=index(a,b,f,g);
                p[i]=p[index(b,a,g,f)]=max(0,box[4*(a*m+b)+2*f+g]+row[i].loss);
            }
        return p;
    }

    void verify() const {
        vector<int> p=candidate(), work(size);
        // Verify directly. Compute the minimum slack over each lower box.
        for (int f=0; f<2; ++f) for (int g=0; g<2; ++g)
            for (int a=0; a<=n; ++a) for (int b=0; b<=n; ++b) {
                int i=index(a,b,f,g);
                assert(p[i]==p[index(b,a,g,f)]);
                assert(max(0,row[i].loss)<=p[i] && p[i]<=row[i].ceiling);
                int &x=work[i];
                x=p[i]-row[i].loss;
                if (b) x=min(x,work[i-1]);
                if (a) x=min(x,work[i-m]);
                if (g) x=min(x,work[i-plane]);
                if (f) x=min(x,work[i-2*plane]);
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
        int P,h,k,t;
        assert(in>>P>>h>>k>>t);
        assert(11<=P && P<=263 && 1<=h && h<=39);
        for (int a=2; a*a<=P; ++a) assert(P%a);
        int n=P*h;
        assert(n<=510 && h<k && k<n && 0<t && t<n);
        Table(P,h,k,t).verify();
        ++count;
    }
    std::cout<<"Verified "<<count<<" rounded potentials.\n";
}
