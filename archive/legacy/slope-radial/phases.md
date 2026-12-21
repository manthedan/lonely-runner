# Character expansion with both winning masks

[Main results and proof index](README.md)

Here $`\beta<L^\tau`$ in the [local notation](local.md#3-pairs). Write $`i=mW-nA\ne0`$, so $`m w-v n=G i`$, and

```math
1\le |i|\le C_1 R_0/(qG)\asymp U\delta/(q\beta).
```

For fixed $`i`$ there are exactly $`G`$ pairs of numerators modulo their periods, given by

```math
m=m_0+A j,\qquad n=n_0+W j,\qquad j\bmod G.
```

Use the signed count $`S(m)`$ of [the lift estimate](lifts.md#1-the-signed-count). Write $`D=(m,C)`$, $`R=C/D`$, and keep $`D\le L^{o(1)}`$ by (5) of the local estimates. The terms of (2) there have $`u\ne0`$ with $`|u|\ll U/(Dq)`$. We use the reduced ratios

```math
\frac{u}{s}=\frac{a_1}{c},\qquad
s=\frac{\beta i}D,\quad c>0,\qquad
H\le\max(|a_1|,c/\delta)<2H. \tag{1}
```

Here $`D\mid\beta i`$ by $`\beta A=C\delta`$, and $`H`$ ranges over dyadic integers with $`H\ll U/(Dq)`$.

## 1. Auxiliary mask

Discard numerator pairs failing a prescribed $`L^{o(1)}`$ bound for the product of the parts of $`(m,v),(n,w)`$ supported on $`\beta`$, at vanishing cost by (5) of the local estimates at both labels. Fix a large prime cutoff $`P`$. For the finitely many primes $`p\le P`$, cap each such numerator gcd valuation at a fixed large $`K`$ by omitting cases above it, with arbitrarily small cost at fixed $`P`$ by the same marked pair estimate. Write $`\mathcal P=\{p:p\le P\text{ or }p\mid\beta\}`$.

Average over $`j`$ by independent prime powers. At $`p\notin\mathcal P`$ the character in the structural sum is independent of this local choice, since the $`p`$-part of $`C`$ divides $`A`$, so $`m\bmod C`$ at this prime is fixed. We may thus work with the probabilities of the gcd masks there. We replace their joint local law by the product of their two marginal local laws. At these primes one marginal depends on $`(i,A)`$, the other on $`(i,W)`$, with the following precise rule.

If $`p\mid A`$, then $`W`$ is a unit there. The numerator $`m`$ has the valuations of $`i`$ through depth $`\nu_p(A)`$, and when that depth is reached, higher digits are independently uniform through depth $`\nu_p(v)`$. The other numerator $`n`$ is uniform modulo the $`p`$-part of $`w`$. Exchange the roles when $`p\mid W`$, and when $`p\nmid AW`$ both are uniform. All this follows from the displayed parametrization.

The total variation error for the local pair of gcd valuations is $`O(1/p)`$ when $`p\mid i`$. Indeed each random valuation is at its minimum except with probability at most $`1/p`$. When $`p\nmid i`$ and $`p\mid AW`$ one is deterministic. When $`p\nmid i A W`$ the two positive valuation events are disjoint, so the joint law differs from the independent one by $`O(1/p^2)`$, including all higher levels. Thus there is a bound

```math
e(i)=\min\left(1,C_2/P+C_2\sum_{p>P,\ p\mid i}1/p\right)
```

for the variation over all these primes. For any $`D_0>0`$ one has $`\sum_{1\le|i|\le D_0} e(i)\ll D_0/P`$ by counting multiples.

Fix the valuations at $`\mathcal P`$. We may replace the joint probability of winning at the two labels, over all the other digits, by a dominating weight

```math
f((i,A))\, f_w((i,W)) + e(i) \tag{2}
```

with $`0\le f,f_w\le1`$. The functions ignore $`\mathcal P`$. The first depends on $`v,G`$ and the prescribed valuations, independently of $`w`$ at fixed $`G`$. The weight and its excess are at most $`2`$ and $`2 e(i)`$ respectively. Indeed use the independent marginal probabilities for the two functions. All other restrictions at these primes, including $`D`$, are deterministic. This is domination after averaging over digits which do not affect the structural count.

This comparison is made on the full signed sum before splitting into ratio ranges. The contribution of the original weight is at most that of the dominating weight plus $`O(1/P)`$ in the total $`q^2`$ normalization, because $`S(m)\ge-\phi(0)\psi(0)`$ and we have the sum bound on $`e(i)`$. Explicitly, multiply the average over $`j`$ at fixed $`i`$ by $`2qG/(Nv)`$, then sum over $`i`$ and the label pairs.

## 2. Character dependence on $`W`$

Fix $`v,G,D`$ and the prescribed gcd valuations at $`\mathcal P`$. Set

```math
\alpha=(D,A),\quad a_* = D/\alpha,\quad \beta_*=\beta/a_*,
  \quad A_*=A/\alpha=R\delta/\beta_*,\qquad i=\alpha j'.
```

We have $`a_*\mid\beta`$ and $`\beta_*\mid R`$, since $`C=\beta(C/\beta)`$ and $`A=\delta(C/\beta)`$ with $`(\beta,\delta)=1`$. Put $`x=m/D`$. Then

```math
a_* x W - A_* n = j',\qquad (x,R)=1,\qquad
s=\beta_* j'.
```

In particular $`j'`$ is a unit modulo $`R/\beta_*`$, and $`r=x^{-1}\bmod R`$ in the character formula.

The following description allows arbitrary dependence of coefficients on $`v,G,D,i,u,\xi`$, but separates $`W`$. Over at most $`\beta^{20} L^{o(1)}`$ pieces, the character factor from (2) of [the lift estimate](lifts.md#1-the-signed-count), averaged over the lifts $`j`$ with the prescribed restrictions, can be written on classes of $`W`$ as

```math
c(i,u,\xi)\,\exp(2\pi i\lambda W/R),\qquad
|c(i,u,\xi)|\le1,\qquad
j'\lambda\equiv a_* u (\eta_\xi/D)\pmod{R/\beta_*}. \tag{3}
```

Here neither $`\lambda`$ nor the coefficient varies with $`W`$ on a class. The class partitions can be chosen independently of $`i,u,\xi`$ for fixed prescribed valuations. We allow an indicator of any such class at the second label. The bound on pieces includes all prescribed valuations.

To verify (3), at primes $`p\mid A`$ parametrize the lifts by uniform $`n`$ modulo the $`p`$-part of $`G`$, which is the whole $`p`$-part of $`w`$. Then $`m=(i+A n)/W`$ locally. The prescribed valuations are independent of the unit $`W`$. In computing $`r`$, use

```math
r=W\big((i+A n)/D\big)^{-1}
```

on the $`p`$-part of $`R`$. The factor after $`W`$ depends on $`n`$ only through $`\nu_p(\beta)`$ digits since $`D R=C`$ and $`C\mid A\beta`$. These digits are available as $`\beta\mid G`$. It is enough to split according to them and average the remaining tests. The congruence for $`j'\lambda`$ follows from $`j' r\equiv a_* W\bmod R/\beta_*`$, since $`R/\beta_*\mid A`$.

At $`p\nmid A`$ parametrize by $`m`$ modulo the $`p`$-part of $`v`$, equal to that of $`G`$, with $`n=(W m-i)/A`$. The $`p`$-part of $`C`$ divides $`\beta`$, so the character phase at this prime needs only $`\nu_p(\beta)`$ digits of $`m`$ and is a scalar at each such choice. When $`p\in\mathcal P`$ and the prescribed valuation at the second label is $`r_p`$, testing it needs at most $`r_p+1`$ digits of $`W`$, which also determine whether the $`p`$-part of $`w=G W`$ ends at this level. Hence use residue classes of $`W`$ to those depths. Outside $`\mathcal P`$ the probabilities were already put in (2).

The digit choices together cost at most $`\beta`$. The residue classes together cost at most $`\beta L^{o(1)}`$ by the product restriction and fixed cutoffs. The prescribed valuations have $`L^{o(1)}`$ choices as their prime powers multiply to $`L^{o(1)}`$. Combining by the Chinese remainder theorem gives (3) with room to spare.

## 3. A divisor of the second label

On using the term $`f_w`$ of (2), expand

```math
f_w((i,W))=\sum_{l\mid(i,W)} b_l(w),\qquad |b_l(w)|\le\tau(l)
```

by divisor inversion. All $`l`$ are taken prime to $`\beta`$ since the local function ignores its primes. The extra error term in (2) requires only $`l=1`$. Each summand at $`l`$ has $`l\mid s`$ since $`l\mid W`$ is prime to both $`A`$ and $`\beta`$, hence to $`D`$. Set

```math
k=(l,c),\qquad t=l/k.
```

Writing $`s=c n_1`$ and $`u=a_1 n_1`$ we require $`t\mid n_1`$. In a range (1) the number of repetitions of a given fraction is therefore

```math
O(U/(D q H t)). \tag{4}
```

From now on the same letter $`t`$ is used only for this divisor.

For precision normalize a fixed anchor contribution per partner by $`qG/v`$ times $`N`$, so after averaging $`j`$ and summing $`i`$ the weights on (2) of the lift estimate are multiplied by $`q\beta/(U\delta)`$. Summing the resulting numbers over $`w`$ and $`v`$ and multiplying by $`2/N^2`$ gives the weighted signed contribution in (7) of the local estimates. Formula (4) and the factor $`D/U`$ in the character expansion show that at each fixed ratio and dual vector the total absolute coefficient apart from $`b_l(w)`$ on a piece of (3) is

```math
\ll_J \frac{\beta Z^{-J}}{U\delta H t} \tag{5}
```

for any fixed $`J`$, on a dyadic dual frequency range $`Z\ge1`$ starting with the unit ball. Different repetitions may give different characters in (3). The estimate includes them all.
