# Boxes and additive orders below exponent three

[Main results and proof index](README.md)

Use the [unit heights and boxes](../modular-boxes/README.md#1-unit-residues) for arbitrary $`M\ge2`$. Thus $`H_M(x,y)`$ is the least height of a rational unit lifting $`x/y`$, and $`Q_M(h;A,B)`$ consists of the residues $`ha/b`$ with $`0<|a|\le A`$, $`1\le b\le B`$ and $`(ab,M)=1`$. Write

```math
\beta=2.7139795787\ldots,\qquad \lambda=4-\beta,
```

with $`\beta`$ as in the [lifting theorem](descent.md#1-statement-and-strategy). We use $`N`$ as the upper bound on each list size and count ordered pairs of labels.

## 1. Two lists

Suppose the left and right lists of units have maximum multiplicities $`N^{\rho_L+o(1)}`$ and $`N^{\rho_R+o(1)}`$ or less. Let $`0\le\rho_L,\rho_R\le1`$. Assume that $`N^{2-o(1)}`$ pairs $`(x,z)`$ from the left and right admit

```math
x/z\equiv a/b\pmod M,\qquad
0<|a|\le P,\quad 1\le b\le Q,\quad (ab,M)=1.
```

Put $`[P]=p,[Q]=q`$, both finite, and suppose

```math
[M]>2(p+q)-\lambda\min\big((p+q)/2,1-(\rho_L+\rho_R)/2\big).\tag{1}
```

Then at each sufficiently large $`N`$ at least one of the following holds with losses tending to zero.

* A box of area at most $`P N^{o(1)}`$ contains $`N^{1-o(1)}`$ right labels.
* A box of area at most $`Q N^{o(1)}`$ contains $`N^{1-o(1)}`$ left labels.

Indeed keep dyadic bands for the two residue multiplicities that retain $`N^{2-o(1)}`$ pairs. Pass to subsequences to take limiting exponents $`u,v`$ of the two support sizes. Their sum is at least $`2-\rho_L-\rho_R`$. The corresponding distinct pairs form a dense graph because the multiplicities are within fixed factors on each side. Choose one reduced lift per residue pair. By (1) the lifting theorem applies with $`B=p+q`$ and $`r=\min(B,u+v)/2`$, putting the right list on the denominator side. It gives a common scale $`h`$ modulo $`M`$ and rational units lifting the labels divided by $`h`$ on a dense subgraph, with the chosen fractions equal to the exact ratios of these representatives. Return to labels by restoring all copies at these residues, giving $`N^{2-o(1)}`$ exact rational pairs with the same bounds.

We include the rational argument to track units. Interchanging the lists and reciprocating if needed, take $`P\ge Q`$. For a fixed $`\epsilon>0`$, Cauchy on right degrees gives $`N^{2-o(1)}`$ ordered left anchor pairs each with $`N^{1-o(1)}`$ common right neighbors. If one such pair has ordinary rational ratio of height $`H\ge Q N^{-\epsilon}`$, [the two-anchor factorization](../modular-boxes/lifts.md#2-two-anchors) places its common neighbors in $`N^{o(1)}`$ rational boxes of area at most $`PQ/H\le P N^\epsilon`$. There is only one exact ratio to factor. Each box uses a scale equal to one anchor times a quotient of divisors of the chosen fractions, and all factors are units at $`M`$. Reduce and multiply by $`h`$ to obtain modular boxes, one retaining $`N^{1-o(1)}`$ right labels.

Otherwise there are $`N^{2-o(1)}`$ pairs on the left list with exact height below $`Q N^{-\epsilon}`$. Repeat on that list on both sides with both parameters $`Q N^{-\epsilon}`$. All reduced ratios of the lifted labels are rational units. At each further repetition both parameters decrease by a factor $`N^\epsilon`$ until a box is found, since height cannot drop below one. Every box after the first step has area at most $`Q`$. Let $`\epsilon`$ tend to zero sufficiently slowly. The subsequence argument gives the assertion on the original sequence, since any fixed failure could have been retained throughout.

In particular on **one** list of units of multiplicity at most $`N^{\rho+o(1)}`$, if $`\theta\ge0`$, $`\xi>0`$ and

```math
M\ge N^{\beta\theta+\lambda(\theta+\rho-1)_++\xi},\tag{2}
```

then $`N^{2-o(1)}`$ pairs have height at most $`N^{\theta+o(1)}`$ if and only if one box of area at most $`N^{\theta+o(1)}`$ contains $`N^{1-o(1)}`$ labels. The forward implication uses $`p=q=\theta`$ and the reverse follows by clearing denominators. Both are impossible for $`\theta<1-\rho`$, since a box of area $`AB`$ has at most $`2AB`$ residues. At $`\theta=1`$ the exponent before the margin is $`\beta+(4-\beta)\rho`$.

## 2. Enlarging a box

Suppose now $`\theta=1`$, $`\rho=0`$, $`M\ge N^{\beta+\xi}`$ and call height at most $`Y=N^{1+o(1)}`$ short. If $`w`$ has short neighbors in $`Q_M(h;A,B)`$ with $`AB\le N^{1+o(1)}`$, each such neighbor $`z`$ gives a lift $`p/q`$ of $`w/h`$ by multiplying short and box lifts. Put $`R=\max(|p|/A,q/B)`$, so $`R\le Y`$. For each fixed such reduced lift the [gcd sum estimate](../modular-boxes/lifts.md#5-enlarging-a-box) bounds the number of these neighbors giving this lift by

```math
YN^{o(1)}/R.
```

Indeed the box lift $`a/b`$ of $`z/h`$ must have $`p b/(q a)`$ of ordinary height at most $`Y`$. This is precisely the estimate for one lift, independent of other lifts.

Choose a lift of least $`R`$. The number of lifts with $`R\le T`$ is $`O(1+ABT^2/M)`$, by the same determinant spacing as for equal sides. On $`|p|/A\le q/B`$ use the interval $`[-A/B,A/B]`$ and spacing $`M/(BT)^2`$, and use reciprocals on the other part. If there are two lifts in this range then $`2ABT^2\ge M`$ by their determinant. Thus the **other** lifts with $`T/2<R\le T`$ contribute at most

```math
YN^{o(1)}ABT/M
```

neighbors. Summing up to $`Y`$ bounds their total by $`Y^2 AB N^{o(1)}/M=o(N^{1-\gamma})`$ for some $`\gamma>0`$, since $`\beta>2`$.

Consequently if $`w`$ has $`N^{1-o(1)}`$ such neighbors, its least-$`R`$ lift has $`R\le N^{o(1)}`$. All such $`w`$ therefore belong to one box with the same scale and both dimensions enlarged by subpower factors. This is uniform for a common lower bound on the neighbor count.

## 3. Sharp coefficient

Still under the hypotheses of Section 2, if at least $`(\delta-o(1))N^2`$ pairs are short, $`0<\delta\le1`$, one box of area at most $`N^{1+o(1)}`$ contains at least $`(\Lambda(\delta)-o(1))N`$ labels, where

```math
m=\lfloor1/\delta\rfloor,\qquad
\Lambda(\delta)=\frac{m+\sqrt{m((m+1)\delta-1)}}{m(m+1)}.
```

The coefficient is sharp.

For detail, suppose the current list has at least $`\kappa N^2`$ ordered short pairs for fixed $`\kappa>0`$. Restrict to the labels with degree at least $`\kappa N/4`$ in this list. This loses at most $`\kappa N^2/2`$ ordered pairs in the two directions. By Section 1 a set $`S`$ of $`N^{1-o(1)}`$ of the high-degree labels lies in one box of area at most $`N^{1+o(1)}`$. These labels have at least $`\kappa N |S|/4`$ short incidences with the list. Thus at least $`\kappa N/8`$ labels have at least $`\kappa |S|/8`$ neighbors in $`S`$. Section 2 includes all these labels in one enlarged box.

The [partition proof](../modular-boxes/lifts.md#6-the-sharp-coefficient) now applies. While there are at least $`\kappa N^2`$ short ordered pairs in the remaining list, start such a part of size at least $`\kappa N/8`$. Whenever more than $`\kappa^2 N`$ other remaining labels each have at least $`\kappa^2 N`$ neighbors in the part, add them all, enlarging the box by Section 2. This takes at most $`\kappa^{-2}`$ enlargements. Remove the part and continue. Each of at most $`8/\kappa`$ removals loses at most $`4\kappa^2 N^2`$ short pairs between the part and the remainder in both directions. Taking $`\kappa`$ tending to zero sufficiently slowly gives disjoint parts of box area at most $`N^{1+o(1)}`$ accounting for all but $`o(N^2)`$ short pairs. As in the linked proof the largest part proportion $`s`$ satisfies

```math
\delta-o(1)\le j s^2+(1-js)^2,\qquad j=\lfloor1/s\rfloor,
```

by filling total mass one with as many parts of size $`s`$ as possible and one remainder. Inversion gives $`s\ge\Lambda(\delta)-o(1)`$. The separated integer intervals at arbitrarily large prime moduli from that proof still give sharpness.

## 4. Arbitrary multiplicities at the effective size

Take any nonempty list of at most $`N`$ units, with $`n_x`$ labels at residue $`x`$. Suppose

```math
R=\frac{N^2}{\sum_x n_x^2}\longrightarrow\infty,\qquad
M\ge R^{\beta+\xi}.
```

If at least $`(\delta-o(1))N^2`$ pairs have height at most $`R^{1+o(1)}`$, a box of area at most $`R^{1+o(1)}`$ contains at least $`(\Lambda(\delta)-o(1))N`$ labels. Here the powers tending to zero are relative to $`R`$ even if it grows very slowly.

Sample $`m=\lceil R\rceil`$ times independently, taking each residue with probability $`n_x/N`$ and giving any unused mass to a dummy symbol. Dummy entries never count in boxes or pairs. The expected number of ordered short pairs at distinct sample positions is at least $`(\delta-o(1))m^2`$. Its variance is $`O(m^3)`$ by independence on disjoint positions. The expected sum of squared sample multiplicities over real residues is at most $`m+m(m-1)/R=O(m)`$. Thus with probability tending to one we can discard all dummy entries and all real entries of multiplicity exceeding $`(\log m)^2`$ while retaining at least $`(\delta-o(1))m^2`$ short pairs. Indeed the expected number of discarded real entries is $`O(m/(\log m)^2)`$.

With probability tending to one, every box of area at most $`m^2`$ meeting the sample has sample proportion before discards within $`o(1)`$ of its true proportion relative to $`N`$. To see this, condition on one real sampled entry at a specified index. A box containing it is determined by its two dimensions and the numerator and denominator for that entry, since these fix the scale. For area at most $`m^2`$ there are $`O(m^8)`$ choices. For each resulting box the remaining sample indicators are independent with the true mean. Their centered sum has moment of order $`48`$ bounded by $`O(m^{24})`$ since only products with each index appearing at least twice can contribute. A deviation above $`m^{3/4}`$ therefore has probability $`O(m^{-12})`$. Sum over all choices and all $`m`$ indices, accounting for the conditioned entry by an error at most one.

Take samples satisfying both conclusions. Apply Section 3 with size parameter $`m`$ and margin $`\xi/2`$. The resulting box has area at most $`m^{1+o(1)}\le m^2`$ and sample proportion at least $`\Lambda(\delta)-o(1)`$ even before discards. The uniform approximation transports the conclusion to the original list. Distinct-label examples already give sharpness for lists of size $`N`$.

## 5. Arbitrary additive orders

The [order-sensitive almost-cover result](../modular-boxes/README.md#2-a-consequence-for-almost-covers) remains true with the cutoff $`N^{3+\xi}r_v`$ replaced throughout by

```math
N^{\beta+\xi}r_v^{4-\beta} .\tag{3}
```

Also its large-prime positive-fraction conclusion with subpower multiplicity holds already for $`g>N^{\beta+\xi}`$ by Section 3.

Only the [counting step for congruences](../modular-boxes/orders.md#1-removing-nonunit-factors) needs a new check. Take $`g\le N^C`$ and a list $`W`$ of at most $`N`$ integers with $`d_v=g/\gcd(g,v)`$ and multiplicity $`r_v`$ at the residue of $`v`$ modulo $`g`$. Suppose $`N^{2-o(1)}`$ pairs satisfy

```math
av\equiv bw\pmod g,\quad 0<|a|,|b|\le KN
```

for fixed $`K`$, with $`d_v,d_w`$ above their respective cutoffs (3). Choose one witness per pair. As in that argument, fix the orders

```math
D=d_v=Me,\qquad D'=d_w=Mf,\qquad
e=\gcd(D,a),\quad f=\gcd(D',b)
```

with $`M`$ the additive order of the common product. There are subpower many triples of orders by divisibility. Also fix dyadic bands $`[r_v]=\rho,[r_w]=\rho'`$ retaining $`N^{2-o(1)}`$ pairs. Write $`s=[e]`$, $`s'=[f]`$. The units

```math
x=v/(g/D),\qquad z=w/(g/D')
```

reduced modulo $`M`$ satisfy $`(a/e)x\equiv(b/f)z`$ with both reduced coefficients units. Thus $`P=KN/f`$, $`Q=KN/e`$ suffice for $`x/z`$. The residue multiplicities on this pair of lists have exponents at most $`\rho+s,\rho'+s'`$ respectively, since at most $`e,f`$ residue classes can merge on the two sides. Truncate these bounds at one.

Now $`p+q=2-s-s'`$ and the minimum in (1) is at least $`1-(\rho+\rho'+s+s')/2`$. Thus the required threshold on the right of (1) is at most

```math
\beta+\lambda(\rho+\rho')/2-(2-\lambda/2)(s+s').
```

Averaging the two order inequalities from (3) gives

```math
[M]\ge\beta+\xi+\lambda(\rho+\rho')/2-(s+s')/2,
```

which is strictly larger. Section 1 applies. If its left list supplies the box, we get $`N^{1-o(1)}`$ labels with common order $`D`$ above (3), satisfying

```math
\frac{v}{g/D}\bmod M\in Q_M(h;A,B),\qquad eAB\le N^{1+o(1)}.
```

For the right list use $`D',f`$. This proves the strengthened counting step.

The [normalization and discard argument](../modular-boxes/orders.md#2-application-to-almost-covers) is unchanged. In particular additive orders are preserved on the normalized sublist and multiplicities can only decrease, so a label originally above (3) remains above it. The box on lifting back retains the factor $`e`$ in its area bound. Since $`r_v\le N`$, the new cutoff is at most the preceding one and is lower by a fixed power for $`r_v\le N^{1-\epsilon}`$ with any fixed $`\epsilon>0`$.
