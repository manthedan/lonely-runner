# Removing the residual orders

[Main results and proof index](README.md)

Use $`V_0,D,e_v,\epsilon`$ of [the denominator selection](cluster.md#3-a-common-part). Thus $`L=\log N`$, $`l=\log L`$, and each prime divides fewer than $`\epsilon N`$ residual orders $`e_v`$, where $`\epsilon\to0`$. For the fixed test carried through that selection, $`|\mathcal C(V_0,V_0)|`$ is bounded below.

Take $`T=T_N\to\infty`$ sufficiently slowly that

```math
T\epsilon=o(1),\qquad T\le\sqrt l.
```

Set $`\eta=T^{-1/2}`$ and $`P=L^\eta`$. In particular $`P`$ grows faster than every fixed power of $`T`$, and $`\eta T\to\infty`$.

## 1. Small primes

Remove the labels with $`p^{\nu_p(e_v)}\ge L^{1/4}`$ for at least one $`p\le P`$. Partition the removed set $`U`$ into $`U_p`$ by choosing one such prime per label. For $`v\in U_p`$ use

```math
s=p^{\nu_p(\gamma)-\nu_p(D)}.
```

Then $`r_v=s/(s,v)`$ is a multiple of the least power of $`p`$ at least $`L^{1/4}`$. All partners $`w\in V_0`$ except fewer than $`\epsilon N`$ have $`p\nmid e_w`$, hence $`s\mid w`$. These exceptions over all first labels cost at most $`4\epsilon/q^2`$ by the pair bound. For the others apply [the single-power estimates (4) and (5)](../slope-orders/orders.md#1-a-projection-and-a-new-election). With the witness $`J`$ and narrow hits $`I_v`$, the cost for $`U_p`$ is at most

```math
O_{R,d}\left(\frac{|U_p|}{N}(q^{-3}+o_q(1))+L^{-1/16}\right).
```

Summing gives $`O_{R,d}(q^{-3})+o_q(1)`$ since $`P=L^{o(1)}`$. This gives [the deletion criterion (2)](cluster.md) on $`U`$ and the change in discrepancy is $`o(1)`$.

## 2. Sampled projections

On the remaining list let

```math
E_v=\prod_{p>P}p^{\nu_p(e_v)},\qquad
k_v=\#\{p:p\mid E_v\}.
```

We show (2) of the deletion criterion for the sublist $`U`$ on which $`E_v\ge L^{1/4}`$. We use [the projection bounds](projection.md) with integers $`s`$ constructed as follows. From the primes $`p>P`$ dividing at least one $`d_v`$ on $`V_0`$, select each independently with probability $`\alpha`$. Always include all primes $`p>P`$ of $`\gamma`$ outside this support. Let $`s`$ be the full part of $`\gamma/D`$ on the included primes. Thus $`r_v`$ is the selected part of $`E_v`$ and the least prime of $`s`$, when present, exceeds $`P`$.

At $`\alpha=1`$, formula (3) and estimate (6) of [the denominator selection](cluster.md) imply

```math
\sigma(c_v)=o(l)
```

uniformly, since primes up to $`P`$ have total weight $`O(\log P)=o(l)`$. Indeed the prime exponents of $`c_v`$ above $`P`$ are exactly those of $`a_v D/(D,d_v)`$. So [flatness (2)](projection.md#1-flatness-from-the-reduced-numerators) holds on every sublist of $`U`$ with $`Y=L^{1/4}`$. For arbitrary $`\alpha`$ and every realization, the extra primes that can enter $`c_v`$ belong to the denominator support. By (4) in that same selection they have total weight $`O(l)`$. Thus $`\sigma(c_v)\ll l`$. On labels with at least $`T/2`$ distinct selected primes in $`E_v`$ we have $`r_v\ge P^{T/2}`$, so flatness again holds uniformly there by $`\eta T\to\infty`$.

## 3. Comparing unequal groups

Take sublists $`A,B`$ of $`U`$ with

```math
k_v\ge h\ge k_w\quad(v\in A,\ w\in B)
```

for any integer $`h\ge1`$. We prove

```math
\mathbb E\!\left[J\sum_{v\in A,w\in B,\ v\ne w}I_v I_w\right]
  \ll_{R,d}q^{-3}+o_q(1). \tag{1}
```

All constants here are independent of the splitting parameter $`h`$. We may discard $`o(N)`$ labels on either side or $`o(N^2)`$ ordered pairs throughout.

First restrict $`A`$ to $`k_v\ge h T^2`$ and take $`\alpha=1/(hT)`$. Each such $`v`$ has expected selected count at least $`T`$, so its probability of having fewer than $`T/2`$ is $`O(1/T)`$ by the binomial variance. For each $`w\in B`$, the probability that any prime of $`E_w`$ is selected is at most $`1/T`$. There is therefore a choice for which after discarding $`o(N)`$ labels all remaining first labels satisfy flatness as a group, and $`s`$ divides all remaining second labels. Apply the final, re-elected case of [the rectangle estimate](projection.md#3-use-on-rectangles).

Next restrict $`A`$ to $`h\le k_v<hT^2`$ and take $`\alpha=\min(1,T/h)`$. If $`\alpha<1`$ the same lower estimate for the first labels applies, and if $`\alpha=1`$ we already have flatness. Every label under consideration on either side has expected selected count at most $`T^3`$. The expected number of pairs sharing any selected prime in the residual orders is at most

```math
\alpha\sum_{w\in B}\sum_{p\mid E_w}
\#\{v\in A:p\mid E_v\}
  \le \alpha h\epsilon N^2=o(N^2).
```

Choose a realization where after dropping $`o(N)`$ labels the first group has flatness, the count of selected primes per label in both groups is at most $`T^4`$, and $`o(N^2)`$ pairs share a selected prime. This follows by averaging the sum of the exceptional proportions, using Markov's inequality for the upper count. Now

```math
\sum_{p\mid r_v}1/p\le T^4/P=o(1)
```

on both sides. The [conditional product and rectangle estimates](projection.md#3-use-on-rectangles) give (1) in this range as well.

For fixed $`0<\tau<1`$ sort $`U`$ by nondecreasing $`k_v`$ and cut into $`O(1/\tau)`$ successive groups, each of size at most $`\tau N`$. Each two different groups satisfy the ordering for (1) in one orientation, including ties. Ordered pairs from within a group have total cost at most $`4\tau/q^2`$ summed over groups. After multiplication by $`q^2`$ and taking $`N\to\infty`$ then $`q\to\infty`$, the upper limit is at most $`4\tau`$. Let $`\tau\downarrow0`$. This proves the deletion criterion on $`U`$.

## 4. The common divisor

Call the remaining list $`V_1`$. Both deletions together preserve the discrepancy up to $`o(1)`$. Set

```math
D_1=\operatorname{lcm}_{v\in V_1}d_v,
  \qquad G=\gamma/D_1=\gcd\big(\gamma,\{v:v\in V_1\}\big).
```

Every prime power in an $`e_v`$ for $`v\in V_1`$ is at most $`L^{1/4}`$, either by §1 or because it divides $`E_v<L^{1/4}`$. Thus $`D_1`$ divides $`D`$ times $`\operatorname{lcm}(1,\ldots,\lfloor L^{1/4}\rfloor)`$, whose additional logarithmic cost is $`o(L)`$ even using the factorial. Consequently [estimate (6)](cluster.md#3-a-common-part) gives

```math
D_1/d_v\le N^{o(1)},\qquad
v/G=a_v D_1/d_v\in\mathbb Z \tag{2}
```

uniformly on $`V_1`$. Here $`D_1/d_v`$ divides the product of $`D/(D,d_v)`$ with that same small least common multiple.
