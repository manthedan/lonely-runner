# The estimate at polynomially bounded moduli

[Main results and proof index](README.md)

Use the notation of Theorem 2, with $`n\ge2`$ the modulus, $`U_n`$ its unit group, $`1\le H<n`$, and a nonzero function $`f`$ on $`U_n`$. Put

```math
A=\|f\|_1,\quad B=\|f\|_2^2,\quad R=A^2/B,\quad
Z=\max(2,R),\quad m=\log_n R,\quad h=\log_n H.
```

Here $`1\le R\le |U_n|`$. For the unshifted count take $`f`$ nonnegative, replacing any complex weights by their absolute values for upper bounds. Write

```math
J_n(H,f)=\sum_{u,v\in U_n}f(u)f(v)
\#\{(a,b)\in[1,H]^2:au\equiv bv\pmod n\},
```

using integer multipliers. A superscript $`\times`$ restricts both multipliers to units. We first work with losses $`n^{o(1)}`$ uniform in the other parameters. These losses are $`O_\epsilon(Z^\epsilon)`$ for any fixed $`\epsilon>0`$ in the range $`n\le Z^5`$.

## 1. Multipliers restricted to units

We claim

```math
J_n^\times(H,f)
  \le n^{o(1)}\left(\frac{H^2 A^2}{n}
  +H B n^{\Delta(m,h)}\right). \tag{1}
```

We spell out the changes to [the factorization argument](../mixed-energy/powers.md), which was stated for a prime modulus and a set. The input there called the set size has two roles. In the normalization of squared norms use $`B`$. In the exponent calculation use $`R`$.

Indeed, on $`U_n`$ the operators $`T_D f(z)=\sum_{a\in D} f(z/a)`$ for sets of unit multipliers obey the same [Gram inequality](../mixed-energy/powers.md#2-a-sums-of-squares-bound-for-products) by commutation. Use $`y=H`$ and allow arbitrary multiplier ranges $`[1,X]`$ restricted to $`y`$-smooth units, meaning that their prime factors are at most $`y`$. Denote the corresponding counts by $`J_{n,y}^\times(X,f)`$ and the counts with $`\gcd(a,b)=1`$ also imposed by $`P_y(X)`$. Define

```math
n^{\delta_n}=\max_{1\le T\le\sqrt n}\frac{P_y(T)}{TB}.
```

At $`T=1`$ this ratio is one. For any $`u,v`$, two distinct positive reduced fractions in this range giving $`au\equiv bv`$ have nonzero determinant divisible by $`n`$ with magnitude less than $`n`$, impossible. Thus $`P_y(T)\le A^2`$ there, and at a maximizing $`T`$ we have $`0\le\delta_n\le m-\log_n T`$.

For larger ranges $`X`$, reduction by the pair gcd preserves the congruence since that gcd is a unit. In a dyadic band of reduced height comparable to $`V`$ each reduced pair has $`O(X/V)`$ preimages. Up to $`\sqrt n`$ the maximum above applies. Beyond $`\sqrt n`$ there are $`O(V^2/n)`$ reduced pairs per $`u,v`$, by spacing of fractions in $`[0,1]`$ and the same argument for their reciprocals, as in [the primitive maximum](../mixed-energy/powers.md#3-the-primitive-maximum). Weighting this last bound costs $`A^2`$. Consequently for $`X=n^{x+o(1)}`$ with bounded $`x`$,

```math
\frac{J_{n,y}^\times(X,f)}{XB}
  \le n^{\max(\delta_n,x-(1-m))+o(1)}. \tag{2}
```

The bands can be split at $`\lfloor\sqrt n\rfloor`$. The spacing proof also applies above $`n`$.

Now [the factor splitting and moment comparison](../mixed-energy/powers.md#4-splitting-the-maximizing-range) goes through unchanged. In detail, products of any fixed number $`k`$ of smooth units up to $`X`$ are smooth units up to $`X^k`$ with multiplicity $`n^{o(1)}`$. Thus (2) gives the moment bound (8) there after division by $`B`$. Every factor of a unit is also a unit, so the maximizing class splits as before, with each factor operator using only units. Since $`f`$ is nonnegative, the product of the corresponding operators still dominates the original class pointwise. The triangle inequality gives (10) there after division by $`B`$. The scalar comparison (11)–(12) uses only these two moment bounds and the Gram inequality. Hence [the final exponent argument](../mixed-energy/powers.md#5-concluding-the-two-bounds) gives (1), using the unit interval operator in its last single-factor comparison. At $`y=H`$ every multiplier up to $`H`$ passes the smoothness test.

## 2. All multipliers

A congruence counted by $`J_n(H,f)`$ has $`\gcd(a,n)=\gcd(b,n)=d`$ since $`u,v`$ are units. Put

```math
n_d=n/d,\qquad H_d=\lfloor H/d\rfloor,\qquad
f_d(w)=\sum_{\substack{u\in U_n\\u\equiv w\bmod n_d}} f(u)
  \quad(w\in U_{n_d}).
```

Dividing the congruence by $`d`$ gives the exact identity

```math
J_n(H,f)=\sum_{\substack{d\mid n\\d\le H}}
J_{n_d}^\times(H_d,f_d). \tag{3}
```

In every term $`n_d\ge2`$. We have $`\|f_d\|_1=A`$ and

```math
B\le B_d=\|f_d\|_2^2\le d B
```

by positivity and the bound of $`d`$ on the number of lifts of a residue. Put $`R_d=A^2/B_d`$.

Apply (1) in (3). The main terms are bounded by $`H^2 A^2/(dn)`$. For the errors write

```math
\lambda=\log_n d,\quad l=\log_n(B_d/B),\quad
m_d=\log_{n_d} R_d=\frac{m-l}{1-\lambda},\quad
h_d=\log_{n_d}H_d\le h.
```

The last inequality follows from $`H/d\le(n/d)^h`$. We have $`0\le l\le\lambda`$. By [monotonicity and the Lipschitz bound](../mixed-energy/powers.md#properties-of-the-exponent),

```math
(1-\lambda)\Delta(m_d,h_d)
  \le(1-\lambda)\Delta(m,h)+(m\lambda-l)_+
  \le\Delta(m,h)+\lambda-l.
```

Thus $`H_d B_d n_d^{\Delta(m_d,h_d)}\le H B n^{\Delta(m,h)}`$. There are $`n^{o(1)}`$ divisors, so

```math
J_n(H,f)\le n^{o(1)}
  \left(\frac{H^2 A^2}{n}+H B n^{\Delta(m,h)}\right). \tag{4}
```

All subpower estimates here can be read with an arbitrary fixed positive exponent and a constant depending on it, so they include bounded $`n_d`$.

## 3. Intervals and the constant term

Return to arbitrary complex $`f`$. Let $`I`$ be any interval of $`H`$ consecutive residues modulo $`n`$, and put

```math
F_I(z)=\sum_{u\in U_n} f(u)\mathbf1_I(z/u),\qquad
V_I(f)=\sum_{z\bmod n}\left|F_I(z)-\frac Hn\sum_{u\in U_n}f(u)\right|^2.
```

At $`H\le\sqrt n`$ we have $`\Delta(m,h)\ge m+h-1`$ by [the exponent formula](../mixed-energy/powers.md#properties-of-the-exponent). Thus (4) gives

```math
J_n(H,|f|)\le H B n^{\Delta(m,h)+o(1)}.
```

For $`I=[1,H]`$ this bounds the variance by the full second moment.

For any translate, at each $`u,v`$ subtract one fixed solution in the interval from all the others, representing the interval by consecutive integers. Each difference has two nonzero coordinates of absolute values less than $`H`$, since $`u,v`$ are units. Congruences with the same sign on both sides cost at most $`2J_n(H,|f|)`$ in total weight. For opposite signs the count per sign choice is the inner product of $`F_{[1,H]}`$ for $`|f|`$ with its reflection under $`z\mapsto-z`$, at most $`J_n(H,|f|)`$ by Cauchy. Accounting for one fixed solution per pair gives

```math
V_I(f)\le A^2+4J_n(H,|f|).
```

For $`H\ge\sqrt n`$, use [additive Fourier completion](../mixed-energy/completion.md). It works on the full cyclic group since multiplication by $`u\in U_n`$ permutes this group. In brief,

```math
V_I(f)=\frac1n\sum_{r\not\equiv0\bmod n}
  \left|\sum_{u\in U_n} f(u)\widehat{\mathbf1_I}(ru)\right|^2,
  \qquad
\widehat{\mathbf1_I}(a)=\sum_{x\in I}e^{-2\pi i a x/n},
```

where $`r`$ runs through nonzero residues. For each inner term use the least absolute representative of $`ru`$, with one fixed choice at a tie. It is nonzero, even when $`r`$ is a nonunit. Split by sign, first at magnitude $`T_0=\lceil n/H\rceil`$ and then in dyadic bands up to $`\lfloor n/2\rfloor`$. With upper endpoint $`T`$ we have $`|\widehat{\mathbf1_I}(ru)|\le 2n/T`$ by the geometric series. One can truncate the last endpoint at $`\lfloor n/2\rfloor`$. For all sufficiently large $`n`$, $`T_0\le\lfloor n/2\rfloor`$.

For a fixed sign $`\sigma`$, a term with magnitude $`b`$ has $`\sigma r=b u^{-1}`$. With $`g(u^{-1})=|f(u)|`$ the squared norm of this band's contribution, including $`1/n`$, is therefore at most

```math
\frac{4n}{T^2}J_n(T,g)
  \le n^{o(1)}
  \left(A^2+\frac nT B n^{\Delta(m,\log_n T)}\right).
```

The exponent bound $`\Delta(m,1-h)\ge m-h`$ handles the first term. For the second, $`t=\log_n T\ge 1-h`$ gives

```math
1-t+\Delta(m,t)\le h+\Delta(m,1-h)
```

by the Lipschitz bound. Summing the $`O(\log n)`$ norms by the triangle inequality gives

```math
V_I(f)\le H B n^{\Delta(m,1-h)+o(1)}.
```

This proves Theorem 2 for $`n\le Z^5`$. A separate argument treats larger $`n`$ to retain a loss depending only on $`R`$.
