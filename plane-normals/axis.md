# One row on the axis

[Results and notation](README.md)

At most one row can lie on the long axis since all pair determinants are nonzero. We give a separate proof of both results in this case. After permuting the roles write

```math
x_1=(a,u),\quad x_2=(b,v),\quad x_3=(0,t),\qquad abt\ne0.
```

Use $`a,b`$ for scalar transverse coordinates in this chapter. Write $`a/b=A/B`$ with coprime signed integers $`A,B`$, and put

```math
S=\max(|A|,|B|),\qquad W=B u-A v\ne0.
```

Clearing $`W,t`$ by a common denominator and using ordinary gcd on the resulting integers gives the primitive relation proportional to $`(B t,-A t,-W)`$. Thus

```math
h=\frac{\max(S|t|,|W|)}{(|t|,|W|)}, \tag{20}
```

using the rational gcd, which scales linearly upon clearing denominators.

## 1. The weighted graph bound

For positive rationals use

```math
T(x,y)=xy/(x,y)^2,\quad
W_z(m)=\exp\left(z\sum_{p>z,\ p\mid m}1/p\right),\quad
T_z(x,y)=T(x,y)/W_z(T(x,y)),
```

where $`z=0`$ or $`z\ge20`$. The gcd convention makes $`T`$ integral. The estimate [Scale Mass (3)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) applies on dyadic intervals after clearing all denominators on both sides together. Write $`q=5/2`$ and $`\gamma=1-1/q`$.

Here is the form we use. Take two weights on positive rationals of masses $`\ll1`$ and pointwise bounds $`O(1/M_1),O(1/M_2)`$ respectively. For pairs satisfying

```math
\frac{\max(S y,x)}{(x,y)}\le R,\qquad W_z(T(x,y))\ge Z
```

with $`S\ge1,\ Z\ge1`$, the product mass is at most

```math
\ll\left(\frac{R^2}{S Z M_1 M_2}\right)^{1/q}. \tag{21}
```

Indeed decompose according to dyadic ranges $`2^i\le x<2^{i+1}`$ and $`2^j\le S y<2^{j+1}`$. Then $`T_z\le 2 R^2 2^{-|i-j|}/(S Z)`$. If the masses on the two parts are $`x_i,y_j`$, the graph bound gives (21) times

```math
2^{-|i-j|/q}(x_i y_j)^\gamma.
```

For weights, integrate the unweighted estimate over the superlevel sets, using Hölder's inequality in each weight variable with the given sup bounds. Sum by Cauchy–Schwarz at fixed $`i-j`$ and a geometric series. Parts with either mass below $`\eta`$ save an extra factor $`\eta^{\gamma-1/2}`$ in this bound.

## 2. Applying the graph bound twice

Normalize each list by assigning mass $`1/N`$ per row. The counts of rows above transverse coordinates $`a,b`$ are $`n_a,m_b`$ respectively. Group $`a`$ into grades $`\lambda_1`$ a power of two with $`n_a\asymp N/\lambda_1`$, using disjoint dyadic bins. Do likewise for $`b`$ with $`\lambda_2`$. Use $`X_i,Y_j`$ for the masses of grades $`\lambda_1=2^i,\lambda_2=2^j`$. We may suppose $`i\le j`$ by symmetry.

For fixed $`a,b`$ condition the first two positions uniformly over the two fibers. Then $`|W|`$ has atom masses at most $`2/\max(n_a,m_b)`$, since fixing either coordinate and the signed difference fixes the other coordinate. Drop $`W=0`$. The axis variable $`|t|`$ has masses at most $`2/N`$. For parameters $`L_0\ge1`$ and $`Z_1,Z_2\ge1`$ impose

```math
h\le L_0 N,\qquad W_z(T(|a|,|b|))\ge Z_1,\qquad
W_z(T(|W|,|t|))\ge Z_2.
```

By (20) and (21) the conditional contribution for fixed $`a,b`$ is

```math
\ll\left(\frac{L_0^2\lambda_1}{S Z_2}\right)^{1/q}.
\tag{22}
```

On the other hand the grade-pair mass with $`S\le U`$ is at most

```math
\ll\left(\frac{U^2}{\lambda_1\lambda_2 Z_1}\right)^{1/q}
(X_iY_j)^\gamma, \tag{23}
```

by (21) with $`S`$ in that formula set to one, and the mass refinement in its proof. Absolute values merge at most two transverse coordinates here. For $`U<1`$ the restricted mass vanishes.

Use (22) above $`U=(L_0^2\lambda_1^2\lambda_2 Z_1/Z_2)^{1/3}`$ and (23) below it. Thus each grade pair contributes

```math
\ll\left(\frac{L_0^4}{Z_1 Z_2^2}\right)^{1/(3q)}
2^{-|i-j|/(3q)}(X_i Y_j)^\gamma. \tag{24}
```

This also holds with the grades reversed. The last two factors sum to $`O(1)`$ with the same small mass saving as in §1.

For Theorem 2 every prime dividing two primitive entries divides $`T(|a|,|b|)`$ or $`T(|W|,|t|)`$ by the coprime reduction in (20). On $`k\le\lambda<k+1`$ for large integers $`k`$, take $`z=k^2`$, $`L_0=e^{k+1}`$. By (2) one of $`Z_1,Z_2`$ can be $`e^{\delta k^2/2}`$ with the other one. The bound (24) is summable in $`k`$ with a vanishing tail, proving the theorem.

## 3. The dense case

Suppose $`\gg N^3`$ triples on this configuration have $`h\le C N`$. Take $`Z_1=Z_2=1`$ and $`L_0=\max(1,C)`$. By (24) we can keep one pair of grades $`\lambda_1\asymp\lambda_2\asymp\Lambda`$ with positive total mass of such triples. Indeed tails in the grade difference or small masses contribute arbitrarily little, and boundedly many pairs remain. By (22) and (23) we can require $`S\asymp\Lambda`$. Fix a pair $`a,b`$ for which a positive conditional mass in (22) remains.

Put $`M=N/\Lambda\asymp n_a\asymp m_b`$. Remove values of $`|W|`$ of conditional mass below $`\epsilon/M`$ for sufficiently small fixed $`\epsilon`$. By (21) with $`M_1=M/\epsilon`$ their total contribution costs $`O(\epsilon^{1/q})`$. Each remaining value has mass $`\asymp1/M`$, and each axis value has mass $`\asymp1/N`$. By the dyadic refinement of (21) we can fix a pair of dyadic intervals for $`|W|,S|t|`$ of comparable scales, with $`\gg M N`$ good distinct value pairs. Thus $`|W|\asymp S X`$, $`|t|\asymp X`$ on the selected sets, and

```math
T(|W|,|t|)\ll N^2/S\ll M N.
```

Apply the [dense case of Scale Mass §1](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) with unequal side sizes $`M,N`$. This gives comparable positive rationals $`z_W,z_t`$ and descriptions

```math
\begin{split}
|t|&=z_t r/s,\qquad s\asymp D_t=\sqrt{N z_t/X},
  \qquad r\ll N/D_t,\\
|W|&=z_W r'/s',\qquad s'\asymp D_W=\sqrt{M z_W/(S X)},
  \qquad r'\ll M/D_W
\end{split} \tag{25}
```

with positive integer fractions, for $`\gg N`$ values of $`|t|`$ and $`\gg M`$ of $`|W|`$. To check the unequal sizes, clear all denominators by one factor. In the cited maximization replace $`N^2`$ by $`MN`$. The comparison still bounds the scale mismatch $`F`$ by a constant and gives positive density with side sizes $`\asymp M,\asymp N`$. Thus the two reference numbers have bounded ratio in both directions by the definition of $`F`$. Delete the lowest heights below $`c M`$ and $`c N`$ on the respective sides. This costs at most a small constant fraction of the edges for sufficiently small fixed $`c`$, by the individual counting estimate. The surviving heights are then $`\asymp M,\asymp N`$ since their product is $`O(MN)`$. Undoing the common dilation gives (25).

Now $`D_t\asymp\Lambda D_W`$ and $`D_W\gg1`$. If $`D_t`$ diverges along a subsequence the first description in (25) gives (1) on the axis. Otherwise we may pass to a subsequence with $`D_t,D_W,\Lambda`$ bounded. Then $`M\asymp N`$. The selected $`|t|`$ lie in an arithmetic progression of length $`O(N)`$ by clearing the bounded denominators. Similarly the selected signed differences $`W`$ lie in such a progression.
By the lower atom mass on $`|W|`$, $`\gg N^2`$ pairs of second coordinates have these differences. Fixing $`u`$ or $`v`$ in turn gives $`\gg N`$ rows in a translated progression of length $`O(N)`$ in each of the first two roles, since $`A,B\ne0`$. This proves Theorem 1.
