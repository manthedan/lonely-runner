# Two rational directions by frequency separation

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed. A hit of $`v`$ at uniform time $`t\in\mathbb R/\mathbb Z`$ means $`\|vt\|\le1/N`$. Use mass $`2/N`$ per row. Write $`C_V`$ for the count retaining one interval at each center, choosing the smallest speed among all rows sharing that center. Then $`\{C_V>0\}`$ is the union of hits up to null sets. Write $`A_V=\mathbf1_{\{C_V=0\}}`$. By the [weighted variance bound](../fixed-height/scales.md) one has

```math
\|C_V\|_2^2\ll |V|/N.
```

The constant is absolute. At each reduced center the chosen speed depends only on the reduced denominator, as required there.

## 1. A logarithmic moment

Let $`r`$ be rational of reduced denominator $`s`$, with no size restriction. Write $`q_v=\operatorname{den}(vr)=s/\gcd(s,v)`$. For $`F=C_V`$ or $`A_V`$,

```math
\sum_{n\in\mathbb Z}|\widehat F(n)|^2\log\operatorname{den}(nr)
  \ll\sum_{v\in V}\frac2N\log q_v. \tag{1}
```

The same holds for the event that $`C_V`$ lies in any specified subset of the nonnegative integers.

Indeed for $`p^e\Vert s`$ and $`1\le k\le e`$, shift $`t`$ by $`j/p^{e-k+1}`$ with uniform residue $`j`$. Let $`U`$ be the sublist of rows with $`\nu_p(q_v)\ge k`$. The retained count on $`V\setminus U`$ is unchanged under this translation, as the center grids of all these rows are preserved simultaneously. Moreover

```math
0\le C_V-C_{V\setminus U}\le C_U
```

by taking the union of active centers. Thus the mean square change in $`F`$ is at most $`4\|C_U\|_2^2\ll|U|/N`$, including for event indicators since the count is integer valued.

By Parseval this change equals twice the Fourier energy on $`n`$ with $`\nu_p(\operatorname{den}(nr))\ge k`$. Sum over these prime powers with weights $`\log p`$ to get (1).

Put $`B=\max V`$ when the list is nonempty. For any fixed $`D>0`$ and $`0<|n|\le N^D`$,

```math
|\widehat C_V(n)|\le N^{-1+o(1)}\min(1,NB/|n|). \tag{2}
```

In fact the aggregate over the retained numerators for a given speed $`v`$ is a sum of Ramanujan sums over some divisors $`d\mid v`$, each bounded by $`\gcd(d,n)`$ by the prime-power formula. The integral over the centered interval is bounded by $`\min(2/(Nv),1/(\pi |n|))`$. The claim follows from the divisor bound and

```math
\sum_{v\le N^C}\frac{\gcd(v,n)}v
  \le\sum_{d\mid n}\sum_{u\le N^C/d}\frac1u\ll_C \tau(|n|)\log N.
```

All event indicators and counts under consideration have variation $`O(NB)`$ by the number of interval endpoints. For an event indicator $`F`$ this gives

```math
\sum_{|n|\ge TNB}|\widehat F(n)|^2\ll 1/T\qquad(T\ge1). \tag{3}
```

Indeed the squared norm of the change under translation by $`u`$ is bounded by $`O(N B|u|)`$, since its pointwise square is its absolute value. Average over $`0\le u\le1/(TNB)`$.

## 2. Two distinct directions

Take two nonempty lists $`V_i`$, $`i=1,2`$, as above. Let $`r_i`$ be distinct rationals with denominators $`s_i`$ and put $`B_i=\max V_i`$. Assume

```math
\frac1N\sum_{v\in V_i}\log\operatorname{den}(v r_i)=o(\log N),\qquad
L=\operatorname{lcm}(s_1,s_2)\gg N\min(B_1,B_2). \tag{4}
```

The second hypothesis follows by spacing from $`B_i|\theta-r_i|\ll 1/N`$ at a common $`\theta`$. Write $`C_i=C_{V_i}`$. For each of the two choices of order $`(i,j)`$ and for $`F_i=C_i`$ or an event indicator determined by $`C_i`$,

```math
\int F_i C_j=\int F_i\int C_j+o(1). \tag{5}
```

This includes testing against a count retained within any sublist on side $`j`$, since the same hypotheses hold with reduced maxima.

To prove it use (1) and (4) to see that all but $`o(1)`$ of the squared norm on each side lies on frequencies with $`\operatorname{den}(n r_i)\le Q=N^{o(1)}`$, for suitable $`Q`$ common to both lists. Cauchy bounds the discarded part of the Fourier pairing by $`o(1)`$. On the intersection of the two remaining supports every frequency $`n`$ has $`L\mid n q_1 q_2`$ for some integers $`q_i\le Q`$. Consequently the number of nonzero such frequencies up to absolute value $`T N\min(B_1,B_2)`$ is

```math
\ll \sum_{q_1,q_2\le Q}\frac{T N\min(B_1,B_2)q_1q_2}{L}
  \le T N^{o(1)}. \tag{6}
```

If $`B_j\le B_i`$, (2) on the slower side $`j`$ gives squared mass at most $`N^{-2+o(1)}`$ on this intersection up to absolute frequency $`N^D`$, by summing (6) dyadically in $`T\ge1`$. The tail is $`o(1)`$ by variation for $`D>2C+3`$. If $`B_i<B_j`$ and $`F_i`$ is a count, apply the same argument on side $`i`$. Otherwise use (3) to discard the frequencies larger than $`T N B_i`$ with cost $`O(T^{-1/2})`$ by Cauchy. At fixed $`T`$ the retained part is negligible by (2) and (6) on side $`j`$. Let $`T`$ grow to prove (5).

## 3. The two-line theorem

Assume now that $`V_1,V_2`$ form a disjoint partition of a list of at most $`N`$ speeds. Strengthen (4) by requiring $`L/(N\min(B_1,B_2))\to\infty`$, and let the cores

```math
U_i=\{v\in V_i:\ \operatorname{den}(v r_i)=1\}
```

each have cardinality $`\gg N`$. Suppose $`|V_i|\le (1/2+o(1))N`$ for both lists. Then the measure missed by the combined list is bounded below away from zero.

Indeed suppose on some subsequence it tends to zero. Set $`A_i=A_{V_i}`$, $`p_i=\int A_i`$, $`\mu_i=\int C_i\le2|V_i|/N`$. Both $`p_i`$ are bounded below by the [common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers). From (5),

```math
p_i-o(1)\le\int A_i C_j=p_i\mu_j+o(1)
```

for $`i\ne j`$. Hence both $`\mu_j\to1`$ and the cost of discarded intervals $`2|V_j|/N-\mu_j`$ tends to zero. Moreover

```math
\int A_i(C_j-1)_+
  =\int A_i C_j-p_i+\int A_i A_j=o(1).
```

These two expressions sum to the integral of the negative part of $`(C_1-1)(C_2-1)`$. The signed integral is $`o(1)`$ by (5) for the two counts. Consequently

```math
|\{C_1\ge2,\ C_2\ge2\}|=o(1). \tag{7}
```

On the other hand, the [packing gap](../torus-lines/packing.md) applied to either core at a fixed smaller total mass gives a fixed positive saving upon merging its intervals. The cost of discarding intervals on the core alone is $`o(1)`$ since the loss at any center can only increase with extra labels.

Therefore $`\int (C_{U_i}-1)_+\gg1`$. The second moment bound and Cauchy give $`|E_i|\gg1`$ for $`E_i=\{C_{U_i}\ge2\}`$. These sets have respective periods $`1/s_i`$. Their common nonzero Fourier frequencies are multiples of $`L`$, so (3) on the slower side gives

```math
|E_1\cap E_2|=|E_1||E_2|+o(1).
```

This contradicts (7), since $`C_{U_i}\le C_i`$ pointwise.

In this statement it suffices that $`|U_1|+|U_2|\ge |V_1|+|V_2|-(1/2-\epsilon)N`$ for fixed $`\epsilon>0`$. The proof through $`\mu_i\to1`$ gives $`|V_i|\ge(1/2-o(1))N`$ for both lists, hence both cores have size at least $`(\epsilon-o(1))N`$. One may also allow $`o(N)`$ discarded rows at cost $`o(1)`$ in coverage.

## 4. A single-sided consequence

Under (4), if $`|V_1|\le(1/2+o(1))N`$, $`|V_2|\le(1/2-\epsilon)N`$, the first application of (5) already gives a contradiction to almost coverage of the union, without any core assumption. More generally, in a hypothetical almost cover by two lists satisfying (4), each list has size at least $`(1/2-o(1))N`$ unless the other list itself almost covers along the relevant subsequence. If both lists have sizes asymptotic to $`N/2`$, the points on which both retained counts exceed one have measure $`o(1)`$ even without any core. A positive lower bound on the intersection of any two such subsets suffices for a contradiction.
