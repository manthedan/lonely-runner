# Dilations of a determinant

[Main results and proof index](README.md)

## 1. Coefficients and slopes

All sets here are finite. Take a set $`J`$ of $`V`$ distinct nonzero signed integers of absolute value at most $`2J_0`$, with $`J_0\ge1`$, and put

```math
E=\exp(\log(4J_0)/\log\log(16J_0)).
```

For $`Z\ge1`$ let $`\Lambda_Z`$ be the nonzero reduced fractions with both parts of absolute value at most $`Z`$. Write $`C_\gamma`$ for the number of tuples

```math
(\lambda,j,j')\in\Lambda_Z\times J\times J,
  \qquad \gamma=\lambda j/j'.
```

We claim

```math
\sum_\gamma C_\gamma^2\le Z^2 V^2 E^{O(1)} .\tag{1}
```

For coprime positive integers $`x,y\le 4J_0^2`$, the number of $`\lambda,\lambda'\in\Lambda_Z`$ with $`|\lambda/\lambda'|=x/y`$ is at most

```math
\frac{4Z^2\tau(x)\tau(y)}{\sqrt{xy}}.
```

Indeed let $`|\lambda|=a/b`$, $`|\lambda'|=c/d`$ in reduced form. Since $`x\mid ad`$, $`y\mid bc`$, split

```math
x=x_1 x_2,\quad x_1\mid a,\quad x_2\mid d,\qquad
y=y_1 y_2,\quad y_1\mid b,\quad y_2\mid c.
```

The fractions $`(a/x_1)/(b/y_1)`$ and $`(c/y_2)/(d/x_2)`$ are equal and individually reduced. Hence for each splitting there are at most $`Z/\max(x_1,y_2)`$ choices of their common numerator and $`Z/\max(y_1,x_2)`$ of their common denominator. This proves the bound allowing the four sign choices.

Let $`f(n)`$ count pairs $`j,k\in J`$ with $`|jk|=n`$. In a coincidence of $`\gamma`$ the ratio of two $`\lambda`$ values in absolute value is the ratio of two such products. By the [elementary divisor bound](../high-order/harmonics.md#5-allowing-larger-multiplicities), the divisor counts up to $`4J_0^2`$ and the maximum of $`f`$ are $`E^{O(1)}`$. Thus the left side of (1) is bounded by

```math
Z^2 E^{O(1)}\sum_{u,v\le4J_0^2} f(u)f(v)\frac{\gcd(u,v)}{\sqrt{uv}}.
```

Bound the gcd by the sum of all common divisors. The sum is then at most

```math
\sum_{q\le4J_0^2}\left(\sum_{h\le4J_0^2/q}f(qh)/\sqrt h\right)^2
  \le (1+\log(4J_0^2))\sum_u\tau(u) f(u)^2\le E^{O(1)} V^2
```

by Cauchy and $`\sum f=V^2`$. This proves (1).

## 2. Two weighted lists

For multisets $`X,X'`$ of integers, each of cardinality at most $`2m\le2N`$, suppose the largest point multiplicity is $`p`$. Count ordered quadruples with multiplicity by

```math
P_\gamma(X,X')=\#\{(x,y,x',y')\in X^2\times (X')^2:
\gamma(x-y)=x'-y'\ne0\}.
```

Then

```math
\sum_{\gamma\ne0} P_\gamma(X,X')^2
  \ll m^6 p^2\log(2N).\tag{2}
```

For a single set $`B`$ on both sides with no multiplicities, [the grid count](../grid-orders/grid-harmonic.md#1-a-fourth-moment-for-different-dilations) gives the bound $`O(|B|^6\log(2|B|))`$. Negative slopes cost a factor two on exchanging $`x',y'`$.

For the general case sample a set $`B`$ independently at each point of the union, with probability equal to its larger multiplicity divided by $`p`$. Take nonempty lists. A given quadruple lies in $`B`$ with probability at least the product of its requested four multiplicities divided by $`p^4`$, including when some of the points coincide. Hence $`P_\gamma(X,X')\le p^4\mathbb E P_\gamma(B,B)`$. The triangle inequality in the Euclidean norm bounds its norm by

```math
O(p^4\sqrt{\log(2N)}\,\mathbb E|B|^3).
```

Since $`\mathbb E|B|\le4m/p`$ and $`m/p\ge1/2`$, expansion over triples and independence at distinct points give $`\mathbb E|B|^3\ll(m/p)^3`$. This proves (2).

## 3. Determinants at small slopes

Use [the parameters $`H,h,W,\theta,\alpha,\gamma`$](powers.md#1-notation) with $`L=N/H`$. Use two parameters $`I_0,J_0`$ in $`[1,2H]`$ and $`M=I_0 J_0`$. Take index sets $`I,J`$ of distinct signed nonzero integers of absolute value at most $`2I_0,2J_0`$ and of sizes $`U,V`$ respectively. At each $`i\in I`$ take a multiset $`X_i`$ of integers of size at most $`2\rho N/U`$ and point multiplicity at most $`p`$. At each $`j\in J`$ take $`Y_j`$ of size at most $`2\sigma N/V`$ with multiplicity at most $`q`$. Suppose all entries are bounded in absolute value by a fixed power of $`N`$, and assume

```math
\begin{gathered}
N^{-1/3}\le\rho,\sigma\le1,\qquad
u=p/H,\quad v=q/H,\qquad u J_0,v I_0\ll1.
\end{gathered} \tag{3}
```

Write

```math
\mathcal B(t)=\sum_{i\in I,j\in J}
\#\{x\in X_i,\ y\in Y_j:\ jx-iy=t\}.
```

For fractions in lowest terms use the count

```math
\mathcal R(Z)=\sum_{\lambda=a/b\in\Lambda_Z}
\sum_{at=br,\ t,r\ne0}\mathcal B(t)\mathcal B(r).
```

Put $`z=Z/L`$. In this chapter $`F\lesssim G`$ abbreviates

```math
F\le W^{O(1)} M^{O(1)/\log h} G
```

where the implicit constant in the exponent of $`M`$ is absolute and independent of $`\kappa`$. The exponent of $`W`$ may depend on $`\kappa`$ and the fixed polynomial size exponents. We claim

```math
\frac{\mathcal R(Z)}{N^3 H Z}
  \lesssim \rho\sigma\sqrt{uv}
\sqrt{(\rho+z I_0)(\sigma+z J_0)}. \tag{4}
```

For fixed $`\lambda,i,i',j,j'`$ allow also zero determinants and write the equation as

```math
ajx-bj'x'=aiy-bi'y'.
```

Count the choices for each common value and apply Cauchy over the value and the five fixed indices. This bounds $`\mathcal R(Z)`$ by $`\sqrt{S_X S_Y}`$, where $`S_X`$ sums solutions to

```math
aj(x_1-x_2)=bj'(x'_1-x'_2)
```

over these indices with $`x_1,x_2\in X_i,\ x'_1,x'_2\in X_{i'}`$, and $`S_Y`$ is the analogous count on the other side.

The two zero differences contribute at most $`O(Z^2 U^2 V^2(\rho N/U)^2p^2)`$ to $`S_X`$. For nonzero differences at fixed $`i,i'`$ the count is

```math
\sum_\gamma C_\gamma P_\gamma(X_i,X_{i'})
  \lesssim Z V (\rho N/U)^3 p
```

by (1), (2) and Cauchy, since $`E^{O(1)}\lesssim1`$ with $`E`$ from Section 1. Indeed for $`\log J_0\le\sqrt h`$ we have $`E\le W^{O(1)}`$, and otherwise $`\log\log(16J_0)\ge(\log h)/2`$. Thus

```math
S_X\lesssim Z N^3 (V/U)p \rho^2
  \left(\rho+\frac{ZUVp}N\right).
```

We have $`ZUVp/N=zUVu\ll z I_0`$ by (3). Interchanging the two sides gives $`S_Y`$. Taking the geometric mean proves (4).

## 4. The large slopes

A complementary bound is

```math
\frac{\mathcal R(Z)}{N^3 H Z}
  \lesssim z^{\alpha-1}(\rho\sigma)^{2-\alpha/2}(uv)^{\alpha/2}. \tag{5}
```

Indeed the case $`Z=1`$ of (4) gives

```math
\sum_{t\ne0}\mathcal B(t)^2
  \lesssim N^3 H(\rho\sigma)^{3/2}\sqrt{uv}.
```

Here $`I_0/L,J_0/L\ll N^{-1/3}`$ since $`H=N^{o(1)}`$. Also $`\sum_t\mathcal B(t)\le4\rho\sigma N^2`$.

On the positive integers put $`f(t)=\mathcal B(t)+\mathcal B(-t)`$. Every nonzero pair $`t,r`$ counted in $`\mathcal R(Z)`$ determines its slope and satisfies $`\sqrt{|tr|}/\gcd(t,r)\le Z`$. The [pair estimate (2)](powers.md#2-a-pair-estimate) and Hölder give

```math
\mathcal R(Z)\lesssim Z^\alpha
\|f\|_{2/(2-\alpha)}^2
  \le Z^\alpha \|f\|_1^{2-2\alpha}\|f\|_2^{2\alpha}.
```

The two norm bounds just given prove (5).

## 5. The norm after signed multipliers

For $`k\ne0`$ let $`F(k)`$ count these determinants with a nonzero signed multiplier $`l`$, $`|l|\le K L`$, such that $`lt=k`$. Take $`1\le K\le W`$. We prove

```math
\boxed{\displaystyle
  \left(\sum_{k\ne0} F(k)^2\right)^{1/2}
  \lesssim N^2(\rho\sigma)^{3\gamma/2}
  (Muv)^{\gamma/2}(uv)^{\theta/5}.} \tag{6}
```

The exponent $`3\gamma/2`$ will allow the use of [the frequent divisor bound](powers.md#4-frequent-divisors) on each side.

In a coincidence $`lt=l'r`$ the ratio $`l/l'=r/t`$ belongs to $`\Lambda_{KL}`$. Take dyadic upper endpoints $`Z`$ for its height. Each reduced pair with height in $`(Z/2,Z]`$ gives at most $`4K L/Z`$ choices of $`l,l'`$. Thus

```math
\frac{\sum_{k\ne0} F(k)^2}{KN^4}
  \le 4\sum_Z \frac{\mathcal R(Z)}{N^3 H Z}.
```

There are $`O(\log N)=O(W)`$ bands. Write $`S=\rho\sigma`$. It suffices to bound the square root of each summand on the right, divided by $`S^{3\gamma/2}(Muv)^{\gamma/2}`$, by $`\lesssim(uv)^{\theta/5}`$.

If $`z=Z/L\le S(uv)^{1/10}`$, use (4). Here $`Muv\ll1`$ by (3), so $`z\ll1`$ and

```math
(\rho+z I_0)(\sigma+z J_0)
  \ll S+zM\le S(1+M(uv)^{1/10}).
```

The resulting bound after division is

```math
\begin{aligned}
  &\lesssim S^{3/4-3\gamma/2}
    (uv)^{1/4-\gamma/2} M^{-\gamma/2}
    (1+M(uv)^{1/10})^{1/4}\\
  &\ll (uv)^{\theta/2}+(Muv)^{\theta/2}(uv)^{1/40}
    \ll (uv)^{\theta/5},
\end{aligned}
```

using $`\theta\to0`$. Otherwise by (5) and $`z>S(uv)^{1/10}`$ the bound after division is

```math
\begin{aligned}
  &\lesssim z^{-\theta/2}
    S^{1-\alpha/4-3\gamma/2}(uv)^{\alpha/4-\gamma/2} M^{-\gamma/2}\\
  &\le S^{5\theta/4} (uv)^{\theta/5} M^{-\gamma/2}
    \le (uv)^{\theta/5}.
\end{aligned}
```

This proves (6).
