# Taking the branches together

[Statement](README.md#1-statement) · [Notation for valuations](levels.md)

Use the reference rectangle. Remove from $`v_0`$ the prime powers on $`\mathcal F`$, calling the resulting integer $`D`$. Write $`v/D=a_v/b_v`$ in lowest terms. Then $`b_v`$ is the part of $`B_v`$ off $`\mathcal F`$, and $`a_v\mid v`$ has $`O_C(L^4)`$ distinct prime factors by (5) and $`a_v\mid A_v(v_0/D)`$.

**Lemma.** Use the first position $`x`$ for the test

```math
b_x>\exp((\log L)^2). \tag{9}
```

The rectangle given by (9), with the two other positions unrestricted, satisfies [comparison (4)](reference.md#3-two-comparisons). The same is true with positions permuted.

## 1. Eligible centers

Fix any subrectangle $`X\times Y\times Z`$ as in the lemma. We may drop all triples on which two labels differ from the reference in valuation at the same prime outside $`\mathcal F`$. Their total score costs

```math
O_{K,R}\left(\sum_{p\notin\mathcal F}\eta_p^2\right)=o(1)
```

by the pair bound and (5). Thus we may require $`(b_x,b_y b_z)=1`$.

For the outside position use only eligible hits, meaning

```math
(n,a_x)\le W=\exp((\log L)^{3/2}).
```

For each label conditional on a positive-length hit, its numerator modulo that label is uniform. The mean log gcd is at most $`\sum_{p\mid a_x}\log p/(p-1)=O_C(\log L)`$, using the elementary prime sum up to $`L^6`$ and the bound on the number of factors above. Markov and the raw first moment show that any ineligible hit occurs with probability $`o(1)`$. By uniform integrability we lose $`o(1)`$ score.

Form $`T_X`$ as in [the truncation at centers](reference.md#3-two-comparisons) using eligible incidences only. At an original center in lowest terms of denominator $`d`$, a label $`x`$ is incident exactly when $`d\mid x`$, and its numerator has gcd $`x/d`$ with $`x`$. Hence eligibility is determined by $`x,d`$, since $`a_x\mid x`$. Thus the truncation, including comparison among different labels, still gives weights depending only on the numerator gcd at each label.

## 2. Concentration

Write $`t=(\theta+k)/D`$ with independent $`\theta`$ uniform in $`[0,1)`$ and $`k`$ uniform modulo $`D`$ using representatives $`0,\ldots,D-1`$. At an original center $`n/v`$ write $`m=b_v n-a_v k`$. The tests at this projected numerator are exactly

```math
|a_v\theta-m|\le r_v b_v/N,\qquad b_v\mid m+a_v k. \tag{10}
```

The projected center $`m/a_v=l/q`$ is taken in lowest terms with $`q>0`$. The original center is $`(l/q+k)/D`$. The congruence in (10) becomes $`b_v\mid q k+l`$, and $`(a_v,m)=(a_v,n)`$.

We claim that $`Z_X(\theta)=\mathbb E[T_X\mid\theta]`$ satisfies

```math
\|Z_X-\mathbb E T_X\|_2=o(1). \tag{11}
```

Use [Projection Cuts, Theorem 1](../projection-cuts/README.md#1-the-projection-theorem) with modulus $`D`$, dividing the weights by $`K`$. At a fixed projected center $`l/q`$ and among speeds $`S<x\le2S`$, any eligible incidence satisfies

```math
q\mid a_x,\quad a_x/q\le W,\qquad
Dq/(2S)\le b_x\le D q W/S.
```

All such $`b_x`$ divide $`D`$ and are coprime to $`q`$. The projected weight used in that theorem is bounded by the probability that at least one of these $`b_x`$ divides $`q k+l`$. This follows from the cap at each original center, which is common to all activating labels for fixed $`k`$. By coprimality this is the same probability as for $`b_x\mid k`$.

For a nonempty set of these denominators let $`M`$ be their minimum. Their logarithms to base $`M`$ lie in $`[1,1+\log(2W)/\log M]`$, of length $`o(1)`$ by (9). Apply [the divisor estimate (9) of Relative Primes](../relative-primes/rare.md#1-a-divisor-bound-in-an-arbitrary-residue-system) with parameter $`M`$, for instance with exponent bounds $`1/2,2`$. This gives $`o(1)`$ uniformly, proving (11).

## 3. Conditioning on a pair

For fixed $`\theta`$, sum over proposed inside hits $`y,z,m_y,m_z`$ satisfying the two inequalities of type (10) and having different projected centers. If both activate, their two congruences determine a single class of $`k`$ modulo $`\operatorname{lcm}(b_y,b_z)`$. Restrict the outside list to

```math
X'=\{x\in X:(b_x,b_y b_z)=1\}.
```

For fixed $`\theta`$, the truncated count $`T_{X'}`$ constructed **within this sublist** depends only on $`k`$ modulo $`\operatorname{lcm}_{x\in X'} b_x`$. Indeed (10) decides the active incidences, eligibility is given by $`(m,a_x)`$, and equality of actual centers for these incidences is just equality of their projected centers. One can therefore count the eligible hits at each projected center up to $`K`$, including all possible real lifts.

The two moduli are coprime divisors of $`D`$. Thus $`T_{X'}`$ is conditionally independent of the activation of the pair, given $`\theta`$. It bounds the allowed score through the pair by the cap, and $`T_{X'}\le T_X`$ pointwise by the truncated-count interpretation. In particular the upper bound on the conditional mean after activation is $`Z_X(\theta)`$. Using a sum of individual probabilities in place of the truncated count here would lose the projected weight bound.

By (11) omit $`\theta`$ with $`Z_X(\theta)>\mathbb E T_X+o(1)`$ at a sufficiently slowly vanishing tolerance, losing $`o(1)`$ score by uniform integrability. Multiply the remaining upper bound by each pair activation probability and integrate. The sum of these integrated probabilities is at most the product of the inside single masses by [the pair bound](reference.md#1-distant-triples). Since $`\mathbb E T_X`$ is at most the raw outside mass, this proves (4).
