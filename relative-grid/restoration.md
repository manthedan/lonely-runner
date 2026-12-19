# Restoring discarded intervals, including a smaller problem on the axis

[Main results and proof index](README.md)

## 1. One plane

Use [Planes](planes.md) at the relative scale P. Take a shifted list W and a list U on the long axis, $`|W|+|U|\le N`$. The union is sparse and satisfies [Descent (1)](descent.md#1-three-excesses). If U is nonempty require $`I=P^{o(1)}`$. Elect the smallest label at each center internally in their union and use radius $`1/N`$. Write $`X,Z`$ for the winning counts in W and U respectively and, after subsequences,

```math
x=\lim\mathbb EX,\quad a=\lim\mathbb EZ,\quad
w=\lim 2|W|/N=x+r,\quad b'=\lim 2|U|/N=a+s.
```

For fixed $`k\ge8`$ count all ordered triples of distinct winners using at least two shifted labels, each with score $`\min(1,k/(X+Z-2))`$ at $`X+Z\ge3`$. Denote this sum by $`T_k`$. We claim

```math
\limsup\mathbb E T_k
  \le x^3+3x^2 a+F(x+a,r)+s(3w^2-6(x-1)_+), \tag{1}
```

where

```math
F(m,r)=3(m^2-2(m-1)_+)r+3mr^2+r^3.
```

This is the bound of [Restoration (5)](../axis-pairs/restoration.md#1-one-plane) with no diffuseness requirement on the axis.

Let Y count discarded W hits whose winning label is in W, and V discarded U hits whose winning label is in U. The masks in these counts are functions of the respective numerator gcds. We prove

```math
\mathbb E Y=r+o(1),\qquad \mathbb E V=s+o(1),\qquad
\mathbb E[Y(Z-1)_+]\le r a^2/2+o(1). \tag{2}
```

If U is empty these hold directly.

## 2. Separating the shifted hits

Write $`a_v=v d_v/G`$ as in [Classes](classes.md) and $`b=gB`$, so $`b\le P^{O(1)}`$. On U,

```math
e_u(b)=b/(b,a_u)\le P^{o(1)},\qquad u/(Gb)\le NP^{o(1)}.
```

For some fixed $`\eta>0`$ the whole shifted list satisfies one of

```math
e_v(b)\ge P^\eta,\qquad v/(Gb)\ge NP^\eta. \tag{3}
```

Indeed if $`B\ge P^{\lambda/4}`$ in Planes (1), write $`v/(Gb)=(A j+B l)/(B d)`$ with $`d,|j|\le P^{o(1)}`$ and $`j\ne0`$. Its denominator is at least $`B/|j|`$, and is $`e_v(b)d_v`$. Otherwise $`A\ge NP^{\lambda-o(1)}`$ by $`I=P^{o(1)}`$, and $`|B l|\le NP^{\lambda/4+o(1)}`$. The second alternative follows by positivity.

For a hit on any label v put $`h_v=(m_v,a_v)`$. For fixed $`0<\delta<1`$, the expected number of hits with $`h_v>P^\delta`$ is at most $`P^{-\delta+o(1)}`$. Indeed a uniform numerator modulo v induces uniform residues modulo $`a_v`$ since $`d_v\mid G`$. Use [Regularity (2)](regular.md#1-typical-labels-and-pairs) on $`a_v`$ to sum reciprocal divisors supported through $`P^{20}`$, omitting $`O(NP^{-2})`$ exceptions after accounting for the subpower multiplicity. The tail of primes above $`P^{20}`$ costs $`O(P^{-2})`$ by summing their reciprocals over multiples in $`[1,NP^2]`$ with this multiplicity. At any one center, hits satisfying $`h_v\le M`$ involve at most

```math
\exp((\log\log P)^2) M^2 \tag{4}
```

labels. Indeed for two of them $`a_v/(a_v,a_u)`$ divides $`m_v`$ and similarly with their roles exchanged by [Lifts §5](lifts.md#5-election-losses-between-denominator-ranges). Thus fixing one such hit leaves at most $`M^2`$ possible ratios of normalized numerators and at most the displayed prefactor for the choice of $`d_v`$.

The expected number of shifted hits sharing their center with any axis hit is $`O(P^{-c})`$ for some $`c>0`$. Write $`v/u=p/q`$ in lowest terms, v shifted and u on the axis. In the first case of (3), $`q\ge P^{\eta-o(1)}`$ by the relative denominators at $`Gb`$. If $`p\ge P^{\eta/3}`$ then $`h_v\ge P^{\eta/3-o(1)}`$ by the shared center and $`p\le d_u a_v/(a_v,a_u)`$. Otherwise $`u/v\ge P^{\eta/2}`$ and the shifted error must have magnitude at most $`P^{-\eta/2}`$. In the second case of (3) the speed ratio directly gives $`p\ge P^{\eta-o(1)}`$. We may decrease $`\eta`$ before these estimates. An axis hit lost to a smaller shifted label in the first case similarly requires $`h_u\ge P^{\eta-o(1)}`$, and in the second case the competitor cannot be smaller. This proves both mean assertions in (2).

## 3. Testing for an axis hit

Put $`L=\log P`$, $`z=L^{1-1/\sqrt{\log L}}`$ and

```math
M_0=\prod_{p\mid b,\ p\le z}p^{\lceil2\log L/\log p\rceil},
  \qquad Q_*=\prod_{p\mid b}p^{\nu_p(G)+\nu_p(b)}.
```

Relax the axis winning masks at primes dividing b by retaining at these primes only the part of the numerator gcd dividing $`M_0`$. Leave all other prime coordinates unchanged. These masks are larger, with fraction changed uniformly

```math
\ll z/L^2+\sum_{p\mid b,\ p>z}1/p=o(1)
```

by [Lifts (2)](lifts.md#1-normalization). Group the axis labels by $`d=Q_* /(Q_*,u)`$. These d divide $`e_u(b)d_u`$, hence are subpower. For one group d let $`B_d`$ mean that there is any hit with the relaxed masks. For two groups $`d<e`$ let $`B_{de}`$ mean there are two such hits at distinct centers, one in each. We claim uniformly for either event E and some fixed $`c>0`$,

```math
\mathbb E[Y\mathbf1_E]
  =\mathbb E Y\,\Pr(E)+O(P^{-c}). \tag{5}
```

Trim Y to $`Y'`$ by requiring $`h_v\le P^\delta`$, $`\delta=\eta/100`$. By §2 the cost is power-small, the total weight per center is at most $`P^{2\delta+o(1)}`$, and $`\mathbb E(Y')^2\ll P^{2\delta+o(1)}`$ by the distinct-center bound and this cap.

For the first case of (3) put $`Q=Q_* /(Q_*,deM_0)`$ using $`e=1`$ for a one-group event. The event is invariant under shift by $`1/Q`$. For each tested label u one has $`Q\mid u`$ and the shift of the numerator by $`u/Q`$ preserves the retained prime powers at every prime. This follows at $`p\mid Q`$ from the factors $`de M_0`$ and at every other prime from the full p-part of u dividing $`u/Q`$. For shifted labels each order $`Q/(Q,v)`$ has size at least $`P^{\eta-o(1)}`$, since $`e_v(b)\mid Q_* /(Q_*,v)`$ and $`Q_*/Q`$ is subpower. The number of distinct orders is subpower, even for very large G. Each divides $`b d_v`$, and b has size $`P^{O(1)}`$ while the $`d_v`$ take subpower many subpower values. Thus the projection parameter is at most $`P^{-\eta+o(1)}`$. Apply [Projection cuts, Theorem 1](../projection-cuts/README.md#1-the-projection-theorem) with exponent loss $`1/4`$ to $`Y'`$ divided by its center cap, and undo the division. This proves (5).

For the second case of (3) average $`Y'`$ at radius $`h=1/(Gb N^2 P^{\eta/2})`$. The event has $`O(Gb N^2P^{o(1)})`$ boundary points by counting the axis intervals, so Cauchy–Schwarz and the second moment of $`Y'`$ bound the change in the pairing by $`O(P^{\delta-\eta/4+o(1)})`$. Each interval in $`Y'`$ has radius at most $`hP^{-\eta/2}`$. Use the upper and lower averaged bounds by radii $`h(1\pm P^{-\eta/2})`$ at the same centers with weights the original lengths divided by $`2h`$. The weights are equal at reduced centers of the same denominator, with sum per center at most $`P^{2\delta-\eta/2+o(1)}`$. The mass parameters are bounded and the means differ from $`\mathbb E Y'`$ by $`O(P^{-\eta/2})`$. The [variance estimate for reduced centers](../projection-cuts/scales.md) at exponent $`1/2`$ gives (5).

Let $`Z_d`$ count original axis winners in group d and $`B_d^0=\{Z_d>0\}`$. Then

```math
\mathbf1_{\{Z>0\}}\ge
  \sum_d\mathbf1_{B_d^0}-\sum_{d<e}\mathbf1_{B_{de}},
```

since distinct winners always use distinct centers. Replacing $`B_d^0`$ by $`B_d`$ on the right costs $`o(1)`$ in expectation against Y. Indeed for distinct centers the excess relaxed marks have mean $`o(1)`$, so use the [marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) on Y and those extra hits, by Descent (1). For equal centers use the power-small bound of §2 times the subpower number of groups.

For the one-group **probabilities** use

```math
\Pr(B_d)\ge\mathbb E Z_d-\mathbb E(Z_d)_2/2.
```

Keep the full second-order subtraction even for a group of positive size. Its sum and $`\sum_{d<e}\Pr(B_{de})`$ together cost at most half the expected number of ordered distinct-center pairs of relaxed hits on U, at most $`a^2/2+o(1)`$ by the marked pair formula. Applying (5) to the subpower many events gives

```math
\mathbb E[Y\mathbf1_{\{Z>0\}}]
  \ge r(a-a^2/2)-o(1).
```

The pair formula also gives $`\mathbb E[YZ]=ra+o(1)`$ since the centers in the product are distinct by definition. Subtraction proves (2).

## 4. The additional scores

First suppose all winning fractions in the union are at least a fixed positive constant. Use the two rules of [Restoration §3](../axis-pairs/restoration.md#3-two-restoration-scores) in addition to $`T_k`$, with every ordering and at distinct centers.

1. One Y hit and two winners with at least one from W have score $`\min(1,2/(X+Z-2))`$.
2. One V hit and two winners from W have score $`\min(1,2/X)`$ if $`Z\le B_0 X`$ for fixed $`B_0\ge1`$, and zero otherwise.

In either pattern fixing the discarded label and one winner gives a constant cap on the sum. Fixing two winners gives a constant cap on the sum over centers of the maximum score of a discarded hit at that center. For rule 1 there are at most $`X+Z-2`$ such centers and for rule 2 at most $`Z\le B_0 X`$. For each discarded label require $`h_v\le M=\exp((\log\log P)^3)`$. The omitted mean tends to zero by [Lifts §5](lifts.md#5-election-losses-between-denominator-ranges), which gives average log gcd $`O(\log\log P)`$ outside $`o(N)`$ labels. The cost in score tends to zero by the constant caps at pairs involving that label and the marked pair formula applied to the omitted hits and all winners. By (4) the third pair cap now has logarithm $`O((\log\log P)^3)`$. Thus the additional scores meet the exact requirements in [Planes §§2–4](planes.md#2-the-cuts) including the retention condition. The three rules are mutually exclusive per ordered label triple. Using (2) of Planes once per placement of the roles and adding back the negligible terms gives a combined expected upper bound of $`w^3+3w^2 b'+o(1)`$.

For clarity, the first additional rule contributes at least

```math
6Y(X-2+\min(Z,1)).
```

Indeed its contribution at $`X+Z\ge3`$ is $`3Y(X-1)(X-2+2Z)\min(1,2/(X+Z-2))`$, since exactly one shifted center is unavailable. This implies the stated inequality there and the lower bound is nonpositive at smaller counts. By the pair formula $`\mathbb E[Y(X-1)]=rx+o(1)`$, so by (2) and nonnegativity the lower limit is at least $`6r(x+a-1)_+-3ra^2`$. For the second rule the contribution is $`6V(X-1)_+`$ on $`Z\le B_0 X`$. The loss from this restriction is at most $`6VZ/B_0`$ with expectation $`O(1/B_0)`$ by the distinct-center bound and the single winner at the own center. Since $`\mathbb E[VX]=sx+o(1)`$ the lower limit is at least $`6s(x-1)_+-O(1/B_0)`$. Send $`B_0`$ to infinity. Subtracting and expanding gives (1).

Remove the lower bound on winning fractions by deleting labels winning on less than a fraction $`\delta>0`$ of their centers and electing again. The counts differ only on an event of probability at most $`2\delta`$. Their original total has uniformly integrable square by [Cluster pairs](../cluster-pairs/README.md#1-the-theorems), so the original capped expression on this event costs arbitrarily little as $`\delta\downarrow0`$. The two means change by $`O(\delta)`$ since each newly won interval is contained in the interval of a deleted winner at the same center. At fixed winning means the right side of (1) is nondecreasing in the two raw means, with each raw mean at least its corresponding winning mean. Apply (1) to the trimmed list then let $`\delta\downarrow0`$.

## 5. Combining the corrections

In a global partition allow finitely many axes $`U_j`$, with shifted parts $`W_i`$ grouped by $`i\in I_j`$ for pairwise disjoint index sets. Also allow other parts. Use limiting winner means $`x_i,a_j`$ on the shifted parts and axes and discarded means $`r_i,s_j`$. An axis can have a subpart $`T_j`$ designated as a smaller problem, with means $`t_j,h_j`$ for its winners and discarded hits. Write m for the total winner mean and $`R+S`$ for the total discarded mean, with $`S=\sum_j s_j`$. We have $`m\le2`$. Assume all means needed for local elections in $`W_i\cup U_j`$ and $`T_j`$ agree with the global means in the limit. Use the following allowances above the product of the three winner means, summing over all orderings.

* For each i use (1) on its shifted cube and products with two positions there and the third on its axis.
* For the cube of each $`T_j`$ allow $`F(t_j,h_j)`$ and any positive excess of that smaller problem.
* On the cube of each other part allow $`F(x,r)`$ with its corresponding two means. The remaining products have no additional allowance.

These are valid for scores from the global capped expression since internal elections preserve every original winner in the retained sets, and the number of occupied centers can only decrease. Thus the score per surviving ordered winner triple can only increase. Apply this also when the axis is empty.

The total allowance apart from the smaller positive excesses is at most $`F(m,R+S)`$. Indeed all $`F`$ terms outside the smaller cubes cost at most $`F(m,R)`$ by monotonicity in the first variable and superadditivity in the second. As in [the calculation with several axes](../axis-pairs/restoration.md#4-several-planes-and-axes),

```math
\sum_i(x_i^2-2(x_i-1)_+)+\sum_j(t_j^2-2(t_j-1)_+)
  \le m^2-2(m-1)_+.
```

Split each argument above one into one and the excess over one. The left side is the sum of squares of numbers in $`[0,1]`$ with sum at most m, giving the inequality by concentration. Since $`0\le h_j\le s_j`$, $`w_i=x_i+r_i`$, the total of the terms linear in $`s_j,h_j`$ is at most

```math
S(3m^2-6(m-1)_++6mR+3R^2)=S\,\partial_2 F(m,R).
```

The terms of higher degree on the smaller cubes cost at most $`3m S^2+S^3`$. Adding to $`F(m,R)`$ proves the assertion. Errors in global product bounds can simply be added to this total.
