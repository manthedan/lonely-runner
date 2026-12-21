# A tail estimate with an arbitrary profile

[Main results and proof index](README.md)

[Statement](README.md#1-the-shifted-test)

## 1. Laws of the two residues

Assume $`\Pr(E)=\rho>0`$, so

```math
\rho=\prod_{p\mid\upsilon}(1-1/p).
```

All measures on $`\mathbb Z_p`$ called uniform are additive Haar or its normalized restrictions. At parameter $`P`$ use the following independent prime coordinates for $`(\alpha,\beta)`$.

* For $`p\le P`$, take $`\beta_p`$ uniform subject to $`\beta_p\equiv\upsilon\bmod p^P`$. Independently take $`\alpha_p`$ uniform, requiring it to be a unit if $`p\mid\upsilon`$.
* For $`p>P`$, take the uniform primitive pair, that is, two uniform coordinates conditioned not both divisible by $`p`$.

Each such law is absolutely continuous relative to the ordinary primitive pair law. It tends weakly to $`\beta=\upsilon`$ and $`\alpha`$ uniform conditional on $`E`$, called the limiting pair. All the estimates below hold also for that pair. We use $`dJ`$ for additive Haar probability. For each $`m\ge1`$ and $`n\in\mathbb Z`$, $`m\alpha+n\beta`$ has density at most $`\rho^{-1}\zeta(2)m`$ relative to $`dJ`$. Indeed drop the unit and primitive conditions at this cost apart from the factor $`m`$, then use the density bound $`m`$ for $`m\alpha`$.

## 2. Summing the densities

Denote the density of $`m\alpha+n\beta`$ by $`D_{m,n}(J)`$. Uniformly in $`X\ge1`$ and in the laws above, for fixed $`C\ge1`$,

```math
\sum_{X\le m\le CX}\frac1{m^2}
\sum_{n=-m-1}^1 D_{m,n}(J)\ll_C \rho^{-1} \tag{1}
```

for Haar almost every $`J`$.

Call the first group of primes in §1 low and its complement high. For the limiting pair all primes are low. Condition on the low coordinates of $`\beta`$, leaving high prime coordinates independent. Write $`d`$ for the low prime part of $`m`$ and

```math
r=r(J)=\prod_{p\text{ low}}p^{\min(v_p(\beta),v_p(J))}.
```

This is finite for almost every $`J`$, since $`\sum_{p\mid\upsilon}1/p<\infty`$. Put $`v_p(0)=\infty`$.

The density on the low primes is at most

```math
\rho^{-1}d\,1_{J\equiv n\beta\bmod d}.
```

This follows by dropping the unit conditions. In addition, it is supported where the greatest common divisor of $`d`$ and $`\beta`$ is **exactly** $`r`$. Indeed if $`v_p(m)<v_p(\beta)`$ then $`\alpha_p`$ is a unit and $`v_p(J)=v_p(m)`$. In the other case $`v_p(J)\ge v_p(\beta)`$. Consequently $`r\mid m`$, and the indicated congruence leaves at most one class of $`n`$ modulo $`d/r`$.

Put $`g=\gcd(m/d,n)`$ and

```math
\Psi(J)=\prod_{\substack{p\text{ high}\\p\mid J}}(1-1/p).
```

The density on the high primes is at most

```math
\zeta(2) g\,1_{g\mid J}\Psi(J/g).
```

At such a prime divide the linear form by the exact common prime power in its coefficients. The resulting form extends to an invertible two-row change of coordinates, so its value has the law of the first entry of a primitive pair. This contributes $`(1-1/p^2)^{-1}`$ times $`1-1/p`$ at a nonunit value, or times one at a unit. Scaling back gives the claimed bound. The product law follows also by taking finite products first, with densities bounded by $`\zeta(2)g`$.

For fixed $`m,g`$ the previous class of $`n`$ modulo $`d/r`$ combines with $`g\mid n`$ to leave at most $`O(mr/(dg))`$ choices in the given range, since $`dg/r\mid m`$. The inner sum in (1), conditional on the low $`\beta`$, is therefore at most

```math
O\left(\rho^{-1}mr\,1_{r\mid m}
  \sum_{\substack{g\mid m/d\\g\mid J}}\Psi(J/g)\right).
```

In the outer sum each $`g`$ restricts $`m`$ to multiples of $`rg`$, with total reciprocal weight $`O_C(1/(rg))`$. Finally

```math
\sum_{\substack{g\mid J\\g\text{ high-prime supported}}}
  \frac{\Psi(J/g)}g=1
```

almost everywhere. The local identity at $`e=v_p(J)`$ is $`(1-1/p)\sum_{a=0}^{e-1}p^{-a}+p^{-e}=1`$. The products converge since $`\sum_{p\mid J}1/p`$ has finite expectation, and each $`e`$ is finite almost surely. This proves (1) after removing the conditioning.

## 3. Position weight

Fix a compact interval $`I\subset(0,1)`$ of positive length, with lower endpoint $`a`$. Let $`s,t`$ be independent uniform variables on $`I,[0,1]`$, independent of the pair. For $`|h|\le a/2`$ fixed put

```math
z'=(mt+n)/s,\qquad x=ms+hz'.
```

For $`0\le\lambda\le1`$ and $`T\ge0`$,

```math
\mathbb E\sum_{m>T}\ \sum_{n=-m-1}^1
m^\lambda 1_{|z'|\le1} f(x,m\alpha+n\beta)
  \ll_I \rho^{-1}\int_{x>aT/2} x^\lambda f(x,J)\,dx\,dJ. \tag{2}
```

For fixed $`m,n`$ change variables from $`s,t`$ to $`x,z'`$, with $`ds\,dt=(s/m^2)\,dx\,dz'`$. The indicated region gives $`am/2\le x\le 2m`$, so at each $`x`$ the estimate is (1) on one multiplicative interval, integrating over $`|z'|\le1`$.

For the limiting pair, use also

```math
\mathbb E\sum_{m\ge1}\sum_{n=-m-1}^1
m^{\lambda-1} f(ms,m\alpha+n\upsilon)
  \ll_I \rho^{-1}\int x^\lambda f(x,J)\,dx\,dJ. \tag{3}
```

This time $`ds=dx/m`$ suffices, giving the same weight $`m^{-2}`$ after extracting $`m^\lambda`$. By [horizontal transfer](transport.md#2-the-shifted-array) the expectations in (3) are unchanged on replacing $`f(ms,m\alpha+n\upsilon)`$ by the corresponding bit under the limiting array law given $`E`$ and $`s\in I`$. Exhausting $`(0,1)`$ proves the weighted summability used in [§2 of the statement](README.md#2-control-of-exceptional-times).
