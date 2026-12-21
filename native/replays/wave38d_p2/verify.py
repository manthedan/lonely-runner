"""Exact mass packing and finite LP barrier. Run with python3 -OB."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = HERE.parent.parent if (HERE.parent.parent/'oracle.py').exists() else HERE.parent/'repo_ref/native'
sys.path.insert(0,str(N))
import oracle

SCALE = 10**40

# Audited Wave 36B lower DP, reproduced for standalone replay.
def check(ok, info):
    if not ok:
        raise ValueError(info)


def odd_primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\0\0"
    i = 2
    while i * i <= n:
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return [p for p in range(3, n + 1) if sieve[p]]


PRIMES = odd_primes(10 ** 6)


def tail_bound(p2):
    """Upper bound for sum over primes p > p2 of 1/p^2 (integer ceilings, then 1/m^2 tail)."""
    unit = 10 ** 24
    total = sum(-(-unit // (p * p)) for p in PRIMES if p > p2)
    return F(total, unit) + F(1, PRIMES[-1])


def g_lower(tau, k_res, p2):
    """Lower bound for G(tau) = Haar{rho(r) > 1 - tau | r odd}.
    Sufficient event: sum_{p | r} 1/p < tau.  Weights ceil(K/p), floors in the DP, Markov tail."""
    bins = -((-k_res * tau.numerator) // tau.denominator)      # k with k/K < tau
    dp = [0] * bins
    dp[0] = SCALE
    for p in PRIMES:
        if p > p2:
            break
        w = -(-k_res // p)
        if w >= bins:
            dp = [x * (p - 1) // p for x in dp]
        else:
            dp = [dp[k] * (p - 1) // p + (dp[k - w] // p if k >= w else 0) for k in range(bins)]
    t = tail_bound(p2)
    total = F(0)
    for k, x in enumerate(dp):
        room = tau - F(k, k_res)
        if x and room > t:
            total += x * (1 - t / room)
    return total / SCALE


def frames():
    signed=(N/'oracle.py').read_text().split('def binary_contact():')[1].split('"""')[3]
    m,H=28,70
    for line in signed.splitlines():
        key,*args=line.split()
        i,*p,a,b,w=map(int,args)
        images=[]
        if key=='Q':
            K=2 if i<7 else 3
            images=[(j,0,j*i,j*(i+1)) for j in range(1,K+1)]
        elif key=='D':
            n,d=p
            images=[(j,-k,j*i,j*(i+1)) for j in range(1,70//i+1) for k in range(j+1) if j*i<70 and 28*abs(j*n-k*d)<(i+1)*d]
        else:
            h,s=p
            pairs=[(0,1),(0,2)]+[(1,k) for k in range(-3,4)] if i<56 else [(j,k) for j in (1,2) for k in range(-2,2)]
            images=[(j,k,j*h+k*i,j*(h+s)+k*(i+1)) for j,k in pairs]
        yield [((j*a+k*b)%2,F(l,28),F(r,28)) for j,k,l,r in images]
def bins(e,l,r,m):
    l,r=sorted([l*m,r*m])
    for v in range(l//1,-(-r//1)):
        i=max(v,-1-v)
        if i<9*m//4:
            yield 2*i+e,(min(r,v+1)-max(l,v))/(r-l)
def pack():
    for line in (N/'replays/wave34b/verify.py').read_text().split('ROWS="""')[1].split('"""')[0].strip().splitlines():
        key,*args=line.split()
        if key=='P':continue
        l,u,v,w,a,b,_=map(int,args)
        yield [(e,F(i,16),F(j,16)) for e,i,j in [(a,l,u),(b,v,w),((a+b)%2,l+v,u+w)]]
def price():
    low = F(3, 16) / (1 - F(1, 4))
    mid = F(1, 4) / 2 - F(1, 6) / 8
    paid = low + mid + F(1, 4)
    check(paid == F(29, 48) and 8*(1-paid) == F(19, 6), "packing")
    # Image boxes on the common refinement at 1/48. Low union bounded by (0,3/4)
    # with only even output above 3/8. Middle weights use the worst possible
    # window (3/2,2). Multiplication by 3 swaps the two odd classes.
    for target in (1, 3):
        for out in range(108):
            for mark in range(24):
                load = F(int(out < 18 or (out < 36 and mark%2 == 0)))
                load += int(36 <= out < 48 or (72 <= out < 96 and mark%2 == 0))
                for j in range(1, 5):
                    if 24*j <= out < 36*j and mark%j == 0 and (mark//j)%2:
                        load += F(1, 2) if out < 32*j and (3*(mark//j))%4 == target else 1
                cap = F(1, 2) if 72 <= out < 96 and mark%4 == target else 1
                check(load <= cap, (out, mark, load))
    for a,b in [(252,310),(310,327),(327,331),(331,334)]:
        bound = g_lower(F(3*a,19000),18000,4000)
        print(a, bound*10**6//1)
        check(bound > min(F(b,1000),F(1,3)), "new band")


def witness():
    mask = json.loads((HERE/'mask.json').read_text())
    check(len(mask)==2 and all(len(row)==252 for row in mask), "shape")
    z = [F(v,1000) for pair in zip(*mask) for v in pair]
    check(all(0<=v<=1 for v in z), "range")
    check(z[0]==z[1]==1 and all(z[2*i+1]==1 for i in range(186,225)), "full")
    for i in range(112):
        if 42<=i<84:
            check(z[2*i+1]==1, "middle odd")
        else:
            for e in range(2):
                for j in range(2):
                    check(z[2*i+e]+z[4*i+2*j]>=1, "pure")
    check(z[450]==z[451]==0, "free bin")
    mass=(sum(z)+F(2,3))/224
    check(mass<1 and sum(z[:448])/224>F(78,2695)>F(351,344960), "mass and heavy")
    for rows,n in [(list(frames()),182),(list(pack()),49)]:
        check(len(rows)==n,(len(rows),n))
        vals=[sum(z[i]*w for t in f for i,w in bins(*t,112)) for f in rows]
        check(min(vals)>=1, ("LP",min(vals)))
        print(n,"row minimum",min(vals))
    check(sum(map(len,frames()))==1139, "images")
    check(2*70+113>252 and 70+2*113>252 and 184<224, "O geometry")
    check(z[140]+z[227]+z[367]==0, "pointwise separation")
    print("mass",mass)


def graph():
    with tempfile.TemporaryDirectory() as d:
        base=Path(d)/'native'
        shutil.copytree(N,base)
        claims=base/'claims.jsonl'
        rows={c['id']:c for c in map(json.loads,claims.read_text().splitlines())}
        obj=base/'objects.yaml'
        data=json.loads(obj.read_text())
        for wave in (HERE.parent/'wave38d',HERE):
            if not (wave/'delta_claims.jsonl').is_file():
                continue
            for c in map(json.loads,(wave/'delta_claims.jsonl').read_text().splitlines()):
                rows[c['id']]=c
            for k,values in json.loads((wave/'delta_objects.yaml').read_text()).items():
                ids={v['id'] for v in values}
                data[k]=[v for v in data[k] if v['id'] not in ids]+values
            dest=base/'replays'/wave.name
            dest.mkdir(parents=True,exist_ok=True)
            for file in ('blueprint.md','reproduce.sh'):
                shutil.copy(wave/file,dest/file)
        claims.write_text(''.join(json.dumps(c,ensure_ascii=False)+'\n' for c in rows.values()))
        obj.write_text(json.dumps(data,ensure_ascii=False))
        subprocess.run([sys.executable,'-OB','query_graph.py','--validate','--assurance'],
                       cwd=base,check=True)


if __name__=='__main__':
    check(oracle.exact_p_N(list(range(1,13)),12)==0, "oracle")
    price()
    witness()
    graph()
    for name,digest in json.loads((HERE/'manifest.json').read_text())['files'].items():
        check(hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name)
    print("Wave 38D Phase 2 OK")
