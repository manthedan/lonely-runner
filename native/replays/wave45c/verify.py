from fractions import Fraction as F
from pathlib import Path
N = Path(__file__).resolve().parents[2]
if not (N / "oracle.py").exists():
    N = Path(__file__).resolve().parents[1] / "repo_ref/native"

def check(ok, info):
    if not ok:
        raise ValueError(info)

def frames():
    bc_text = (N / "oracle.py").read_text().split("def binary_contact():")[1]
    signed = bc_text.split('"""')[3]
    for line in signed.splitlines():
        key, *args = line.split()
        i, *p, a, b, w = map(int, args)
        check(w > 0, "positive weight")
        if key == "Q":
            k_top = 2 if i < 7 else 3
            images = [(j, 0, j * i, j * (i + 1)) for j in range(1, k_top + 1)]
        elif key == "D":
            num, den = p
            images = [
                (j, -k, j * i, j * (i + 1))
                for j in range(1, 70 // i + 1)
                for k in range(j + 1)
                if j * i < 70 and 28 * abs(j * num - k * den) < (i + 1) * den
            ]
        else:
            h, s = p
            pairs = (
                [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
                if i < 56
                else [(j, k) for j in (1, 2) for k in range(-2, 2)]
            )
            images = [
                (j, k, j * h + k * i, j * (h + s) + k * (i + 1)) for j, k in pairs
            ]
        yield key, [((j * a + k * b) % 2, F(l, 28), F(r, 28)) for j, k, l, r in images]


def bin_weights(e, l, r, m):
    l, r = sorted([l * m, r * m])
    for v in range(l // 1, -(-r // 1)):
        idx = max(v, -1 - v)
        if idx < 9 * m // 4:
            yield 2 * idx + e, (min(r, v + 1) - max(l, v)) / (r - l)


def w34b_rows():
    raw = (
        (N / "replays" / "wave34b" / "verify.py")
        .read_text()
        .split('ROWS="""')[1]
        .split('"""')[0]
        .strip()
    )
    p_rows, om_rows = [], []
    for line in raw.splitlines():
        key, *args = line.split()
        if key == "P":
            i, _ = map(int, args)
            p_rows.append(i)
        else:
            l, u, v, w, a, b, _ = map(int, args)
            om_rows.append(
                (
                    key,
                    [
                        (e, F(x0, 16), F(x1, 16))
                        for e, x0, x1 in [(a, l, u), (b, v, w), ((a + b) % 2, l + v, u + w)]
                    ],
                )
            )
    return p_rows, om_rows


OLD = (
    "101100101111001110011110111101110011110010011111000111001100000011110000010011110011110001000000111111000000111100000011000000001010000010000000110000110000000011110000000011111100111111111111000000000010111111111111000100111001000000000000000000000000",
    "101100101101011010011100110101110011110010011111000111001100110100110100000011110011110001000000111111000000111001000000000000010000100000010001001000010100000100010001001000111000100000111111111111111111111111111111111111111000000000000000000000000000",
)
NEW = (
    "110011110011000011111010111111110000000010110011000011000011110011111111111111110011000111110000111111111010111100000000000000001001000000000110000000110000001111110000111111000000000011111111000000000001001000110011110000001000000000000000000000000000",
    "010010110111000011111010110110010000000011110011000011000101110100010100000011110011000111110000111111111010111100000000000100110000001100000001001000010100000100000011111000111000110001111111111111111111111111111111111111111000000000000000000000000000",
)

import sys
sys.path.insert(0, str(N))
from oracle import verify_lp_dual_exact

HEIGHTS = (F(9,4), F(11,5), F(17,8), F(19,9), F(21,10), F(41,20))

def triple(i,j,a,b):
    s = 2*(i+j)+(a+b)%2
    return (2*i+a, 2*j+b, s, s+2)

def audit(mask):
    z = [int(x) for pair in zip(*mask) for x in pair]
    check(len(z)==504 and set(z)=={0,1} and sum(z)==223, "bits")
    check(all(z[373:450:2]), "unit interval")
    check(F(sum(z[:448]),224) > F(78,2695) > F(351,344960), "heavy")
    for c in HEIGHTS:
        check(all(i//2+1<=112*c for i,v in enumerate(z) if v), c)
    # On each sixth-bin all three indices are constant.
    for h in range(672):
        for e in (0,1):
            top = 3 if 336<=h<450 else 2
            check(sum(z[2*(k*h//6)+k*e%2] for k in range(1,top+1))>=1,(h,e))
    p,om = w34b_rows()
    qdl = list(frames())
    check(p==[0,3,4,5,12,13,14,15] and len(om)==49 and len(qdl)==182,"lists")
    for kind,im in qdl+om:
        s = sum(z[j]*w for t in im for j,w in bin_weights(*t,112))
        check(s>=1,kind)
        if kind in ("O","M"):
            check(1526*s>=1500 and 1539*s>=1539,kind)
    check(sum(z[k] for k in triple(70,113,0,1)[:3])>=1,"old failure")
    failures=[]
    count=0
    for i in range(56,84):
        for j in range(100,140):
            for d in (0,1):
                if 2*i+j+d>=252 and i+j+d<224:
                    count+=1
                    x,y,s,t=triple(i,j,0,1)
                    if not z[x]+z[y]+z[s+2*d]:
                        failures.append((i,j,d))
    check(count==1420,"triangle count")
    print("mass",F(sum(z),224),"band",count,"failures",len(failures),failures[:1])
    return z,failures

def main():
    old,fail=audit(OLD)
    check(len(fail)==54 and (68,116,0) in fail,"first cut")
    z,fail=audit(NEW)
    check(not fail,"band")
    pairs=[(80,92),(84,93),(34,184),(37,183),(44,164),(48,156),
           (49,163),(51,150),(54,144),(56,140),(58,136),(62,130),
           (64,158),(70,112),(73,107),(80,94),(81,95)]
    A=[]
    for n,(i,j) in enumerate(pairs):
        check(i<=j and 2*i+j>=252 and i+j+2<=224,"O")
        indices=triple(i,j,int(n>=2),1)
        check(not any(z[h] for h in indices),"empty")
        row=[0]*504
        for h,w in zip(indices,(1,1,F(1,2),F(1,2))):
            row[h]+=w
        A.append(row)
    v=verify_lp_dual_exact(A,[1]*17,[1]*504,[1]*17)
    primal=[0]*504
    for row in A:
        primal[row.index(1)]=1
    check(sum(primal)==v and all(sum(x*y for x,y in zip(row,primal))>=1 for row in A),"primal")
    check(v==17,"dual")
    print("heights", *HEIGHTS, "added >=",v/224,"removed >=",(v-1)/224)

if __name__=="__main__":
    main()
