# Product cells and the weight at a fixed coefficient

[Main results and proof index](README.md)

For a fixed pair of speeds we bound the weight with one of their own coefficients fixed. We use [the one-prime theorem](../high-primes/main.md), its initial gcd deletions and the $`n=1`$ case of [Proposition 4](prime.md). The estimate for a fixed prime also uses [Proposition 2](determinants.md).

## Statement

Use the limiting notation of [the iteration](iteration.md). In particular $`\mu>5/2`$, $`L=2\alpha+1-\mu`$ and $`\gamma_i\le L`$. Work at anchor $`x`$ with one chosen relation and one aggregate weight per ordered triple.

**Proposition 5.** On a band with limiting parameters as above, after deleting $`o(N^2)`$ weight we have, uniformly at every $`x,z`$ and positive integer $`j`$,

```math
\sum_{y:\ |c|=j} w(x,y,z)
  \le N^{-R_c+o(1)},\qquad
R_c=\min(2\alpha-1-\min(\gamma_b,L/2),\ \mu-1-\alpha).
```

The same holds after permuting the roles. In particular $`R_c\ge\mu-2>1/2`$. If the three cofactor exponents vanish, this gives $`R_c=\alpha-\max(1-\alpha,L)`$. For a uniform assertion with varying parameters, take $`\mu>5/2+\delta`$ with fixed $`\delta>0`$ and use the bands described below.

In fact $`\min(\gamma_b,L/2)`$ in the first term may be replaced by the exponent $`f`$ of a maximal specified factor of $`b`$ at $`x,y`$ on the load band in question, while adding $`f+u`$ in the second term, where $`u`$ is the exponent of a prescribed factor of $`c`$ at $`x,z`$. We formulate this on a band in the proof.

## 1. Original loads and product cells

First partition into common signs and dyadic bands for speeds in the three roles, heights, primes and cofactors. These give only $`N^{o(1)}`$ bands. **Within each band, before any further restrictions**, take the two original coefficient loads at each triple

```math
\sum_{z':\ |b'|=|b|}w(x,y,z')=N^{-r+o(1)},\qquad
\sum_{y':\ |c'|=|c|}w(x,y',z)=N^{-r'+o(1)}.
```

Here $`b',c'`$ denote the coefficients assigned to the alternative triples. Loads below $`N^{-20}`$ cost at most $`N^{-17+o(1)}`$ in total in either direction, since there are at most $`N^{3+o(1)}`$ settings. The remaining loads fall in logarithmically many dyadic classes, by the opposite bounds with divisor one.

It suffices to prove $`r'\ge R_c`$ on every large family restricted to a band and a class of each load, taking limiting exponents. Indeed, if violations by a fixed exponent margin carried large weight, some band and two load classes would retain a large family. Passing to a subsequence would violate the limiting inequality. Thus we may remove the violating incidences at a margin tending to zero sufficiently slowly. Summing the surviving bounds over the original bands costs only a subpower factor. Equivalently, with $`R_c(x,y,z)`$ evaluated at the actual parameters, the estimate is

```math
\sum_{y:\, |c|=j} N^{R_c(x,y,z)}w(x,y,z)\le N^{o(1)}.
```

We may impose the finitely many permutations simultaneously.

Use $`X=x/G,\ Y=y/G,\ Z=z/G`$ with the triple gcd $`G`$, and put $`M=\max(x,y,z)`$. Put $`B=|b|`$, $`C=|c|`$ and choose a fixed sign $`\sigma`$ with

```math
B Y\equiv \sigma C Z\pmod X,\qquad
|B Y-\sigma C Z|\le H X,
```

where $`H=N^{\alpha+o(1)}`$ is an integer upper bound for the three coefficients in this band.

At a fixed $`x,G`$, a cell records a residue modulo $`X`$ and a half-open bin $`[k H X,(k+1)H X)`$, for any integer $`k`$. Assign $`B Y`$ to its cell. The number of used cells, including the parameters $`x,G`$, is at most

```math
N^{2+r+r'-\alpha+o(1)}.\tag{1}
```

To prove (1), first count the incidences $`x,G,y,B`$ and $`x,G,z,C`$ meeting the two load classes. The total band weight is at most $`N^{2+o(1)}`$ by the opposite bound with divisor one. Since $`G\mid x`$, the original loads give at most $`N^{2+r+o(1)}`$ and $`N^{2+r'+o(1)}`$ such incidences, respectively. Keep only incidences $`x,G,y,B`$ of remaining weight at least $`N^{-r-\eta}`$, with $`\eta\to0`$ slowly enough to dominate the subpower losses and the exponent loss in largeness. This costs at most $`N^{2-\eta+o(\eta)}`$ and leaves a large family. Count only cells used after this pruning.

For a used cell pick one incidence $`x,G,y,B`$ there. It has at least $`N^{\alpha-r-o(1)}`$ different $`z`$ by the individual bound and uniqueness on each ordered triple. The corresponding $`\sigma C Z`$ are in cells with the same residue, in the original or an adjacent bin. Each $`x,G,z,C`$ can thus be charged by at most three used cells. The half-open convention covers both signed bins and a difference of exactly $`H X`$. This proves (1). Freeze this pruned cell inventory now, before any of the following restrictions.

## 2. Two edges at a common label

First prescribe any $`D\mid C`$ specified by $`x,G,z`$, including the option $`D=1`$. Fix it per such setting and restrict to a common limiting exponent $`u=[D]`$. After fixing $`D`$, choose on a further large restriction $`A\mid B`$ specified by $`x,G,y`$ with maximal exponent $`f=[A]`$, using the diagonal convention in §2 of [the iteration](iteration.md). We can take $`A`$ single valued at each $`x,G,y`$. Since $`G\mid x`$, these factors are also specified by $`x,z`$ and $`x,y`$, respectively. If $`A`$ contained $`p_b`$ on a large family, listing its divisors would specify $`p_b`$ there, contrary to Proposition 4 at $`n=1`$. Thus $`f\le\gamma_b`$. Also $`f\le L/2`$ by [the bound on specified factors](prime.md#4-an-upper-bound-on-specified-factors).

At each $`x,G,y`$ pair two edges, with repetitions and order allowed, giving weight $`w_1 w_2`$. This has large total by Cauchy over at most $`N^{2+o(1)}`$ settings. The upper bound $`N^{o(1)}`$ on weight per setting bounds each marginal by a subpower times the old weight. We have

```math
(B_1/A,B_2/A)=N^{o(1)}
```

after negligible deletions. Otherwise at some fixed positive exponent cutoff one can choose, at each $`x,G,y`$, a first edge maximizing the second-edge weight that shares a divisor above the cutoff with its residual. Since the first-edge weights sum to at most $`N^{o(1)}`$, these choices would specify such a divisor of $`B_2/A`$ by $`x,G,y`$ on a large family, contradicting maximality by multiplication by $`A`$.

For the first edge retain its cell. Let $`U=kHX+(B_1Y\bmod X)`$ be the lowest representative with this residue in the bin, known from the cell. Then

```math
|U-B_1 Y|\le H X.
```

For the second edge retain its endpoint $`z`$ and write $`Z=z/G`$. Put

```math
P=(B_1/A) (C_2/D),\qquad Q=B_2/A.
```

Their gcd is subpower by the preceding deletion and the original within-edge bound $`(B_2,C_2)=N^{o(1)}`$. To obtain the congruence multiply the second edge relation by $`B_1/A`$. This avoids division by a possible nonunit modulo $`X`$, since

```math
Q B_1Y-\sigma P D Z=(B_1/A)(B_2Y-\sigma C_2 Z).
```

As $`U\equiv B_1 Y\pmod X`$, we have

```math
Q U\equiv\sigma P D Z\pmod X,\qquad
[P]=2\alpha-f-u,\quad [Q]=\alpha-f.
```

At fixed cell and endpoint this permits at most

```math
N^{(3\alpha-2f-u-\mu)_++o(1)}\tag{2}
```

choices of $`(P,Q)`$. To see this, the cross determinant of two choices is divisible by $`X`$ up to subpowers since $`(D Z,X)=N^{o(1)}`$. If $`x`$ is fast, the ratio $`P/Q`$ has range of length at most $`N^{\alpha-u+o(1)}`$. If $`[x/M]<0`$ then $`y,z=M N^{o(1)}`$. Using both exact edge and bin bounds gives

```math
\left|U-\sigma(P/Q) D Z\right|
  \le H X(1+B_1/B_2)\le N^{\alpha+o(1)} X.
```

Thus in both cases the range length is at most $`N^{\alpha-u+o(1)}x/M`$. The spacing between distinct ratios is at least $`X N^{-2\alpha+2f-o(1)}`$, and the gcd bound allows only subpower many pairs for each rational value. This proves (2).

Factor $`P`$ into $`B_1/A,C_2/D`$ at subpower cost and guess $`A`$ in at most $`N^{f+o(1)}`$ ways. The cell congruence then determines $`Y`$ up to subpower many classes modulo $`X`$ by $`(B_1,X)=N^{o(1)}`$. The bound $`|U-B_1Y|\le HX`$ places $`Y`$ in an interval of length at most $`N^{o(1)}X`$, so at most subpower many $`y`$ occur. The total weight of the first edge at the recovered $`x,G,y,B_1`$ is at most $`N^{-r+o(1)}`$ by the original load. Given $`x,y,z`$, the second edge costs at most $`N^{-\alpha+o(1)}`$.

Multiply (1), the at most $`N`$ second endpoints, (2), and these recovery bounds. Largeness gives

```math
2\le 2+r+r'-\alpha+1+(3\alpha-2f-u-\mu)_++f-r-\alpha,
```

or

```math
r'\ge \min(2\alpha-1-f,\ \mu-1-\alpha+f+u).
```

As $`0\le f\le\min(\gamma_b,L/2)`$, this proves the proposition. The uniform lower bound $`R_c\ge\mu-2`$ uses $`\gamma_b\le L`$ and $`\alpha\le1`$.

## 3. Fixing only the prime

For a fixed $`x,z,p_c`$ there are at most $`N^{\gamma_c+o(1)}`$ possible values of $`s_c`$ in the band. Summing the coefficient estimate gives

```math
\sum_{y:\,p_c=j}w(x,y,z)\le N^{-R_c+\gamma_c+o(1)}.
```

If all three cofactor exponents are positive, [Proposition 2](determinants.md) gives $`\gamma_c\le L/2<1/4`$. If at least one vanishes, [cofactor comparison](iteration.md) gives

```math
\gamma_c\le\min(L,1-\alpha)\le 1-\mu/3<1/6.
```

Indeed the two terms in the minimum agree at $`\alpha=\mu/3`$, and they vary in opposite directions. In both cases $`R_c-\gamma_c>1/4`$. The band argument of §1 gives the uniform bound $`N^{-1/4+o(1)}`$ for $`\mu>5/2+\delta`$ with fixed $`\delta>0`$.
