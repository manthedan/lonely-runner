# Removing one center from a raw count

## 1. Statement

Let $`V`$ consist of at most $`N`$ **distinct** positive integers, with no height bound. For each $`v\in V`$ take any radius $`r_v>0`$. Use a real lift of a uniform time $`t`$ modulo one. At scale $`u>0`$ let

```math
X_u(t)=\#\{(v,n)\in V\times\mathbb Z: |v t-n|\le u r_v\},\qquad
\mu=2\sum_{v\in V} r_v.
```

A hit $`(v,n)`$ has center $`n/v`$. Thus a speed may give several hits at long radii. Define

```math
T(t)= X_1(t)-\max_{z\in\mathbb Q}
\#\{(v,n)\text{ hit at scale }1:n/v=z\}.
```

Use zero for the maximum when there are no hits. All counts are periodic.

**Theorem 1.** For every $`\epsilon>0`$ and
$`K\ge\max(2,1024\mu)`$, with $`\mu>0`$,

```math
\Pr(T\ge K)
  \ll_\epsilon N^\epsilon \mu^2
(1+\log^+(1/\mu))\,K^{-3+\epsilon}. \tag{1}
```

In fact (1) holds for $`X_1\ge K`$ and no center carrying more than half the hits, with the same range of $`K`$.

We use the projection of pairs in [the distinct-center estimate](../ratio-root/unequal.md#3-prime-and-prime-square-projections). Here all hits are counted, including repeats at a center. This permits the direct use of a displacement formed with two specified labels. We will only need projections by primes.

## 2. The variance and an arithmetic bound

For any $`u>0`$ we have

```math
\mathbb E X_u=u\mu,\qquad
\operatorname{Var}(X_u)\ll_\epsilon N^\epsilon u\mu. \tag{2}
```

In fact, at speeds $`v,w`$ write $`g=(v,w)`$ for the gcd. The pair of hits $`(v,n),(w,m)`$ has signed displacement

```math
d=(v m-w n)/g.
```

Its two centers are distinct exactly when $`d\ne0`$. As in [the overlap calculation](../ratio-root/unequal.md#2-pair-and-variance-bounds), at fixed $`d`$ the integral counting such pairs is the length of the intersection of intervals of radii $`u r_v/v,u r_w/w`$ at distance $`|d|g/(v w)`$, multiplied by $`g`$. This follows by translating both centers together in steps of $`1/g`$ and unfolding one period. It also holds for $`v=w`$. Summing the nonzero terms gives at most $`4u^2 r_v r_w`$ by comparing the decreasing sum on each half-line to its integral. The remaining cost for $`d=0`$ is

```math
2u g\min(r_v/v,r_w/w)\le 2u\frac{g}{\sqrt{v w}}\sqrt{r_v r_w}.
```

We include a trace argument for the subpower norm of the matrix $`(g/\sqrt{v w})_{v,w\in V}`$. Write $`v/w=a/b`$ in reduced form and split into dyadic ranges $`a\asymp A,b\asymp B`$. The entries with $`a b>N^4`$ together have norm at most $`1`$ by their absolute sum. On any one remaining range bound by the zero-one matrix $`T`$ of its edges times $`1/\sqrt{AB}`$, taking dyadic lower endpoints.

For fixed $`k`$ a closed walk counted by $`\operatorname{tr}((T T^{\mathsf T})^k)`$ has successive reduced ratios with numerators alternating between the two ranges. Choose a starting point in at most $`N`$ ways and the numerators in at most $`(4AB)^k`$ ways. Their product equals the product of the denominators, so all denominators lie in a divisor list of subpower size in $`N`$ at fixed $`k`$. These data determine the walk. Thus

```math
\|T\|^{2k}\le\operatorname{tr}((T T^{\mathsf T})^k)
  \le N^{1+o(1)}(4AB)^k.
```

The norm is the Euclidean operator norm. Taking $`k`$ sufficiently large after $`\epsilon`$ and summing the dyadic ranges proves the required $`O_\epsilon(N^\epsilon)`$ bound. Applying it to the vector $`(\sqrt{r_v})`$ gives (2).

For $`P\ge2`$ put $`\omega(d)=\#\{p\in[P,2P]:p\mid d\}`$ for nonzero integers $`d`$, counting primes only. At any $`u>0`$ and any fixed integer $`k\ge1`$,

```math
\mathbb E \sum_{\substack{\text{ordered pairs of hits at }u\\d\ne0}}
\omega(d)^k\ll_k (u\mu)^2. \tag{3}
```

Indeed $`\sum_{1\le d\le L}\omega(d)^k\ll_k L`$ uniformly in $`P,L`$, by expanding, grouping repeated primes and using $`\sum_{p}1/p\le2`$ on the range. Apply partial summation to the decreasing intersection lengths on each half-line in the pair calculation.

## 3. Prime projections

Use the set $`E`$ from either assertion of §1 and put

```math
P=K/(128\mu),\qquad X^*=X_{2P}.
```

For each prime $`p\in[P,2P]`$ and each $`t'\in E`$ there are $`\gg K^2`$ ordered pairs of hits at scale $`1`$ of distinct centers, with the following additional property. Writing $`v,w`$ for their labels and

```math
e=\min(\nu_p(v),\nu_p(w)),
```

at least $`K/2`$ hits at scale $`1`$ have label divisible by $`p^e`$. In fact sort the hits in increasing order of $`\nu_p`$ and use any of the first $`\lceil K/4\rceil`$ as the first hit. There are at least $`K/2`$ choices outside its center for the second hit.

For each $`e`$, let $`f_e(t')`$ count **all** ordered pairs of hits at scale $`1`$ of distinct centers with that value of $`e`$ and this additional property. The set $`E`$ is not imposed in $`f_e`$. By simultaneous translation of the numerators, $`f_e`$ has period $`1/p^e`$, so

```math
\int_0^1\sum_{b=0}^{p-1} f_e((t+b/p^e)/p)\,dt
  =p\int_0^1 f_e(t')\,dt'.
```

For $`e=0`$ the substituted intervals partition a period. For $`e\ge1`$ each interval has length $`1/p`$, an integer multiple of the period.

From a hit $`(v,n')`$ at $`t'=(t+b/p^e)/p`$ with $`p^e\mid v`$ we get a hit $`(v,n)`$ at $`t`$ with scale $`2P`$, where

```math
n=p n'-b v/p^e.
```

This is injective for each $`b`$, so $`X^*(t)\ge K/2`$ whenever a pair is counted. For a pair the displacement changes from $`d'`$ to $`p d'`$. Conversely, the labels determine $`e`$ and at least one of $`v/p^e,w/p^e`$ is a unit modulo $`p`$. Thus the two projected hits determine $`b`$ and both original numerators uniquely. We conclude

```math
p K^2\Pr(E)\ll
\mathbb E\left[1_{X^*\ge K/2}
  \sum_{\substack{\text{ordered pairs of hits at }2P\\d\ne0}}
1_{p\mid d}\right]. \tag{4}
```

Sum over the primes, using $`\sum_{P\le p\le2P}p\gg P^2/\log P`$. The mean of $`X^*`$ is $`K/64`$, so (2) gives

```math
\mathbb E [(X^*)^2 1_{X^*\ge K/2}]
  \ll_\epsilon N^\epsilon K.
```

By Hölder on the time and pair space, the summed right side in (4) is at most

```math
O_{\epsilon,k}\big((N^\epsilon K)^{1-1/k}
(K^2)^{1/k}\big)
```

using (3). After division by $`P^2 K^2/\log P`$, choose $`1/k<\epsilon/2`$ and use
$`\log P\ll_\epsilon K^{\epsilon/2}(1+\log^+(1/\mu))`$. This proves (1).

## 4. A large target set at saturation

We record a converse at the scale of powers. Write $`A\lesssim_* B`$ for $`A\le N^{o(1)} B`$, and use $`\gtrsim_*,\asymp_*`$ accordingly as $`N\to\infty`$.

**Theorem 2.** Fix a finite nonempty set of roles $`i`$, each with its own list $`V_i`$ and radii, with the corresponding quantities from §1 given a subscript $`i`$. The lists may overlap. Take positive $`K_i`$ and $`P`$ bounded above by fixed powers of $`N`$, with

```math
K_i\asymp_* K\ge2,\quad K_i\ge2,\quad
P\ge 8,\qquad  P\mu_i\le K_i/128.
```

Suppose $`E`$ is any measurable set of times with

```math
\Pr(E)\gtrsim_* \frac{1}{P^2 K}.
```

Assume either of the following on $`E`$.
* All $`T_i\ge K_i`$.
* All $`X_{1,i}\ge K_i`$, and for one fixed role $`i_0`$ we have $`T_{i_0}\ge K_{i_0}`$. In this case also assume $`P\ge N^c`$ for some fixed $`c>0`$, and that all labels in $`V_{i_0}`$ are polynomially bounded in $`N`$.

Then there is $`J=N^{o(1)}`$ such that the following set of times $`t`$ has measure $`\gtrsim_* 1/K`$:

```math
K_i/2\le X_{2P,i}(t)\le J K_i\qquad\text{for all }i. \tag{5}
```

Wherever $`T_i\ge K_i`$ is assumed, one may require at least $`K_i/2`$ hits to remain in that role even after removing a most populated center at scale $`2P`$. One can further require $`t=p t'-b/p^e\bmod1`$ for some $`t'\in E`$, prime $`p\in[P,2P]`$, $`e\ge0`$ and integer $`b`$, with $`e=0`$ in the second case. For each $`t'\in E`$ one may restrict the primes to any measurable choice of a fixed positive fraction of them, in the second case with $`p`$ further required to divide neither label of the selected pair in role $`i_0`$.

**Proof.** Write $`X_i^*=X_{2P,i}`$, and let $`T_i^*`$ be $`X_i^*`$ after deleting one most populated center. For each allowed pair $`(p,t')`$ in the first case, choose the role $`j`$ with smallest $`\nu_p`$ at rank $`\lceil K_j/4\rceil`$ in the order from §3. Then $`\gg K_j^2`$ pairs within role $`j`$ have distinct centers and leave at least $`K_i/2`$ hits in **every** role after cutting to labels divisible by $`p^e`$, where $`e`$ is determined by the pair. In the second case there are $`\gg K_{i_0}^2`$ pairs of distinct centers for every $`t'\in E`$, and for each pair at most $`O_c(1)`$ primes must be dropped to ensure both labels are units, with the implied constant also depending on the height exponent. Use $`e=0`$ and $`j=i_0`$ in this case.

These cuts delete fewer than $`K_i/4`$ hits in role $`i`$. Different centers in the retained set stay different under the affine map, giving the optional assertion about removing a center.

The period calculation of §3 applies with the extra cut requirements in all roles. To impose the image condition, when counting the selected pairs at $`(p,t')`$ one may enlarge the restriction on $`t'`$ to its periodic extension by all multiples of $`1/p^e`$. This can only increase the left side after integrating and preserves the existence of a preimage with an integer $`b`$. All selections here can be taken measurable by a fixed tie-breaking order.

Let $`S`$ impose the lower bounds of (5), the optional lower bounds after removing a center and the image condition. Write $`D_i^*`$ for the number of ordered distinct-center pairs at scale $`2P`$. By (4) summed over primes and roles we have

```math
K \lesssim_* P^2 K^2\Pr(E)
  \lesssim_* \sum_i\mathbb E\left[1_S
  \sum_{\text{pairs in }D_i^*}\omega(d)\right].
```

For some role $`i`$ the summand on the right is $`\gtrsim_* K`$. By (3) at any fixed $`k\ge2`$, Hölder gives

```math
K\lesssim_*
\big(\mathbb E[1_S D_i^*]\big)^{1-1/k} (K^2)^{1/k}.
```

Since $`K`$ is polynomially bounded and $`k`$ can be arbitrarily large, $`\mathbb E[1_S D_i^*]\gtrsim_* K`$.

The estimate (2) implies in every role

```math
\mathbb E[(X_i^*)^2 1_{X_i^*\ge K_i/2}]\lesssim_* K.
```

For any $`L=N^{\delta}`$ with $`\delta>0`$ fixed, we also have

```math
\mathbb E[(T_i^*)^2 1_{T_i^*\ge L K_i}]\lesssim_* K/L
```

by (1) and dyadic summation. Indeed $`x^2(1+\log^+(1/x))\ll K_i^2`$ for $`0<x\le K_i`$.

Every distinct-center pair has at least one member outside the largest center, hence $`D_i^*\le2 X_i^* T_i^*`$. Its expectation on $`X_i^*>L^2 K_i`$ is $`\lesssim_* K/\sqrt L`$ by Cauchy–Schwarz on $`T_i^*\ge L K_i`$ and the first bound with $`T_i^*\le X_i^*/L`$ elsewhere. Thus on $`S`$ with $`X_i^*\le L^2 K_i`$ we retain $`\gtrsim_* K`$ expected pairs. Each other role $`j`$ exceeds $`L^3 K_j`$ with probability $`\lesssim_* 1/(K L^6)`$. Imposing these remaining upper bounds costs $`\lesssim_* K/L^2`$ expected pairs. We obtain measure $`\gtrsim_* 1/(K L^4)`$ for the desired set with $`J=L^3`$. This holds for every fixed $`\delta>0`$, so the conclusion follows by a diagonal choice $`\delta\to0`$.
