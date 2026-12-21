# Exact divisibility in almost covers at large additive orders

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose a prime above $`N^{2.714}`$ divides at least $`.44N`$ speeds of an almost cover, with no large concentration in a single nonzero residue class. If no short progression of multiples contains a positive fraction of the speeds, the multiples of that prime alone still almost cover. In particular they number at least $`(3/4-o(1))N`$. We prove this simultaneously for a family of divisors, including composite divisors.

## 1. The result

For $`N\to\infty`$ take sets $`V=V_N`$ of at most $`N`$ distinct positive integers. There is no size bound on the speeds. Assume for uniform time on the circle

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0
```

and, for every fixed $`B>0`$,

```math
\sup_{q\ge1}\#\{v\in V:v=qj,\quad 1\le j\le BN,\quad j\in\mathbb Z\}=o_B(N).
```

The latter hypothesis holds if the additive energy of $`V`$ is $`o(N^3)`$ by Cauchy on sums in a progression.

For a positive integer $`g`$ write $`W_g=V\setminus g\mathbb Z`$ and, for each $`v\in W_g`$, put

```math
d_v=g/\gcd(g,v),\qquad
r_v=\#\{w\in W_g:w\equiv v\pmod g\}.
```

These are the additive order and the number of labels at its residue. Set $`\beta=2.7139795787\ldots`$ as in the [modular lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy).

**Theorem.** Fix $`\epsilon,\xi>0`$. There exists a constant $`A_\xi>0`$ with the following property. Let $`\mathcal G`$ be any family of positive integers $`g`$ satisfying

```math
|W_g|\le(55/98-\epsilon)N.
```

For every $`g\in\mathcal G`$ require that every $`v\in W_g`$ satisfy

```math
r_v\le N\exp\left(-A_\xi\frac{\log N}{\log\log N}\right),\qquad
d_v>N^\xi\max\{N^2,(N/r_v)^\beta\} .\tag{1}
```

A common set of $`o(N)`$ labels may be exempted from (1). Then for $`Q=\operatorname{lcm}(\mathcal G)`$,

```math
\boxed{p_N(V\cap Q\mathbb Z)\longrightarrow0.}
```

The [retained mass bound](../scale-mass/README.md) therefore gives $`|V\cap Q\mathbb Z|\ge(3/4-o(1))N`$.

For example the multiplicity test allows $`r_v\le N^{1-\eta}`$ for any fixed $`\eta>0`$. For primes $`g>N^{2.714}`$ the order test holds with $`\xi=.00001`$, since $`d_v=g`$ for every outside label. When $`|V|=N`$ the required fraction of multiples is $`43/98+\epsilon`$, with $`43/98=0.4387755\ldots`$. The theorem uses the exact least common multiple and permits a different residue multiplicity at every label.

The [general divisor result](../near-half/README.md) has no condition (1), uses at most $`.50023N`$ outside labels and allows a slowly growing loss in the divisor. Its [separate criterion](../near-half/modular.md) at $`55/98`$ applies when there are few short congruences. Our proof allows short congruences at a positive proportion of pairs. The theorem does not settle the Lonely Runner conjecture.

## 2. Proof map

* [Harmonic cancellation](harmonics.md). After polynomial normalization consider $`av-bw=kg`$ with $`|a|,|b|\le KN`$ and $`k\ne0`$. Apart from a negligible set of pairs, the squared counts summed over $`k`$ are $`o(N^4)`$. A large count would force many exact rational ratios by [modular lifting](../modular-lifts/README.md). At a fixed nonzero $`k`$ these become equal nonzero determinants of pairs of planar points. When residue classes are larger we instead use divisibility of differences within those classes.
* [Transfer](high-transfer.md). The harmonic estimate and Parseval control the average of departure and arrival tests over the times missed by the multiples. The comparison at eleven, eight and seven times then gives the stated fraction. Each further effective divisibility restriction increases the normalized common divisor by more than $`N^2`$, so only a bounded number of steps is needed.

## 3. Exact finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_harmonics.py
```

[The checks](check_harmonics.py) count 121,996 solutions with nonzero harmonics at three composite moduli, compare two computations of the conditional product spectrum, test the determinant and difference arguments, and check 280,917 cases of normalization and the fraction $`55/98`$. The limiting estimates are proved separately.
