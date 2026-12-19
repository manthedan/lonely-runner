# Short products at a reduced modulus

[Main results and proof index](README.md)

Keep the [assumptions of Theorem 2](README.md#2-modular-slopes), except that smoothness is unnecessary here. We prove that for $`0\le h<A`$ and $`D+h>0`$, the number of distinct records in (2) is at most $`N^{2+h+D-\delta}`$ for some $`\delta>0`$ along the sequence. Throughout we may take further subsequences and select common dyadic ranges or signs and limiting exponents of finitely many parameters. We use the standard divisor bound on integers bounded by a fixed power of $`N`$.

Suppose the number has exponent at least $`2+h+D`$. If $`D=0`$, then $`h>0`$. Fix $`d`$ globally by pigeonholing its subpower many values. In $`b y-c z=aQ`$ we have $`a\ne0`$, since otherwise the reduced height of $`y,z`$ would be at most $`N^{h+o(1)}`$ with $`h<1`$. Apply [the short-slope energy theorem](../slope-energy/README.md#2-no-prescribed-coefficient) to $`Q,y,z`$ with common divisor one. The map from $`x`$ to $`Q`$ is injective and $`[Q]=\mu`$, so all hypotheses hold and we contradict the assumed energy bound on $`V_1`$.

In the rest of the chapter $`D>0`$.

## 1. Repeated residues

Let $`m(x,d,r)`$ count the labels $`y\in V_1`$ with $`y\equiv r\bmod Q`$, using all pairs $`x,d`$ under consideration. For some $`\epsilon_0>0`$ we have

```math
\sum_{x,d,r} m(x,d,r)^2\le N^{2+D-\epsilon_0}. \tag{4}
```

Indeed the diagonal costs at most $`N^{2+o(1)}`$ since $`d\mid x`$. For a fixed pair of different labels $`y,y'`$ any modulus $`Q`$ contributing divides $`y-y'`$ and has subpower many possibilities. When $`D<1`$, at most one $`x`$ is possible for each $`Q`$. Two distinct multiples $`Qd,Qd'`$ would have reduced height at most $`N^{D+o(1)}`$. For $`D=1`$, the number $`m_0`$ of these multiples satisfies

```math
m_0^4\le N^{1+o(1)}E(V_0)\le N^{4-\kappa+o(1)}
```

by Cauchy–Schwarz, since all sums of these multiples are $`Q`$ times integers bounded by $`N^{1+o(1)}`$. This proves (4), for example with $`\epsilon_0=\min(D/2,\kappa/8)`$.

If $`h=0`$ the desired contradiction follows at once. For each fixed $`b,c`$, the number of solutions is bounded by a subpower times (4). At fixed $`x,d`$ the relation between the two residue classes has at most $`(b,Q)`$ neighbors in one direction and $`(c,Q)`$ in the other. Use $`2m_r m_s\le m_r^2+m_s^2`$ for each pair of related classes. Summation over $`b,c`$ costs subpowers. Hence we can suppose $`h>0`$.

## 2. A change in the walk estimate

Write the count as $`N^{2+a+o(1)}`$ where $`a\ge h+D`$. Take one witness per record. We use [the selection and walks for short modular slopes](../prime-pairs/short-slopes.md#1-frequent-factors) with components $`x,d`$, left labels $`y`$ and right labels $`z`$. There are $`N^{2+o(1)}`$ or fewer vertices on either side by $`d\mid x`$. The degree and divisor selection in §1 there uses only this bound, simple edges within each component and polynomial magnitudes. Here the labels in a component are larger than its modulus. We give the resulting walk estimate explicitly.

After restriction and making subpower copies, the selected absolute coefficient factorizations are

```math
|b|=F_l F_r b',\qquad |c|=E_l E_r c',
  \qquad f_i=[F_i E_i],\qquad f=(f_l+f_r)/2\le h.
```

The factors with subscript $`l`$ are determined by the left copy, and likewise for $`r`$. The remaining graph has $`N^{2+a+o(1)}`$ edges. Each edge is kept on only one pair of copies. From every surviving copy there are at least $`N^{ka-o(1)}`$ walks of any fixed length $`k`$ with residuals $`b',c'`$ on different steps having subpower gcds. The minimum degrees are at least $`N^{a-o(1)}`$. These statements are the outputs of the cited selection, allowing unequal original degree scales.

Use the coordinates $`(F_l/E_l)y`$ and $`(E_r/F_r)z`$ in the congruence. Along a walk the interior coordinates cancel after multiplying, with subpower loss in the modulus, since all numerator and denominator factors have subpower gcd with $`Q`$. At fixed endpoint copies we obtain a congruence of their coordinates scaled by the two signed products of residuals, with cross determinants divisible by $`Q`$ up to subpowers. The products have subpower gcd by the walk restrictions and (2). Their absolute sizes have fixed exponents summing to $`2k(h-f)`$. As in [the slope spacing estimate](../prime-pairs/short-slopes.md#2-slopes-and-walks), there are at most

```math
N^{(2k(h-f)-\mu+D)_++o(1)}
```

possible residual lists. In detail if $`P_*,Q_*`$ bound the product sizes in dyadic ranges, ratios have range $`O(P_*/Q_*)`$ and separation at least $`Q N^{-o(1)}/O(Q_*^2)`$. Each ratio gives subpower choices of the products and then of their ordered factors.

To recover an interior label on side $`i`$ guess its two factors in $`N^{f_i+o(1)}`$ ways. The edge congruence specifies the label modulo $`Q`$ up to subpower choices. At most $`N^{D+o(1)}`$ lifts are possible in the range of $`V_1`$, because $`[Q]=\mu-D`$. Thus the cost of an interior vertex is $`N^{f_i+D+o(1)}`$. For even $`k`$ start on the side with larger $`f_i`$, so the sum of the interior $`f_i`$ is at most $`(k-1)f`$, as also holds for odd lengths. The terminal copy costs at most $`N^{1+o(1)}`$ choices. Counting walks gives

```math
k(a-f-D)+f+D\le1+\big(2k(h-f)-\mu+D\big)_+. \tag{5}
```

## 3. Excluding both alternatives

Suppose $`f<h`$ and take the first $`k`$ with $`k(h-f)+f+D>1`$. We have $`k\ge2`$ by $`h+D\le1`$. Then (5) implies

```math
\mu\le 1-f+k(h-f).
```

For $`k=2`$ this contradicts $`h<A`$. For $`k\ge3`$ use $`(k-1)(h-f)\le1-f-D`$ to get

```math
\mu\le2-2f-D+(1-f-D)/(k-1)\le5/2,
```

also impossible.

Thus $`f=h`$ and both residuals have exponent zero. At a left vertex, guessing the two factors at the right endpoint gives at most $`N^{f_r+D+o(1)}`$ neighbors by the single-step recovery. Likewise the degree at a right vertex is at most $`N^{f_l+D+o(1)}`$. The minimum degree implies $`f_l=f_r=h`$ and $`a=h+D`$.

In particular each vertex now has degree at most $`N^{h+D+o(1)}`$. By (4) the number of right vertices, including copies, with $`m(x,d,z\bmod Q)\ge N^{D-\epsilon_0/2}`$ is at most $`N^{2-\epsilon_0/2+o(1)}`$. All edges at these vertices are negligible. For the rest, count from the left. Each left vertex has at most $`N^{h+o(1)}`$ possible neighboring residues since the right factors and residuals recover the residue up to subpower choices. Each such residue permits fewer than $`N^{D-\epsilon_0/2}`$ right labels and these have subpower many copies. This leaves at most $`N^{2+h+D-\epsilon_0/2+o(1)}`$ edges, a contradiction. This proves the short-product estimate.
