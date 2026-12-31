# Applications and limits of the window proposal

These steps continue the [earlier argument](blueprint.md) and have no independent review.

### What transfers to actual integer races?

**Step 24 [2–3].** Let V consist of QW and the m outsiders, with N−1 distinct positive speeds in total. If the strict base set E={x∈I: min_{w∈W} ‖wx‖>1/N} has length exceeding the bound on |F∩I|, then V has a strict time. In fact strict length upstairs is at least |E∖F|/Q by the change of variables, regardless of component count. For ordinary weak clearance at an individual x it suffices that W clears weakly there and x passes the pointwise tests. A first failure with this split must have its whole weak base set inside F.

**Step 24b [2,24, thin transfer].** For a concrete application let 4|J, N=J³, m=⌊J^{3/2}⌋. Take W consisting of N³ and the first N−2−m positive integers in residues [J²/4,3J²/4] mod J². Add **arbitrary** m distinct outsiders of rank at most two to QW. In the interval I centered at 1/J² of length 1/N retain its concentric subinterval of length 1/(8J⁴) and remove hits of N³. For large J the remaining E clears W because the other speeds are ≤3N and their distances at the center are ≥1/4. The cut traverses J⁵/8 full periods, so |E|=(1−2/N)/(8J⁴) and no component is longer than N^{−3}. Step 2 loses o(|E|) since B grows at most as a fixed power of log N. Almost every x of E therefore lifts in the asymptotic sense. On the narrow subinterval itself S1's rank-two budget only reaches J^{4/3−ε} up to constants. The relative uniform-lift price is separate ([L1–2](length.md)).

**Step 25 [24, obstruction].** Let N be odd, 2≤m≤N/4, Q=2, W=[1,N−m−1] and outsiders 1 and N−2j for 1≤j<m. These form a primitive ordinary race. The first strict component of W is

```math
(1/N,(N-1)/(N(N-m-1))),\qquad |E|=m/(N(N-m-1)).
```

Lift 0 fails strictly there because x/2<1/N. On lift 1 each odd v=N−2j blocks strictly on ((N−2)/(Nv),(N+2)/(Nv)). These intervals overlap since consecutive v,v−2 have 2v>N+2, start at 1/N and extend past the upper endpoint (cross-product difference m(N−4)>0). Thus even weak lifting fails on this entire component. A window starting at 1/N of length s≤1/N loses at least min(s,m/N²) in length. Yet t=1/N clears the whole race weakly since no speed is divisible by N.

**Step 25b [24, all orders exactly six].** Let m≥24 be a multiple of 24, N≡1 mod 6 with N≥8m, d=m/8, q=N−m, Q=6 and W=[1,N−m−2]∪{N−d−1}. Use outsider 1 and every integer v≡1 mod 6 in

```math
[j(N-m/6)-3,jN+3],\qquad 1\le j\le 5.
```

This takes ≤11+15m/36≤m outsiders. Pad with distinct 1+6iq for positive i. The first strict component is (1/N,(N−1)/(N(N−d−1))), of length d/(N(N−d−1)). On it y=1/x lies between N−m/6 and N. Lift 0 is blocked by 1. For 1≤k≤5 take j=6−k and the nearest v≡1 mod 6 to jy. Then vk+j=0 mod 6 and |vx−j|≤3/y<6/N. This blocks every lift strictly. Yet t=1/q clears the primitive full race strictly. Indeed (q,6)=1, no w is a multiple of q, and each displayed interval lies strictly between jq and (j+1)q.

**Step 26 [24, genuine isolated base].** For odd N≥9, use Q=2, m=2, W=[1,N−4]∪{N−1}. At x=1/N all W clear weakly and 1,N−1 force opposite slopes, isolating x in the weak base set. Outsiders 1,N block both lifts strictly (distances 1/(2N),0). Replacing N by 3 permits a weak lift at k=1. Both lists have a strict time elsewhere at 1/(N−2). Positive length does not characterize equality and an averaged estimate does not control this atom.

**Step 27 [scope].** No claim of sharpness of Step 3 for actual blocking, or of closing [the majority problem](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/native/blueprints/wave77c.md). There is no argument here that arbitrary exteriors supply sufficient local length. For quantitative recovery and the need to change [W4](../../chair/interval/blueprint.md)'s cutoff on thin pieces see [L1–12](length.md). Proof dependencies are elementary calculations here and [audit §2](audit.md). Steps 6–7,13,15 adapt the chair's S2–5 and S9. The energy, order selection, and bounds above require independent review.

**Step 28 [controls].** [verify.py](verify.py) uses the same exact oracle in the original and refreshed sprint exports. It checks conditional laws, the projected count and likelihood calculations, tuple extension up to third moments including overlaps of prime powers, components and isolated points, and finite analogues of C6–8 and L9–12. The C example tests the core without adding padding or enumerating W. These tests do not verify asymptotics. Use the strict AST checker on verify.py and run twice with python3 -OB -S, comparing to [results.txt](results.txt).
