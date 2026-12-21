# Short steps and a single grid below exponent 92/67

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [determinant argument](../anchor-determinants/README.md) turns incidences with lattices of prime index into three-term relations. We control the common factor of the three multipliers in these relations by restricting each lattice to a divisor and varying the set of points used with each short step.

## 1. Lattice bound

As $`P\to\infty`$, allow uniform factors $`P^{o(1)}`$ in the comparison symbols $`\lesssim,\gtrsim,\asymp_*`$. Take a planar lattice $`\Lambda`$, a centered parallelogram $`B`$, a set $`Y\subset B`$ of primitive vectors of $`\Lambda`$ with no two proportional, and a set $`\mathcal L`$ of distinct sublattices of $`\Lambda`$ of prime indices $`p\asymp_*P`$. The indices may repeat.

**Lemma.** Let

```math
J\ge1,\qquad 0<\tau\le\omega<3/5,\qquad
|B|/\det\Lambda\lesssim P^{1+\omega},\quad
|Y|\lesssim P^{2\tau},\quad |\mathcal L|\lesssim P^J.
\tag{1}
```

Then one cannot have $`\sum_{L\in\mathcal L}|Y\cap L|\gtrsim P^{J+\tau}`$.

The [proof](steps.md) replaces the comparison with a raw count of short relations in [Anchor Determinants](../anchor-determinants/incidences.md#2-the-number-of-short-relations). A lattice of index $`g`$ inside $`L`$ costs a factor of $`g`$ when bounding the common divisor of the multipliers. Passing to this lattice also decreases the area by that factor in coordinates suited to the step count.

## 2. Consequences

**Theorem.** The multiplier theorem of [Anchor Determinants](../anchor-determinants/README.md#1-results), including its two applications, holds for all fixed $`4/11<\alpha<25/67`$. Its single-grid theorem holds for every fixed $`s<92/67`$.

In particular let $`V`$ consist of at most $`N`$ distinct positive integers and let

```math
p_N(W)=\Pr_t\{\|v t\|>1/N\text{ for all }v\in W\},
```

using uniform time modulo one and distance to the nearest integer. Suppose $`p_N(V)\to0`$, and only $`o(N^3)`$ triples of labels have all three pair heights $`\max(v,w)/\gcd(v,w)`$ above $`N^s`$. Then for every $`H_N\to\infty`$ we have

```math
\min_{g\in\mathbb Z_{>0}}
p_N\big(V\cap\{gj:j\in\mathbb Z,\ 1\le j\le NH_N\}\big)
  \longrightarrow0.
```

This includes $`\max V/\gcd V\le N^s`$. The result concerns covered measure. The unrestricted single-grid problem and exact Lonely Runner conjecture remain open.

**Proof.** We detail the changes to [the multiplier proof](../anchor-determinants/groups.md#1-initial-ranges). Take $`10/27\le\alpha<25/67`$ and set

```math
.30\le\beta_0=3-1/\alpha<8/25,\qquad
\omega=5\beta_0-1<3/5.
```

In (5) there replace $`3.025`$ by $`3.027`$, since $`2+(3-1/4)(25/67)<3.027`$. The two margins still use only $`1/\alpha>2.6`$, $`2-3\alpha-3/4>0`$ and $`1-3\beta_0>0`$. In the high degree alternative of (6) use $`t\le 2\beta-1/2<.14`$. In the mixed alternative $`\sigma\le\beta-t<.07`$. The first candidate size bound $`W^2/T\lesssim P^{1+\omega}`$ has exponent below two, as required. Use [the same simultaneous group selection](../anchor-determinants/groups.md#3-matching-on-both-sides) with our lemma in place of the earlier determinant bound. This again gives the strict inequality $`a>J-1`$ in (7) there.

At [high degree](../anchor-determinants/high.md) we retain $`\rho>.68`$ and the ambiguity comparison $`.64+2t<1`$. The lifted exponent has $`g'>4-3\beta-k`$, with $`1-3\beta_0>0`$ as before, and $`(W')^2/T'`$ has upper exponent $`7\beta_0-1<1.24`$. Thus $`\rho>2(.24)`$ suffices.

For [unequal degrees](../anchor-determinants/mixed.md) the initial comparison at few right vertices uses $`7\beta_0-2<.24`$ and $`-1+3\beta<0`$. In (11) there use $`\psi<(1+2\beta)/3<.55`$. This keeps $`g'>5-3\beta-k-\psi>\max(0,3+\beta-k)`$ in the reverse count, since $`k+3\beta\le3+3\beta_0`$ and $`2-4\beta-\psi>0`$. The reverse bound for $`(W')^2/T`$ has exponent at most $`7\beta_0-2+2\psi<1.34`$. Its exceptional-leg tests therefore still have a power saving. The candidate pairing uses $`B\ge2-\beta-\psi>1>2(.34)`$, as needed. This proves the graph result.

In [the applications](../anchor-determinants/README.md#2-proof) we still have $`1/\alpha>67/25=2.68`$ and $`2\alpha<3/4`$, retaining all three scale comparisons there. Pick $`\max(s,15/11)<a<A<1+\alpha_0<1+\alpha<92/67`$ to give the asserted single-grid range.

## 3. Checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The [finite checks](check.py) test an index restriction by 257 with 8,000 points left and 6,400,000 step comparisons, of which 10,823 omit a point. They cover 172,876 progression triples, 41,755 with a common index factor and 12,249 using the extra factor in (7). The rank checks give 870 line cases and 424 plane cases with 5,480 tested solutions. The last check uses rational arithmetic for 1,612 exponent comparisons including the limiting endpoint. These diagnostics are separate from the asymptotic arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
