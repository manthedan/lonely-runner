# A change bound in terms of the retained mean alone

[Main results and proof index](README.md)

Use all notation and assumptions from [the weighted change bound](weighted.md), including one retained interval per center and masks nonincreasing under divisibility. Write $`\gamma=1/10000`$. We prove for every $`h>0`$ that

```math
\boxed{\displaystyle
  \mathbb E K(K-1)\ll S_f(S_f^\gamma+N^{-\gamma}).} \tag{1}
```

In particular there is no hypothesis on $`S`$. The distinction between $`S`$ and $`S_f`$ matters for very small retained fractions.

## 1. A product bound at a fixed displacement

Let $`v=g a`$, $`w=g b`$, $`\gcd(a,b)=1`$. For a fixed nonzero integer $`n`$ sample uniformly from the $`g`$ representatives of

```math
a k-b j=n
```

modulo $`(j,k)\mapsto(j+v,k+w)`$. Write $`P(n)`$ for the probability that both centers survive. Local pairs of valuations of $`j,k`$, capped at the respective speed exponents, are independent across primes. Indeed solutions are of the form $`(j_0+a t,k_0+b t)`$ with $`t`$ uniform modulo $`g`$.

Define $`F(d)`$ for $`d\mid a`$ as follows. Evaluate the first mask with valuations at $`p\mid a`$ fixed to $`\nu_p(d)`$, using the independent uniform-input law at all remaining primes of $`v`$. Let $`F(d)`$ be the resulting mean. Define $`G(e)`$ analogously on $`e\mid b`$ for the second mask. Put

```math
H(n)=\prod_{p\mid n,\ p\nmid ab}(1-1/p)^{-2}.
```

Then

```math
P(n)\le H(n)F(\gcd(n,a))G(\gcd(n,b)). \tag{2}
```

To see this, at each $`p\mid a`$ replace the valuation of $`j`$ by its minimum with $`\nu_p(a)`$. This equals $`\min(\nu_p(n),\nu_p(a))`$, and the valuation of $`k`$ has the ordinary uniform law since $`p\nmid b`$. This replacement can only increase the product of masks. Do the analogous replacement at $`p\mid b`$.

At $`p\nmid ab`$ dividing $`g`$, both valuations have the uniform-input marginal laws. If $`p\nmid n`$, at most one of $`j,k`$ is divisible by $`p`$. With all other primes fixed the two masks are nonincreasing functions of the respective valuations. Subtract each from its value at valuation zero. The resulting nonnegative differences have product zero, hence nonpositive covariance. Thus replacing this pair by independent copies of its marginals can only increase the expected product. If $`p\mid n`$, bound both masks by their values at zero. These values together cost at most $`(1-1/p)^{-2}`$ times the product expectation under independent inputs, by restricting both valuations to zero. Applying these replacements one prime at a time proves (2).

## 2. Summing over the displacement

Both $`F,G`$ are nonincreasing under divisibility. We have

```math
F(1)\le\alpha_v a/\varphi(a),\qquad
\overline F=\frac1a\sum_{d=1}^a F(\gcd(d,a))\ll\alpha_v. \tag{3}
```

The first bound follows by restricting the input to be coprime to $`a`$. For the second, $`\overline F`$ is the mean on independent uniform inputs after truncating the valuations at each $`p^e\Vert a`$ to at most $`e`$. At any such step the conditional mean with other primes fixed increases by at most $`p^{-e-1}`$ times the value at zero. The original conditional mean is at least $`(1-1/p)`$ times that value. Thus the successive multiplicative costs are at most $`1+1/(p(p-1))`$, with bounded product. The same bounds hold for $`G`$ and $`\alpha_w`$.

For $`I\subset[-U,U]`$ an interval and $`U\ge1`$, we claim

```math
\sum_{n\in I\cap\mathbb Z,\ n\ne0}P(n)
  \ll \alpha_v\alpha_w\big(|I|+U^{3/4}W(ab)\big),
  \qquad W(d)=\prod_{p\mid d}(1-p^{-3/4})^{-4}. \tag{4}
```

Expand $`F(\gcd(n,a))=\sum_{d\mid a,\ d\mid n}c_d`$ by Möbius inversion, with $`|c_d|\le2^{\omega(d)}F(1)`$, and similarly for $`G`$ with coefficients $`c'_e`$. Expand $`H(n)=\sum_{l\mid n}h_l`$ on positive squarefree $`l`$ coprime to $`ab`$, with

```math
h_l=\prod_{p\mid l}((1-1/p)^{-2}-1).
```

The product for $`\sum_l h_l/l^{3/4}`$ converges. The three divisors $`d,e,l`$ are pairwise coprime. The count of nonzero multiples of $`del`$ in $`I`$ is

```math
|I|/(del)+O((U/(del))^{3/4}),
```

including $`del>U`$, when the count is zero. These expansions applied to (2) give main term

```math
|I|\overline F\,\overline G\sum_l h_l/l\ll |I|\alpha_v\alpha_w
```

by (3). The error is at most a constant times

```math
U^{3/4} F(1)G(1)
\prod_{p\mid ab}\left(1+\frac{2p^{-3/4}}{1-p^{-3/4}}\right)
  \ll U^{3/4}\alpha_v\alpha_w W(ab),
```

again by (3), proving (4). Excluding the zero displacement permits the estimate even for arbitrarily large common factors $`g`$.

## 3. Random sublists

Use [the pair computation](weighted.md#2-a-bound-for-each-pair) with (4) above in place of the minimum bound there. It gives a contribution at most a constant times

```math
\alpha_v\alpha_w\, C_{vw},\qquad
C_{vw}=\frac1{N^2}\big(x_v x_w+x_w W(ab)q(R)\mathbf1_{\mathcal P}\big)
  \quad(v\le w).
```

The computation uses only upper bounds, so the constant on the main term causes no change. This also applies to $`v=w`$, as distinct lifted intervals at that speed have nonzero displacement.

For any sublist $`V'`$ write $`s=(2/N)\sum_{v\in V'}x_v`$. By [the unmarked sums](weighted.md#3-the-two-unmarked-sums) and [their interpolation](weighted.md#4-integrating-the-retained-fractions),

```math
\sum_{v\le w\in V'} C_{vw}\ll s(s^\gamma+N^{-\gamma}).
```

For $`1<s\le2`$ the left side is $`O(1)`$ directly. Indeed the sum for $`U_0`$ there is at most one by $`x_w,q(R)\le1`$, and (6) there gives $`U_2\ll1`$. In that summation use $`a_X\le1`$, $`b_Y\le\min(1,Y)`$ for $`X<1`$, and the same Cauchy argument when $`X\ge1`$.

Now include each speed independently with probability $`\alpha_v`$. The probability both endpoints occur is $`\alpha_v\alpha_w`$ for distinct speeds and at least this much for equal speeds. Also $`\mathbb E s=S_f`$ and $`\mathbb E s^2\le S_f^2+2S_f/N`$ since each summand is at most $`2/N`$. Thus

```math
\mathbb E s^{1+\gamma}
  \le(\mathbb E s)^{1-\gamma}(\mathbb E s^2)^\gamma
  \ll S_f(S_f^\gamma+N^{-\gamma}).
```

Taking expectations proves (1).
