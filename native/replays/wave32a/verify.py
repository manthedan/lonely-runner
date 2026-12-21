"""Exact finite checks for W32A. Analytic limit arguments are in blueprint.md."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

root = Path(__file__).resolve().parent


def check(value, reason):
    if not value:
        raise ValueError(reason)


def reject(token):
    raise ValueError("Nonintegral JSON number: " + token)


def read(text):
    return json.loads(text, parse_float=reject, parse_constant=reject)


def baseline():
    base = root / "base_native"
    for line in (root / "inputs/pinned.sha256").read_text().splitlines():
        digest, path = line.split()
        check(sha256((root / path).read_bytes()).hexdigest() == digest, path)
    cards = list(map(read, (base / "claims.jsonl").read_text().splitlines()))
    counts = Counter(c["status"] for c in cards)
    check((len(cards), counts["AUDITED"], counts["DOUBLE_AUDITED"]) == (649, 305, 185), "baseline")
    print("674f37db: 649 claims, 305 AUDITED, 185 DOUBLE_AUDITED")


def ledger():
    gap = F(1, 10**14)
    cutoff = F(1, 2) - F(1, 5 * 10**28)
    check(2 * (1 - cutoff) < 1 + gap**2 / 2, "anchor vs residual budget")
    check(F(1, 2) < F(211, 400), "gain radius")
    c, a, r = F(2, 5), F(3, 5), F(1, 1000)
    # zeta(2) < sum through 4 plus the integral from 4
    upper = sum(F(1, j*j) for j in range(1, 5)) + F(1, 4)
    check(2*c < 1 and upper < 1+2*c, "conditional excess")
    for gap_x, u in [(F(1, 2), 0), (F(1, 5), 0), (F(1, 5), 6)]:
        x = F(1, 25)
        lo, hi = gap_x-2*r, gap_x+2*r
        dz = u*hi + F(2, 100)
        check(x > r and x+gap_x+r < a, "affine support")
        check(hi+c*dz < 1, "determinant")
        check((lo > c or u*lo-F(2, 100) > 1) == bool(u or gap_x > c), "primitive miss")
        if not u and gap_x < c:
            check(hi < c and dz < 1, "forced hit")
    print("Anchor margin and affine conditioning boxes verified")


def words():
    data = read((root / "inputs/word_certificate.json").read_text())
    D, rows = data["denominator"], data["weights"]
    q, a, B = 24, 14, 216
    h = [3,3,4,4,4,5,5,5,6,6,6,6,6,6,6,6,5,5,5,4,4,4,3,3]
    alphabet = "0123456789abcdefghijklmnopqrstuvwxyzAB"
    P = set(range(a-q//2, a))
    Q = {q-1-i for i in range(q) if i not in P}
    check(D > 0 and len(rows) == 514 and len({w for w,_ in rows}) == 514, "word basis")
    labels, left, right, U, V = (Counter() for _ in range(5))
    nonconsecutive = 0
    for code, w in rows:
        sites = [alphabet.index(code[0])]
        check(w > 0, "positive weights")
        for ch in code[1:]:
            k = alphabet.index(ch)
            check(1 <= k < q+a, "internal gaps")
            sites.append(sites[-1]+k)
        for s in (sites, [B-1-i for i in reversed(sites)]):
            check(0 <= s[0] < q <= s[1] and s[-2] < B-q <= s[-1] < B, "endpoints")
            l, t = int(s[0] in P), int(s[-1]-(B-q) in Q)
            labels[l,t] += w
            for i in s:
                left[l,i] += w
                right[t,i] += w
            for i,j in combinations(s, 2):
                U[j-i] += w
                if j-i == 37 and any(i < x < j for x in s):
                    nonconsecutive += w
    for l,t in product(range(2), repeat=2):
        check(labels[l,t]*4 == D*q*q, "labels")
    for bit,i in product(range(2),range(B)):
        check(left[bit,i] == D*(q//2 if i>=q else q*((i in P)==bit)), "left")
        check(right[bit,i] == D*(q//2 if i<B-q else q*((i-B+q in Q)==bit)), "right")
    for i,j in product(range(B), repeat=2):
        k = B+j-i
        if i >= B-q and j < q:
            if (i-B+q in Q) == (j in P):
                check(k < q+a, "cross gaps")
                V[k] += 2
        else:
            V[k] += 1
            # Such a cross pair at distance 37 also has an intervening point.
            if k == 37:
                nonconsecutive += D
    A = [sum(x*y for x,y in zip(h,h[k:])) for k in range(B)]
    for k in range(B):
        check((U[k]+D*V[k])*A[0] == D*B*(A[0]-A[k]), "lag "+str(k))
    check(A[0] == 570 and A[37] == 0, "autocorrelation")
    p = F(nonconsecutive, D*B)
    check(p == F(13,108), "nonconsecutive fraction")
    print("514 words, 1083 equations plus zero lag, p =", p)
    return p, F(sum(h)**2, q*A[0])


def jitter(p, H):
    e = p/2
    check(2*max(2*e,e/p) <= 1, "endpoint capacities")
    base = (e,1-2*e,e)
    # Categories low, middle, high. Average the unshared edge first.
    def joint(states):
        return [[sum(w*(l,1-l-e,e)[i]*(e,1-e-h,h)[j] for w,l,h in states)
                 for j in range(3)] for i in range(3)]
    adj = joint([(F(1,2),2*e,0),(F(1,2),0,2*e)])
    far = joint([(p,e/p,e/p),(1-p,0,0)])
    check(adj[0][2]==0, "extremes")
    for i,j in product(range(3),repeat=2):
        check((1-p)*adj[i][j]+p*far[i][j]==base[i]*base[j], "pair cancellation")
    k = 10001
    rate = H/(k*(k-1))
    d = (38-e)/24
    target = F(1581,1000)
    check(H == F(19,20) and rate*k*(k-1)==H, "cluster repair")
    check(d*(1+rate*k) < target < F(19,12), "strict intensity improvement")
    check(d == F(8195,5184) and 1-target/2 == F(419,2000), "chart budget")
    print("Exact jitter cancellation, cluster repair and strict upper bound", target)


if __name__ == "__main__":
    baseline()
    ledger()
    jitter(*words())
