# Lifting two multipliers to a common preimage

[Graph argument](graph.md#1-the-graph-lemma)

We exclude the remaining case of Lemma 2 with $`\ell\asymp_* L`$ and $`L\asymp_* H`$. In this case the rows and right bins both number at most $`\lesssim K`$, and each row has $`\gtrsim L`$ different labels. We exploit two rows mapping to the same bin and sharing many additional labels. The new row lies at finer resolution $`1/(LX)`$, while the image bin count stays at most $`\lesssim K`$. We allow arbitrary positive integer labels $`m\asymp_* L`$.

## 1. Two bounds by orthogonality

Let $`\mathcal A`$ be at most $`\lesssim K`$ points at mutual distances $`\gtrsim1/T`$ on the circle. Assume $`T`$ polynomially bounded in $`H`$, with $`K L\lesssim T`$. Use integer multipliers $`p,r\asymp_*L`$ in any fixed common range of this form. The letter $`p`$ here imposes no primality requirement. The following estimates hold.

* For each $`p`$, count $`n_{p y}`$ points of $`\mathcal A`$ whose images under $`p`$ are in a bin $`y`$ of a partition into equal intervals of width $`\lesssim L/T`$. Then

```math
\sum_{p,y}n_{p y}^2\lesssim L K. \tag{18}
```

* Count $`V_{pr}`$ cells of width $`\asymp_*1/(L T)`$ meeting the set of $`w`$ for which both $`p w`$ and $`r w`$ are within $`\lesssim1/T`$ of $`\mathcal A`$, again using an equal partition. Then

```math
\sum_{p,r} V_{pr}\lesssim L^2 K. \tag{19}
```

Take $`f`$ to be a sum of nonnegative smooth bumps on the circle, one per point, equal to at least one on a sufficiently large interval of width $`\asymp_*1/T`$ around it. Use dilates of one fixed bump. Then $`\|f\|_\infty\lesssim1`$ by spacing and $`\int f,\int f^2\lesssim K/T`$. We can restrict Fourier sums to nonzero frequencies of size bounded by a sufficiently large fixed power of $`H`$, besides keeping the zero term. Indeed the coefficients obey $`|\widehat f(n)|\lesssim_j(K/T)(1+|n|/T)^{-j}`$ up to subpower factors for each fixed $`j`$. The discarded tails may be made smaller than any required fixed power by taking $`j`$ large.

For the first estimate, a counted pair of points differs from $`a/p`$ by $`\lesssim1/T`$ for some integer $`a`$. Integrating the product of the two corresponding bumps after translation therefore majorizes its count up to a factor $`\lesssim T`$. It follows that

```math
\begin{aligned}
  \sum_{p,y} n_{p y}^2
  &\lesssim T\sum_p\sum_{a\bmod p}\int f(t) f(t+a/p)\,dt\\
  &= T\sum_p p\sum_{p\mid n}|\widehat f(n)|^2\\
  &\lesssim T \big(L K/T+L^2 K^2/T^2\big)\lesssim L K.
\end{aligned}
```

Here and below nonzero frequencies have subpower many divisors.

For the second, the bumps can cover the images of each entire qualifying cell. Thus

```math
\sum_{p,r} V_{pr}\lesssim
L T\int\left|\sum_p f(pw)\right|^2 dw
  \lesssim L T \big(L K/T+L^2 K^2/T^2\big)
  \lesssim L^2 K.
```

For nonzero output frequencies use Cauchy over the possible divisors $`p`$, then Parseval. The other term is the square of the mean.

## 2. A choice of two labels

Write $`\mathcal L_t`$ for the retained set of labels at row $`t`$. We start with $`\asymp_* K L`$ edges. Apply (18) to the rows with $`T=X`$, using $`K L/X=L^2/N`$. Drop all edges of pairs $`(p,y)`$ with $`n_{p y}`$ above a sufficiently large subpower. These account for fewer than half the edges by (18). We may drop also rows with fewer than a sufficiently small subpower times $`L`$ surviving labels. Hence all remaining rows still have $`\gtrsim L`$ choices, and all label-bin pairs have only subpower multiplicity.

Call two edges $`(t,p),(s,r)`$ paired if they enter the same bin. Count pairs with a common further label $`m\in\mathcal L_t\cap\mathcal L_s`$. There are $`\gtrsim K L^3`$ such triples of two edges and an extra label. Indeed for each $`y,m`$ count the edges to $`y`$ from rows also having $`m`$. The sum of these counts is $`\gtrsim K L^2`$ and their number is $`\lesssim K L`$. Cauchy gives the claimed bound for the sum of squares. It follows that $`\gtrsim K L^2`$ ordered edge pairs have $`\gtrsim L`$ common labels, since there are $`\lesssim K L^2`$ pairs in total by the multiplicity bound.

For each fixed pair $`p,r`$ there are $`\lesssim K`$ paired edges. As the number of pairs of labels with gcd exceeding $`G`$ is $`\lesssim L^2/G`$ by counting multiples, we may require

```math
g=(p,r)\lesssim1.
```

Indeed take $`G`$ a sufficiently large subpower. Fix one $`g`$ retaining $`\gtrsim K L^2`$ pairs of edges with the common label property. Write $`p=g p_0,\ r=g r_0`$. Thus $`p_0,r_0`$ are coprime and $`\asymp_* L`$.

Let $`\mathcal A`$ consist of the centers of the original right bins together with all translations by multiples of $`1/g`$. It is covered at scale $`1/Y`$ by $`\lesssim K`$ points at mutual distances at least $`1/Y`$, by taking a maximal separated subset. In (19) use this subset with $`T=Y`$, since

```math
\frac{K L}{Y}=\frac{L^3}{N}\lesssim1.
```

Count cells at resolution $`1/X`$ in which both images under $`p_0,r_0`$ are within $`\lesssim1/Y`$ of $`\mathcal A`$, with the allowed slack chosen large enough for the errors in §3. The number $`V_{p_0 r_0}`$ so obtained sums to $`\lesssim L^2 K`$ over $`p_0,r_0`$ by (19). Thus we can fix a pair $`p,r`$ with

```math
V_{p_0 r_0}\lesssim K
```

and with $`\gtrsim K`$ paired edges having $`\gtrsim L`$ common labels. Indeed pairs with larger cell counts by a sufficiently large subpower supply less than half the paired edges under consideration by the $`\lesssim K`$ bound at each $`p,r`$.

## 3. Lifting and new occupancy

For each retained pair of edges we have

```math
p t-r s=\nu+O(1/Y),\qquad \nu\in\mathbb Z.
```

Choose $`i,j\bmod g`$ with $`p_0 i-r_0 j\equiv\nu\bmod g`$, possible by coprimality. There is a point $`u`$ on the circle satisfying

```math
t=r_0 u+i/g,\qquad s=p_0 u+j/g+\omega,\quad |\omega|\lesssim1/X
  \quad\bmod1. \tag{20}
```

Indeed $`p_0(t-i/g)-r_0(s-j/g)`$ differs from an integer by $`O(1/(gY))`$. Among the $`r_0`$ solutions of the first equation, $`p_0 u`$ runs through all lifts modulo $`1/r_0`$, so one gives error $`O(1/(g r_0Y))\lesssim1/X`$ since $`r\asymp_* L`$.

Keep fixed $`i,j`$ on $`\gtrsim K`$ pairs of edges. We may select $`\asymp_* K`$ of the $`u`$ at mutual distances $`\gtrsim1/(LX)`$. Indeed an interval of this length allows subpower many choices of $`t`$ by (20) and original spacing. Each $`t`$ fixes the edge with label $`p`$, and hence the bin, with subpower many choices of $`s`$ by §2. For each selected $`u`$ the $`\gtrsim L`$ common labels $`m`$ have $`m u`$ in the cells counted by $`V_{p_0 r_0}`$. Multiplying (20) by $`m`$ puts $`p_0 m u`$ and $`r_0 m u`$ within $`\lesssim1/Y`$ of the stipulated translates since $`m\asymp_* L`$.

It remains to check occupancy. At the original samples use the consequence of (2)

```math
\sum_{d\le Z}
\#\{t:\|d t\|\le Z/X\}^2\ll K Z H^{-c_1}
  \qquad (1\le Z\le K H^{c_1}) \tag{21}
```

with $`0<c_1<c`$ sufficiently small. As in [Joint Paths §2](../joint-large-values/paths.md#2-repeated-multiplier-choices), in a dyadic range $`d\asymp D`$ reduce the numerator modulo $`d`$ to a denominator $`q\mid d`$, at offset scale $`O(Z/D)`$. Cauchy over divisors and (2) at $`q\asymp Q`$ cost $`\lesssim (D/Q) K Q (Z/D) H^{-c}`$ using the possible multiples. Sum over dyadic $`D,Q`$.

A selected $`u`$ with $`\|d u\|\le Z/(LX)`$ has by (20)

```math
\|g d t\|\le r Z/(L X)\lesssim Z/X.
```

Each $`t`$ has subpower multiplicity and $`g\lesssim1`$. Therefore the analogue of (21) holds at the selected $`u`$ with $`LX`$ replacing $`X`$ and a smaller fixed exponent, by increasing $`Z`$ in (21) by enough of a subpower. This implies (2) at the new scale by using $`Z=2Q U`$ in the analogue, again decreasing the exponent.

We have obtained the forbidden first-type graph of [Joint Paths Lemma 4](../joint-large-values/paths.md#2-repeated-multiplier-choices) at

```math
N'=N L,\quad Y'=N'h=X,\quad X'=Y'L=LX,
  \qquad K=hL^2.
```

The sample count and spacing, (2) at the new scale and $`\gtrsim L`$ multipliers per sample entering $`\lesssim K`$ bins of width comparable to $`1/X`$ give exactly its incidence hypotheses. The length comparison $`L^3/N'=L^2/N`$ saves a power, with $`N'=H^{4+o(1)}`$ and $`h,L\le H`$, as required in its proof. The contradiction proves this case of Lemma 2.
