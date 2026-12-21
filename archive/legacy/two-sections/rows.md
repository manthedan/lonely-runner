# Common rows and the two moduli

[Main results and proof index](README.md)

For $`d\ge1`$ write

```math
K(d)=\prod_{p^e\parallel d} p^{\lceil e/2\rceil}.
```

This is the least positive integer whose square is a multiple of $`d`$. In particular $`K(d_1 d_2)\le K(d_1)K(d_2)`$, and $`K`$ respects divisibility.

## 1. Heights

Suppose $`\gtrsim N H`$ pairs in Theorem 1 are available, fixing one assignment $`a,b`$ on each. By dyadic restriction and subsequences take

```math
x\asymp_*N^\xi,\qquad y\asymp_* N^\nu
```

with $`\max(\xi,\nu)\ge\mu`$. Necessarily $`\xi\ge\nu`$. Otherwise at each $`y`$ the products $`x a=r_y+y b`$ have only $`\lesssim 1+H N^{\xi-\nu}`$ different values, since they lie in one residue class in a centered interval of length $`\lesssim H N^\xi`$. Each product is nonzero and has only subpower many divisors, costing a power in the number of pairs.

Use $`D=N^\xi`$. We now have $`x\asymp_*D`$, $`y\lesssim D`$, $`|r_y|\lesssim DH`$ for each participating $`y`$, and $`(r_y,y)\lesssim1`$ by (2). At each $`y`$ there are $`\lesssim H`$ distinct $`x`$, by fixing $`b`$ and using the divisor bound again.

## 2. Choosing two sections

The count of ordered triples $`(x,y_1,y_2)`$ with both pairs present is $`\gtrsim N H^2`$ by Cauchy over $`x`$. We may require

```math
K\left(\frac{y_i}{(y_i,y_j^2)}\right)\gtrsim H\qquad
(i,j)=(1,2),(2,1). \tag{4}
```

Indeed, for fixed $`y_j`$ there are $`\lesssim H N^{-\epsilon}`$ choices of $`y_i`$ for which the left side is below $`H N^{-\epsilon}`$. Each divides $`y_j^2 l^2`$ for some integer $`1\le l<H N^{-\epsilon}`$. Once $`y_j`$ is fixed it also has $`\lesssim H`$ neighbors $`x`$. Sum the exceptions and take $`\epsilon\to0`$ slowly.

Consequently two fixed, different moduli satisfy (4) and give $`\gtrsim H^2/N`$ common rows. Write $`r_i=r_{y_i}`$ and

```math
\delta=2\alpha-1>0,\qquad
U_i=r_i+y_i b_i=x a_i\ne0,\qquad
(x,y_i),(r_i,y_i)\lesssim1\qquad(i=1,2). \tag{5}
```

The coordinates $`b_i`$ have absolute value $`\lesssim H`$. At any single prescribed value of either coordinate there are only subpower many rows by the divisor bound on $`U_i`$. Thus we can greedily retain $`\gtrsim N^\delta`$ distinct $`x`$ with all first coordinates different and all second coordinates different.

## 3. The scale

Choose $`s`$ satisfying

```math
0\le s<\delta,\qquad
22\mu>73\alpha-53s/2,\qquad
4\mu>15-14\alpha+11s. \tag{6}
```

Indeed by (1), both $`0`$ and $`(146\alpha-44\mu)/53`$ are strictly less than $`(4\mu-15+14\alpha)/11`$. Also $`(146\alpha-44\mu)/53<\delta`$ by $`44\mu>40\alpha+53`$, which follows from (1) for $`\alpha>1/2`$.

Put

```math
T=H N^{-s/2},\qquad n=N^{\delta-s}.
```

Cover the possible $`(b_1,b_2)`$ by $`\lesssim N^s`$ squares of side $`O(T)`$ and take one containing $`\gtrsim n`$ rows. Write $`w_i`$ for the displacement of $`b_i`$ from an integer corner of the square, enlarging it by a bounded amount if necessary. Thus

```math
U_i=R_i+y_i w_i,\qquad |R_i|\lesssim DH,\quad |w_i|\ll T.
```

Both $`T`$ and $`n`$ grow by fixed powers.
