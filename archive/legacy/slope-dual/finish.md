# Counting the dual rows

[Main results and proof index](README.md)

Fix the pair of labels and $`P,\theta,e`$ as in [Long coordinates](long.md). Use the box (3) there of volume parameter $`V_*=\prod_i M_i\asymp\delta^s J/e`$, the linear form $`y'=\sum c'_i n_i`$, and $`W=C_*r`$. The set $`\mathcal A`$ contains the primes in the first $`m`$ bins not dividing $`W`$. Each has a unit coefficient in the first $`l`$ coordinates. We count rows in the box and divisors $`E'=E/e`$ with

```math
\frac{\varepsilon H}{Pe}\le E'\le\frac{2H}{Pe},\qquad
y'=E'\ell,\quad \ell\ne0. \tag{1}
```

All the conditions of the previous chapters remain in force. We prove that the number of row-divisor pairs is at most

```math
q^{o(1)} V_*\,\prod_{p\mid W}(1-1/p) \tag{2}
```

in the limit order $`N\to\infty`$ then $`q\to\infty`$. Here $`q^{o(1)}`$ means a bound $`C_\sigma q^\sigma`$ for every fixed $`\sigma>0`$, valid for $`N`$ sufficiently large depending on $`q`$ and the fixed parameters.

## 1. Sieve on the box

For $`p\in\mathcal A`$ divide the support of $`|y'|`$ into

```math
T=\{p:\nu_p(y')=1\},\qquad
U_2=\{p:\nu_p(y')\ge2\}.
```

The product of their distinct primes is at most $`X^{2\xi}`$ by [the two small-product restrictions](profiles.md#1-parameters-and-profile). For any fixed pattern $`T,U_2`$ the number of rows is bounded by

```math
\ll_s V_*\, \prod_{p\in U_2}p^{-2}
\prod_{p\in T}p^{-1}
\prod_{p\in\mathcal A\setminus(T\cup U_2)}(1-1/p).
\tag{3}
```

The same bound with extra factor $`O(1/p)`$ holds for rows satisfying [condition (2) of the missing-prime analysis](short.md#3-what-is-left-to-count) at any one specified prime $`p`$ in the first $`m_0`$ bins.

To prove this, assign each prime of $`\mathcal A`$ to its first long coordinate with unit coefficient. Count the shorter coordinates $`i>l`$ first. In the extra condition of (2), if its first unit is on a short coordinate, the linear congruence modulo that prime costs $`O(1/p)`$ already here since $`p\le M_i`$, by fixing the other short coordinates. Otherwise retain the extra condition with the long-coordinate requirements.

For a prime assigned to $`i\le l`$, all earlier coefficients are divisible by that prime. The conditions of divisibility and avoidance modulo this prime thus involve only coordinates $`i`$ and later. In particular they can be handled in descending order of $`i`$. At a square divisibility there is one complication. Earlier coefficients might be divisible by the prime just **once**. To keep the full factor $`p^{-2}`$, first fix the common residue classes of all long coordinates modulo the product

```math
D_*=\prod_{p\in T\cup U_2}p
```

times the extra prime when it is assigned to a long coordinate. Among residue tuples the proportion satisfying these first divisibilities is the reciprocal of the common modulus. This follows by the Chinese remainder theorem since each linear form is primitive there. In the remaining coordinates after division by this common modulus, square divisibility at any prime in $`U_2`$ is now one ordinary congruence modulo that prime. Its first unit is still at the same index. Each avoidance condition at a prime outside the support is also unchanged in this respect.

Proceed in descending order. After fixing later coordinates, each required divisibility gives one class on the current variable, together of modulus at most $`X^{2\xi}`$. Each prime to be avoided there excludes one class after taking those divisibilities into account. Apply the [elementary upper sieve](../grid-witness/sieve.md#2-proof-of-the-sieve-bound). Its intervals have lengths $`\gg\delta X^{\alpha-4\xi-\eta}`$ since $`M_i\gg\delta X^\alpha`$ and the common modulus was at most $`X^{2\xi+\eta}`$. All sieve primes are at most $`X^\eta`$, so the length requirement holds. The resulting factors are the avoidance product in (3) and the extra $`1/p`$ on every prime of $`U_2`$. This proves the stated bounds after summing over the accepted residues. In this paragraph the extra prime, when present, is included in the common modulus once.

## 2. Dividing a given value

For a given nonzero form value, there are at most $`q^{o(1)}`$ possibilities for all the prime powers of $`E'`$ outside the bins. Indeed the primes through $`Z`$ below the bins lie in a fixed finite set and their exponents are bounded by [the conditions on $`D`$](profiles.md#1-parameters-and-profile). Above $`Z`$, the total number of primes of $`|y'|`$ is $`O_\mu(1+\log q)`$ by $`|y'|\le 2H c_0 qN`$ and the polynomial size relative to $`X`$. At most $`O_{B_0}(1+\log(1+\log q))`$ of them can divide $`D`$. Listing that many factors with bounded multiplicities costs $`\exp(O((1+\log(1+\log q))^2))=q^{o(1)}`$.

In the bins $`E'`$ has only available primes, each to power at most one. For each prime of $`U_2`$ use the two choices of inclusion. The subset of $`T`$ included in $`E'`$ has its log sum restricted to an interval of length $`\log(2/\varepsilon)`$ after all other factors have been fixed. Write $`T_0`$ for the part of $`T`$ in the first $`m_0`$ bins. The number of divisors to consider per row is thus

```math
\ll_\varepsilon
q^{o(1)}\, 2^{|U_2|+|T|}\mathcal C(T_0). \tag{4}
```

In fact one may fix the choices on $`T\setminus T_0`$ and cover the resulting interval for $`T_0`$ by boundedly many unit intervals.

For exceptional rows of §1 use (4) with the concentration replaced by one. Sum (3) over the patterns and over each possible extra prime, using the extra $`1/p`$ estimate. The cost is

```math
\ll q^{o(1)} V_*(\log X)^{-9}
\prod_{p\in\mathcal A}(1+1/p+2/p^2)
  \ll q^{o(1)} V_*(\log X)^{-8}.
```

It is negligible in (2), since $`\prod_{p\mid W}(1-1/p)\gg 1/\log X`$ by the elementary prime estimates and the polynomial bound on $`W`$.

For a nonexceptional row, the [two lower profiles](short.md#3-what-is-left-to-count) imply

```math
|T_0\cap\textstyle\bigcup_{i\le t}\mathcal P_i|
  \ge1.85t-3B_q-2|U_2|\quad(1\le t\le m_0).
```

Indeed both $`D`$ and $`\ell`$ contribute their available primes in these bins to $`y'`$, and a repeated prime can lose at most two from their combined count. Since $`m_0/m\to1`$, this gives [the admissible profile](entropy.md#1-statement) through all $`m`$ bins, with slack $`3B_q+2|U_2|`$.

For each $`U_2`$ combine (3) and (4) and apply [divisor concentration (2)](entropy.md#1-statement) to the sum in $`T`$, with available primes reduced to $`\mathcal A\setminus U_2`$. The result, summed over $`U_2`$, costs

```math
\ll_\tau q^{o(1)} V_*\, e^{3\tau B_q}
\prod_{p\mid W}(1-1/p)
\prod_{p}(1+2 e^{2\tau}/p^2).
```

The final product is finite. Since $`B_q`$ is a fixed multiple of $`1+\log q`$ and $`\tau>0`$ is arbitrary, we have proved (2).

## 3. Summing the multipliers and lifts

At fixed $`P,\theta`$ the possible $`e`$ are squarefree, supported on primes of $`C_*`$ not dividing $`r`$. Therefore

```math
\prod_{p\mid W}(1-1/p)\sum_e\frac1e
  \le\prod_{p\mid r}(1-1/p).
```

Sum (2) over $`e`$, recalling $`V_*\asymp\delta^s J/e`$ and $`J=qH/P`$. Each retained $`E`$ has at least a fixed multiple of $`q\delta^d`$ dual vectors in the specified count, yielding distinct integer rows by injectivity of $`D_t^\top`$. Thus the number of these multipliers at fixed $`P,\theta`$ is bounded by

```math
\ll q^{o(1)}\delta\frac{H}{P}
\prod_{p\mid r}(1-1/p).
```

Average over the $`r`$ choices of $`\theta`$ and sum over $`P`$ using

```math
\sum_{P:\ p\mid P\Rightarrow p\mid r}\frac1P
  =\prod_{p\mid r}(1-1/p)^{-1}.
```

Division by $`H`$ gives $`O(q^{o(1)}\delta)=o(1)`$ uniformly in the pair. This is exactly the normalization in [Geometry §3](geometry.md#3-displacements-and-common-lifts).

The discarded weighted mass in upper limit can be made arbitrarily small. The displacement and shortest-length losses are controlled by $`\varepsilon`$ and the prime-power loss by $`P_0,B_0`$. The remaining errors tend to zero in the order $`N\to\infty`$ then $`q\to\infty`$ at fixed choices of those parameters. This proves [Theorem 2](README.md#2-the-small-window-estimate).
