# An interval excluded by pairing at any divisor

[Main results and proof index](README.md)

Use the [two-cap assumptions](README.md#2-two-bounds-with-the-same-anchor), initially allowing any $`\mu>2`$. We may pass to further subsequences and large restrictions throughout. In particular one may fix signs and dyadic ranges and take limiting exponents of any fixed finite list of positive polynomially bounded integers. A quantity is specified by some parameters if it belongs to a list of subpower size given those parameters.

## 1. Uniform loss at exponent one

Allow the common exponent $`\beta`$ of the two multipliers to be any fixed positive number, with the anchor coefficient of magnitude at most $`N^{\beta+o(1)}`$. Take $`\mu\ge 2+\lambda`$ with fixed $`0<\lambda\le 2/5`$. We have for some $`\eta=\eta(\lambda)>0`$

```math
\beta\le1-\eta\qquad\text{or}\qquad
\beta\ge\mu-1. \tag{4}
```

The margin is independent of the original polynomial height bound.

For $`\beta>1`$ this is [the spacing estimate](../prime-cells/iteration.md#1-graphs-at-one-anchor). In detail, at fixed $`x,G,y,z`$ the slopes $`b/c`$ have range of length at most $`N^{o(1)}x/M`$. This follows by size if $`[x/M]=0`$, and otherwise by the bound on $`|bY+cZ|`$ and $`[y/M]=[z/M]=0`$. The cross determinant for two slopes is divisible by $`X`$ up to subpower loss by $`(X,Y)=N^{o(1)}`$. Thus there are at most $`N^{o(1)}(1+N^{2\beta-\mu})`$ slopes. Each determines $`b,c`$ up to subpowers since $`(b,c)`$ is subpower. At $`x,y`$ the cap on $`c`$ bounds the total weight for each such value by $`N^{-\beta+o(1)}`$. Summing over at most $`N^{3+o(1)}`$ choices of the three speeds and $`G\mid x`$ gives

```math
\beta\le 1+(2\beta-\mu)_+,
```

which suffices.

For $`0<\beta\le1`$ the [coefficient recovery bound](../coefficient-recovery/consequences.md#1-every-proper-omission) gives $`\mu-2\le\beta`$, so $`\mu\le3`$. We may fix $`G`$ to a single value on a large family. Indeed put $`n_j`$ equal to the number of multiples of $`j`$ in the first and second lists together. Then $`\sum_j n_j\le N^{1+o(1)}`$ by the divisor bound. By (2) at $`n=1`$ the weight with $`G=j`$ and $`n_j<N^{1-\epsilon}`$ summed over such $`j`$ is at most

```math
N^{o(1)}\sum_{j:n_j<N^{1-\epsilon}}n_j^2
  \le N^{2-\epsilon+o(1)}.
```

Send $`\epsilon`$ to zero slowly and fix one of the remaining subpower many choices.

After division by this $`G`$, the labels $`X,Y,Z`$ are at most $`N^4`$ and their reduced triple height is at least $`N^{2+\lambda/2}`$ for all large indices. This uses $`\max(X,Y,Z)=N^{\mu+o(1)}`$ and $`(X,Y)`$ subpower. Divide the coefficient tuple by its gcd, which is subpower by $`(b,c)`$. At each pair $`X,Y`$ any given absolute value of the resulting third coefficient carries at most $`N^{-\beta+o(1)}`$ weight, by the possible subpower factors and the cap on $`c`$. Thus, summed over pairs, the number of distinct values is at least $`N^{2+\beta-o(1)}`$. By [the distinct-value version of the quadratic theorem](../one-multiplier/README.md#1-statement) it is at most $`N^{3-\eta}`$, with $`\eta>0`$ depending only on $`\lambda`$. This proves (4).

## 2. An arbitrary tag

Return to $`\alpha\le1`$ and choose $`d\mid |c|`$ on every edge. Choose $`F\mid |b|`$ of maximal exponent subject to being specified by $`x,y,d`$ on some further large family. We can first pass to a large restriction realizing this maximum. Indeed a diagonal subsequence attaining the supremum can be taken with all losses subpower, as in [the maximal-divisor convention](../prime-threshold/paths.md#2-two-inequalities-from-the-paths). This maximality persists under further large restrictions. Fix $`F,G`$ as functions of $`x,y,d`$ at subpower cost by retaining most productive choices, using $`G\mid x`$. Take $`c`$ positive by changing signs if necessary. Put

```math
b=F R,\qquad c=d S,\qquad
f=[F],\quad e=[R],\quad \rho=[S],\quad
\beta=e+\rho=2\alpha-[d]-f.
```

**Pairing lemma.** If $`\beta>0`$ then (4) holds for this $`\beta`$, with the same margin. Moreover when $`\rho>0`$ we have $`e\ge\mu-2`$, by [coefficient recovery](../coefficient-recovery/consequences.md#1-every-proper-omission).

Here is the [pairing argument](../prime-cells/iteration.md#2-pairing-at-the-opposite-prime), including the case of an arbitrary composite $`d`$. Take all ordered pairs at each setting $`x,y,d`$ with weights $`d w_1w_2`$. The total weight is large by Cauchy–Schwarz, since $`\sum 1/d\le N^{2+o(1)}`$ over these settings by the harmonic sum. Both marginal weights are at most a subpower times the original by (2). Denote the third labels by $`z_1,z_2`$ and write $`Z_i=z_i/G`$. We have

```math
\frac{a_1R_2-a_2R_1}{d}X+R_2 S_1 Z_1-R_1 S_2 Z_2=0. \tag{5}
```

Multiply through by $`(d,X)`$ to make the first coefficient integral. Indeed the difference in its numerator times $`X`$ is divisible by $`d`$, and $`(d,X)`$ is subpower by $`(c,XY)`$. The first coefficient has magnitude at most $`N^{\beta+o(1)}`$ after this multiplication.

On no large restriction of these pairs can a divisor of $`R_2`$ of positive exponent be specified by the **entire first edge**. Otherwise, at each $`x,y,d`$ choose a first edge whose list covers the greatest second-edge weight. Since $`d\sum w_1\le N^{o(1)}`$ at each setting, the chosen lists still work on a large family of second edges. This would increase the exponent of $`F`$ by multiplying it by the specified divisor. The same observation holds with the orders reversed. It also applies when $`\rho=0`$.

After negligible deletions $`(R_1,R_2)`$ is therefore subpower by listing divisors of $`R_1`$. Also $`(S_1,S_2),(S_1,Z_2),(S_2,Z_1)`$ are subpower, using (2) with $`dn\mid c_i`$ for each divisor $`n`$ of the other $`S`$ or label in the appropriate order. For these deletions one first imposes a fixed positive exponent cutoff and then lets it tend to zero sufficiently slowly. The two new multipliers have subpower gcd by these deletions and $`(b_i,c_i)`$ subpower. Each has subpower gcd with $`X`$ and the other endpoint by the same deletions and the original $`(b_i,XZ_i),(c_i,X)`$ bounds. The speed comparisons persist, as do $`(X,Z_i)=N^{o(1)}`$.

For the cap on $`R_1 S_2`$ at $`x,z_1`$ split any divisor $`n=n_1 n_2`$ with $`n_1\mid R_1`$ and $`n_2\mid S_2`$. The first edge costs at most $`N^{o(1)}/n_1`$ in weight by $`n_1\mid b_1`$ at $`x,z_1`$. For each such edge the second costs at most $`N^{o(1)}/(dn_2)`$ by $`dn_2\mid c_2`$ at $`x,y`$. Sum over the subpower number of splittings and include the multiplier $`d`$. The bound persists on multiplying the coefficients by $`(d,X)`$, since there are subpower many possible values of this integer and for each value $`m`$ one may use $`n/(n,m)`$ in place of $`n`$. The reverse cap follows by symmetry. This proves the lemma by applying §1 with the pair histories kept as parallel edges.
