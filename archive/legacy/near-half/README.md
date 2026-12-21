# A common-divisor reduction below half for Lonely Runner almost covers

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds, with no upper bound on their sizes. For uniform time on the unit circle set

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V).
```

Suppose $`p_N(V)\to0`$ as $`N\to\infty`$ and for every fixed $`A>0`$,

```math
\sup_{g\ge1}|V\cap g[AN]|=o_A(N),\qquad
g[AN]=\{gj:1\le j\le AN,\ j\in\mathbb N\}.
```

The latter condition holds if the additive energy is $`o(N^3)`$, by Cauchy–Schwarz on sums of speeds from a progression.

Call a sequence of positive integers $`L_N`$ admissible if every fixed positive integer divides $`L_N`$ eventually. For example $`L_N=k_N!`$ is admissible for any positive integers $`k_N\to\infty`$, however slowly. Write $`Q:L_N=Q/\gcd(Q,L_N)`$.

**Theorem.** Suppose at most $`.53N`$ speeds exceed $`B=B_N>0`$. Let $`Q`$ be the least common multiple of all positive integers $`g`$ for which at most $`.50023N`$ speeds fail divisibility by $`g`$. Then for any $`R_N\to\infty`$ and every admissible $`L_N`$,

```math
\boxed{\displaystyle
  p_N\left(\{v\in V:v\le R_N B,\quad (Q:L_N)\mid v\}\right)\longrightarrow0.}
```

When $`|V|=N`$ the conclusion simultaneously uses every divisor occurring at least $`.49977N`$ times and a speed cutoff starting at the $`.47`$ quantile. If one such divisor has least prime factor tending to infinity, its exact multiples still almost cover and number at least $`(3/4-o(1))N`$. The proof gives [bounded ratios between quantiles and between divisors](simultaneous.md#3-bounded-ratios), extending [the general tightness theorem](../tight-divisor/README.md) under the progression hypothesis.

**An alternative involving short congruences.** Let $`g=g_N\ge1`$ and suppose the exact multiples of $`g`$ in $`V`$ leave a positive amount of time uncovered, bounded away from zero. If $`\limsup |V\setminus g\mathbb Z|/N<55/98`$, then for some fixed $`K>0`$ and all sufficiently large $`N`$, at least $`N^2/K`$ ordered pairs outside those multiples satisfy

```math
av\equiv bw\pmod g,\qquad av\ne bw,\qquad
0<|a|,|b|\le KN
```

for suitable integers $`a,b`$ depending on the pair.

## Proof map

1. [The divisor argument](divisor.md) uses the [heavy center estimate](../tight-divisor/strength.md#1-keeping-the-heavy-mass) to control intervals covering two times. Two outside hits at different centers instead require a departure and an arrival if no interval covers both. Applying [the marked pair calculation](../short-relations/moments.md#1-two-nearby-times) across 17 nearby times gives the threshold.
2. [The simultaneous argument](simultaneous.md) uses [the separated scale inequalities](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) for the speed cutoff and [the prime ordering argument](../tight-divisor/strength.md#2-arbitrarily-many-divisors) to impose the divisor conditions together.
3. [The congruence alternative](modular.md) uses conditional second moments when the short congruences are sparse. Successive comparisons at eleven, eight and seven times give the threshold $`55/98`$.

The conclusions are asymptotic and do not establish the Lonely Runner conjecture.

## Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_congruence.py
python3 -IB check_transfer.py
```

[The divisor script](check_transfer.py) verifies the numerical comparisons, 343 departure count states, and 390 exact projected counts over 9,165 lifts of time. The examples include 3,465 lifts with coincident centers. [The congruence script](check_congruence.py) checks 1,294 label pairs, 93,168 vanishing characters and the three thresholds. These checks illustrate the argument. They do not prove its limiting claims.
