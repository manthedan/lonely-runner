# Freezing coordinates of a branch

[Statements](README.md) · [Counting branches](count.md) · [Choosing the intervals](intervals.md)

We prove incompatibility in (4) when $`a>.96u_C`$, with any choice of prime ranges. Set $`u=u_C,\ \theta=\theta_C,\ z=u-a`$. By (4),

```math
0\le\theta\le z<.04u,\qquad \rho_C>z.
\tag{13}
```

## 1. Coordinates determined by a point

Use the data at $`C`$. There are $`\asymp_* R_C T`$ incidences, each between one point and one matching branch. Choose $`I\subseteq C`$ of largest cardinality for which there is a function of the point specifying the coordinates on $`I`$ so that $`\gtrsim R_C T`$ incidences respect these choices. Allow passage to any subsequence for this selection. Let $`J=C\setminus I`$ and work with the incidences respecting the function.

At a point $`x`$ let $`V(x)`$ count such branches. For each $`i\in J`$ the sum over the points of the largest multiplicity of any one prime in position $`i`$ saves a power against $`R_C T`$. Otherwise we could extend the function, since the point determines the direction at that prime. Thus for some fixed $`\epsilon>0`$ we can discard points losing $`o(1)`$ of the incidences, so that at each remaining point and every $`i\in J`$ no prime is used more than $`N^{-\epsilon}V(x)`$ times. Indeed take $`\epsilon`$ smaller than half the above savings.

Group points and branches by the coordinates on $`I`$. This partitions both sets. In a group use $`U'`$ for the number of remaining points, $`R'`$ for the number of branches and $`M'`$ for the number of incidences. Ignore points with zero degree. We have

```math
U'\lesssim T N^{\theta_J},\qquad
\sum U'\lesssim T N^\theta.
```

Choose one nonempty group with

```math
M'\gtrsim R' T,\qquad M'\gtrsim U' N^{\rho_C-\theta}.
\tag{14}
```

Indeed $`\sum M'\gtrsim R_C T`$ and $`\sum R'\le R_C`$, so the two lower cutoffs can each lose at most one quarter by suitable subpower factors. We now have $`U'\gtrsim T`$.

## 2. Small remaining exponent

Suppose $`a_J>0`$. Counting ordered pairs at each branch in the chosen group gives

```math
(M')^2/R'\lesssim (U')^2.
```

Indeed by Cauchy–Schwarz there are at least $`(M')^2/R'`$ pairs with multiplicity. Those on the same line through zero cost at most $`\lesssim G M'`$ since the points are distinct and satisfy (2). This is negligible by (14). The remaining multiplicity is subpower by the determinant argument in [Counting branches §1](count.md#1-a-block-of-coordinates). Hence (14) gives

```math
N^{\rho_C-\theta}\lesssim M'/U'\lesssim U'/T\lesssim N^{\theta_J}.
```

But $`\rho_C\ge z+\theta_J+E_J`$ by (4), where $`E_J\ge .1\theta_J`$ by (3). This contradicts $`\theta\le z`$ if $`\theta_J>0`$, and $`\rho_C>z`$ if $`\theta_J=0`$.

## 3. Large remaining exponent

We are left with $`a_J\le0`$, so $`u_J\ge a>.96u`$. Use $`l`$ from [Moments §2](moments.md#2-the-choice-of-moment) with $`u_J`$ replacing its parameter $`u`$. Each restriction to $`J`$ of a branch in the group gives an indicator of prescribed directions on these positions.

Let $`F`$ sum the products of these indicators over ordered $`l`$-tuples of branches in the group having no repeated primes on $`J`$. At each remaining point in the group this gives at least $`(1-o(1))V(x)^l`$, since each already chosen branch excludes at most $`|J|N^{-\epsilon}V(x)`$ choices. Under independent uniform symbols each such product has mean at most $`\lesssim N^{-l u_J}`$. Thus

```math
\mathbb E |F|^2\le(R')^l\mathbb E F\lesssim (R')^{2l}N^{-l u_J}.
```

Use (6), (14) and convexity over the $`U'`$ points. They give

```math
U'(R'T/U')^l
  \lesssim U'(M'/U')^l
  \lesssim (U'N^{1.003-\gamma})^{1/2}(R')^l N^{-l u_J/2}.
```

By (7) we get $`[U'/T]\ge.115 u_J`$. This contradicts $`[U'/T]\le\theta<.04u`$. This argument used a nonnegative polynomial throughout the last step.
