# Two simultaneous prime deficits from exterior reflections

**Step 1 [statement].** Let $`V_n\subset[1,\lfloor9n/4\rfloor]\cap\mathbb Z,\ |V_n|\le n+o(n)`$ and $`p_n=\Pr_{t\in\mathbb R/\mathbb Z}(\min_{v\in V_n}\|vt\|>1/n)\to0`$.
Write $`C=9/4,\ a=1/4,\ P=10^{12},\ \epsilon=10^{-5}`$. Take any weak limit of $`n^{-1}\sum_{v\in V_n}\delta_{(v/n,v)}`$ with density $`0\le f\le1`$ against real length times Haar probability on $`[0,C]\times\widehat{\mathbb Z}`$.
Extend by zero, put $`m(r)=\int f(x,r)dx,\ M=\int m\le1,\ F(x,r)=f(x,r)+f(-x,-r)`$.
Assume Case 1, i.e. no profinite unit $`s`$ has $`\sum_{j\in\mathbb Z}F(x+2j,r+js)=1`$ a.e.
**Then at least two distinct odd primes $`p\le P`$ have $`p\int_{p\mid r}m(r)dr<M-\epsilon`$.** The comparison uses actual mass $`M`$.
Suppose this fails, so outside some one odd prime $`p_0\le P`$ every odd prime through $`P`$ has the reverse weak inequality. All profile claims are a.e.

**Step 2 [OBJ_SPRINT5_REFLECTION_SIEVE].** Set $`k=500`$ for $`p_0=3`$, otherwise $`k=1250`$. For an odd mark $`r`$, let $`L=\sum_{p\mid r}1/p,\ s=\max_{p\mid r}1/p,\ T=L-s`$ with empty values zero. The sum is finite a.s. by its expectation.
Take $`A`$ to require $`p_0\nmid r,\ \sum_{p>P,p\mid r}1/p\le10^{-6}`$, and

```math
k(sT+T^2/2)\le1-L. \tag{1}
```

Deleting divisors preserves all tests. Inequality (1) also improves when any reciprocal is decreased, since $`T`$ is the minimum sum after removing one entry. On $`A`$, $`L^2\le s^2+1/250`$, so $`L<2/5`$ and the sum at primes $`\ge5`$ is below $`21/100`$ (split at $`s=1/3`$).
Write $`\rho(r)=\prod_{p\mid r}(1-1/p)>3/5`$ there and $`Q(r)=\rho(r)^{-1}\int_{(u,r)=1}m(u)du`$.

**Step 3 [2, second order].** Let $`N(u)=\#\{p:p\mid r,\ p\mid u\}`$, with $`r\in A`$ fixed. By Step 1 and $`0\le m\le C`$,

```math
\rho(r)(Q(r)-M)=\int (M-m)N+\int(m-M)(N-1)_+
  \le\epsilon L+10^{-6}+(C-M)(sT+T^2/2).
```

Indeed $`\mathbb E(N-1)_+\le\mathbb E\binom N2\le sT+T^2/2`$. Thus on $`A`$,

```math
Q(r)-1\le\eta:=5/(4k)+\epsilon,
```

using $`M+(C-M)/k\le1+5/(4k)`$ and $`\epsilon L+10^{-6}<\epsilon\rho`$.

**Step 4 [2, simultaneous reflections].** For fixed odd $`q`$ (integer or profinite, $`\rho(q)>0`$), take $`h`$ Haar even conditioned on $`(q,h)=1`$. The following are lower bounds for the probability that the first one, two or three of $`q-h,q-2h,q-4h`$ all lie in $`A`$, also after fixing any positive-probability binary condition on even $`h`$.

```math
\begin{array}{c|c|ccc|c}
  p_0&k&\alpha&\theta&\tau&\eta\\\hline
  3&500&31/60&183/1000&121/1000&251/100000\\
  \ge5&1250&515/1000&88/1000&51/1000&101/100000
\end{array} \tag{2}
```

Indeed at each odd prime not dividing $`q`$, use independent uniform $`h/q\bmod p`$, assigning each reflected divisor to one residue. All three residues are distinct except the first and third at 3. At primes dividing $`q`$, no divisibility occurs, so the all-unit experiment gives a lower bound by deletion. Each tail restriction beyond $`P`$ costs at most $`10^{-6}`$ by Markov.

**Step 5 [4, verify.py sieve].** For independent hits with probabilities $`1/p`$, let $`U_k(J)`$ be the probability of (1) using just primes in $`J`$. With $`J_j=\{p:p\ge j\}`$, exact lower bounds in millionths are

```math
\begin{array}{c|r}
  (500,J_5)&775145\\
  (1250,J_5)&721644\\
  (1250,J_5\setminus\{5\})&815642\\
  (1250,J_5\setminus\{7\})&783957\\
  (1250,J_3\setminus\{5\})&644192\\
  (1250,J_3\setminus\{7\})&616374\\
  (1250,J_3\setminus\{11\})&593555\\
  (1250,J_3)&561440
\end{array}
```

Condition on the smallest hit $`p\le251`$, inserting a hit at 251 when no smaller one occurs. For $`s=1/p`$ take the largest integer $`t`$ allowing $`T=t/20000`$ in (1).
The reverse dynamic program sums hits at larger primes through 20000 with weights $`\lceil20000/p'\rceil`$, dropping totals at least the maximum threshold. At total $`i<t`$, allow fraction $`1-1/(t-i)`$ by Markov, since the remaining expected reciprocal sum is at most $`1/20000`$. Round each mass down at scale $`10^{16}`$, including when mixing over first hits.
For $`p_0=5,7,11`$ the single probability before the tail is $`(1-1/p_0)U_{1250}(J_3\setminus\{p_0\})`$, checked separately. For $`p_0\ge13`$ bound this from below by $`(12/13)U_{1250}(J_3)`$, since deleting any hit preserves (1). For $`p_0=3`$ use $`2U_{500}(J_5)/3`$.

**Step 6 [4–5].** For pairs and triples first require every output to avoid 3, probability $`1/3`$. Also avoid $`p_0\ge5`$ on all $`j`$ outputs at cost factor $`1-j/p_0`$. For (1) on the rest take $`u=U_k(J_5\setminus\{p_0\})`$ and use $`2u-1,3u-2`$ respectively.
For triples when $`p_0=3`$ or $`p_0\ge11`$ replace $`u`$ by $`U_k(J_5)`$ (insert a fresh independent hit experiment at the excluded prime if needed). Improve $`3u-2`$ by the probability of at least two failures, using the following subevent.
Primes 5 and 7 hit distinct outputs, probability $`6/35`$. Require the first of those outputs to take another hit among primes $`[11,b]`$, the second among $`[11,c]`$, with $`(b,c)=(127,83)`$ for $`k=500`$ and $`(313,199)`$ otherwise.
Those thresholds violate (1) even at the largest primes. Conditional probability is $`1-\prod_{11\le p\le b}(1-1/p)-\prod_{11\le p\le c}(1-1/p)+\prod_{11\le p\le b}(1-(1+1_{p\le c})/p)`$. The corrections including $`6/35`$ exceed $`38270,52917`$ millionths respectively. With Step 4 tail losses this verifies (2).

**Step 7 [THM_TOTAL_COPRIME Step 2, THM_RIGHT_CONTACT Step 7, THM_UNIT_PRESSURE Steps 2–5, THM_W62E_TRANSFER Step 14].**
Say a position interval is full if $`f=1`$ on odd marks in $`A`$ there. From positive omitted limit mass on $`A`$ in any open subinterval of $`(2-a,2)`$ or $`(2,2+a)`$, choose omitted odd integer $`q`$ with

```math
\rho(q)>3/5,\qquad |V_n^*(q)|/(n\rho(q))\le 1+\eta+o(1),
  \quad V_n^*(q)=\{v\in V_n:(q,v)=1\}.
```

Use joint convergence of position, mark, totient ratio and coprime mass with limit weighted by $`1-f`$, testing open relaxations of Step 3, then diagonalize. Impose $`o(n)`$ errors at these denominators for the cited shifted and left payment tests whose total failures are $`o(n^2)`$. We may shrink the open intervals toward a support point one stage at a time. Also $`[h]+[2h]\ge1`$ except $`o(n)`$ integers $`0<h<an`$, by the cited pure test, with membership brackets in $`V_n`$.
In a full interval, any indicated reflections from (2) landing there are simultaneously present with at least the stated lower fraction of coprime inputs up to $`o(n)`$ errors. More precisely in an input interval of scaled length $`l`$ with even binary condition of unconditioned Haar mass $`w`$, the count is at least $`n\rho(q)lw`$ times the bound, minus $`o(n)`$.
To prove this truncate $`A`$ to tests on primes through $`K\ge p_0`$, giving cylinders $`A_K\downarrow A`$. CRT and inclusion-exclusion for the other divisors of $`q`$ give the Step 4 law on these cylinders with error $`O_K(2^{\omega(q)})=o(n)`$ for fixed binary cylinders. Truncate high binary valuations with vanishing cost. Any missing reflections in $`A_K`$ cost at most the total missing count there in the interval per map by injectivity, which divided by $`n`$ has limit tending to zero. Use intervals strictly inside the full region, then exhaust it. Moving endpoints approaching its boundary cost $`o(n)`$ extra labels. No multi-label weak independence is required.

**Step 8 [THM_UNIT_PRESSURE (5), THM_UNIT_MEAN, 2–4].** For omitted profile points $`(2-d,r)`$, $`0<d<a,\ r\in A`$, we have

```math
Q(r)-1\ge\tfrac18\int_{2-2d}^2 \mathbb E[f(z,u)\mid (u,r)=1,\ u\equiv r\pmod4]\,dz.
```

In the left strip $`(2-a,2)`$ the integrand is at least $`(2/3)(5/12-21/100)/(1-21/100)`$, since the chance of a ternary unit after conditioning is at least $`2/3`$ and the loss of high-prime inputs is below $`21/100`$. This contradicts Step 3 for $`d\ge1/16`$.
Once full for distances above $`d_0`$, the RHS is at least $`\alpha(\min(2d,a)-d_0)_+/8`$, since conditioning removes potential prime divisors from the test in Step 2. Apply twice with $`(d_0,d_{\min})=(1/16,7/128),(7/128,3/64)`$, each time exceeding $`\eta`$ for $`d\ge d_{\min}`$.

**Step 9 [7–8, THM_UNIT_PRESSURE Steps 2–5].** For a remaining left departure use Step 7 with $`q=2n-D,\ D/n\to d\le3/64`$. On coprime slots $`0<h<q/2`$ set $`z(h)=[h]+[q-h]+[q+h],\ B(h)=(z(h)-1)_+`$.
The unshifted test gives $`z\ge1`$ up to the cited errors. Odd inputs $`h<D`$ already pay $`n\rho(q)d/2-o(n)`$ in $`B`$ on slots $`h,2h,(q-h)/2`$ by the cited odd payment. As $`3q/2>Cn`$, summing $`B`$ leaves at most $`\eta n\rho(q)+o(n)`$ for all unused slots.
Take $`l=(a-d)/4`$, even $`h/n\in(l,2l)`$ with $`4\mid h`$ or $`h>2D`$. Pairs $`h,2h`$ are disjoint and unused by parity, valuation and size. Both $`q-h,q-2h`$ land at distances between $`3/64`$ and $`a`$ up to endpoint errors. When both are present, purity gives $`B(h)+B(2h)\ge1`$.
By (2) and Step 7 the extra price divided by $`n\rho(q)`$ is at least $`\theta(l+\min(l,2l-2d))/4-o(1)`$, exceeding $`\eta`$ even at $`d=3/64`$. Thus the entire left strip is full.

**Step 10 [7, THM_RIGHT_CONTACT, THM_W62E_TRANSFER Step 14].** If there is any right omission mass on $`A`$ within $`(2,2+a)`$, take its first essential support distance $`d\in[0,a)`$, and choose $`q=2n+D,\ D/n\to d`$ as in Step 7. Keep $`0<D<an`$.
With the same slots, put $`N=1_{z=0},\ R(x)=B(x)-N(h)`$ for $`h=x/2`$ on even $`x`$, $`h=(q-x)/2`$ on odd. Folded doubling permutes the slots, so $`\sum R=|V_n^*(q)|-\varphi(q)/2`$. The cited outward-shift classification gives $`R\ge0`$ off even $`x\le2D`$ and odd $`x\le D`$, with $`R\ge-[x]`$ on the latter, up to $`o(n)`$ errors.
Expanding $`B=z-1+N`$ on evens through $`D`$ cancels even $`N`$'s through $`D`$, and the remaining odd costs $`N(x)+[x]\le1`$. The two prefix parities each have $`D\rho(q)/2+o(n)`$ coprime slots. Thus

```math
\sum_{2\mid x,\ x\le D}z(x)+\sum_{2\mid x,\ D<x\le2D}B(x)+\sum_{x>2D}R(x)_+
  \le n\rho(q)(d/2+\eta)+o(n). \tag{3}
```

**Step 11 [2,4,7,9–10].** In (3), use the following disjoint payments. Values below are normalized by $`n\rho(q)`$, ignoring $`o(1)`$ and taking open scaled intervals.
1. The first sum pays $`\alpha d/2`$ by $`[q-x]`$ on the full right interval before departure. Also pair $`x\le D`$ of odd positive binary valuation with $`2x`$. For $`x\le D/2`$, $`[x]+[2x]\ge1`$ pays $`d/6`$. For the rest, $`[x]+B(2x)\ge[q-2x]`$ by purity, paying $`\alpha d/6`$ on the left. The valuation class has Haar mass $`1/3`$.
2. Use $`v`$ of odd positive valuation with $`d<v/n<\min(2d,(a+d)/2)`$. Both $`q-v,q-2v`$ are in the full left range. When present, $`B(v)+R(2v)_+\ge1`$ by purity at $`v`$, since $`N(v)=0`$. This pays $`\theta\min(d,(a-d)/2)/3`$. No earlier $`B`$ has this valuation.
3. For $`h`$ of odd positive valuation with $`2d<h/n<(a+d)/4`$, use $`2h,4h`$. The three reflections $`q-h,q-2h,q-4h`$ in the left strip pay $`R(2h)_++R(4h)_+\ge1`$ when present, by purity at $`2h`$. This pays $`\tau(a-7d)_+/12`$. These slot pairs are disjoint by valuation, and above $`4d`$ while the preceding slots are at most $`4d`$.
All statements allow the moving endpoint errors of Step 7. Subtracting $`d/2`$ yields

```math
\eta\ge (2\alpha-1)d/3+\theta\min(d,(a-d)/2)/3+\tau(a-7d)_+/12.
```

This fails at all breakpoints $`0,1/28,1/12,1/4`$ for both rows of (2), hence everywhere by affinity between them.

**Step 12 [THM_W60A_PRODUCTS (A), 7,9,11].** Thus both strips are full. Use the exterior budget at $`Q=(C,1)`$. Its first two integrals alone are at least $`\alpha a/2+a/6+\alpha a/6`$, by Step 11 item 1 in the profile directly. Indeed $`f(x,t)+f(2x,2t)\ge1`$ for $`x<a`$ by weak transfer of purity. The double map preserves length times Haar onto its image, and $`f(x,t)+f(2x,2t)f(Q-(2x,2t))\ge f(Q-(2x,2t))`$. Each reflected odd mark over the indicated binary class has uniform odd-prime digits. This exceeds $`a/2`$ since $`\alpha>1/2`$, a contradiction.

**Step 13 [1–12, THM_CASE2_ALL_HEIGHT].** Consequently if for every large $`n`$ at most one odd prime $`p\le10^{12}`$ has $`p\#\{v\in V_n:p\mid v\}<|V_n|-10^{-5}n`$, then $`\min_{g=1,2}|V_n\triangle g[1,n]|=o(n)`$. Otherwise extract a limit a positive distance from both grids, necessarily Case 1 by the cited theorem, and transfer the two strict inequalities back on their fixed cylinders.
This leaves the regime of simultaneous deficits open. No conclusion for only the ordinary or indexed tests is asserted. The replay checks constants, finite slot geometry, shifted signs and controls. It does not check the analytic limit arguments.
