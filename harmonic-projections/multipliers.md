# A lower exponent uniform in the power scale

[Main results and proof index](README.md)

## 1. A diagonal selection

Suppose there is no uniform positive lower bound for $`\max s_i`$ as claimed in [setup §3](setup.md#3-fixing-the-parameters). Choose $`\beta_j\to0`$ and subsequences in §2 there with $`\max s_i\to0`$. Use the same §1 throughout. At the $`j`$th scale we may take $`N`$ arbitrarily large along its subsequence. Select one member for each $`j`$, with $`N`$ increasing sufficiently fast.

Write $`\beta=\beta_j`$, $`X=\lfloor N^\beta\rfloor`$ along this diagonal. We may insist that the $`N^{o(1)}`$ losses in (3)–(6), including the reciprocal Fourier threshold, are $`X^{o(1)}`$ here. We may also insist on this for $`\log N`$ and all divisor counts of positive integers through $`N^{2C+10}`$, by the usual subpower divisor bound with $`C`$ enlarged if necessary. Indeed for each fixed $`\beta_j`$ these requirements hold with tolerance $`X^{1/j}`$ eventually. The progression exclusion of setup §1 holds on this diagonal without any condition at the varying power, since its proof uses a fixed power and arbitrary selections among the covers.

Put $`A=A_2`$, $`B=A_3`$. At each angle in $`\Omega`$ the number of choices of $`|a|`$ is at most $`X^{o(1)}`$. Thus (6), counting only the last two multipliers and using the Fourier threshold, gives

```math
\sum_{m,n}\int |F_2(mt) F_3(nt)|^2\,dt\ge (X/N)X^{-o(1)}. \tag{9}
```

Here $`m,n`$ are positive through $`L=X^{1+o(1)}`$, restricted by $`(m,n)\le X^{o(1)}`$ as in (4). Normalize repeated pairs to a single reduced pair by dividing by their gcd. Each integral is unchanged by Haar invariance, and only $`X^{o(1)}`$ pairs reduce to the same pair, so (9) holds also with reduced pairs only.

## 2. Extracting many ratios

Use $`w_A(u)=|A\cap(A+u)|/N`$ and define $`w_B`$ likewise. For each reduced pair the integral in (9), multiplied by $`|A|^2 |B|^2`$, is the additive energy of $`m\cdot A`$ against $`n\cdot B`$, that is, the number of equalities of ordered differences $`ma-nb=ma'-nb'`$. It equals

```math
|A||B|+2N^2 T_{m,n},\qquad T_{m,n}=\sum_{z\ge1}w_A(nz)w_B(mz).
```

The first terms sum to at most $`L^2 N^2`$, negligible against the lower bound $`N^3 X^{1-o(1)}`$ from (9). Hence $`\sum T_{m,n}\ge NX^{1-o(1)}`$.

Write $`D_m=\sum_{z\ge1}w_B(mz)`$. Then $`\sum_{m\ge1}D_m\le NX^{o(1)}`$ by the divisor bound on differences. For any fixed $`\varepsilon>0`$ there are at most $`X^{1-\varepsilon+o(1)}`$ values of $`m`$ with $`D_m>N X^{-1+\varepsilon}`$. Their total contribution to $`\sum T_{m,n}`$ is at most

```math
X^{1-\varepsilon+o(1)}\sum_{n,z\ge1} w_A(nz)
  \le N X^{1-\varepsilon+o(1)}.
```

Drop these values. Also drop pairs with $`T_{m,n}<N X^{-1-\varepsilon}`$, at similar cost. Since $`T_{m,n}\le D_m`$, this leaves at least $`X^{2-\varepsilon-o(1)}`$ pairs. Taking $`\varepsilon`$ to zero sufficiently slowly gives $`X^{2-o(1)}`$ pairs, each with energy at least $`N^3 X^{-1-o(1)}`$.

For any such pair some translate of $`n\cdot B`$ intersects $`m\cdot A`$ in at least $`N X^{-1-o(1)}`$ points by comparing the energy with the number of pairs. By (3) and [the difference triangle inequality](../short-span/dilate.md#7-a-large-dilate) with this intersection in the middle,

```math
|A-(n/m)\cdot B|\le N X^{1+o(1)}. \tag{10}
```

## 3. Products at a fixed power

Choose a positive even integer $`k`$ with $`k=1/(4\beta)+O(1)`$, and put $`Q=X^k=N^{1/4+o(1)}`$. Choose $`k`$ pairs of (10) independently. Multiply the ratios $`n/m`$ in odd positions and their inverses in even positions. Write $`r/s`$ for this product, using the full products without reduction. The difference triangle inequality applied successively to (10) and its rescaled reverse gives

```math
|s\cdot A-r\cdot A|\le N Q^{1+o(1)}.
```

Indeed the intermediate sets are dilates of $`B,A,B,\ldots`$, of sizes at least $`N X^{-o(1)}`$ each. The loss per step $`X^{o(1)}`$ contributes $`Q^{o(1)}`$ in all.

There are at least $`Q^{2-o(1)}`$ distinct ordered product pairs $`(r,s)`$ with $`r,s\le L^k=Q^{1+o(1)}`$. Each pair comes from at most $`(\tau(r)\tau(s))^k=Q^{o(1)}`$ choices since each original factor divides its product. Here $`\tau`$ is the ordinary divisor function, and the bound is by the diagonal selection. Discard pairs of reduced height below $`Q^{1/2}`$. These number $`O(Q^{3/2+o(1)})`$ by summing $`O(h L^k/h)`$ over reduced heights $`h\le Q^{1/2}`$.

Each remaining pair has additive energy at least $`N^3 Q^{-1-o(1)}`$ by Cauchy–Schwarz. Thus for one dyadic range of reduced heights above $`Q^{1/2}`$, the sum of the integrals of the squared Fourier products for $`A`$ against itself, with both sums divided by $`N`$, is at least

```math
(Q/N) Q^{-o(1)}=(L^k/N)N^{-o(1)}.
```

Use [the inverse for summed squares](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares) with multiplier bound $`L^k`$, exponent loss zero and the parameter called $`\tau`$ there arbitrarily small and fixed below $`1/10`$. The multiplier and reduced height exponents are bounded away from zero as required. It gives progressions of length at most $`N^{1+\xi}`$ containing at least $`N^{1-\xi^2}`$ labels of $`A`$ for arbitrarily small fixed $`\xi>0`$. Diagonalization contradicts the progression exclusion in setup §1. This proves the uniform lower bound.
