# Consequences for weighted triples and boxes

[Main results and proof index](README.md)

## 1. Dense weighted triples

Use the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples). On a family of weight at least $`N^{2-o(1)}`$ let $`\alpha=[h]`$ be the coefficient exponent and $`\mu=[D]`$ the exponent of the largest speed divided by the common gcd. Suppose that $`\alpha=1`$ and $`\mu\ge2.698`$. We derive a contradiction from [the lifting theorem](README.md#1-rational-lifts).

Take [the dense preparation](../dense-endpoint/triples.md#1-preparation), valid here since its weighted reductions use $`\mu>5/2`$. Write

```math
G=\gcd(x,y,z),\quad X=x/G,\quad Y=y/G,\quad Z=z/G,\quad
AX+BY=CZ
```

with $`x`$ a largest speed and retain all the fixed-margin exclusions used there. Use the [scaled weights and load bounds](../height-frontier/frontier.md#1-varying-the-number-of-rows). The cofactor exponents agree since $`\alpha=1`$, so $`C`$ has a cofactor of minimal exponent. On $`N^{3-o(1)}`$ triples the scaled weights are $`N^{-o(1)}\le g\le1`$. Fix a single $`x,G`$ leaving $`N^{2-o(1)}`$ pairs $`Y,Z`$. We have $`[X]=\mu`$, and $`|B|,|C|`$ have exponent one.

### Passing to units

Write $`d_W=\gcd(W,X)`$ for $`W=Y,Z,B,C`$. The first two are subpower by the pairwise gcd hypothesis. Since $`(B,C)=N^{o(1)}`$, the other two are also subpower. Indeed $`d_B\mid CZ`$ and $`d_B\le\gcd(B,C)\gcd(X,Z)`$, with the symmetric bound for $`d_C`$. Fix all four on a dense subgraph. Set

```math
D_1=d_Yd_B,\quad D_2=d_Zd_C,\quad F=\gcd(D_1,D_2),
  \qquad M=X/\gcd(X,F).
```

At any prime $`\pi\mid M`$, writing $`m=\operatorname{ord}_\pi X`$, at least one of $`BY,CZ`$ has valuation below $`m`$. Otherwise both $`D_1,D_2`$ would be divisible by $`\pi^m`$. The congruence makes those valuations equal below $`m`$, so $`D_1/F,D_2/F`$ and all four $`W/d_W`$ are units there. Cancelling $`F`$ gives

```math
\frac{(D_1/F)(B/d_B)}{(D_2/F)(C/d_C)}
\equiv \frac{Z/d_Z}{Y/d_Y}\pmod M.
```

Both side labels can be made distinct residues at subpower cost. Indeed $`Y,Z\le X`$ and $`X/M=N^{o(1)}`$, so each residue has subpower multiplicity on either side. Choose one representative per residue independently, using averaging. Both resulting size exponents are one.

Apply the lifting theorem with each height bound of exponent one, since the fixed extra factors are subpower and $`[M]=\mu\ge2.698`$. The displayed left side differs from the original slope $`B/C`$ by a fixed nonzero rational factor. Thus on a dense subgraph these original slopes too are products of rational row and column factors.

### Comparing columns

Restrict $`g`$ to the dense subgraph. The weights sum to $`N^{2-o(1)}`$ so Cauchy gives

```math
\sum_{y,z,z'}g(x,G,y,z)g(x,G,y,z')\ge N^{3-o(1)}.
```

Use the prime factors $`p_b,p_c`$ of $`B,C`$ with exponents above $`1/2`$ and cofactor exponents $`\gamma_b,\gamma_c<1/4`$ in the linked load bounds. Pairs repeating both prime labels cost at most $`N^{2+o(1)}`$ by the third load bound there.

At fixed $`z,z'`$ the quotient $`BC'/(B'C)`$ is independent of $`y`$, where $`B',C'`$ denote the coefficients at the second column. When $`p_b\ne p_b'`$, the reduced numerator is divisible by $`p_b`$. Indeed this prime divides neither the other cofactor nor $`C`$, since the cofactor is small and $`(B,C)`$ is subpower. Thus $`p_b`$ has boundedly many possibilities by polynomial size. The first load bound gives a sum of products at most $`N^{\gamma_b+o(1)}`$. When $`p_b=p_b'`$ and $`p_c\ne p_c'`$, the reduced denominator similarly gives a bounded list for $`p_c`$. The second load bound gives at most $`N^{1-R_c+\gamma_c+o(1)}`$ with $`R_c\ge\mu-2>1/2`$. Summing over at most $`N^2`$ column pairs contradicts the lower bound. This proves $`\mu<2.698`$.

## 2. Boxes and orders

Set $`\beta=2.698,\ \lambda=4-\beta=1.302`$. In [the two-list box argument](../modular-lifts/boxes.md#1-two-lists) use these constants at the lifting step. For bounds $`P,Q`$ of exponents $`p,q`$ and multiplicity bounds of exponents $`\rho_L,\rho_R`$ between zero and one, it suffices that

```math
[M]\ge 2(p+q)-\lambda\min\bigl((p+q)/2,1-(\rho_L+\rho_R)/2\bigr)
```

with strict inequality when the minimum is zero. Indeed the sum of support exponents after multiplicity selection is at least $`2-\rho_L-\rho_R`$, and the remaining rational argument needs only the exact lifts.

On one list, at height exponent $`\theta>0`$ and multiplicity exponent $`\rho<1`$, the short-pair and box equivalence therefore holds at

```math
[M]\ge\beta\theta+\lambda(\theta+\rho-1)_+.
```

In particular the sharp box coefficient at $`\theta=1,\rho=0`$ holds with $`[M]\ge2.698`$. Only $`\beta>2`$ is needed for the strict power saving in the [enlargement](../modular-lifts/boxes.md#2-enlarging-a-box). The same proof via [sampling at effective size](../modular-lifts/boxes.md#4-arbitrary-multiplicities-at-the-effective-size) gives the sharp coefficient at effective size $`R\to\infty`$ for $`\liminf\log_R M\ge2.698`$. Indeed at sample size $`\lceil R\rceil`$ the threshold still holds along every converging subsequence of modulus exponents, including the infinite limit. The [sharp-coefficient argument](../modular-lifts/boxes.md#3-sharp-coefficient) itself requires only the stated two-list test and enlargement.

The [arbitrary additive-order result](../modular-lifts/boxes.md#5-arbitrary-additive-orders) holds with the label-specific threshold $`N^{\beta+\xi}r_v^\lambda`$ for fixed $`\xi>0`$. In the order comparison there $`2-\lambda/2>1/2`$ as required. The [three further order applications](../fourth-stage/modular.md#4-consequences) also hold with $`\beta`$ in place of $`b`$ throughout their table. Their harmonic comparison uses precisely the lifting bound with $`r=(p+q)/2`$ and the transfer estimates use $`\beta>1`$. All other assumptions there are retained.

Finally [the arithmetic collapse proposition](../level-pairs/collapse.md#1-statement) holds at $`\mu\ge2.698`$. In its notation $`\sigma=1-\theta`$, so $`[M]\ge\mu-\theta\ge2.698\sigma`$ with strict inequality if $`\sigma=0`$. This suffices for its two-list box step with both support lower bounds $`\sigma`$. The enlargement still has $`[M]>2\sigma`$, and $`[M]>1+\sigma`$ also holds. The result here for weighted triples concerns coefficient exponent **one**. Applications needing a general weighted triple estimate still have to meet its separate height condition.
