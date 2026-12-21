# Shared points and a single grid below exponent 147/107

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We use arithmetic progressions to count incidences with lattices of prime index. Two auxiliary lattices can be chosen with a common primitive point, which controls a frequency difference after Poisson summation.

## 1. Incidences

Use factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$ as $`P\to\infty`$. Take a planar lattice $`\Lambda`$, a centered parallelogram of area $`V`$ and a set $`Y`$ of primitive vectors of $`\Lambda`$ in this parallelogram with no two proportional. Take a set $`\mathcal L`$ of distinct sublattices of $`\Lambda`$ of prime indices $`p\asymp_*P`$, allowing repeated indices.

**Lemma.** Suppose

```math
J\ge1,\qquad 0<\tau\le\omega<5/8,\qquad
V/\det\Lambda\lesssim P^{1+\omega},\quad
|Y|\lesssim P^{2\tau},\quad |\mathcal L|\lesssim P^J.
```

Then one cannot have

```math
\sum_{L\in\mathcal L}|Y\cap L|\gtrsim P^{J+\tau}.
```

See [the common neighbor construction](adjacent.md) and [the dual count](dual.md). The lemma improves [the short step bound](../compressed-steps/README.md#1-lattice-bound) and has the following application.

## 2. Consequences

**Theorem.** The multiplier theorem of [Anchor Determinants](../anchor-determinants/README.md#1-results), including its two applications, holds for every fixed $`4/11<\alpha<40/107`$. Its single-grid theorem holds for every fixed $`s<147/107`$.

Explicitly, let $`V`$ now denote a set of at most $`N`$ distinct positive integers. At uniform time $`t`$ modulo one put

```math
p_N(W)=\Pr\{\|vt\|>1/N\text{ for all }v\in W\}.
```

Suppose $`p_N(V)\to0`$ and that only $`o(N^3)`$ triples in $`V`$ have all three pair heights $`\max(v,w)/\gcd(v,w)`$ above $`N^s`$. Then for every $`H_N\to\infty`$,

```math
\min_{g\in\mathbb Z_{>0}}
p_N\big(V\cap\{gj:j\in\mathbb Z,\ 1\le j\le NH_N\}\big)
  \longrightarrow0.
```

This includes $`\max V/\gcd V\le N^s`$. The unrestricted single-grid question and exact Lonely Runner conjecture remain open.

**Proof.** Start with the [previous range](../compressed-steps/README.md#2-consequences) and take $`25/67\le\alpha<40/107`$. In the [initial estimates (5)–(6)](../anchor-determinants/groups.md#1-initial-ranges) take

```math
8/25\le\beta_0=3-1/\alpha<13/40,\qquad
\omega=5\beta_0-1<5/8.
```

Use $`3.03`$ for the upper bound in (5), since $`2+(11/4)(40/107)<3.03`$. The initial margins use only $`1/\alpha>2.6`$, $`2-3\alpha-3/4>0`$ and $`1-3\beta_0>0`$. In (6), at high degree $`t\le 2\beta-1/2<.15`$ and at unequal degrees $`\sigma\le\beta-t<.075`$. In the common candidate problem $`W^2/T`$ still has upper exponent at most $`5\beta_0<2`$. Using the lemma of §1 in [the simultaneous group selection](../anchor-determinants/groups.md#3-matching-on-both-sides) gives $`a>J-1`$ there.

At [high degree](../anchor-determinants/high.md) take $`.67`$ for the large class threshold since $`\rho\ge1-\beta+2t>.67`$. Thus $`1+t<1.34`$, the class count is $`\lesssim P^{.33+t}`$ and $`.66+2t<1`$ for the ambiguity comparison. Also $`3t<1`$. The lifted bound $`g'>4-3\beta-k`$ exceeds zero by $`1-3\beta_0>0`$, and $`(W')^2/T'`$ has upper exponent $`7\beta_0-1<1.275`$, with $`\rho>2(.275)`$.

For [unequal degrees](../anchor-determinants/mixed.md) at few right vertices we have $`7\beta_0-2<.275`$ and $`-1+3\beta<0`$. In (11) there use $`\psi<(1+2\beta)/3<.55`$. This gives $`g'>5-3\beta-k-\psi>\max(0,3+\beta-k)`$ since $`k+3\beta\le3+3\beta_0`$ and $`2-4\beta-\psi>0`$. The upper exponent for $`(W')^2/T`$ in the reverse count is $`7\beta_0-2+2\psi<1.375`$. Thus its exceptional-leg tests have a power saving, and $`B\ge2-\beta-\psi>1>2(.375)`$ still gives the required candidate pairing.

For [the applications](../anchor-determinants/README.md#2-proof), we have $`1/\alpha>107/40=2.675`$ and $`2\alpha<3/4`$. This retains the required $`1/\alpha>2.6`$, $`H^2/N\le H^{-.675}`$ and $`H^5/N^2\le H^{-.35}`$ for $`H^{1/\alpha}\le N`$. Thus both corollaries persist. Taking $`\max(s,15/11)<a<A<1+\alpha_0<1+\alpha<147/107`$ yields the single-grid range.

## 3. Checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_adjacent.py
python3 -IB check_dual.py
```

The [common neighbor tests](check_adjacent.py) use 144 primitive points and 194 lattices. They compare 6,260 residue classes and count 40,868 choices of a common neighbor over the pairs. There are 4,298 discarded starts with a step and 2,480 pairs for which the chosen third index is negative. Of 88,480 records, 45,392 use $`B>1`$. The script also checks 441 graph cases and 2,541 exponent choices for the lattice lemma, including the limiting endpoint.

The [dual tests](check_dual.py) check 810,000 character evaluations on 27,000 kernel points at index 30. Among 1,493,184 residue triples they test 8,208 missing-frequency reconstructions, 3,024 nontrivial, and 8,920 full-frequency rotations with 1,964 clusters containing more than one point. The largest cluster has 10 points. There are 27,176 incidences. With $`\delta=2/9`$ and $`B=2`$, 2,038 points pass both size tests, including 310 with all three frequencies present. These finite tests are separate from the asymptotic arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
