# Paths at height exponent above two

[Main results and proof index](README.md)

## 1. The anchored setting

Take the [two-cap graph](../one-anchor/README.md#1-graph-and-notation), allowing $`\mu>2`$ in place of $`\mu>5/2`$. We give the precise assumptions. A weighted finite family consists of possibly parallel edges carrying

```math
aX+bY+cZ=0,\qquad X=x/G,\quad Y=y/G,\quad Z=z/G
```

for positive integer speeds $`x,y,z`$ and a common positive integer divisor $`G`$. There are at most $`N`$ distinct labels in each position, all bounded by a fixed power of $`N`$. We use limiting exponents $`[u]=\lim\log_N|u|`$ with uniform convergence over the edges considered. We call a bound $`N^{o(1)}`$ a subpower bound.

* For $`0<\alpha\le1`$ take integer coefficients $`|a|\le N^{\alpha+o(1)}`$, $`[b]=[c]=\alpha`$. The coefficient $`a`$ may vanish.
* Use a common scale $`M`$ with $`[M/G]=\mu>2`$, $`x,y,z\le M N^{o(1)}`$, and take limiting speed exponents. If $`[x/M]<0`$ require $`[y/M]=[z/M]=0`$.
* The gcds $`(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)`$ are subpower. Parentheses on integers denote gcds in such conditions.
* At the indicated pairs, for all positive integers $`n`$ the nonnegative weights obey

```math
\sum_{x,y\ \mathrm{fixed},\ n\mid c} w\le N^{o(1)}/n,
  \qquad
\sum_{x,z\ \mathrm{fixed},\ n\mid b} w\le N^{o(1)}/n.
```

Each inequality is an opposite divisor bound, or cap. It includes the sum over $`G`$.

Use $`0<\nu\le1`$ with $`\mu\ge2+\nu`$. A family with total weight $`N^{2-o(1)}`$ is called large. It is always permissible to take a further large restriction and subsequence, for example to fix common dyadic bands for finitely many quantities, signs or limiting exponents. A quantity is specified by given data if it belongs to a list of $`N^{o(1)}`$ possible values determined by those data.

## 2. Two inequalities from the paths

Fix a positive divisor $`d`$ of $`|c|`$ at each edge, with

```math
\rho=\alpha-[d]>0.
```

Take a specified divisor of $`|b|`$ given $`x,y,d`$, and one of $`|c|/d`$ given $`x,z`$, each of maximal possible exponent on any further large restriction. Write $`f,u`$ for these exponents respectively and put

```math
e=\alpha-f,\qquad r=\rho-u,\qquad S=e+r.
```

The maxima are available simultaneously. For the first take a sequence approaching the supremum, retaining one sufficiently late index of each so that all losses in the exponent of the list size, total weight and previous estimates tend to zero. This follows [the maximal-divisor convention](../prime-cells/iteration.md#2-pairing-at-the-opposite-prime). The attained maximum persists on all further large restrictions, so one can proceed in order through any fixed finite collection. When prescribing a specified divisor in the path argument one may fix it per data value by keeping a most productive choice, at subpower cost.

We use the [weighted path calculation](../high-primes/main.md#3-a-weighted-path-calculation) through its two inequalities (2), in the [parallel-edge version](../one-anchor/no-own.md#the-weighted-path-inequalities). For every integer $`i\ge1`$ and $`j\ge0`$ these give

```math
\begin{aligned}
  \rho+jS &\le 1+\big((2j+1)S-\mu\big)_+,\\
  \rho-q+iS &\le 1+\big(2iS-\mu\big)_+,\qquad q=\min(e,r).
\end{aligned}\tag{1}
```

Here the own parts left and right have residual exponents $`e,r`$ because we can prescribe the two maximal divisors before selection. Every selected divisor is specified at its corresponding endpoint. To prescribe both at once, start with the fixed divisors just described and require their multiples at every frequency threshold in that calculation. Each eligible list starts nonempty after the low-degree deletions, and the growth and residual tests still apply.

For clarity we check the range of this input. No use of $`\mu>5/2`$ is needed in (1). The passage to parallel edges uses $`2\alpha<\mu`$ at fixed $`x,G,y,z`$. Distinct slopes $`b/c`$ are separated by at least $`X N^{-2\alpha-o(1)}`$ by eliminating $`Z`$ modulo $`X`$. Their range has length at most $`N^{o(1)}x/M`$, using the equation if $`x`$ is slow. Each slope fixes both coefficients up to subpower choices by the gcd bound. Thus the cap on $`c`$ gives aggregate weight $`N^{-\alpha+o(1)}`$ between two fixed vertices.

In the path calculation the left vertices are $`y,d`$, the right vertices $`z`$, in a component $`x,G`$. Their respective local weights are $`dw,w`$. The selection and pruning there give subpower many copies with fixed factors of exponents $`f,u`$ and local degree at least $`N^{-o(1)}`$. The signed residuals have exponents $`e,r`$. For any fixed length $`k`$ the path tests retain local weight at least $`N^{-o(1)}`$ at each step and give subpower gcd between the products of departing and arriving residuals. For given endpoint copies these products have at most

```math
N^{o(1)}(1+N^{kS-\mu})
```

possible ratios, by the same spacing test after telescoping the congruences and the relative real errors. The ratio recovers the residual lists up to subpower choices. For a prescribed arriving residual of exponent $`p`$ the total local weight at a step to an interior vertex is bounded by $`N^{-p+o(1)}`$ by the opposite cap. At the final step use the aggregate bound just checked, allowing $`N^{1+[d]+o(1)}`$ terminal copies on the left and $`N^{1+o(1)}`$ on the right. Including the local normalization at the penultimate vertex, the last step thus costs at most $`N^{1-\rho+o(1)}`$ with all endpoints counted. Comparing with the path lower bound gives (1) by using odd lengths and starting even lengths on the side with smaller residual exponent. This checks the hypotheses independently of subsequent uses of $`\mu>5/2`$ in the cited proofs.

## 3. The interval missed by every even path

The two consequences we need are

```math
\begin{aligned}
  S>0 &\ \Longrightarrow\ e\ge\nu,\\
  L_i&=i e+\rho+(i-1)r\ \notin\ (1,1+\nu)\qquad(i\ge1).
\end{aligned}\tag{2}
```

For the first assertion use the first crossing above one on the left sides of (1) in order of path length. It exists if $`S>0`$. For length $`2i`$ the previous left side gives $`(i-1)S\le1-\rho`$ and the even inequality gives $`\mu\le1-\rho+i S+q`$. For length $`2j+1`$ with $`j\ge1`$ the previous left side gives $`jS-q\le1-\rho`$, while $`\mu\le1-\rho+(j+1)S`$. Both imply

```math
\mu\le2-2\rho+S+q\le2+e
```

since $`q\le r\le\rho`$. This is the [general first crossing](../prime-cells/iteration.md). For the second assertion use $`q\le r`$ and $`L_i=iS+\rho-r\ge iS`$ to obtain

```math
L_i\le 1+(2L_i-\mu)_+.
```

Thus $`L_i>1`$ implies $`L_i\ge\mu-1\ge1+\nu`$.
