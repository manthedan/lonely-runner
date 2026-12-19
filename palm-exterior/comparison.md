# The prime comparison

[Theorems](README.md) · [Cuts](cuts.md) · [Batches](batches.md)

## 1. Inserting primes at two hits

Use the surviving rows of [Cuts §4](cuts.md#4-the-remaining-rows). Write $`X_i,Y_i`$ for the two counts on a row. We wish to bound

```math
\sum_i\mathbb E[X_i T_L\min(Y_i,K)].
```

Take a fixed finite block of the permitted primes and put $`H=\sum_p 1/p`$. As always, take $`N\to\infty`$ first. Later the minimum prime and $`H`$ tend to infinity. One can exclude a set of primes of finite reciprocal sum by the prime reciprocal theorem in arithmetic progressions.

For two hits $`(x,n)`$ in $`X_i`$ and $`(w,l)`$ in $`T_L`$ at different centers put

```math
g=\gcd(x,|w|),\qquad D=(xl-wn)/g,\qquad R=\max(x,|w|)/(gN).
```

We may insert

```math
\frac1H\sum_p1_{\{p\mid D\}}
\tag{1}
```

in the displayed sum at an upper limiting cost $`O_K(H^{-1/2})`$. Indeed the [pair mesh calculation](../relative-affine/lift.md#1-common-divisibility) gives $`0<|D|\le 2AR`$, with measure at most $`2A/(N^2 R)`$ per integer by the $`g`$ lifts. Thus even at bounded $`R`$ the distinct-center pair costs $`O(N^{-2})`$, and at $`p\mid D`$ only $`O(1/(pN^2))`$. In upper limits one may take $`R`$ arbitrarily large by [Cuts (2)](cuts.md#2-a-bounded-comparison).
At fixed block the integer mean square of $`\sum_p(1_{\{p\mid D\}}-1/p)`$ on this range is at most $`H+o_{R\to\infty}(1)`$ by the Chinese remainder theorem. Apply Cauchy–Schwarz and the measure bound, retaining only the bound $`K`$ on the interior factor.

Fix $`p`$ in (1), suppressing $`1/H`$ until the end. Require

```math
\nu_p(w)=e_p,\qquad b=b_p(x)\le h_i.
\tag{2}
```

The omitted contribution in upper limit is $`O_K((\sqrt\delta+1/p)/p)`$. Indeed the first requirement omits at most $`O(N/p)+o_p(N)`$ columns. After division by $`p^{e_p}`$ either the offset alone is a unit modulo $`p`$, or one horizontal coefficient is a unit. In the latter case a single index residue in that direction is excluded, giving the bound in the enclosing index box with all side lengths tending to infinity. For the second requirement use the quantile in each row and the $`p\mid D`$ estimate above. On (2) we have $`b=\nu_p(g)`$.

## 2. Interior labels below the exterior level

By subadditivity treat separately the interior hits with $`c=\nu_p(y)<b`$ and those with $`c\ge b`$, with bound $`K`$ still available on each count. The former can occur only among low labels of the row. At a triple of hits shift the time by

```math
t'=t+\frac{sm}{p^{c+1}},\qquad 1\le s\le p-1.
```

All the structural numerators shift by integer multiples of $`m`$, so the structural selection and the cutoff on the full layer are unchanged. The exterior numerator changes to $`n+smx/p^{c+1}`$, and $`D`$ is unchanged.
All prime parts of the exterior numerator gcd other than the $`p`$ part are unchanged. Its valuation at $`p`$ can increase for at most one digit, by dividing out the common power of $`p`$. Thus the exterior winner is still retained for at least $`p-2`$ digits. At time $`pt'`$ the interior hit has numerator

```math
p n_y+s m y/p^c,
```

a unit modulo $`p`$ and congruent to $`p n_y`$ modulo the prime-to-$`p`$ part of $`y`$. Hence this hit still wins by divisibility monotonicity, with its interval multiplied by $`p`$. The new numerator and $`y`$ determine the digit uniquely. The change of variables has no further multiplicity when summed over $`c`$ and the digits.

Write $`P_i`$ for the count on exterior and selected structural pairs at different centers with $`p\mid D`$, retaining the structural cutoff. Write $`Y_i'`$ for the interior count at $`pt`$ on **all** low labels with the enlarged intervals. The contribution just considered is bounded above by

```math
\frac1{p-2}\sum_i\mathbb E[P_iY_i'].
\tag{3}
```

In a limiting law $`\mathbb E P_i\ll r_i/p`$ by §1, and $`a_i=\mathbb E Y_i'\ll p l_i`$, with the fractions now denoting their limits. The products in (3) pass to this law by $`P_i\le L X_i`$ and uniform integrability of the sparse squares at fixed $`p`$, taking a joint limit also of the integer counts $`P_i`$. In the limit $`P_i\le X_i\min(F,L)`$. By [conditioning under the exterior count](cuts.md#1-conditioning-by-one-sparse-count),

```math
\mathbb E[P_i(Y_i'-a_i)^2]\le
  \mu_{X_i}\mathbb E[\min(F,L)]\,a_i\ll r_i p l_i.
```

Thus $`\mathbb E[P_iY_i']\ll r_i(l_i+\sqrt{l_i})`$ by Cauchy–Schwarz in the law weighted by $`P_i`$. The total cost in (3) is $`O(\delta^{1/4}/p)`$ by [Cuts (4)](cuts.md#4-the-remaining-rows).

## 3. Lifting the remaining hits

For $`c\ge b`$ we use the following change of variables, now writing $`t'`$ for the original target time and $`t`$ for the source. Work modulo $`m`$. Average over $`u`$ and sum over $`j`$ in

```math
t=\frac{t'+m u/p^b+m j}{p},\qquad
0\le u<p^b,\quad 0\le j<p.
```

For the exterior and structural hits require both numerators, after adding the corresponding speed times $`m(u/p^b+j)`$, to be divisible by $`p`$. This has multiplicity exactly $`1_{\{p\mid D\}}`$ with the indicated averaging. For $`b=0`$ the two conditions specify a common $`j`$ precisely under that compatibility condition, since at least one coefficient is a unit. For $`b>0`$ they specify $`u\bmod p`$ under the same condition, allowing all $`j`$. The errors in the source are divided by $`p`$. The structural numerator test is unchanged since $`p\nmid m`$, and the horizontal index is unchanged. The entire cutoff at the target equals $`1_{\{F(pt)\le L\}}`$ since every structural speed has order at least $`b`$.

For fixed exterior and structural labels and fixed $`u`$, integration in $`t'`$ and summation in $`j`$ give $`p`$ times the integral in $`t`$ by the interval partition in [the two-hit lift](../relative-affine/lift.md#2-the-lift). We use upper bounds independent of the shift $`u`$ in this integral.

* A change losing the exterior winner is impossible at $`b=0`$ by monotonicity. At $`b>0`$ it requires a source numerator divisible by $`p`$, since all other gcd parts are preserved. Divide the exterior speed and numerator by $`p`$ in this error. The raw source pair then uses scaled radii $`A/p^2,A/p`$. Its centers are still distinct. The [pair mesh estimate](../relative-affine/lift.md#1-common-divisibility) and (2) of Cuts give total upper limiting cost $`O(K/p^2)`$ **after** the factor $`p`$, since division lowers the reduced height by at most $`p`$.
* Each interior hit with $`c\ge b`$ is transported with the original error interval to time $`pt`$. Its shifted numerator changes only in the $`p`$ part of its gcd with the label. If it loses the election there, that numerator must be divisible by $`p`$. It gives a raw interior hit at $`t`$ in the enclosing interval of radius $`A/p`$. The least interior speed at that center hits this same interval. Hence the truncated interior count at the target is bounded above by the transported winning count plus $`K`$ times the **full** interior winning count $`Y_{\mathrm{nar}}`$ at $`t`$ with that enclosing radius.

Write $`X_{i,p}`$ for $`X_i`$ with intervals divided by $`p`$ and restricted by $`b_p(x)\le h_i`$. Similarly $`T_p,F_p`$ denote the two structural counts at $`J/p`$ with no label restriction added. Put

```math
M_p=1_{\{F(pt)\le L\}}.
```

We have $`F_p M_p\le L`$ since each narrow hit also gives one at $`pt`$. The latter interior error costs at most

```math
Kp\sum_i\mathbb E[X_{i,p} F_p M_p Y_{\mathrm{nar}}].
```

The products pass to the limit by this cutoff and the sparse square bounds. There drop $`M_p`$ and use [Cuts §1](cuts.md#1-conditioning-by-one-sparse-count) with the ordinary $`F_p`$. The three means are $`O(r_i/p),O(1/p),O(1/p)`$, giving $`O(K/p^2)`$ in total.

For the transported winning count relax $`c\ge b`$ and use all labels of $`V_i`$. For its low part again bound $`T_p`$ by $`F_p`$ and retain the cutoff for passage to the limit. Its mean at $`pt`$ is $`O(l_i)`$, so the upper limiting cost after the factor $`p`$ is $`O(\sqrt\delta/p)`$ by [Cuts (4)](cuts.md#4-the-remaining-rows).

Denote by $`Y_{i,p}`$ the high interior count at $`pt`$, with unchanged intervals. The only remaining terms, before division by $`H`$, are bounded above by the sum over primes of

```math
p\sum_i\mathbb E[X_{i,p} T_p M_p Y_{i,p}].
\tag{4}
```

We can omit all further restrictions on the pairs for this upper bound. In particular every $`T_p`$ uses exactly the **same horizontal selection**. The next step is to [combine the primes](batches.md) before bounding that selection by one.
