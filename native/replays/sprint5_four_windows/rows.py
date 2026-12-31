"""Independent checks of trial incidence, recovery and packing for fusion/bands.
Invoke from the pinned checkout. Only the native oracle supplies standard quantities.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as O


def need(ok, *args):
    if not ok:
        raise ValueError(args)


def controls():
    need(O.verify_f_kill_mass() and O.verify_g2_barrier_exact(), "barriers")
    O.verify_239_240_exact()
    need(O.unit_charges() == (97, 25, 7376, 83), "near unit")
    need(O.unit_geometry() == (2680, 2493, 5173, 258, 2461), "saturation")
    need(O.exact_L([1,3,4,7])[0] == F(1,5), "1347")
    print("oracle barriers, 239/240, 1347, saturation pass")
    cases = dict(O.CANONICAL_SETS)
    cases['1347'] = ([1,3,4,7],5)
    cases['n22'] = ([1,4,5,6,7,16,25,29,*range(34,48)],22)
    for m in range(1,8):
        cases['3m-'+str(m)] = ([*range(1,m), *range(4*m+1,6*m+1)],3*m)
    for mask in range(4):
        d = {70+2*i for i in range(2) if (mask>>i)&1}
        cases['tight-'+str(mask)] = (sorted({x*(1+(x in d)) for x in range(1,74)}),74)
    print("name n size height_ok upper_even_holes high4 tail P S1 S3 ordinary p")
    for name,(v,n) in cases.items():
        p = O.exact_p_N(v,n)
        ordinary = sum(O.exact_K_at_M(v,n,q) for q in range(1,3*n) if q%n)
        indexed = []
        for j in (0,1,3):
            miss = 0
            shift = F(1,j*n) if j else 0
            for q in range(1,1+(n if j else 2*n)):
                for b in range(q):
                    if gcd(q,b)==1:
                        t = F(b,q) + shift*F(1,q)
                        miss += all(O.dist_to_int(t*x)*n >= 1 for x in v)
            indexed.append(miss)
        info = (sum(2*x>n and x%2==0 and x not in v for x in range(n+1)),
                sum(n<x<=2*n and x%4==0 for x in v),sum(x>2*n for x in v))
        print(name,n,len(v),int(4*max(v)<=9*n),*info,*indexed,ordinary,p)
        if name in ('EX_CONSEC_12','EX_DOUBLES_12'):
            need(sum(indexed)+ordinary+p==0, name)
        if name == 'n22':
            need(sum(indexed)==0 and ordinary==4 and p>0 and all(info), name)
        if name.startswith('tight'):
            need(sum(indexed)==72 and p==ordinary==0, name)


def trial(n,b,q,j,limit,weak=False):
    # Lift the center before reducing the tested time. Keep exact contacts separate.
    u,d = (b*j*n+1,q*j*n) if j else (b,q)
    bound = d if weak else d-1
    ans = set()
    for v in range(1,limit+1):
        a = v*u % d
        if n*a <= bound or n*(d-a) <= bound:
            ans.add(v)
    return ans


def deletion():
    stats = Counter()
    worst = [F(0),F(0)]
    for n in range(3,46):
        H = 9*n//4
        for weak in (False, True):
            paid = Counter()
            for j in ((0,) if weak else (0,1,3)):
                Q = 3*n-1 if weak else n if j else 2*n
                for q in range(1,Q+1):
                    if weak and not q%n:
                        continue
                    counts = Counter()
                    for b in range(q):
                        if gcd(b,q)!=1:
                            continue
                        stats['index'] += 1
                        row = trial(n,b,q,j,H,weak)
                        paid.update(row)
                        for v in row:
                            opts = [i for i in range(-5,6) if not (b*v+i)%q
                                    and (abs(v-i*j*n)<j*q if j else abs(i)*n<=q if weak else abs(i)*n<q)]
                            need(len(opts)==1,n,b,q,j,v,opts)
                            counts[v,opts[0]] += 1
                            stats['weak_hit' if weak else 'strict_hit'] += 1
                        if j:
                            stats['shift_contacts'] += len(trial(n,b,q,j,H,True)-row)
                    for (v,i),c in counts.items():
                        if i:
                            need(c<=abs(i),n,q,v,i,c)
                        else:
                            need(v%q==0,n,q,v)
            for v,c in paid.items():
                # At most 6 per q ordinarily. Indexed nonzero caps 2, 6, 1.
                need(c<=(v+18*n if weak else 3*v+11*n),n,v,c)
                worst[weak] = max(worst[weak],F(c,n))
    print("deletion n=3..45",sorted(stats.items()),"max incidence/n indexed ordinary",*worst)


def eligible(n,x,h):
    return (0 < x < n and n < h < 2*n and gcd(x,h)==1 and
            h!=n+x and 2*h+x!=3*n and h+x!=2*n and (2*x<=n or h>n+x))


def exhaust(n,totals):
    common = {}
    ordinary = {}
    indexed = {}
    small = Counter()
    upper = Counter()
    od_mid = set()
    ix_mid = set()

    def record(tab, x,h,b,q,j,kind):
        need((x,h) not in tab and eligible(n,x,h),n,x,h,b,q,j)
        row = trial(n,b,q,j,2*n,tab is ordinary)
        if tab is common:
            need(row==trial(n,b,q,0,2*n,True),n,x,h,b,q,"contact")
        target = {h,x}
        if h+x<=2*n:
            target.add(h+x)
        if h>n+x:
            target.add(h-x)
        need(row==target,n,x,h,b,q,j,row,target)
        tab[x,h] = row
        totals[kind] += 1

    for q in range(1,3*n):
        for b in range(q):
            if gcd(q,b)!=1:
                continue
            inv = pow(b,-1,q)
            if 3*n < 4*q and q < n:
                for weak in (False,True):
                    need(trial(n,b,q,0,2*n,weak)=={q,2*q},n,b,q)
                upper[q] += 1
                totals['both.upper'] += 1
            if 4*q<n:
                need(trial(n,b,q,3,2*n)=={q,2*q},n,b,q)
                small['i',q] += 1
                totals['S3.small'] += 1
            if 2*q>n and 4*q<3*n and q%2:
                Q = 3*n-1-(3*n-1+inv)%q
                if Q%4==2 and 10*Q>29*n:
                    h = Q-2*q
                    need(h%4==0 and h>n and trial(n,b,q,3,2*n)=={q,2*q,h}, n,q,b,Q)
                    need((q,Q) not in ix_mid,n,q,Q)
                    ix_mid.add((q,Q))
                    totals['S3.middle'] += 1
            if n<2*q and q<n:
                x = q-inv
                h = q+x
                if 2*x<=n and 2*h+x<3*n and n<h and h+x!=2*n:
                    record(indexed,x,h,b,q,1,'S1.row3')
            if n<q<2*n:
                x = inv
                if q>n+x and q+x!=2*n and 2*q+x!=3*n:
                    record(common,x,q,b,q,0,'both.row1')
                h = q-x
                if n<h<n+x and 2*x<=n and 2*h+x>3*n:
                    record(common,x,h,b,q,0,'both.row2')
            if q>2*n:
                x = inv
                if 4*x<n and q>2*n+2*x:
                    need(trial(n,b,q,0,2*n,True)=={x,2*x},n,x,q)
                    small['o',x] += 1
                    totals['ordinary.small'] += 1
                if n<2*x and 4*x<3*n and x%2 and q%4==2 and 10*q>29*n:
                    h = q-2*x
                    need(h%4==0 and h>n and trial(n,b,q,0,2*n,True)=={x,2*x,h},n,q,x)
                    need((x,q) not in od_mid,n,x,q)
                    od_mid.add((x,q))
                    totals['ordinary.middle'] += 1
                h = inv
                x = q-2*h
                if 0<2*x<=n and n<h<n+x and h+x!=2*n:
                    record(ordinary,x,h,b,q,0,'ordinary.row3')

    for x in range(1,n):
        if 4*x<n:
            need(small['i',x]==O.euler_phi(x),n,x)
            need(small['o',x]==sum(gcd(x,q)==1 for q in range(2*n+2*x+1,3*n)),n,x)
        if 4*x>3*n:
            need(upper[x]==O.euler_phi(x),n,x)
    want_mid = {(x,Q) for x in range(1,n,2) if n<2*x and 4*x<3*n
                for Q in range(29*n//10+1,3*n) if Q%4==2 and gcd(Q,x)==1}
    need(od_mid==ix_mid==want_mid,n,'middle')
    need(ordinary==indexed and not (common.keys() & indexed.keys()),n,"common")
    common.update(indexed)
    need(common.keys()=={(x,h) for h in range(n+1,2*n) for x in range(1,n) if eligible(n,x,h)},n,"coverage")
    for x in range(1,n):
        degree = Counter()
        used = set()
        for h in range(n+1,2*n):
            if (x,h) not in common:
                continue
            alts = {v for v in common[x,h] if v!=x and v%4}
            need(alts and min(alts)>n,n,x,h,alts)
            if x%2==0 and 2*x<=n:
                need(all(v%2 for v in alts),n,x,h,alts)
                degree.update(alts)
                if h<n+x or n+3*x<h<n+4*x:
                    need(used.isdisjoint(alts),n,x,h,alts)
                    used.update(alts)
                    totals['even.disjoint'] += 1
            if x%2 and 2*x<=n:
                if not h%4:
                    need(used.isdisjoint(alts) and all(v%2 for v in alts),n,x,h,alts)
                    used.update(alts)
                    totals['odd.disjoint'] += 1
                for k,(ok,v) in enumerate(((h<n+x and h%4==0,h+x),
                                           (h<n+x and not (h+x)%4,h),
                                           (h>2*n-x and h%4==0,h-x),
                                           (h>2*n-x and not (h-x)%4,h))):
                    if ok:
                        need(alts=={v},n,x,h,k,alts)
                        totals['window'+str(k+1)] += 1
            if x%2 and 2*x>n and not (h-x)%4:
                need(alts=={h},n,x,h,alts)
                totals['terminal'] += 1
        need(max(degree.values(),default=0)<=3,n,x,degree)


def boundary():
    # Independent negative controls when the stated clipping/strictness is dropped.
    print("edge mutations")
    for target in ("S3_contact","S1_contact","h=n+x","tail","high4","q=3n"):
        found = False
        for n in range(3,70):
            if found:
                break
            for x in range(1,n):
                if found:
                    break
                if target=="S3_contact" and 4*x<n:
                    b,q,j=pow(1,-1,x),x,3
                    extra = trial(n,b,q,j,2*n,True)-trial(n,b,q,j,2*n)
                    need(3*x in extra,n,x)
                    found = True
                elif target=="q=3n" and 4*x<n and gcd(x,3*n)==1:
                    b,q,j=pow(x,-1,3*n),3*n,0
                    extra = trial(n,b,q,0,2*n,True)-{x,2*x}
                    need(3*x in extra,n,x)
                    found = True
                else:
                    for h in range(n+1,2*n):
                        if gcd(x,h)>1:
                            continue
                        b,q,j = pow(x,-1,h),h,0
                        if target=="h=n+x" and h==n+x:
                            extra = trial(n,b,q,0,2*n)-{x,h,h+x}
                            need(n in extra,n,x,h)
                        elif target=="S1_contact" and eligible(n,x,h) and 2*x<=n and h<n+x and 2*h+x<3*n:
                            b,q,j=pow(-x,-1,h-x),h-x,1
                            extra = trial(n,b,q,j,2*n,True)-trial(n,b,q,j,2*n)
                            if not extra:
                                continue
                        elif target=="tail" and x%2 and 2*x>n and h>n+x and not (h-x)%4:
                            extra = {v for v in trial(n,b,q,0,9*n//4) if v>2*n}
                            if not extra:
                                continue
                        elif target=="high4" and x%2 and 2*x>n and h>n+x and not (h-x)%4:
                            extra = trial(n,b,q,0,2*n)-{x,h}
                            need(extra=={h-x},n,x,h)
                        else:
                            continue
                        found = True
                        break
                if found:
                    print(target,"n x b q j extra",n,x,b,q,j,sorted(extra))
        need(found,target)


if __name__=="__main__":
    controls()
    deletion()
    totals=Counter()
    for size in [*range(3,85),90,96,101,112,120,135,168]:
        exhaust(size,totals)
    print("trials n=3..84,90,96,101,112,120,135,168",sorted(totals.items()))
    boundary()
