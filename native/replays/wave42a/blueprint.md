# Wave 42A · Adversarial Cross-Audit of Wave 41B

Independent zero-Astra audit of `native/replays/wave41b/` (all 6 claims and 1 object). Replay under `python3 -OB`, SHA256 manifest verification, `check_verifier_ast.py`, and `scripts/lint_math.py --check` all passed on Wave 41B; independent exact checks in `wave42a/verify.py` stress-test every inequality omitted by Wave 41B's verifier.

## Verdicts Summary

| Card ID | Audit Verdict | DAG Status | Key Audit Finding |
|---|---|---|---|
| `THM_W41B_LINEAR` | `AUDITED` | `AUDITED` | Constant `128`, Doob coupling, and `k>=2` bound all exact |
| `THM_W41B_HEIGHT` | `AUDITED` | `AUDITED` | `200k^2/M` exact on both `[1,M]` and `[M,2M)` for `M>=k>=16` |
| `THM_W41B_TRIPLES` | `AUDITED` | `AUDITED` | `400N` cutoff, `1/300` measure, exact `N=k` threshold `58<=64` |
| `THM_W41B_SIEVE` | `AUDITED-WITH-REPAIR` | `AUDITED` | Proof repaired: signed `W`, `|int prod U - a^j|`, support weight, non-integer `lambda` |
| `BARRIER_W41B_MOMENTS` | `AUDITED-WITH-REPAIR` | `AUDITED` | Hypothesis repaired: second bound needs `k>=2` (witness `k=1, M=1/2`) |
| `THM_W41B_ENERGY` | `AUDITED-WITH-REPAIR` | `AUDITED` | Proof repaired: `n>k` shell sum, `n`-sum in `d>M`, `[M,2M)` band check |
| `OBJ_W41B_RELATIONS` | `AUDITED` | `audited` | Exact definition consistent across `TRIPLES` and `SIEVE` |

Note: `query_graph.py` schema allows `AUDITED` (not `AUDITED-WITH-REPAIR`) as the JSONL `status`; repairs are recorded in each card's `hypotheses`/`source` and itemized below.

## 1. `THM_W41B_LINEAR` — `AUDITED`

Step 1 [Sequential bound]: At fixed $`t`$, $`D(t)`$ counts population hits on the closed arc $`\|vt\|\le x`$. Sampling $`k`$ speeds without replacement gives avoidance probability $`\prod_{i=0}^{k-1}(M-D-i)/(M-i)\ge(1-D/(M-k+1))_+^k`$ for all $`M\ge k\ge1`$. Convexity of $`u\mapsto u_+^k`$ and $`\int_0^1 D(t)\,dt=Mq`$ (for $`0<q=2x<1`$) yield $`\mathbb E[p(x)]\ge b`$. Boundary points $`\|vt\|=x`$ have measure zero, so strict and closed avoidance measures agree.

Step 2 [Doob coupling]: Exposing a uniform permutation $`(\pi_1,\ldots,\pi_M)`$ one entry at a time, fix prefix $`(\pi_1,\ldots,\pi_{i-1})`$ and two choices $`u,w`$ in the remaining pool. The involution swapping values $`u,w`$ is a bijection between conditional suffix laws. If $`w`$ appears in positions $`i+1,\ldots,k`$, the unordered $`k`$-sets coincide (difference $`0`$); otherwise they differ by one exchange (difference in $`[-q,q]`$). Thus each Doob increment is zero-mean with conditional range width at most $`q`$. Conditional Hoeffding gives $`\mathbb E[e^{-\theta(M_k-M_0)}]\le\exp(k\theta^2 q^2/8)`$; optimizing at $`\theta=4s/(kq^2)`$ gives $`\exp(-2s^2/(kq^2))`$ for all $`s>0`$ (vacuous when $`b-s\le0`$).

Step 3 [Constant `128` and small $`k`$]: With natural log $`\log`$, $`M\ge2k`$, $`k\ge2`$, and $`x=\log k/(32k)`$, we have $`q=\log k/(16k)\le 1/(16e)<1`$ and $`y=Mq/(M-k+1)\le 2q=\log k/(8k)\le 1/(8e)<1/2`$. Using $`\log(1-y)\ge-2y`$ on $`[0,1/2]`$ gives $`\log b\ge -2ky\ge -4kq=-\frac14\log k`$, so $`b\ge k^{-1/4}`$. Taking $`s=k^{-1/4}/2`$ gives

```math
\frac{2s^2}{kq^2}=\frac{2\cdot k^{-1/2}/4}{k\cdot\log^2 k/(256k^2)}=128\frac{\sqrt k}{\log^2 k},
```

which is NOT inverted: its global minimum on $`k\ge2`$ occurs near $`k=e^4\approx54.6`$ with value $`8e^2\approx59.11`$. For small $`k`$, $`kq<k^{-1/4}/2`$ makes failure deterministic zero. For general $`M\ge(1+\eta)k`$ ($`\eta>0`$), $`x=\eta\log k/(16(1+\eta)k)`$ gives $`y\le\log k/(8k)<1/2`$, $`b\ge k^{-1/4}`$, and exponent $`32((1+\eta)/\eta)^2\sqrt k/\log^2 k`$.

## 2. `THM_W41B_HEIGHT` — `AUDITED`

Step 1 [Mean and grid covariance]: For $`k\ge16`$ and $`q=2/k`$, $`\frac d{dk}[k\log(1-2/k)]=\log(1-u)+u/(1-u)>0`$ ($`u=2/k`$), so $`(1-q)^k\ge(7/8)^{16}>1/10`$. For $`v,w\in U`$, reduce by $`\gcd(v,w)`$ to coprime $`a,b`$ with $`h=\max(a,b)`$. Conditioning on the larger phase yields a rotated uniform grid of size $`h`$ for the smaller, with arc discrepancy at most $`1/h`$ for arbitrary (open or closed) arcs of length at most $`q`$, hence $`|\int I_v I_w - q^2|\le q/h`$ including $`v=w`$ ($`h=1`$).

Step 2 [Off-diagonal multiplicity on both populations]: For $`h\ge2`$, there are $`2\phi(h)<2h`$ ordered coprime pairs with $`\max(a,b)=h`$. On $`[1,M]`$, $`\#\{d:dh\in[1,M]\}=\lfloor M/h\rfloor\le 2M/h`$. On $`[M,2M)`$, the half-open interval $`[M/h,2M/h)`$ has length $`L=M/h`$: if $`L\ge1`$ it holds at most $`L+1\le 2L`$ integers; if $`1/2<L<1`$ (i.e. $`M<h<2M`$) it holds at most $`1<2L`$; if $`h\ge2M`$ it holds $`0`$. Thus $`\mathbb E_{v,w}[h^{-2}]\le M^{-1}(1+4\sum_{h\ge2}h^{-2})\le 5/M`$ on both populations for every integer $`M\ge1`$.

Step 3 [$`L^2`$ decomposition, variance, and coupling]: Expanding $`D=C+(g-q)\otimes(g-q)`$ gives cross inner product $`\operatorname{Var}_v(\int I_v(g-q))\ge0`$, so $`\|C\|_2\le\|D\|_2`$ and $`\|g-q\|_2^2\le\|D\|_2`$. Since $`0\le A=(1-g)\otimes(1-g)\le1`$ and $`0\le A+C\le1`$, Taylor expansion yields $`\operatorname{Var}_{\mathrm{iid}}(p)\le k\langle C,f\otimes f\rangle+\binom k2\|C\|_2^2`$. Zero row/column integrals of $`C`$ allow subtracting $`(1-q)^{k-1}`$ from both factors; Lipschitz bound $`k-1`$ and Cauchy-Schwarz give $`k(k-1)^2\|D\|_2^2+\binom k2\|D\|_2^2<k^3\|D\|_2^2\le 20k/M`$. Chebyshev with gap $`1/10-1/50=2/25`$ gives $`3125k/M`$; redraw-on-collision coupling adds $`\binom k2/M`$. Total $`\le(3125/16+1/2)k^2/M<200k^2/M`$ for $`k\ge16`$ (vacuous for $`M\le200k^2`$).

## 3. `THM_W41B_TRIPLES` — `AUDITED`

Step 1 [Shift and combinatorial core]: With $`q=2/N\le 2/5\le 1/2`$, $`f(\delta)=\mathbb E A(\delta)`$ is continuous with $`f(0)=0`$ and circle average $`kq(1-q)>1/3`$, so some shift gives $`\mathbb E A=\mathbb E B=u=1/3`$. Because $`q\le1/2`$, each departure/arrival set is a single arc per speed of length at most $`q`$. Verified identities: $`2(J(X)+J(Y))\ge d(3-d)\ge 2(A+B)-(A)_2-(B)_2-4AB`$ (since $`|A-B|\ge A+B-2AB\iff\min(A,B)(\max(A,B)-1)\ge0`$) and $`P(j)=(j-1)(j-4)(3j-13)=3(j)_3-19(j)_2+52j-52\ge 8J(j)-60\mathbf1_{j=0}`$.

Step 2 [Pair error and Selberg triple bound]: Each pair contributes $`2\lfloor 400N/h\rfloor`$ to every containing triple, and each triple holds $`3`$ pairs, so the unordered pair average of $`\lfloor 400N/h\rfloor`$ is at most $`R_3(400N)/6\le 1/180`$. Using $`1/h\le(1+\lfloor 400N/h\rfloor)/(400N)`$ and $`k(k-1)<N^2`$ yields ordered error $`e=2(181/180)/400`$. Vaaler's Beurling-Selberg majorant $`S_H^+`$ of degree $`\le H=400N`$ satisfies $`S_H^+\ge\mathbf1_{[-x,x]}\ge0`$ with mean $`c_0=q+1/(H+1)<q(1+1/800)`$, hence $`|\widehat{S_H^+}(m)|\le c_0`$. Integrating products over ordered triples retains only relations counted in $`R_3(H)`$, yielding $`\mathbb E(X)_3\le(k)_3q^3(801/800)^3(31/30)`$.

Step 3 [Threshold and examples]: Exact `Fraction` evaluation gives $`\mathrm{margin}-T>60/300`$ for all $`N=k\ge58`$ (so $`k\ge64`$ has strict headroom: $`0.2101>0.2`$) and for all $`N=k+1,k\ge4`$ (since $`T=u(-20+112u-144u^2)`$ peaks on $`u>0`$ at $`7/18>1/5`$, giving $`T\le0`$). For a pair-relation-free initial block of size $`l`$ followed by speeds exceeding $`H`$ times the preceding sum, any triple relation must lie inside the block, giving $`R_3(H)\le((2H+1)^2-1)\binom l3/\binom k3`$.

## 4. `THM_W41B_SIEVE` — `AUDITED-WITH-REPAIR`

Step 1 [Repair 1: Support-size monotonicity of $`R_j`$]: Instead of informal padding, fix any nonzero relation vector of support size $`s\in[1,j]`$. Its average contribution to $`R_j(H)`$ is $`\binom{k-s}{j-s}/\binom kj=(j)_s/(k)_s`$, which is at most $`(m)_s/(k)_s=\binom{k-s}{m-s}/\binom km`$ for $`j\le m\le k`$. Summing over all relations gives $`R_j(H)\le R_m(H)\le\rho`$.

Step 2 [Repair 2: Signed lower polynomial $`W`$ and two-sided $`U`$-integral]: Let $`U=S_H^+`$ and $`W=S_H^-`$ of degree $`\le H=\lceil k/\rho\rceil`$. Note $`W`$ is NOT everywhere nonnegative (e.g. $`\min W<-0.15`$ at $`H=10`$). The telescope still holds verbatim:

```math
0\le\prod_{r=1}^j U_r-\prod_{r=1}^j I_r=\sum_{r=1}^j I_1\cdots I_{r-1}(U_r-I_r)U_{r+1}\cdots U_j\le\sum_{r=1}^j U_1\cdots U_{r-1}(U_r-W_r)U_{r+1}\cdots U_j,
```

since $`0\le I_s\le U_s`$, $`W_r\le I_r`$, and $`U_r-W_r\ge0`$. Moreover, nonzero relation terms in $`\int\prod U_r`$ can be negative, so the lower bound uses $`|\int\prod U_r-a^j|\le\rho a^j`$ (not just the upper bound). With $`a=\int U\le q(1+\rho)`$ and $`\int(U-W)=2/(H+1)\le 2q\rho/\lambda\le q\rho<2q\rho`$, both signs give error at most $`a^j-q^j+\rho a^j+2jq\rho a^{j-1}(1+\rho)\le 5(j+1)\rho q^j`$.

Step 3 [Repair 3: Non-integer $`\lambda\ge2`$]: Wave 41B's verifier only checked integer $`n`$. For arbitrary real $`\lambda\ge2`$, put $`n=\lceil\lambda\rceil\ge2`$ and let $`m`$ be the least odd integer $`\ge12\lambda`$, so $`12\lambda\le m\le 12n+1`$. Thus $`(m+1)\rho\le(12n+2)/(100\cdot32^n)\le1/4`$, $`(1+\rho)^{m+1}\le e^{1/4}<4/3`$, $`5(1+\lambda)e^{3\lambda}\rho\le(n+1)(21/32)^n/20\le1/4`$, and $`\lambda^{m+1}/(m+1)!\le(e/12)^{m+1}\le4^{-12\lambda}\le e^{-2\lambda}/4`$. Combining with odd Bonferroni and $`(1-q)^k\ge e^{-2\lambda}`$ yields $`p(\alpha/k)\ge e^{-2\lambda}/2`$. The pigeonhole digit-sum bound $`\max V\ge((H+1)^m-1)/(mH)`$ is exact.

## 5. `BARRIER_W41B_MOMENTS` — `AUDITED-WITH-REPAIR`

Step 1 [Optimal cubic bounds]: Mass $`2/3,1/3`$ at $`1,4`$ matches Poisson(2) factorial moments through order 3 with zero mass at 0. For $`\mathrm{Bin}(k,2/k)`$, $`k\ge4`$, $`s=1/k\le1/4`$, the masses $`(s-4s^2,2-4s+8s^2,8s-8s^2,1-5s+4s^2)/3`$ at $`0,1,3,4`$ are nonnegative, sum to 1, and match factorial moments through order 3; $`-(j-1)(j-3)(j-4)/12\le\mathbf1_{j=0}`$ attains equality on $`\{0,1,3,4\}`$, proving optimality of $`(k-4)/(3k^2)`$.

Step 2 [Hypothesis repair on common-interval bound]: At $`k=1,M=1/2,V=\{1\},x=1/k=1`$, the bound $`\mathbb E\binom Xr\ge\binom kr/(kM)`$ FAILS for $`r=0`$ ($`1<2`$) and $`r=1`$ ($`1<2`$) because $`1/(2kM)=1>1/2`$ wraps around the circle. Requiring **$`k\ge2`$** forces $`2M\ge k\implies kM\ge k^2/2\ge2>1`$, so $`\{t:\|t\|\le 1/(2kM)\}`$ has exact measure $`1/(kM)`$ without overlap, and $`x=1/k\le1/2`$, making the bound exact for all $`r\ge0`$.

## 6. `THM_W41B_ENERGY` — `AUDITED-WITH-REPAIR`

Step 1 [Upper bound clarifications]: Writing nonzero $`c=n a`$ ($`a`$ primitive, $`d=\max|a_i|`$), for $`d\le M`$ the congruence $`a_1r_1+a_2r_2\equiv0\pmod d`$ has exact kernel size $`d`$ by surjectivity, each class has at most $`2M/d`$ elements, and $`(M)_3\ge M^3/2`$ gives probability $`\le8/(Md)`$. Subcase $`d\le k/n`$ gives $`O(1/(Mkn^2))`$. For $`k/n<d\le M`$, using $`\sum_{a\ne0}w(na)=O(\min(1/n,k/n^2))`$, the shell sum gives $`O(1/(Mkn^2))`$ for $`n\le k`$; for $`n>k`$, $`\sum_{d=1}^M d^{-3}=O(1)`$ (not $`O(n^2/k^2)`$), giving $`O(k/(Mn^4))`$ per $`n`$ and $`O(1/(Mk^2))\ll O(1/(Mk))`$ total. For $`d>M`$, uniqueness gives probability $`O(1/M)`$, and summing over $`n\ge1`$ yields total weight $`\sum_{n\ge1}O(k/(n^2M))\cdot O(n^{-2})=O(k/M)`$, so contribution $`O(k/M^2)\le O(1/(Mk))`$ since $`M\ge k^2`$.

Step 2 [Lower bound band check]: For $`k/4\le d\le k/2`$, $`a,b\in[49d/100,51d/100]`$, and bands $`v\in[L_0+M/5,L_0+3M/10]`$, $`w\in[L_0+7M/10,L_0+4M/5]`$, setting $`z=(av+bw)/d`$ gives $`0.98L_0+0.441M\le z\le1.02L_0+0.561M`$. For both $`[1,M]`$ ($`L_0=1`$) and $`[M,2M)`$ ($`L_0=M`$), $`v_{\max}<z_{\min}\le z_{\max}<w_{\min}`$ and $`z\in U`$. Kernel size is $`\gcd(a,b,d)d\ge d`$ even without primitivity; each band holds $`\gg M/d`$ elements per class (since $`M/(10d)\ge k/5`$), giving probability $`\gg1/(Md)`$ per ordered draw, $`\Theta(k^3)`$ distinct vectors, and weights $`\ge(4/\pi^2)^3 k^{-3}`$ by $`\sin\theta/\theta\ge2/\pi`$ on $`(0,\pi/2]`$. Multiplying by $`\binom k3`$ yields $`\Theta(k^2/M)`$.
