# Specifying both cofactors by repeated pairing

[Main results and proof index](README.md)

We use the [general hypotheses](README.md), together with [the one-prime theorem](../high-primes/main.md) through §8. This proof needs neither individual displacement estimates nor an energy assumption.

## Statement

Call a family **large** if it has weight $`N^{2-o(1)}`$. Work on a large family with limiting exponents $`\mu>5/2`$, $`\alpha`$, $`L=2\alpha+1-\mu`$. Write

```math
|a|=p_a s_a,\qquad |b|=p_b s_b,\qquad |c|=p_c s_c,\qquad
[s_i]=\gamma_i,\quad [p_i]=\pi_i=\alpha-\gamma_i.
```

Here $`[u]=\lim\log_N|u|`$. An assignment is **specified** by given parameters if it belongs to a list of $`N^{o(1)}`$ possibilities depending only on those parameters. We may take subsequences and further large families to obtain uniform limiting exponents, fix signs and make specified choices single valued by retaining a most productive entry at each setting. Restrict also to common dyadic bands for the speeds in the three roles and the heights.

We use the proof of the one-prime theorem, which excludes fixed-margin violations on every large family. In particular $`\pi_i>1/2`$ and $`0\le\gamma_i\le L<1/2`$. Make the initial gcd and square deletions of [§2 there](../high-primes/main.md#2-restrictions-and-two-counting-rules). In divisibility expressions $`(u,v)`$ denotes $`\gcd(u,v)`$. Thus $`(a,yz),(b,xz),(c,xy)`$ and all pairwise coefficient gcds are subpower. The largest square divisor of each absolute coefficient is also subpower. All divisor counts for nonzero integers of polynomial height are $`N^{o(1)}`$.

**Proposition 1.** If $`\gamma_c>0`$, then on a further large family, both $`s_a`$ and $`s_b`$ are specified by $`x,y,p_c`$. Neither $`p_a`$ nor $`p_b`$ can be specified by $`x,y,p_c`$ on any large family. This holds simultaneously in every permutation for which the opposite cofactor has positive exponent.

The positive exponent condition matters in the second conclusion. For $`\gamma_c=0`$ the opposite divisor bound permits only $`N^{-\alpha+o(1)}`$ weight per $`x,y,p_c`$. A single triple could account for that much weight.

## 1. Graphs at one anchor

Use the following broader class of large weighted graphs. The vertices in a component $`x,G`$ are labels $`y`$ on the left and $`z`$ on the right, from the initial speeds, with $`G`$ dividing all three. Write $`X=x/G`$, $`Y=y/G`$, $`Z=z/G`$. Retain a common dyadic speed scale $`M`$ from the original family, with $`[M/G]=\mu`$ and $`\max(x,y,z)\le M N^{o(1)}`$. Call the anchor $`x`$ slow when $`[x/M]<0`$ and fast otherwise. For a slow anchor require both $`y,z=M N^{o(1)}`$. At every edge we have

```math
aX+bY+cZ=0,\qquad |a|\le N^{\alpha+o(1)},\quad
|b|,|c|=N^{\alpha+o(1)},\quad
|b|=q t,\quad |c|=p s,
```

where $`a`$ may vanish, $`0<\alpha\le1`$, and $`p,q`$ are primes with fixed exponents $`\pi=[p]>1/2`$, $`\nu=[q]>1/2`$. Write $`g=\alpha-\pi`$, $`v=\alpha-\nu`$. These parameters may change at the next step.

Require

```math
(X,Y),\ (X,Z),\ (b,c),\ (b,XZ),\ (c,XY)=N^{o(1)}.
```

At every $`x,y`$ the sum of weights with $`d\mid c`$ is at most $`N^{o(1)}/d`$, and at every $`x,z`$ the sum with $`d\mid b`$ is at most $`N^{o(1)}/d`$. No estimate at $`y,z`$ is assumed. Multiple edges are allowed. The two end label sets may be the same. These conditions hold on the original family with $`p=p_c`$, $`q=p_b`$, $`t=s_b`$, $`s=s_c`$.

### A height check

Temporarily allow $`0<\alpha<\mu-1`$. We show that largeness forces $`\alpha\le1`$. At a given $`x,G,y,z`$, the possible ratios $`b/c`$ have size $`N^{o(1)}`$ and lie in a range of length $`\le N^{o(1)}x/M`$. For a slower $`x`$ use the equation to locate them around $`-Z/Y`$. The cross determinant of two choices of $`b,c`$ is divisible by $`X/(X,Y)`$, by eliminating $`Z`$ modulo $`X`$. Distinct ratios are consequently separated by at least $`X N^{-2\alpha-o(1)}`$. Each ratio determines $`b,c`$ up to subpower many choices by $`(b,c)=N^{o(1)}`$. Each given $`c`$ costs at most $`N^{-\alpha+o(1)}`$ here by the cap at $`x,y`$. Thus the total weight is at most

```math
N^{3-\alpha+o(1)}(1+N^{2\alpha-\mu}).
```

Only subpower many $`G`$ occur per $`x`$. The displayed bound contradicts largeness if $`1<\alpha<\mu-1`$.

## 2. Pairing at the opposite prime

Suppose $`g>0`$ and $`q`$ cannot be specified by $`x,y,p`$ on any large subfamily, including subsequences. We now prove that $`t`$ can be specified by those parameters on a further large family.

Choose $`B\mid |b|`$ specified by $`x,y,p`$ of maximal exponent $`f`$ on a further large family. Such maxima can be taken over all further subsequences and large restrictions. Indeed take exponents tending to the supremum and choose one sufficiently late index for each, so the list losses, all subpower errors, dyadic errors and the exponent loss in total weight tend to zero. The supremum is still an upper bound on any further restrictions. We can take $`B`$ single valued at $`x,y,p`$ after a large restriction, and also fix $`G`$ per such setting since $`G\mid x`$. If $`q\mid B`$ on a large family, listing prime divisors of $`B`$ would specify $`q`$. We may therefore restrict further to $`B\mid t`$. In particular

```math
f\le v,\qquad b^*=b/B,\qquad [b^*]=\alpha-f.
```

No divisor of $`b^*`$ of strictly positive exponent can be specified by $`x,y,p`$ on a further large family, by multiplication by $`B`$.

At each fixed $`x,y,p`$ pair two edges independently, with order and repetitions, giving the pair weight $`p w_1 w_2`$. The total is large. Indeed $`\sum w_i\le N^{o(1)}/p`$ in each such group, and the sum of $`1/p`$ over all relevant groups is at most $`N^{2+o(1)}`$. Apply Cauchy to the original total. Any large restriction of the pairs projects to a large family in either individual edge, because each marginal is at most a subpower times the old weight.

We will use the following fact about the pairing. **A positive-exponent divisor of $`b_2^*`$ cannot be specified by the entire first edge on any large restriction of pairs.** If it could, choose one such list at each $`x,y,p`$ by taking a first edge maximizing the second-edge weight that it covers. As $`p\sum w_1\le N^{o(1)}`$, these lists would specify such a divisor of $`b^*`$ by $`x,y,p`$ on a large family. This contradicts maximality. Uniformity for a positive limiting exponent follows by imposing a slightly smaller fixed exponent cutoff.

After a negligible loss we thus have $`(b_1^*,b_2^*)=N^{o(1)}`$, by listing divisors of the first entry. Also $`(s_1,s_2)=N^{o(1)}`$ by the opposite cap with $`p d\mid c_2`$ for divisors $`d\mid s_1`$, and likewise $`(s_1,Z_2)`$ and $`(s_2,Z_1)`$ are subpower by using the two orders. These and subsequent such claims follow by first deleting fixed-width exceptions and sending the width to zero slowly.

Fix signs in the original graph, absorbing the sign of $`c`$ into the other two entries so that $`c=p s`$. Eliminate $`Y`$ to get an edge at anchor $`x`$ between $`z_1`$ and $`z_2`$ with equation

```math
\frac{a_1 b_2^*-a_2 b_1^*}{p}X+b_2^*s_1 Z_1-b_1^*s_2 Z_2=0.\tag{1}
```

The first coefficient is integral since $`(p,X)=1`$ for large $`N`$. Its size is at most $`N^{\beta+o(1)}`$, where

```math
\beta=\alpha+g-f.
```

Both other coefficients have exponent $`\beta`$. They have subpower gcd by the two pairwise deletions and the original $`(b,c)`$ bound. They also have subpower gcd with $`X`$ and the respective other endpoint. For example $`b_1^*s_2`$ has subpower gcd with $`Z_1`$ by the old bound for $`b_1`$ and the deletion for $`s_2`$. Both new primes have exponent $`\nu`$, being $`q_2,q_1`$. The speed conditions at the fixed anchor persist.

For the opposite bound at $`x,z_1`$ with $`d\mid b_1^*s_2`$, sum over splittings $`d=d_1d_2`$ with $`d_1\mid b_1^*`$ and $`d_2\mid s_2`$. The first edge costs at most $`N^{o(1)}/d_1`$ by the old bound at $`x,z_1`$. Given the first edge, the second costs at most $`N^{o(1)}/(p d_2)`$ by the old bound at $`x,y`$. The pairing multiplier is $`p`$. The divisor bound and symmetry prove both required estimates. Now $`\beta<3/2<\mu-1`$ since $`g<1/2`$. The height check shows $`\beta\le1`$.

At the new left vertex, the data consisting of $`x,z_1`$ and the opposite prime $`q_1`$ are known from the first edge. Hence any specified divisor of the own coefficient $`b_2^*s_1`$ has exponent at most $`g`$, since a larger divisor would specify a positive-exponent factor of $`b_2^*`$ after dividing out its gcd with $`s_1`$. In particular the prime $`q_2`$ cannot be specified, because $`\nu>1/2>g`$. This assertion still holds on any further large subfamily of the new graph. One may simply keep pair histories as parallel edges.

### Iteration

In the new graph the opposite and own cofactor exponents are equal, both

```math
g'=\beta-\nu=g+v-f\ge g>0.
```

Its next maximal specified exponent $`f'`$ is at most $`g`$ by the preceding paragraph. The first change of height, $`g-f`$, could have either sign. The next change is $`g'-f'\ge v-f\ge0`$. From now on the two cofactor exponents agree, so the same argument bounds each subsequent increase from below by the preceding one. If $`v-f>0`$, a fixed finite number of repetitions would force height exponent above one, which has been ruled out at every step. Therefore $`f=v`$, and the residual $`t/B`$ has exponent zero. This proves the claimed specification of $`t`$. The same argument also gives $`f'=g`$.

## 3. Excluding a specified prime

Return to the original family. Suppose $`g=\gamma_c>0`$ and $`q=p_b`$ can be specified by $`x,y,p=p_c`$ on a large family. In [the weighted path calculation](../high-primes/main.md#3-a-weighted-path-calculation) take $`d=p`$, prescribing $`q`$ at the left vertices. There $`\beta=g`$, and the residual exponents satisfy $`p_l\le\gamma_b<1/2`$, $`p_r\le\beta`$. Put $`S=p_l+p_r`$. When $`S>0`$, the first length with left side of (2) there above one gives

```math
\mu\le2-2\beta+S+\min(p_l,p_r)\le2+p_l<5/2.
```

Indeed, if the first crossing has even length $`k=2j`$, use $`\mu\le1-\beta+jS+\min(p_l,p_r)`$ and $`(j-1)S\le1-\beta`$. If it has odd length $`k=2j+1`$, use $`\mu\le1-\beta+(j+1)S`$ and $`jS-\min(p_l,p_r)\le1-\beta`$. Both give the first inequality. For the second, $`S+\min(p_l,p_r)\le p_l+2p_r\le p_l+2\beta`$ suffices, even if $`p_l>\beta`$. Hence $`S=0`$. Both residuals therefore have exponent zero, so $`b`$ is specified by $`x,y,p`$ and $`s=s_c`$ by $`x,z`$. On a further large family, fix $`b,G`$ per $`x,y,p`$ and $`s`$ per $`x,z`$, including across different $`y`$. Restrict to common dyadic speed bands in the three roles before pairing.

Form the same ordered pairs at each $`x,y,p`$, again with weight $`p w_1 w_2`$. They have large total. With signs fixed and $`c_i=p s_i`$ their equation is

```math
k X+s_1 Z_1-s_2 Z_2=0,\qquad k=(a_1-a_2)/p\in\mathbb Z.\tag{2}
```

Both $`s_i`$ have exponent $`g<1/2`$, and $`|k|\le N^{g+o(1)}`$. At every $`x,z_1`$ the new weight with $`d\mid s_2`$ is at most $`N^{o(1)}/d`$ by the two original caps, just as in §2. Thus we can ensure $`(s_2,s_1),(s_2,Z_1)=N^{o(1)}`$, keeping the original subpower gcds $`(X,Z_i),(X,s_i)`$. Pairs with $`k=0`$ cost negligibly, since given $`x,z_1`$, the integer $`s_1 z_1`$ has subpower many divisors $`s_2`$, and each costs $`N^{-g+o(1)}`$.

We give the needed path argument for (2) in [the small-height lemma](small.md). That lemma only needs the cap just proved at $`x,z_1`$ and the specification of $`s_1`$ there. Its conclusion contradicts largeness, excluding the assumed specification of $`p_b`$.

The same proof after swapping $`x,y`$ excludes $`p_a`$ specified by $`x,y,p_c`$. Applying §2 in both orientations now gives Proposition 1.

**Cofactor comparison.** At the first step of §2 the new height satisfies $`\alpha+g-f\le1`$ with $`f\le v`$. Hence $`g-v\le1-\alpha`$ for any $`g=\gamma_c>0`$ and $`v=\gamma_b`$. For $`g=0`$ the inequality holds since $`v\ge0`$ and $`\alpha\le1`$. Permuting the roles gives

```math
|\gamma_i-\gamma_j|\le1-\alpha
```

for every two coefficients.
