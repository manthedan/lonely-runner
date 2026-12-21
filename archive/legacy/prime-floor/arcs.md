# A common time for three labels

[Main results and proof index](README.md)

Use the polynomial speed setting in [the statement](README.md#1-statements) and (4). We may take subsequences and further large restrictions throughout. An exception at any fixed exponent cutoff which cannot be large, even on a subsequence, has a power saving. Thus we may send a cutoff to zero sufficiently slowly. We use the standard subpower bound on the number of divisors of every nonzero integer of polynomial size.

## 1. Preparing the labels

On a large family we may fix a common $`G`$. Indeed if $`W_G`$ is the total weight for an individual value and $`n_G`$ counts labels in the union divisible by $`G`$, then

```math
W_G\le N^{o(1)}n_G^2,\qquad \sum_G n_G\le N^{1+o(1)}.
```

Bound $`\sum_G W_G`$ by $`\max_G\sqrt{W_G}\sum_G\sqrt{W_G}`$. Divide all the speeds by this fixed $`G`$ and keep the notation $`x,y,z`$ for the divided labels. Take common dyadic ranges per role. Write $`J=(x,y)`$ with parentheses denoting gcd, so $`J`$ is subpower. For

```math
M=\max(x,y)
```

we have $`[M]=\mu`$, since $`|c|z\le2h M`$.

Take any fixed $`0\le\eta\le(\mu-1-\alpha)/2`$, with

```math
\rho=N^{-\eta},\qquad R=\rho/N.
```

At a time $`t\bmod 1`$, use a real lift. A hit at speed $`v`$ means an integer $`m_v`$ with $`|v t-m_v|\le R`$. It is unique if present. Its center is $`m_v/v`$. Use the integer displacements

```math
d_{ij}=i m_j-j m_i
```

for any two speeds $`i,j`$. The conditions below are unchanged by a common integral translation of the time and centers.

## 2. Lifting the first pair

For each triple take all times with three hits at distinct centers and

```math
a m_x+b m_y+c m_z=0. \tag{6}
```

Their measure is between $`R^2 N^{-o(1)}/|c|`$ and $`R^2 N^{o(1)}/|c|`$.

For the lower bound put $`T=10+10(|a|+|b|)/|c|`$. For every positive multiple $`e`$ of $`J|c|`$ with $`e\le M R/(J T)`$, solve $`x n_y-y n_x=e`$ in integers. Then

```math
x(a n_x+b n_y)=-c z n_x+b e
```

is divisible by $`c`$, and likewise after multiplication by $`y`$ in place of $`x`$. Thus $`c\mid J(a n_x+b n_y)`$. Use $`m_x=J n_x,\ m_y=J n_y`$ and define $`m_z`$ by (6). At the center of the faster of $`x,y`$ the other phase error has magnitude $`J e/M\le R/T`$. At distance at most $`R/(M T)`$ both errors have magnitude at most $`2R/T`$, hence the third is at most $`R`$ by (6). We have $`d_{xy}=J e\ne0`$, and all centers are distinct by the two equations with nonzero coefficients.

The intervals for different $`e`$ are disjoint modulo one by uniqueness of the hits and the value of $`d_{xy}`$. Since $`[M R]=\mu-1-\eta>\alpha`$ and $`J,T`$ are subpower, counting the multiples gives the lower bound.

For the upper bound, at all times under consideration the cross product satisfies

```math
(x,y,z)\times(m_x,m_y,m_z)
  =(d_{yz},-d_{xz},d_{xy})\in(\mathbb Z\setminus\{0\})(a,b,c)
\tag{7}
```

by primitivity.

In particular $`c\mid d_{xy}`$ and $`0<|d_{xy}|\le 2 M R`$. Each such value costs measure at most $`2 R J/M`$, since the possible numerator pairs have centers spaced by a time step $`1/J`$. This gives the upper bound.

## 3. Pointwise control after truncation

Give the occurrences in §2 density $`|c|w`$ over time. The resulting measure on triples and time has total mass at least

```math
\rho^2 N^{-o(1)}. \tag{8}
```

Its density summed over completions at each fixed $`x,y`$ at a given time is subpower. Indeed there are only subpower many possible $`|c|`$ by (7) and the divisor bound on $`d_{xy}`$, and at any such value use (4).

At any two speeds with phase radii $`R_1,R_2`$, the measure of simultaneous hits at distinct centers is at most $`4R_1R_2`$ by the [pair bound](../ratio-root/unequal.md#2-pair-and-variance-bounds). If $`l\mid x`$ and $`l\mid m_x`$, replace that hit by one at speed $`x/l`$ and radius $`R/l`$ to gain a factor $`1/l`$ in this bound. Hence discarding individual occurrences with $`(x,m_x)`$ or $`(y,m_y)`$ above $`K_0`$ costs at most

```math
\rho^2 N^{o(1)}/K_0,
```

by the fixed-pair density estimate and the divisor bound. Choose $`K_0=N^{o(1)}`$ sufficiently large to keep (8). Each center now allows at most $`K_0`$ labels in either of these two roles, since they must be the reduced denominator times an integer at most $`K_0`$.

Let $`X(t)`$ count all distinct centers at radius $`R`$ on the union of the lists. The [finite tail bound, Theorem 4](../ratio-root/unequal.md#1-statement) gives

```math
\int X^2\mathbf1_{\{X>K\}}\ll \rho^2 N^{o(1)} K^{-1/2}
```

for large $`K`$, since the total raw mean is at most $`6\rho`$ and the logarithmic factor costs $`O(1+\log N)`$ for nonempty lists. The pointwise density after summing over all triples is at most $`N^{o(1)} K_0^2 X^2`$ by the fixed-pair estimate. Discard all times when $`X>K`$, with $`K=N^{o(1)}`$ sufficiently large after $`K_0`$. Then (8) still holds, and **the total density over all triples is subpower at every time**.

In particular by the pair bound the retained measure has mass at most $`R^2 N^{o(1)}`$ at any fixed pair of labels in any two roles. No bound at a pair involving $`z`$ was needed to obtain this. The construction applies anew on every further large family.
