"""The modifications to the common high-speed profile for unpaired omissions."""
from math import lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sprint4_profile'))
from ledger import N, H, M, A, O, T, Z, Ledger, mark, label, ceildiv, check

class System(Ledger):
    def base(self):
        def sig(v,s):
            terms=[(j,1) for j in s]+[(v,-4*N)]
            self.row(terms)
            self.row([(j,-c) for j,c in terms])
        sig(A,range(2*N))
        sig(T,range(4*N,4*H))
        sig(O,range(4*N+1,4*H,2))
        sig(Z,[j for j in range(4*N,4*H) if j%4 or j>=8*N])
        self.row([(T,4*N),(A,-4*N)]+[(j,-1) for j in range(2*N,4*N,2)])
        self.row([(A,3)],1)
        self.row([(j,15) for j in range(0,2*N,2)]+[(O,-13*4*N)])
        self.U={(i,p):(self.var(),self.var()) for i in range(3*N//8,3*N//4)
                for p in range(4) if i<N//2 or p%2==0}
        self.row([(Z,4*N),(A,-4*N)]+[(d,-1) for (i,p),(d,k) in self.U.items() if i>=N//2])
        self.row([(O,4*N),(A,-4*N)]+[(d,-1) for (i,p),(d,k) in self.U.items() if i>=N//2 and p==0])
        # The even part of Z contains distinct multiples supplied by unpaired y=2 mod 4.
        self.row([(O,4*N),(Z,-4*N)]+[(d,1) for (i,p),(d,k) in self.U.items() if i>=N//2 and p==2])
        for i in range(N//2,3*N//4):
            d=self.U[i,2][0]
            self.row([(d,1)]+[(label(j,2),-1) for j in range(3*i,min(H,3*i+3))]
                     +[(label(j,0),-1) for j in range(4*i,min(H,4*i+4))])
        for (i,p),(d,k) in self.U.items():
            self.row([(d,1),(k,-1)])
            self.row([(d,1),(label(i,p),-1)])
            self.row([(k,1),(mark(i,p),-1)])
            if i>=N//2:
                self.row([(k,min(i,2*N-2*i-2)),(O,-2*N)])
            self.third(i,p,k)
        for i in range(N):
            s=1 if i<N//2 else -1
            for p in (0,1):
                self.row([(label(i,p),1),(label(i,p+2),1),
                          (label(2*i,2*p),s),(label(2*i+1,2*p),s)]
                         +[(self.U[i,m][0],-1) for m in (p,p+2) if (i,m) in self.U],1+s)
            for p in range(4):
                if i>=N//2 and p%2:
                    continue
                k=mark(i,p)
                self.row([(label(i,p),1),(k,-1)])
                if p%2:
                    self.row([(k,i),(T,-N)])
                    self.row([(k,16 if 3*(i+1)<=N else 15),(Z,-64)])
                else:
                    c=max(i,N//4) if i<N//2 else N-i-1
                    self.row([(k,c),(O,-2*N)])
                self.lines(i,p)

    def third(self,i,p,k):
        for s in (-3,-2,1):
            for j in range(max(N,3*N-3*i),3*N-2*i+1):
                z=j+s
                if not max(N,3*N-3*i-3)<=z<=3*N-2*i-2:
                    continue
                den=lcm(abs(s),abs(s+1))
                for r in range(4):
                    if (p|r)%2==0:
                        continue
                    terms=[(k,den)]
                    for b in (0,1):
                        l,u=sorted((j+b*i,z+b*(i+1)))
                        check(N<=l<u and den%(u-l)==0)
                        terms.extend((label(w,r+b*p),-(den//(u-l))) for w in range(l,min(u,H)))
                    self.row(terms)

    def branch(self,lo,hi,cr):
        """Bounds on O are lo/1000 and hi/1000."""
        self.row([(O,-1000)],-lo)
        self.row([(O,1000)],hi)
        c,r=cr
        self.caps={}
        self.dist=cr[0]
        def cap(i,p,pair,coef):
            limit=ceildiv(hi*2*N*M,1000*coef)
            self.caps[i,p,pair]=limit
            if limit>=M:
                return
            x,w=self.U[i,p] if pair else (label(i,p),mark(i,p))
            self.row([(w,M)],limit)
            self.row([(x,M)],c[limit])
            self.row([(x,M),(w,-r[limit])])
        for i in range(N//2):
            for p in (0,2):
                cap(i,p,False,max(i,N//4))
        for i in range(N//2,3*N//4):
            for p in (0,2):
                cap(i,p,True,min(i,2*(N-1-i)))
                cap(i,p,False,N-1-i)

    def pivot(self,i):
        v=super().pivot(i)
        self.row([(v,i),(T,-N)])
        self.row([(v,16 if 3*(i+1)<=N else 15),(Z,-64)])
        return v

    def restrict(self,i,k,cr):
        super().restrict(i,k,cr)
        if N//4<=i<3*N//8:
            for pair in (True,False):
                js=(2*i,2*i+1)
                l=max(k,*(self.caps[j,2,pair] for j in js))
                if l>=M:continue
                self.row([(label(i,1),M),(label(i,3),M)]+
                    [((self.U[j,2][0] if pair else label(j,2)),M) for j in js],2*cr[0][l])

    def condition(self,pattern,threshold,cr):
        """One flag per upper bin. A star leaves the bin unconstrained."""
        for i,s in enumerate(pattern,N//2):
            if s=='*':
                continue
            k=threshold
            if s=='0':
                for p in (0,2):
                    d,w=self.U[i,p]
                    self.row([(d,M)],cr[0][k])
                    self.row([(d,M),(w,-cr[1][k])])
                    self.row([(w,M)],k)
                    self.caps[i,p,True]=min(k,self.caps[i,p,True])
            else:
                check(s=='1')
                self.row([(O,-2*N*M)],-k*min(i,2*N-2*i-2))
                for j in range(H-i,3*N-2*i-2):
                    for r in (1,3):
                        self.row([(label(j,r),-M)],-k)
                for j in range(max(N,3*N-3*i),3*N-2*i-2):
                    terms=[]
                    for r in (1,3):
                        terms.append((label(j,r),-M))
                        for l in (j+i,j+i+1):
                            if l<H:terms.append((label(l,r),-M))
                    self.row(terms,-2*k)
