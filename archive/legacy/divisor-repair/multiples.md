# An assumption directly on the selected speeds

[Main results and proof index](README.md)

Here we impose arithmetic restrictions on the high **labels**, with no assumption about the roots forcing a selection. This also gives a condition stated entirely using the original lists.

**Theorem.** Let $`V_N`$ be tight almost covers of size at most $`N`$ as in [the first forced hit theorem](../remote-repair/README.md#1-statement). Suppose that on every subsequence there is a further subsequence, an integer $`j_0`$ and positive moduli $`d_j`$ for $`j\ge j_0`$ with a uniformly bounded number of distinct prime factors, such that

```math
\sum_{j\ge j_0}\frac{2^j}{d_j}<\infty,\qquad
\#\{v\in V_N:2^j N\le v<2^{j+1}N,\ d_j\nmid v\}=o_j(N) \tag{7}
```

for every fixed $`j\ge j_0`$. Then the same strict repair conclusion holds at every divergent height cutoff. The same holds for boundedly many moduli per shell, with the sum over all of them and the count of labels divisible by none of them.

For example one may take products of up to three arbitrary prime powers, of size comparable to $`2^j j^{3/2}`$. The limiting selection can have any density in the permitted multiples, including one. The sum in (7) asks only for finite total mass of the *allowed* classes in the limit. We make no assumption on the internal pattern of selection, or on the low labels.

## 1. Positions and exceptional classes

Use the [ordinary marking input](../moment-repair/input.md#2-the-marking-input) as in [the first forced hit proof](../remote-repair/proof.md). In the high shells the single-label conditional selection probability $`G(x,J,z)`$ vanishes almost everywhere unless $`d_j\mid J`$, by (7) and the clopen residue test. We prove the single-modulus version, since a bounded number just changes the constants. Write $`H_j=2^{j+1}`$, $`a_j=H_j/d_j`$. Let $`b\ge1`$ be an integral bound for the number of distinct prime factors of the moduli.

As usual argue by contradiction at a fixed additional cost $`\epsilon N`$. Keep the two initial intervals, the exclusion of horizontal vectors, and the weighted input for primitive columns with weight $`(1+x_c)^{-2}`$. Choose $`s_j\ge1`$ tending to infinity slowly enough that $`\sum_j s_j^2 a_j<\infty`$. For every sufficiently large $`j`$ reserve every label

```math
0<v/N<2H_j,\qquad d_j/f\mid v
  \quad\text{for some } f\mid d_j,\quad f\le s_j.
```

These cost at most $`2N\sum_{j\ {\mathrm{large}}}a_j s_j^2<\epsilon N/8`$. Take an increasing finite exhaustion as in [the preliminary additions](../remote-repair/proof.md#2-preliminary-additions). Thus almost surely no **original** active column, primitive or otherwise, meets these open position and clopen congruence tests.

On the changed data a first forced hit at a primitive column $`c`$ will give

```math
x'_c>0,\quad m=L(x'_c,J'_c,Z'_c)<\infty,\quad |my_c|<1,\quad
x'_c\le x_c\le2x'_c. \tag{8}
```

Some $`h\le m`$ must have $`G(h x'_c,hJ'_c,T_h Z'_c)>0`$, by the union bound. The changed data have absolutely continuous law so the almost-everywhere restrictions on $`G`$ apply. Thus for $`h x'_c`$ in a sufficiently high shell $`j`$, the original column $`v=h c`$ satisfies

```math
0<x_v<2H_j,\qquad |y_v|<1,\qquad d_j\mid J'_v. \tag{9}
```

Here only the congruence uses the new row. We will control (9) at **all** columns, including those with high content.

## 2. Counting after the row change

For an integer $`P\ge1`$ put $`Q_P=\operatorname{lcm}(1,\ldots,2^P)`$. Given all the original data choose the row $`\alpha'`$ uniformly among the profinite rows agreeing with the original row $`\alpha`$ modulo $`Q_P`$, conditioned to be primitive at every prime. Write $`J_w=\alpha w`$ and $`J'_w=\alpha' w`$. In this section the probability is conditional on the original data. We will determine $`P`$ before the draw.

Fix $`j`$, abbreviate $`d=d_j`$, $`H=H_j`$, and put

```math
e=\gcd(d,Q_P),\qquad r=d/e,\qquad
\Lambda_e=\{w\in\mathbb Z^2:e\mid J_w\}.
```

By primitivity this sublattice has index $`e`$. A column in (9) belongs to $`\Lambda_e`$. Write it as a positive multiple of $`w`$ primitive in $`\Lambda_e`$. The least positive multiplier giving $`d\mid J'_{a w}`$ is

```math
a=r/\gcd(r,J'_w/e).
```

It divides the original multiplier, so with $`f=r/a`$ we necessarily have

```math
0<x_w<2H/a,\quad |y_w|<1/a,\quad f\mid J'_w/e.
\tag{10}
```

Since $`ae=d/f`$ divides the old $`J_{a w}`$, the reserved labels force $`f>s_j`$.

For any fixed such $`w`$ and integer $`f`$ supported on primes with $`\nu_p(e)=\nu_p(Q_P)`$, one has

```math
\Pr(f\mid J'_w/e)\le 2/f. \tag{11}
```

This assumption holds for every $`f\mid r`$. In fact if $`p\mid f`$ divides both entries of $`w`$, then $`\nu_p(J_w)=\nu_p(e)`$, since otherwise $`w/p\in\Lambda_e`$. The valuation stays fixed because the change at $`w`$ is divisible by $`pQ_P`$ at this prime. The desired extra divisibility is impossible. At all other primes of $`f`$ the unused digits are uniform independently before conditioning on primitivity. This conditioning costs at most two in total, as in [the coset comparison](../moment-repair/perturb.md#1-profinite-change).

For each $`a\mid r`$ there are $`O(1+H/(ea^2))`$ possibilities for $`w`$ in (10). Indeed in coordinates $`(x/(2H),y)`$ distinct directions have determinant of absolute value at least $`e/(2H)`$, lengths at most $`\sqrt{2}/a`$, and angles in an interval of length $`\pi`$. Only one such primitive vector of positive first coordinate occurs per direction. The terms with $`ea^2\le4H`$ thus cost in total

```math
\ll \sum_{a\mid r}\frac{H}{ea^2}\frac{a}{r}
  \ll_b H/d=a_j
```

by $`\sum_{a\mid r}1/a\le2^b`$.

For the remaining terms $`ea^2>4H`$ there is at most **one** possible $`w`$ for this $`j,P`$, even as $`a`$ varies. Two candidates would have determinant strictly below $`4H/(aa')<e`$ in absolute value. By (11) the cost of any part of these terms with $`f\ge U`$ is at most

```math
2\sum_{f\mid r,\ f\ge U}1/f\ll_b U^{-1/2}, \tag{12}
```

using $`\sum_{f\mid r}f^{-1/2}\le(1-2^{-1/2})^{-b}`$. It remains to sum these exceptional contributions over the shells.

## 3. A common precision for the early shells

Take an integer $`n\to\infty`$. By [the choice of scale](../remote-repair/remote.md#2-a-choice-of-scale), rounding half the dyadic exponent to an integer, choose measurably an integer $`l\ge4bn`$ for which every nonzero original lattice vector satisfies

```math
\max(2^{-l}|x|,2^l|y|)\ge 1/8.
```

Put $`T=\lfloor l/(4b)\rfloor`$. We will use one precision $`T\le P\le2T`$. Then $`e\le 2^{2bT}`$ for every $`j`$, by the bound on the number of prime factors. First consider the indices $`j\le20b(T+1)`$ for which the reservations apply. We claim that the total probability for $`ea^2>4H`$ over these indices, averaged over $`P`$, is $`o(1)`$ as $`n\to\infty`$ uniformly in the original data.

Consider the following two ranges separately,

```math
ea>4H,\qquad
ea>H/T^6\ \text{ and }\ a>4T^6.
```

In each range and for each $`j`$, all possible $`w`$ over **all** precisions in the block lie on a single ray determined before the random changes. To see this let $`P\le P'`$ and compare two candidates using only the original data. Then $`e\mid e'`$ and both belong to $`\Lambda_e`$. In the first range $`a'\ge1`$ and in the second $`a'>4T^6`$, so in either case $`4H/(aa')<e`$.

Write $`c`$ for the ordinary primitive vector on that ray. If the changed divisibility holds, $`d\mid J'_{a w}`$ whereas $`d\nmid J_{a w}`$ by the reservation for $`f=1`$. Some $`p\mid d`$ must satisfy $`\nu_p(J'_c)>\nu_p(J_c)`$. Ignore infinite old valuations. With $`D=p^{1+\nu_p(J_c)}`$ this requires $`2^P<D`$ and has probability at most $`2\cdot 2^P/D`$, since the old digits up to $`Q_P`$ are fixed. At each precision (12) also gives cost $`O_b(s_j^{-1/2})`$. For each prime take the smaller bound and sum over the precisions to get

```math
\ll_b\sum_{2^P<D}\min(s_j^{-1/2},2^P/D)
  \ll_b (1+\log s_j)/\sqrt{s_j}.
```

This tends to zero with $`j`$. After summing the bounded number of primes and the $`O_b(T)`$ indices, and dividing by the number of precisions, the result tends to zero by Cesàro averaging.

If $`ea\le H/T^6`$ then $`f\ge T^6/a_j`$. By (12) the cost at each $`j,P`$ is $`O_b(T^{-3}\sqrt{a_j})`$. Otherwise the remaining terms have $`ea\le4H`$ and $`a\le4T^6`$. They cost $`O_b(\sqrt{a_j})`$ since $`f\ge1/(4a_j)`$, and also $`O_b(T^{-3})`$ if $`r>T^{12}`$. For $`1<r\le T^{12}`$ the largest prime power $`D_0`$ dividing $`d`$ satisfies

```math
2^P<D_0\le 2^P r\le2^P T^{12}.
```

For fixed $`j`$ this permits $`O(1+\log T)`$ precisions. Thus their average cost summed over these indices is

```math
\ll_b\frac{1+\log T}{T}
\sum_{j\le20b(T+1)}\sqrt{a_j}=o(1)
```

by Cauchy and (7). The case $`r=1`$ was excluded by $`f>s_j`$. This proves the claim. Choose the first $`P`$ minimizing the sum of the early exceptional probabilities. This is measurable in the original real and profinite data, using only finite congruences and bounded position tests for each fixed $`T`$.

## 4. The late shells

Fix any precision in the block. When $`j>20b(T+1)`$ and $`ea^2>4H`$, we have

```math
|y_w|<1/a<\sqrt{e/(4H)}<2^{-l-3}.
```

Consequently $`x_w\ge X=2^{l-3}`$ by the choice of $`l`$. In particular $`e\le2^{2bT}\le\sqrt{8X}`$.

We first exclude a single event common to all these shells. Range over every $`e\le2^{2bT}`$ dividing $`Q_P`$ and all $`w`$ primitive in $`\Lambda_e`$ with $`x_w\ge X`$, $`|y_w|<1`$. Exclude the possibility

```math
p^k\mid J'_w/e,\qquad k\ge2,\qquad
p^k>x_w^6,\qquad \nu_p(e)=\nu_p(Q_P)
```

for some prime $`p`$. By (11) the cost per $`e,w`$ is $`O(x_w^{-2})`$ since

```math
\sum_{p,k\ge2:\ p^k>Y}p^{-k}
  \le Y^{-1/3}\sum_{p,k\ge2}p^{-2k/3}
  \ll Y^{-1/3}.
```

The original frames range over a compact family, so there are uniformly boundedly many eligible integer columns per unit interval of $`x_w`$. The total cost is $`O(2^{2bT}/X)=o(1)`$.

Outside this event, for each late index the unique possible $`w`$ of §2 allows only $`O_b((1+\log x_w)^b)`$ possible $`f`$. Indeed $`f\mid r`$ has at most $`b`$ available primes, and any exponent at least two requires $`p^k\le x_w^6`$. For each such $`f`$, (11) gives the bound before any exclusion, conditional only on the original data,

```math
\frac{2a}r\le \frac{4H}{r x_w}
  =4a_j\frac{e}{x_w}.
```

As $`e\le\sqrt{8x_w}`$ the total per shell is $`O_b(a_j)`$. Combining §§2–4 shows that for every sufficiently large $`J`$ the probability of (9) at any $`j\ge J`$ is at most

```math
O_b\left(\sum_{j\ge J} a_j\right)+o_n(1).
```

All the estimates hold for boundedly many moduli per shell by summing the corresponding bounds before choosing $`P`$.

## 5. The compact comparison at varying precision

Use the [changes and comparison for the first forced hit](../remote-repair/proof.md#4-changing-the-law) with the following choices. At stage $`n`$ perform the real and coefficient changes with stage index $`n`$. Use the profinite change at the possibly much larger stage $`P=P(B,\alpha)`$ from §3. All randomizations are independent given the old input. The profinite density bound relative to ordinary row law is finite at each input, with a bound depending only on $`P`$. Thus the upper bound on the lower shear width in the [new hit estimate](../remote-repair/remote.md#4-a-first-forced-hit-entering-the-strip) can be chosen separately for each pair $`(n,P)`$ to cost at most $`1/n`$ in conditional probability. This countable choice is measurable. The resulting law is still absolutely continuous since each conditional smoothing has this property. The argument requires only positive widths, however small.

Consequently with probability at least $`1-1/n`$ a primitive column satisfies (8). Indeed the new data satisfy the ordinary first forced hit assertion almost surely and the estimate excludes the case $`|m y_c|\ge1`$ up to the indicated error. Such a column was originally active by the horizontal gap. Large $`x'_c`$ have negligible cost by §§1–4, since $`h x'_c\ge x'_c`$. For bounded positions we must justify continuous approximation with uniform error in spite of the dependence of $`P`$ on $`B,\alpha`$.

For any nonnegative test $`h(x,J,z)`$ supported in a fixed compact horizontal window, put

```math
h^*(x,J,z)=\sup_{P\ge1}
\mathbb E_{J'}[h(x,J',z)\mid J'\equiv J\bmod Q_P],
```

using additive Haar probability. Then $`\|h^*\|_2\le2\|h\|_2`$ for $`d\sigma`$. Indeed these are conditional averages on increasing finite residue partitions at each fixed $`x,z`$. For the maximum of the first $`k`$ averages, denoted by $`g`$, the first crossing of any height $`\lambda>0`$ gives $`\lambda\Pr(g>\lambda)\le\int_{\{g>\lambda\}}h`$. Integrate twice the displayed inequality with respect to $`d\lambda`$ and use Cauchy to obtain the bound, then send $`k`$ to infinity and integrate in $`x,z`$.

Take the primitive active sum weighted by $`r(x_c,y_c)=(1+x_c)^{-2}`$ as in [the comparison bound](../remote-repair/proof.md#4-changing-the-law). The profinite coset comparison allows the replacement of $`h(x'_c,J'_c,Z'_c)`$ by $`2h^*(x'_c,J_c,Z'_c)`$ in this upper estimate, given the old input and the other changes. The coefficient and horizontal comparison kernels are unchanged. The lower shear affects neither of these two data. Thus the expected weighted sum at the new data is bounded by a constant times

```math
\int h^*\,d\sigma\ll_{\mathrm{window}}\|h\|_2.
```

This proves the required uniform control. In particular one can approximate the indicators of conditional void probability zero by continuous functions in $`L^2`$ on the compact window. All projections still converge to the identity because $`P\ge n`$. The [original compact argument](../remote-repair/proof.md#5-no-column-can-supply-7-with-appreciable-probability) now rules out the remaining bounded positions and proves the theorem.
