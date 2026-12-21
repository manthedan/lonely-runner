# Predicting one more congruence

[Theorem and notation](README.md#1-theorem) · [Prediction lists](content.md#4-the-resulting-congruences)

## 1. Primitive components

Fix a sample $`u`$ from [Content §4](content.md#4-the-resulting-congruences). Use the set $`\mathcal X=\mathcal X_u`$ and let $`i`$ index all possible predictions $`(p,a,b)`$ of that section. Write $`i\sim x`$ for (16).

Let $`\mathcal P_q`$ be the space of primitive pairs modulo $`q`$ up to simultaneous multiplication by a unit. Let $`A_{q,i}`$ on $`\mathcal P_q`$ count the number of copies of $`i`$ in the list read at that direction, using the empty list if the first coordinate is not a unit. It is well-defined since the chosen residue uses only the ratio of the two coordinates. We have

```math
\sum_i |A_{q,i}|\lesssim1,\qquad
\sum_{x\in\mathcal X}\sum_{i\sim x}
  \frac1L\sum_q A_{q,i}(x)\gtrsim N. \tag{17}
```

The first inequality is pointwise. Recall that $`q\asymp_*L`$.

Decompose each $`A_{q,i}`$ into [primitive terms](../projective-composite/identities.md#1-finite-lines) $`A_{q,i}^{[l]}`$ at $`l\mid q`$. The arguments $`x`$ are primitive integer vectors, so every term may be read just on $`\mathcal P_l`$. Such a term has mean zero over each fiber of the reduction to $`\mathcal P_{l/r}`$ at every prime $`r\mid l`$.

For a dyadic interval $`J\le l<2J`$ write

```math
f_{l,i}=\frac JL\sum_{q:l\mid q} A_{q,i}^{[l]},\qquad
w_i(x)=\frac1J\sum_{J\le l<2J}f_{l,i}(x).
```

By Möbius inversion and the divisor bound, $`\sum_i |A_{q,i}^{[l]}|\lesssim1`$ pointwise. Thus the $`f_{l,i}`$ are primitive and

```math
\sum_i|f_{l,i}(z)|\lesssim1 \quad(z\in\mathcal P_l).
\tag{18}
```

If $`f_{l,i}\ne0`$ for $`i=(p,a,b)`$, then $`\nu_p(l)<a`$, because $`a=1+\nu_p(q)`$ at any originating $`q`$.

Since the sum of $`w_i`$ over the dyadic intervals gives the inner average of (17), there is a common $`J\lesssim L`$ at $`\gtrsim h`$ samples with

```math
\sum_{i\sim x}|w_i(x)|\gtrsim1
  \qquad\text{for }\gtrsim N\text{ vectors }x\in\mathcal X. \tag{19}
```

Indeed there are logarithmically many intervals and $`O(H^{o(1)})`$ is a uniform pointwise upper bound for the left side by (18). Fix such an interval and pass to a subsequence with limiting exponents

```math
j=\lim\log_H J,\qquad \nu=\lim\log_H N.
```

## 2. Small components

Suppose $`j=0`$. At each retained sample,

```math
\sum_i\sup_{x\in\mathcal X}|w_i(x)|
  \le \frac1J\sum_l\sum_{z\in\mathcal P_l}\sum_i|f_{l,i}(z)|
  \lesssim J\lesssim1
```

since $`|\mathcal P_l|\lesssim l`$. Thus (19) gives a fixed $`i=(p,a,b)`$ at that sample which is compatible with $`\gtrsim N`$ vectors. Returning to $`v=c x_1,\ n=c x_2`$, we have $`p\mid n+bv`$ and $`|u v-n|\lesssim1`$. This gives

```math
\|v(u+b)/p\|\lesssim 1/P
```

for $`\gtrsim N`$ labels, since each occurs in only subpower many vectors. This is condition (3) at $`\gtrsim h`$ samples, impossible by [Transfer §2](transfer.md#2-a-version-of-the-row-inverse).

## 3. A moment estimate

For every fixed integer $`k\ge1`$,

```math
\sum_{x\in\mathcal X}\left(\sum_i|w_i(x)|^2\right)^k
  \lesssim \frac Y{J^k}+J^{k+1}. \tag{20}
```

Indeed choose independent random signs $`\sigma_i`$. Then $`\sum_i \sigma_i f_{l,i}`$ is primitive of modulus $`\lesssim1`$ by (18). Apply [the composite moment bound](../projective-composite/README.md#1-statement) to these tests on the parallelogram $`\mathcal B_u`$ of [Content §2](content.md#2-a-bound-on-the-content-scale).

The inverse determinant is $`Y R\lesssim Y`$ and the estimate on all primitive integer vectors applies. The loss $`J^\eta`$ there for every $`\eta>0`$ is absorbed in the convention on subpowers here. Average over signs and use Jensen's inequality at each $`x`$,

```math
\mathbb E\left|\sum_i \sigma_i w_i(x)\right|^{2k}
  \ge\left(\sum_i|w_i(x)|^2\right)^k.
```

This gives (20).

For each $`x`$ there are only $`O_\beta(P)`$ compatible predictions. Indeed (16) allows at most one residue per prime and exponent. By Cauchy–Schwarz, (19) and (20) imply

```math
N/P^k\lesssim Y/J^k+J^{k+1}. \tag{21}
```

## 4. The larger exponents

Suppose $`j\ge(12/5)\beta`$. To contradict (21) we need just one fixed integer $`k\ge1`$ with

```math
k(j-\beta)>1,\qquad (k+1)j+k\beta<\nu, \tag{22}
```

since $`Y=N h\le N H`$. If $`j\ge0.501`$, use $`k=2`$ since $`3j\le\nu-\epsilon`$ by (1) and $`\beta<\min(\epsilon/20,10^{-4})`$.

Otherwise take the first integer $`k>1/(j-\beta)`$. Then

```math
(k+1)j+k\beta
  \le\frac{j+\beta}{j-\beta}+2j+\beta<\frac52.
```

The right side before the strict inequality is convex in $`j`$ on the interval from $`(12/5)\beta`$ to $`0.501`$, and the bound holds at both ends. This proves (22).

## 5. The remaining exponents

It remains to treat $`0<j<(12/5)\beta`$. The moment here excludes single large terms, and a congruence count will handle their sum.

Choose the first integer $`k>1/j`$. Then $`k j>1`$ and $`(k+1)j\le1+2j<5/2`$. By (20) its right side is at most $`N H^{-\delta}`$ for some fixed $`\delta>0`$. Hence we may keep $`\gtrsim N`$ vectors obeying (19) and also

```math
\max_i |w_i(x)|\le H^{-\delta/(4k)}. \tag{23}
```

Choose now the first integer $`m>1/\beta`$, so

```math
m\beta>1,\qquad m j<(12/5)(1+\beta)<5/2.
```

At each retained vector form ordered $`m`$-tuples of pairs $`(l_s,i_s)`$ with $`i_s=(p_s,a_s,b_s)\sim x`$ for every $`s`$. Give each pair weight $`|f_{l_s,i_s}(x)|`$ and each tuple the product of its weights. We claim the total weight per vector is $`\gtrsim J^m`$ even with the restrictions

```math
p_s\ne p_t,\qquad p_s\nmid l_t,\qquad (l_s,l_t)\lesssim1
  \qquad(s\ne t). \tag{24}
```

Indeed choose the entries successively. Forbid the primes already chosen or dividing a previously chosen $`l_t`$. There are boundedly many by the polynomial ranges, and each excludes only boundedly many compatible $`i`$, so by (23) the sum over the remaining compatible $`i`$ in (19) is still $`\gtrsim1`$. By the triangle inequality this gives $`\gtrsim J`$ available weight before restricting $`l`$. Now discard $`l`$ divisible by a previous prime or sharing a divisor greater than $`B`$ with a previous $`l_t`$. This removes at most

```math
\lesssim J/P+J/B
```

weight by (18), counting multiples using the divisor bound for each $`l_t`$. Take a common $`B\lesssim1`$ large enough for the latter term to be negligible, giving (24) and proving the claim.

Fix a tuple obeying (24), with nonzero functions, and for each $`s`$ a projective direction $`z_s\in\mathcal P_{l_s}`$ for $`x`$. A contributing $`x`$ belongs to an integer sublattice of index at least

```math
\gtrsim (J P)^m. \tag{25}
```

In fact membership in the line spanned by $`z_s`$ modulo $`l_s`$ imposes index $`l_s`$. At common prime factors use the largest required exponent from these constraints, so the index is at least $`\operatorname{lcm}(l_1,\ldots,l_m)\gtrsim J^m`$ by the pairwise gcd bounds. At $`p_s`$ the only possible contribution to this least common multiple is $`p_s^{\nu_{p_s}(l_s)}`$. The congruence of (16) adds a requirement of index $`p_s^{a_s}`$ at this prime. Since $`a_s>\nu_{p_s}(l_s)`$ we gain at least a factor $`p_s`$. These gains are at distinct primes, proving (25) by the Chinese remainder theorem.

Consequently the number of such $`x`$ is

```math
\lesssim 1+Y/(J P)^m.
```

Indeed the vectors lie in a parallelogram of area $`\lesssim Y`$. If they span the plane, triangulate using the sublattice as in [Content §2](content.md#2-a-bound-on-the-content-scale), with minimum triangle area half the index. Otherwise primitivity gives at most two vectors.

There are $`\lesssim J^{2m}`$ choices of the moduli and directions. At fixed moduli and directions the sum of the products of weights over the predictions is $`\lesssim1`$ by (18). Summing and comparing to the lower bound gives

```math
N J^m\lesssim J^{2m}(1+Y/(J P)^m),
  \qquad            N\lesssim J^m+Y/P^m.
```

Both terms save fixed powers compared with $`N`$ by $`m j<5/2\le\nu`$ and $`m\beta>1`$. This final contradiction proves [Theorem 1](README.md#1-theorem).
