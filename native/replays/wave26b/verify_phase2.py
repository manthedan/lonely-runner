#!/usr/bin/env python3
"""Finite arithmetic checks. The geometric argument and its cutoff recursion require review."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, prod, isqrt, ceil
from itertools import combinations, product
from hashlib import sha256
import sys
import json
import re
import tempfile
import subprocess
import shutil
import yaml

root = Path(__file__).resolve().parent
base = root / "base_native"
sys.path.insert(0, str(base))
import oracle
import query_graph as graph


def check(condition, message):
    if not condition:
        raise ValueError(message)


def det(A):
    a = [list(row) for row in A]
    sign = last = 1
    for j in range(len(a) - 1):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            sign *= -1
        for i in range(j + 1, len(a)):
            for b in range(j + 1, len(a)):
                x = a[i][b]*a[j][j] - a[i][j]*a[j][b]
                check(x % last == 0, "Bareiss division")
                a[i][b] = x // last
        last = a[j][j]
    return sign*a[-1][-1]


def bands():
    for D in range(2, 16):
        w = range(1-D, D)
        support = {i+j for i in w for j in w if (D-abs(i))*(D-abs(j)) > 0}
        check(support == set(range(2-2*D, 2*D-1)), "squared Fejer support")
    v = (1, 3, 4, 7)
    check(oracle.exact_p_N(v, 5) == 0, "coprime shear line")
    for M in (1, 19, 10**80):
        U = [(a-M, 1) for a in v]
        check(gcd(*(det(p) for p in combinations(U, 2))) == 1, "saturation")
        raw = best = 0
        hidden = []
        for h in product(range(-2, 3), repeat=4):
            a = sum(h[i]*U[i][0] for i in range(4))
            b = sum(h)
            if not (a or b):
                continue
            raw = max(raw, abs(a)+abs(b))
            norm = (abs(a)+abs(b))//gcd(a, b)
            best = max(best, norm)
            if a+M*b == 0:
                hidden.append(norm)
        check(raw == 2*max(sum(abs(x+e) for x, _ in U) for e in (-1, 1)), "image norm")
        check(set(hidden) == {M+1} and best >= M+1, "primitive obstruction")
    # A saturated coordinate-plane cut versus an index-6 presentation.
    W = [(2, -2, 0, 0), (0, 0, 3, -3)]
    minors = [det(p) for p in combinations(list(zip(*W)), 2)]
    check(gcd(*minors) == 6 and sum(x*x for x in minors) == 6**2*4, "index correction")
    for q in range(1, 51):
        for r in range(1, q+1):
            if gcd(q, r) == 1:
                check(q*r-r*q == 0 and abs(q+r) == q+r, "two-coordinate solve")
    print("PASS projected band, shear, saturation")


def prime(a):
    return a >= 2 and all(a % d for d in range(2, isqrt(a)+1))


def sylvester(r):
    return [[(-1)**((i & ((j+1) % r)).bit_count()) for j in range(r)] for i in range(r)]


def core(r, h):
    A = sylvester(r)
    check(all(row[-1] == 1 for row in A), "last column")
    R = r*h*h
    y = [R**i for i in range(r)]
    x = [h*sum(a*b for a,b in zip(row,y)) for row in A]
    v = x+y+[R**r]
    rows = []
    for i in range(r):
        rows.append([int(i == j) for j in range(r)]+[-h*a for a in A[i]]+[0])
    for i in range(r):
        rows.append([h*row[i] for row in A]+[-int(j == i+1) for j in range(r+1)])
    check(min(v)>0 and all(sum(a*b for a,b in zip(row,v)) == 0 for row in rows), "ideal equations")
    check(abs(det([row[:r]+row[r+1:] for row in rows])) == 1, "solve from y1")
    check(abs(det([row[:-1] for row in rows])) == R**r, "large saturated minor")
    return v, rows


def prototype():
    # Small analogue. Prime powers replace Bertrand primes. P covers all AP differences.
    # These changes test the algebra without pretending to reach l>=256.
    r, n = 8, 576
    m, b = n//4, isqrt(n)
    s = m-2*r-2*b-1
    P = lcm(*range(1, b*b+1))
    ps = [i for i in range(8*n-1, 4*n, -1) if prime(i)][:s]
    q = [1]+[p**i for i,p in enumerate(ps, 1)]
    check(len(q) == s+1 and q[-1] > n**8*P, "radix span")
    check(all(x < y < 8*n*x for x,y in zip(q,q[1:])), "radix ratios")

    def digits(value, end):
        a = [0]*end
        rem = abs(value)
        for j in range(end-1, -1, -1):
            a[j], rem = divmod(rem, q[j])
        check(not rem and max(a) <= 8*n, "digit size")
        return [x if value>=0 else -x for x in a]

    for i in range(1, len(q)):
        check(sum(a*b for a,b in zip(digits(q[i], i), q)) == q[i], "q expansion")
    for h in (isqrt(n), n):
        v0, rows = core(r, h)
        Z = v0[-1] + (n+1)*P + (1-v0[-1]) % P
        residues = [(p, (Z*pow(P,-1,p)) % p) for p in ps]
        u = next(t for t in range(n**3-n-3)
                 if all(((-c-t) % p) > b*b for p,c in residues))
        Z += u*P
        check(Z-v0[-1] <= (n**3+1)*P, "avoidance range")
        ap = [Z+j*P for j in range(b*b+1)]
        previous = prod(ap)*P*prod(q)
        v = list(v0)
        v[-1] = Z
        for i in range(2*r):
            if i == r:
                continue
            v[i] += P
            while gcd(v[i], P) != 1 or gcd(v[i], previous) != 1:
                v[i] += 1
            check(v[i]-v0[i]<2*P, "translation fits")
            previous *= v[i]
        piv = set(range(1, b)) | set(range(b, b*b+1, b))
        extra = [j for j in range(1, b*b+1) if j not in piv][:3*m]
        c = v+q[1:]+[P]+[ap[j] for j in sorted(piv)]
        V = c+[ap[j] for j in extra]
        check(len(c)==m and len(V)==n and len(set(V))==n, "dimensions")
        check(all(gcd(x,y)==1 for x,y in combinations(V,2)), "adjusted coprime")
        check(sum(x>n*P for x in V)>2*n//3 and ap[1]-ap[0]==P, "height and anchor")
        check(all(ap[j] == ap[j-j%b]+ap[j%b]-Z for j in extra), "three-support rows")
        # q coordinates, P, and AP pivot equations are unit triangular.
        # Eliminating them leaves the ideal square system on deleting y1.
        for row in rows:
            err = sum(a*b for a,b in zip(row,v))
            a = digits(err,s)
            check(sum(i*j for i,j in zip(a,q)) == err and abs(err)<n**8*P, "repair")
            check(abs(row[r]-a[0])<=10*n, "shared y1")
        check(sum(i*j for i,j in zip(digits(P,s),q)) == P, "P expansion")
    print("PASS finite coprime analogue n=576, m=144, simple rows, unit triangular corrections")


def asymptotic_checks():
    for ell in (256, 257, 512, 1000, 4096):
        r = 1 << ell
        m = 2*r + (512*r+ell-1)//ell
        n = 4*m
        b = isqrt(n-1)+1
        s = m-2*r-2*b-1
        check(n <= 16*r and s*ell >= 500*r, "radix count")
        check(250*r > 6*n+8*n.bit_length() and (b-1)**2 >= 3*m, "extra rows")
        check((b*b+1)*(F(1,4*n)*F(b,b-1)+F(s,n**3)) < 1, "offset sieve")
        check((8*n)**2 + s*(2*b)**2 <= (10*n)**2, "l2 digits")
        check((10*n + isqrt(n)*isqrt(r) + 2)**2 <= (16*n)**2, "Gaussian rows")
        # Bound the sieve using bit lengths instead of building a giant P.
        j = 100*n.bit_length()+1
        check((j+2)*(3*n.bit_length()+1)+4 < 2*n-1 and j>3*n.bit_length()+2, "sieve slack")
    for r in (2,4,8,16,32):
        for h in (3, 4*r, isqrt(4*r)):
            core(r,h)
    print("PASS Hadamard minors and large-parameter integer inequalities")


def covariance_and_shell():
    # Rectangular torus tests, including translations, integrated on exact cells.
    for a,b in combinations(range(1,10),2):
        if gcd(a,b)>1:
            continue
        for w in (1,2,5):
            for shift in (0,3,11):
                Q = 19*a*b
                count = sum((a*j % Q < w*a*b and (b*j-shift*a*b) % Q < 2*a*b) for j in range(Q))
                check(abs(F(count,Q)-F(2*w,19**2))<=F(2,19*b), "conditional grid")
    b = F(1,2**50)
    p = F(1,80)
    check(p/(1+2/p**2)>b and b<F(1,10**14), "line avoidance constants")
    for n in range(64,1000):
        R = F(17,16*n)
        h = ceil(1/(2*R))-1
        check(2*h*R < 1 and 6*(h-16)>=n, "shell threshold")
        check(2*R*F(n,3)*(1+F(2,16))<F(4,5), "half shell")
        check(2*R*F(n,3)*(1+F(4,32))<F(4,5), "missing modulus")
    check(380*2**(32*36)<2**1200, "density")
    eta = F(1, 2**154)
    check(F(19,20)*(1+eta)*F(33,32) < F(99,100), "explicit surplus")
    check(256*(1/(2*(1+eta))-F(1,6)) >= 65, "explicit shell height")
    check(100*134*2**(128*132+1) <= 2**17000, "explicit density")
    print("PASS mixed-direction pair and surplus-shell arithmetic")


def lifts():
    for s in range(1,4):
        N=2*s+2
        m=N-1
        W=list(range(1,s+1))
        Q=N*lcm(*W)
        mu=oracle.exact_p_N(W,N)
        R=[j*m*Q-1 for j in range(1,s+2)]
        check(oracle.exact_p_N([m*w for w in W]+R,N)>=sum(2*mu/(N*m*v) for v in R)>0, "odd")
    for s in (3,4):
        N=2*s+1
        W=[N**i for i in range(s-1)]
        G=[2*w for w in W]
        mu=F(N-2,N)**(s-1)
        check(oracle.exact_p_N(W,N)==mu, "digit avoidance")
        R=W+[N**(s-1),3*N**(s-1)]
        for v in R:
            cost=mu-oracle.exact_p_N(G+[v],N)
            check(cost==mu*(F(1,N-2) if v in W else F(2,N)), "digit cost")
        lower=mu*(1-F(s-1,N-2)-F(4,N))
        check(oracle.exact_p_N(G+R,N)>=lower>0, "even")
    pairs=[(a,b) for a,b in combinations(range(1,9),2) if gcd(a,b)==1 and a*b<9]
    check(len(pairs)==8 and max(oracle.exact_p_N([a,b],5)-F(1,5) for a,b in pairs)==F(1,5), "k=4")
    check(F(4,25)+F(1,27)<F(1,5), "k=4 tail")
    print("PASS both parities and exceptional sizes")


def validate():
    sha = lambda data: sha256(data).hexdigest()
    check(sha((root/'blueprint.md').read_bytes()) == 'bad89e682a73ebabdaf3a73edd149b4242a4f096a36d1ac8a7d08030584cc75a', 'P1 blueprint')
    script = (root/'reproduce.sh').read_bytes()
    suffix = b'python3 -OB verify_phase2.py\n'
    check(script.endswith(suffix) and sha(script[:-len(suffix)]) == 'd9c3749b3eb37c9114da28ffe4ae80520f2ae23cc5b0fda08951fd0f8ab9e906', 'P1 script prefix')
    check(len((root/'blueprint_phase2.md').read_text().splitlines())<=100, 'P2 line cap')
    for name, digest in [('delta_claims.jsonl', '30c20e4824890d2b81c5f527b9546e46b0deb5d7f122c5989f2bc66069cc1bdd'),
                         ('delta_objects.yaml', '6efdff2c6ae7afd0c3fac67cbf58b8c3b83f64d2970fe5fc3c73647af56cdbe7')]:
        check(sha(re.sub(rb'# P2 additions\n.*?# P2 end\n',b'',(root/name).read_bytes(),flags=re.S))==digest if name.endswith('yaml')
              else sha(b''.join((root/name).read_bytes().splitlines(keepends=True)[:21]))==digest, 'P1 prefix '+name)
    cards = [json.loads(line) for line in (root/'delta_claims.jsonl').read_text().splitlines()]
    check(len(cards)>21 and all(c['status']=='PROVED_UNAUDITED' for c in cards[21:]), 'P2 statuses')
    full = yaml.load((base/'objects.yaml').read_text(), Loader=graph.CardLoader)
    delta = yaml.load((root/'delta_objects.yaml').read_text(), Loader=graph.CardLoader)
    for section in full:
        full[section] += delta[section]
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        tmp = Path(tmp)
        shutil.copyfile(base/'query_graph.py', tmp/'query_graph.py')
        (tmp/'objects.yaml').write_text(yaml.safe_dump(full, sort_keys=False))
        (tmp/'claims.jsonl').write_text((base/'claims.jsonl').read_text().rstrip()+'\n'+(root/'delta_claims.jsonl').read_text())
        subprocess.run([sys.executable,'-OB',str(tmp/'query_graph.py'),'--validate'], check=True)


if __name__ == '__main__':
    check(sys.flags.optimize>=1 and sys.dont_write_bytecode, 'use python3 -OB')
    bands()
    asymptotic_checks()
    prototype()
    covariance_and_shell()
    lifts()
    validate()
    print('P2 exact checks passed. Geometric proofs and asymptotic families are not machine-certified.')
