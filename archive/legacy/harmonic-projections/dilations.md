# Small sumsets with every integer dilation

[Main results and proof index](README.md)

We prove (7) for the three sets in [setup §2](setup.md#2-a-variable-power). In this chapter $`\beta`$ can be any of the allowed fixed choices.

## 1. Many popular triples of coefficients

Consider the $`N^2 X^{1-o(1)}`$ records of (4) there, using $`Y=X`$ up to rounding. Require

```math
(b,c),(a,c)\le X^{o(1)}. \tag{11}
```

The first bound already holds. For the second, $`(a,c)\mid b y`$ so $`(a,c)\le (b,c)(c,y)`$. For any fixed $`\varepsilon>0`$, at a fixed start $`x,y`$ the possible $`|c|`$ sharing a divisor larger than $`X^\varepsilon`$ with $`y`$ number at most $`L \tau(y) X^{-\varepsilon}=X^{1-\varepsilon+o(1)}`$. Use the distinctness at that start, then let $`\varepsilon`$ tend to zero sufficiently slowly.

For $`A=A_1,A_2`$ write

```math
T_m(A)=\#\{v,w\in A:m\mid v-w\}.
```

Then $`\sum_{m\le L} T_m(A)\le N^2 X^{o(1)}`$ by the divisor bound on nonzero differences and $`NL\ll N^2`$ for the diagonal. Fix a common subpower bound $`D`$ in (11). We can impose, keeping $`N^2 X^{1-o(1)}`$ records,

```math
T_{|c|/d}(A)\le N^2 X^{-1+o(1)}
  \qquad (d\mid c,\ 1\le d\le D,\ A=A_1,A_2).
```

Indeed for any fixed exponent loss $`\varepsilon>0`$ in this upper bound there are at most $`2D X^{1-\varepsilon+o(1)}`$ exceptional $`|c|`$, and again one can let $`\varepsilon`$ decrease sufficiently slowly by distinctness at each start.

For fixed $`a,b,c`$ the number of records is at most the number of solutions to

```math
a x\equiv-b y\pmod{|c|}.
```

The two residue multiplicity lists have squared norms $`T_{|c|/(a,c)}(A_1)`$ and $`T_{|c|/(b,c)}(A_2)`$. By Cauchy the number is at most $`N^2 X^{-1+o(1)}`$. There are $`O(L^3)`$ coefficient triples, so those with fewer than $`N^2 X^{-4}`$ records can be dropped at negligible cost. Hence at least $`X^{2-o(1)}`$ coefficient triples are popular, meaning they each have at least $`N^2 X^{-4}`$ records.

One projection of this set of popular triples to two positions has size at least $`X^{4/3-o(1)}`$. Indeed the product of the three two-coordinate projection sizes of any finite set of triples bounds its squared size, by applying the entropy chain rule to a uniform triple and observing that conditioning on fewer earlier positions can only increase entropy. Since each coefficient lies in $`[-L,L]`$, there are two positions with a fixed nonzero coefficient in one and at least $`X^{1/4}`$ choices in the other. Each such pair has some popular completion.

## 2. Ratios with bounded cost

For each popular triple let $`a_i`$ be its signed coefficient at position $`i`$. For each distinct $`i,j`$ we have

```math
|a_i\cdot A_i+a_j\cdot A_j|\le N X^5. \tag{12}
```

Indeed for a fixed representation $`a_i x_i+a_j x_j`$ insert each of the $`\ge N^2 X^{-4}`$ solutions $`v`$ in the middle, writing

```math
a_i(x_i-v_i)+(a_i v_i+a_j v_j)+a_j(x_j-v_j).
```

These are distinct representations by the three displayed entries, since the remaining coordinate of $`v`$ is determined. The middle entry has at most $`N`$ possible values, so (3) proves (12).

Take $`i,j`$ from the end of §1 with $`a_i`$ fixed, and write $`A=A_j`$. Fix one available $`a_j=b_0`$. By the difference triangle inequality using (12) twice through $`-a_i\cdot A_i`$, all the ratios $`\lambda=a_j/b_0`$ have

```math
|A-\lambda\cdot A|\le N X^{12}.
```

Write $`B`$ for this set of ratios. It has size at least $`X^{1/4}`$ and lies in $`b_0^{-1}[-L,L]`$ on the rational grid of denominator $`|b_0|`$.

A bound $`|A-\lambda\cdot A|\le N X^b`$ with $`b`$ absolute persists with another absolute exponent under any bounded number of additions, subtractions, products and division by nonzero scalars among such multipliers. These are [the multiplier operations](../short-span/dilate.md#7-a-large-dilate). Inversion is by rescaling, and the difference triangle inequality proves the product bound by inserting the first dilate as intermediate set. For sums or differences cover each dilate by at most $`X^{b+o(1)}`$ translates of $`A-A`$ via maximal disjoint translates of $`A`$. Then use $`|3A-2A|=N^{1+o(1)}`$ by (3). These arguments also cover zero as an output. In particular $`b\mapsto 10(b+1)`$ suffices per operation with inputs of cost at most $`b`$.

## 3. The first missing integer

If every $`q\in [X]`$ is in

```math
(B-B)/(B-B)
```

using only nonzero denominators, we are done for $`A`$, by the bounded operations including negation. Otherwise take the least missing $`q`$. Since 1 is present we have $`q\ge2`$ and $`q-1`$ is a ratio of differences. Thus $`q`$ itself has bounded cost.

Replace $`B`$ by $`B+q\cdot B`$. This squares its size, since any equality between two distinct sums would give the missing ratio. All new elements still have denominator dividing $`|b_0|`$. After $`j`$ replacements the numerators with this common denominator have magnitude at most $`L(1+X)^j`$, while there must be at least $`X^{2^j/4}`$ elements. Thus eight replacements are impossible. Every $`q`$ is obtained with boundedly many operations on the initial set, proving (7) for $`A`$.

For a remaining role $`A_i`$, take any one popular triple in (12). Insert the two intermediate sets $`-a_j\cdot A_j,q a_j\cdot A_j`$ between $`a_i\cdot A_i`$ and $`-q a_i\cdot A_i`$ in the difference triangle inequality. Using (12), (7) on $`A_j`$ and (3) proves (7) with an absolute exponent on $`A_i`$ too.
