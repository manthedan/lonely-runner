# Reciprocal-height averages of adelic convolutions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Use Lebesgue measure at infinity and give $`\mathbb Z_p`$ measure one at every prime. Write $`\mathbb A`$ for the adeles of $`\mathbb Q`$, with this product Haar measure. In dimension $`d\ge4`$, for all nonnegative $`f_i\in L^{3/2}(\mathbb A^d)`$,

```math
\sum_{\substack{a,b,c\ge1\\\gcd(a,b,c)=1}}
  \frac1{\max(a,b,c)}
\int f_1(x)f_2(y) f_3\!\left(\frac{a x+b y}{c}\right)\,dx\,dy
  \le C_d\prod_{i=1}^3\|f_i\|_{3/2}. \tag{1}
```

For $`d\ge8`$ we may take

```math
C_d=200\,000
  \left(\frac{\sqrt3}2\right)^d
\exp(26\cdot 2^{-d/4}).
```

Thus the sum decays exponentially with the dimension on the unit ball. Its exponential rate is sharp. The term $`a=b=c=1`$ alone attains $`(\sqrt3/2)^d`$ there, by taking all three functions proportional to $`e^{-\pi |x_\infty|^2}`$ times the indicator of $`\prod_p\mathbb Z_p^d`$ at the finite places.

One may choose signs separately for each triple, taking one choice per ordered triple. All these assertions allow additional rational coordinates with counting measure, including an arbitrary number of layers indexed by $`\mathbb Q^r`$.

For a [progression lattice application](dependent.md), the dependent part of the third factorial moment of a winning count is at most $`16 C_d m^2`$ when the normalized number of labels is $`m`$. That argument uses only the law of each selected pair separately.

## 1. A transfer principle

Let $`k\ge3`$ and $`q=k/(k-1)`$. Let $`W`$ assign a nonnegative weight to each ordered primitive tuple of $`k`$ positive integers. Primitive means that the gcd of all entries is one. Write $`[x]`$ for the primitive representative of the positive rational ray through $`x\in\mathbb Q_{>0}^k`$. Assume that all nonnegative finitely supported sequences $`h_i`$ on the positive integers satisfy

```math
\sum_{x\in\mathbb Z_{>0}^k} W([x])\prod_{i=1}^k h_i(x_i)
  \le B\prod_{i=1}^k \|h_i\|_{\ell^q}. \tag{2}
```

For each primitive tuple choose a signed representative $`a=(a_i)`$ with the prescribed absolute entries. Let $`|a|`$ denote that absolute tuple. On $`G=\mathbb A^d\times\mathbb Q^r`$, using counting measure on the second factor, put

```math
T_a(f_1,\ldots,f_k)=\int_{G^{k-1}} \prod_{i=1}^k f_i(x_i)
\,dx_1\cdots dx_{k-1},
  \qquad x_k=-\frac1{a_k}\sum_{i<k}a_i x_i.
```

All rational nonzero dilations preserve Haar measure by the product formula, so any variable could be solved for here.

**Theorem.** If $`d>k`$ and $`f_i\in L^q(G)`$ are nonnegative, then

```math
\sum_a W(|a|) T_a(f_1,\ldots,f_k)
  \le B R_k^d \prod_p (1+E_{p,k,d})^k
\prod_{i=1}^k\|f_i\|_q, \tag{3}
```

where

```math
R_k=\frac{q^{(k-1)/2}}{\sqrt k},\qquad
C_{p,k,d}=\frac{2+(k-2)/k^2}{p^{d/(k+1)}-1},\qquad
E_{p,k,d}=\min(C_{p,k,d},\widetilde C_{p,k,d}).
```

Here $`\widetilde C_{p,k,d}`$ is the [explicit series in (4) of the sharper shell estimate](sharper.md#4-summation), of order $`O_k(p^{-d/k})`$. The sum takes precisely the chosen representatives. For reciprocal maximum weight on primitive tuples we have $`B=200\,000`$ uniformly in $`k`$ by the [explicit reduced-height inequality](../gcd-triples/constant.md). At $`s=d/(k+1)\ge2`$,

```math
\sum_p \frac1{p^s-1}\le\frac43\sum_{n\ge2}n^{-s}
  \le\frac43\,2^{-s}(1+2/(s-1))\le 4\cdot 2^{-s}.
```

At $`k=3`$ one has $`R_3=\sqrt3/2`$ and $`4k(2+(k-2)/k^2)=76/3<26`$, giving (1) with the stated constant by using $`E_{p,k,d}\le C_{p,k,d}`$. For $`4\le d<8`$ take $`C_d`$ from (3) with $`k=3`$, $`B=200\,000`$.

We first prove the theorem with $`r=0`$. At a finite prime the key step will be to rearrange each Fourier transform by size separately on each shell. This lets us iterate through the physical coordinates one place at a time. In particular a unit contributed at a prime $`p`$ by the valuation of a coefficient at another prime cannot change any of the rearranged functions.

## 2. One place

Use a place $`v`$ of $`\mathbb Q`$ and put

```math
D_v=|a_k|_v^d\prod_i |a_i|_v^{-d/k}.
```

For test functions on $`\mathbb Q_v^d`$, Fourier inversion gives the local identity

```math
T_{a,v}(f_1,\ldots,f_k)
  =|a_k|_v^d\int\prod_i \widehat f_i(a_i\xi)\,d\xi.
```

Here we take the same integral as in the definition of $`T_a`$, using the single local group. The factor $`|a_k|_v^d`$ comes from changing variables in the inversion of $`f_k`$. We use $`e^{2\pi i x\cdot\xi}`$ over $`\mathbb R`$ and [self-dual measure](shells.md#1-shells-and-measure) over $`\mathbb Q_p`$.

Over $`\mathbb R`$, Hölder and the sharp Hausdorff–Young inequality give

```math
T_{a,\infty}\le D_\infty R_k^d\prod_i\|f_i\|_q.
\tag{4}
```

Indeed [Beckner, *Inequalities in Fourier Analysis*, Theorem 1](https://www1.cmc.edu/pages/faculty/MONeill/Math%20138/papers138/Beckner.pdf#page=5) gives the constant $`(q^{1/q}/k^{1/k})^{d/2}`$ from $`L^q`$ to $`L^k`$, whose $`k`$-th power is $`R_k^d`$. Start with Schwartz functions. For arbitrary nonnegative $`L^q`$ functions take almost everywhere convergent nonnegative smooth approximations and use Fatou. Each projection to $`x_i`$ takes null sets to null preimages by Fubini.

At a prime $`p`$ use locally constant compactly supported functions. Put $`Q=p^d`$, $`U=\mathbb Z_p^d\setminus p\mathbb Z_p^d`$ and $`L=1-Q^{-1}`$. Let $`\Phi_p f(j,t)`$ for $`0<t<L`$ be the decreasing rearrangement with respect to restricted Haar measure on $`U`$ of

```math
u\longmapsto Q^{-j/k}|\widehat f(p^j u)|.
```

The [first shell estimate](shells.md) and its [sharper version](sharper.md) give

```math
\|\Phi_p f\|_{L^k_t(\ell^q_j)}
  \le (1+E_{p,k,d})\|f\|_q. \tag{5}
```

Writing $`m_i=v_p(a_i)`$ we claim

```math
T_{a,p}\le D_p\int_0^L\sum_{j\in\mathbb Z}
\prod_i\Phi_p f_i(j+m_i,t)\,dt. \tag{6}
```

Indeed in the local Fourier identity take absolute values and write $`\xi=p^j u`$ with $`u\in U`$. Each multiplication of $`u`$ by $`p^{-m_i}a_i`$ preserves restricted Haar measure. The integral of the product of the absolute values over $`U`$ is bounded by the integral of the product of their decreasing rearrangements. This follows by integrating the measures of intersections of superlevel sets, which are at most the minimum of the individual measures and equal that minimum for initial intervals. Finally $`d\xi=Q^{-j}du`$ on the shell and

```math
Q^{-j}\prod_i Q^{(j+m_i)/k}=\prod_i |a_i|_p^{-d/k}.
```

This proves (6). Only the indices of the rearranged functions depend on the valuations.

## 3. Successive rearrangements

Fix a finite family of tuples. Take a finite set $`S`$ containing every prime dividing one of their entries. Take the $`f_i`$ to be nonnegative finite sums of indicators of rectangles times constants, with bounded real sides, compact open sides at the primes in $`S`$ and sides $`\mathbb Z_p^d`$ elsewhere. The places outside $`S`$ contribute one to each integral, since all the coefficients are units there.

Fix a tuple. In the integral for $`T_a`$, hold all places other than the first prime in $`S`$ fixed. Apply (6) to its local integral. The resulting nonnegative functions are obtained by applying $`\Phi_p`$ to each $`f_i`$ separately in this variable. Each still depends only on its own remaining physical coordinates. For fixed values of the new parameters each is simple in the remaining variables, since the original function had only finitely many possible sections.

Repeat at the other primes using Tonelli, then use (4) at infinity. The function obtained from any individual $`f_i`$ is constructed without reference to the coefficients. For a given tuple one simply evaluates it at the translated index in (6) at each place. The $`D_v`$ multiply to one by the product formula.

Write $`t=(t_p)_{p\in S}`$, $`j\in\mathbb Z^S`$ and $`m_i=(v_p(a_i))_{p\in S}`$. We have proved

```math
T_a\le R_k^d\int_t\sum_{j\in\mathbb Z^S}
\prod_i g_i(j+m_i,t)\,dt, \tag{7}
```

where $`g_i`$ are the real $`L^q`$ norms of the transformed sections. They satisfy

```math
\|g_i\|_{L^k_t(\ell^q_j)}
  \le\prod_{p\in S}(1+E_{p,k,d})\,\|f_i\|_q. \tag{8}
```

Indeed after any initial string of primes use the norm $`L^k_{t_{\mathrm{old}}}L^q_{j_{\mathrm{old}},X_{\mathrm{rem}}}`$ in the transformed function. Here $`X_{\mathrm{rem}}`$ collects all remaining physical variables. At the next prime apply (5) separately for each old parameter, index and choice of other remaining variables $`X_{\mathrm{new}}`$. This bounds the norm in the order

```math
L^k_{t_{\mathrm{old}}} L^q_{j_{\mathrm{old}},X_{\mathrm{new}}}
L^k_{t_p}\ell^q_{j_p}.
```

Moving $`L^k_{t_p}`$ to the left through the $`q`$ norms can only decrease the norm by Minkowski since $`q<k`$. This gives the asserted order and proves (8).

## 4. Arithmetic summation

Identify $`j\in\mathbb Z^S`$ with $`r_j=\prod_{p\in S}p^{j_p}`$. The mapping

```math
(|a|,j)\longmapsto r_j |a|
```

is injective because the minimum of the valuations across the coordinates of the image at each $`p`$ recovers $`j_p`$. Its primitive representative is $`|a|`$.

For fixed $`t`$ apply (2) to $`h_i(r_j)=g_i(j,t)`$, extending by zero to all other positive rationals. This use of (2) follows by clearing a common denominator on each finite support and then taking monotone limits. By the injection,

```math
\sum_a W(|a|)\sum_j\prod_i g_i(j+m_i,t)
  \le B\prod_i\|g_i(\cdot,t)\|_q.
```

Use this in (7), integrate by Hölder in $`t`$ and apply (8). This proves (3) when $`r=0`$ on the stated simple functions and finite family.

For arbitrary nonnegative $`L^q`$ inputs approximate by such simple functions in norm, allowing $`S`$ to increase. These rectangles generate the adelic Borel sets and their finite unions exhaust the space. Take a subsequence converging almost everywhere and use Fatou as in (4), or use continuity by ordinary Young's inequality. The product over primes converges since $`d>k`$. Exhaust the family of tuples.

Finally let $`r\ge0`$ be arbitrary. At every fixed choice of the adelic coordinates sum over layer indices $`y_i\in\mathbb Q^r`$ with $`\sum_i a_i y_i=0`$. Write $`b_i(y_i)=f_i(x_i,y_i)`$ for the sections. Then

```math
\sum_{\sum_i a_i y_i=0}\prod_i b_i(y_i)
  \le\prod_i \|b_i\|_q.
```

Indeed the summand is the geometric mean over $`l=1,\ldots,k`$ of $`\prod_{i\ne l} b_i(y_i)^q`$. In the sum of each such product over the constraint the other indices are free and determine $`y_l`$ uniquely. Apply Hölder. Thus $`T_a`$ is bounded by the adelic form on the layer norms, which have the requisite full $`L^q`$ norms. This proves (3).

## 5. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_shells.py
python3 -IB check_sharper.py
python3 -IB check_sum.py
```

* [Local Fourier checks](check_shells.py) compare Fourier inversion and weighted counts on 400 local integrals, including direct solution for the last coordinate on 296 of them. They test 8,520 shell intersections and 18 bounds on mixed norms with exact cyclotomic arithmetic and rational rounding.
* [Sharper shell checks](check_sharper.py) cover 262,144 vectors of thresholds, 36 examples on two shells and 108 geometric sums.
* [Arithmetic checks](check_sum.py) test the primitive identification on 24,697 tuples, Hölder on rational layers in 300 examples and the interpolation constants on 1,680 parameter pairs.

The computations illustrate finite steps. The proofs are independent of them.
