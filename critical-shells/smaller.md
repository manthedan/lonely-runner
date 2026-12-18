# All dimensions below the threshold

[Main results and proof index](README.md)

Use the notation of [the main theorem](README.md#1-the-theorem), now with any $`k\ge3`$, $`1\le d\le k-1`$ and $`q=k/(k-1)`$. Allow an arbitrary shift $`b(a)\in G`$ depending on the coefficient tuple. Define $`T_{a,b}`$ in the same way as $`T_a`$, with

```math
\sum_i a_i x_i=b(a).
```

All choices of a free set of $`k-1`$ coordinates still give the same measure by translation invariance and the product formula.

**Theorem.** Let $`\mathcal P`$ be a finite set of primes. For nonnegative $`f_i\in L^q(G)`$,

```math
\sum_{a:\ p\mid\prod_i a_i\ \Longrightarrow\ p\in\mathcal P}
  \frac{T_{a,b}(f_1,\ldots,f_k)}
{|\prod_i a_i|^{1-d/k}}
  \le\prod_{p\in\mathcal P}(1+C_k/p)
\prod_i\|f_i\|_q. \tag{15}
```

As before there is one sign pattern per ordered absolute tuple, and primitivity is unnecessary. In particular

```math
\sum_{\substack{H(a)\le M\\ \gcd(a)=1}}
  \frac{T_{a,b}(f_1,\ldots,f_k)}{H(a)}
  \ll_k M^{k-1-d}(\log(2M))^{C_k}
\prod_i\|f_i\|_q. \tag{16}
```

Indeed $`|\prod_i a_i|^{1-d/k}\le H(a)^{k-d}`$ and we use all primes at most $`M`$ as in (2). The [box example](../endpoint-shells/README.md#3-divergence-below-the-threshold) with zero shifts shows the power of $`M`$ cannot be decreased.

## 1. Shifted integrals

It suffices to work with a finite subfamily at a time. At a fixed choice of the adelic variables eliminate the rational layers by taking the $`\ell^q`$ norms of each section. This follows from Hölder as in [the preceding transfer](../adelic-triples/README.md#4-arithmetic-summation), because every $`k-1`$ layer indices determine the last one even with the shift. Work henceforth on $`\mathbb A^d`$ alone.

Inequality (15) for $`k=d+1\ge3`$ follows from [the main proof](README.md#3-assembly). At any place, using the shifted relation inserts only a factor of modulus one in the [local Fourier inversion identity](../adelic-triples/README.md#2-one-place). Outside $`\mathcal P`$, Young's inequality for coefficients that are units also holds uniformly for any shift. Include all primes where a shift in the finite family is nonintegral when reducing to finitely many places. The same transformed functions work for all choices of shifts since the phase disappears on taking absolute values. Approximation by simple functions and Fatou apply unchanged.

## 2. The line with three functions

Take $`d=1`$, $`k=3`$, $`q=3/2`$. Eliminate the primes outside $`\mathcal P`$ by Young as in §1. Order the primes of $`\mathcal P`$ as $`p_1,\ldots,p_s`$. Use the ordinary [successive rearrangements](../adelic-triples/README.md#3-successive-rearrangements) on simple inputs. Let $`g_i^{(a)}`$ be the $`L^q`$ norm in all remaining physical coordinates of the transformed input $`i`$ after $`a`$ rearrangements. In particular $`g_i^{(0)}=\|f_i\|_q`$. Here $`a`$ as a superscript counts the primes treated.

At the last step these norms are in just the real variable. As in [the main formula (8)](README.md#3-assembly), ignoring the additional phase gives an upper bound by the integral of the product of the three $`g_i^{(s)}`$, translated in the shell indices by the respective valuation vectors. In this case there is no extra local shift. Multiply by the weight of (15), extend to independent nonnegative valuation indices, and sum by Tonelli. Hölder over all shell and interval variables bounds the left side of (15) by

```math
\prod_{i=1}^3
\|K_{p_1}\cdots K_{p_s}g_i^{(s)}\|_3.
```

The operators here are from [the local estimate (12)](line.md), acting in separate coordinates.

For each $`a\ge1`$ at most $`s`$, (12) gives

```math
\|K_{p_a}g_i^{(a)}\|_{L^3_{j_{p_a},t_{p_a}}}
  \le(1+C/p_a)g_i^{(a-1)}
```

pointwise in the earlier parameters. Take $`X`$ there to be the product of the physical variables remaining after this prime. The old shifts from $`K_{p_1},\ldots,K_{p_{a-1}}`$ are positive sums on the earlier parameters. By the triangle inequality the displayed norm of their sum is bounded by the same sum of the norms. Thus

```math
\|K_{p_1}\cdots K_{p_a}g_i^{(a)}\|_3
  \le(1+C/p_a)\|K_{p_1}\cdots K_{p_{a-1}}g_i^{(a-1)}\|_3.
```

Iterating proves (15) after increasing $`C_k`$. Pass to general inputs as in §1.

## 3. More than the minimum number of functions

Put $`l=\max(3,d+1)`$ and $`q_l=l/(l-1)`$. We have proved (15) for $`k=l`$. Suppose $`k>l`$ and take normalized $`f_i`$ of $`L^q`$ norm one. Work throughout with a finite family of tuples and any fixed shifts. For each $`l`$-element subset $`I`$ of the positions use the functions and weights

```math
f_{i,I}=
\begin{cases}
  f_i^{q/q_l}&i\in I,\\
  f_i^q&i\notin I,
\end{cases}
\qquad
W_I(a)=\prod_{i\in I}|a_i|^{-1+d/l}
\prod_{i\notin I}|a_i|^{-1}.
```

Fix the absolute coefficients outside $`I`$ and their physical variables, solving the relation in a position in $`I`$. The resulting relation on $`I`$ has a shift that can vary arbitrarily with its coefficients. This includes any variations of signs outside $`I`$. The absolute tuple on $`I`$ still determines a unique sign choice. Apply (15) for $`l`$ functions, using $`\|f_{i,I}\|_{q_l}=1`$ inside $`I`$. Integrate over the remaining physical variables at cost one by $`\|f_i^q\|_1=1`$ and sum the remaining absolute coefficients. We obtain

```math
\sum_a W_I(a)T_{a,b}(f_{1,I},\ldots,f_{k,I})
  \le \prod_{p\in\mathcal P}(1+C_l/p)(1-1/p)^{-(k-l)}.
```

Take the geometric mean of the integrands over all $`I`$, using the same relation measure for each. A fixed position lies in the fraction $`l/k`$ of the subsets. Thus the exponent of $`f_i`$ in this mean is

```math
\frac{l}{k}\frac{q}{q_l}+\left(1-\frac{l}{k}\right)q=1
```

and the exponent of $`|a_i|`$ is $`-1+d/k`$. Hölder on the sum of the relation measures now proves (15), since the factor at $`p`$ above is bounded by $`1+C_k/p`$. Rescale the inputs and exhaust the family.
