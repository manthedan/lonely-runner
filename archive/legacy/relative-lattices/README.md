# Progressions on a prescribed set of times

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For Lonely Runner almost covers we give a way to use arithmetic structure when cutting the list by divisibility. A part lying in a bounded collection of bounded-rank progressions can be charged **half the length of its winning intervals** under the hypotheses below. The progressions may have arbitrary steps and translates. The argument uses joint lattice observations at two rationally separated times and a further exclusion of labels that cannot win on a horizontal test.

## 1. A weighted inequality

Take at most $`N`$ distinct positive integer speeds in $`V=V_N`$. Use uniform time $`t`$ modulo one and distance $`\|\cdot\|`$ to the nearest integer. Put

```math
p_N(U)=\Pr(\|vt\|>1/N\text{ for every }v\in U).
```

We call $`V`$ an almost cover if $`p_N(V)\to0`$. At each distinct rational center $`n/v`$ modulo one retain just the interval of radius $`1/(Nv)`$ with the least speed giving that center. The label $`v`$ wins this center. For $`U\subseteq V`$ write

```math
M_V(U)=\frac2N\sum_{v\in U}\omega_v,\qquad
\omega_v=\frac{\#\{\text{centers won by }v\}}v.
```

Thus $`M_V(U)\le 2|U|/N`$ counts lengths with the election in the full list.

Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$ for positive integer $`g`$. Say that $`S`$ is **tight in progressions** if, for every $`\epsilon>0`$, all but at most $`\epsilon N`$ of its terms belong to a union of at most $`K_\epsilon`$ generalized arithmetic progressions of rank at most $`K_\epsilon`$ and volume at most $`K_\epsilon N`$ each, eventually. Here a progression of rank $`d`$ and volume $`\prod_i L_i`$ has the form

```math
\left\{h+\sum_{i=1}^d a_i j_i:0\le j_i<L_i,\ j_i\in\mathbb Z\right\}
```

with integral data and $`L_i\ge1`$. Repeated representations are allowed.

Choose $`E=S\sqcup W\subseteq V`$, with $`S`$ tight in progressions. Assume either of the following, for every fixed $`C>0`$, with $`h`$ an arbitrary integer.

```math
\sup_g |E\cap g[CN]|=o_C(N), \tag{a}
```

```math
\sup_{g,h}|S\cap(h+g[CN])|=o_C(N). \tag{b}
```

In (b) the rest of the list can contain large linear grids.

**Theorem 1.** Suppose the intervals won by $`E`$ cover all but $`o(1)`$ of the circle. Then

```math
\boxed{\displaystyle
  \liminf_N\left(M_V(W)+\tfrac12 M_V(S)\right)>1.} \tag{1}
```

More generally, take any measurable sets of times $`F_N=\{t:Gt\bmod1\in B_N\}`$ with $`G=G_N`$ a positive integer and $`\liminf |F_N|>0`$. It suffices that the intervals won by $`E`$ cover $`F_N`$ except for a set of measure $`o(1)`$, under two additional hypotheses.
* No residue captures a positive fraction of $`S`$,

```math
\max_{r\bmod G}|S\cap(r+G\mathbb Z)|=o(N).
```

* The maximal projected weight of the winners of $`W`$ tends to zero. Explicitly, writing $`c_W(t)=1`$ if $`t`$ is a center won by $`W`$ and zero otherwise, it suffices that

```math
\sup_z\frac1G\sum_{j=0}^{G-1}
c_W((z+j)/G)=o(1).
```

One can impose this condition just on each dyadic range of winning speeds, uniformly in the range, as in [Projection cuts](../projection-cuts/README.md#1-the-projection-theorem). In particular the sum of reciprocals of the **distinct** values $`G/\gcd(G,v)`$ for $`v\in W`$ tending to zero suffices.

The strict gap in (1) may depend on the sequence. A second inequality uses the number of labels that have no smaller competitor of bounded reduced ratio. For $`D\ge1`$ put

```math
S_D=\{v\in S:v/\gcd(v,u)> D\text{ for every }u\in V,\ u<v\}.
```

Then under the same hypotheses

```math
\lim_{D\to\infty}\liminf_N
\big(M_V(W)+|S_D|/N\big)\ge1. \tag{2}
```

For example every label of the form $`2u`$ with $`u`$ present disappears from the second term for $`D\ge2`$, even if it wins many centers. Only the exclusion of labels in $`S`$ is used here.

## 2. Consequences

For an almost cover $`V`$ with no positive fraction in any linear grid of length $`O(N)`$, (1) gives

```math
\liminf_N\big(M_V(W)+M_V(V)\big)>2
```

whenever $`V\setminus W`$ is tight in progressions. In particular one may use the low-additive-energy remainder from [the progression extraction](../progressions/README.md#1-separating-the-speeds). This counts the original winning lengths on both parts.

If $`W`$ is empty, the hypotheses of the theorem are incompatible with coverage since $`M_V(S)\le2`$. In particular suppose an almost cover consists of an arbitrary list of multiples of $`G`$ and a list $`S`$ tight in progressions satisfying the residue condition and (a) with $`E=S`$. Then the multiples alone form an almost cover. Otherwise take $`F_N`$ to be the event of missing the multiples on a subsequence of positive limiting measure. All winning hits on this event must come from $`S`$. The same argument works in the presence of an additional $`W`$ satisfying the projection hypothesis if the upper limit of $`M_V(W)+M_V(S)/2`$ is at most one and (a) or (b) holds.

**Theorem 2.** The weighted inequality gives [simultaneous prime-power restrictions](cuts.md). In an almost cover one may impose any number of prime-power divisibility conditions with the indicated uniformity assumptions. If the nonmultiples split as in (1) with cost at most $`1+o(1)`$ for each condition, one retains almost coverage on the common multiples after an arbitrarily slow divisor loss. In particular one can use the count bound $`2|W|+|S|\le N+o(N)`$. The part $`S`$ may vary with the prime power.

## 3. Proof of Theorem 1

The [relative Haar law](mixing.md) shows that conditioning on $`F_N`$ does not change the limiting lattice laws of the progressions used in the proof. [Coincident lifts](centers.md) controls the projected raw counts, and [the marked first moment](marks.md) identifies their conditional contribution for arbitrary selections inside the progressions. The observation of $`F_N`$ is unnecessary in the unweighted case.

Work on a subsequence where the expression in (1) tends to its lower limit. Take the [partition](partition.md) of $`E`$ into higher-dimensional parts $`H`$, one-dimensional parts $`A`$ and a remainder $`R`$, so $`|R\setminus W|=o(N)`$. Pass further for all numerical limits. By [the external calculation](partition.md#4-the-conditional-contribution-from-the-remainder) the conditional mean of the count of winners from $`R`$ is $`m_R=\lim M_V(R)`$. Write $`m_H,m_A`$ for the corresponding limiting masses. By [the horizontal test](horizontal.md#5-comparing-with-the-original-winning-mass),

```math
1\le m_R+m_H/2
  \le m_R+(m_H+m_A)/2
  \le \lim\big(M_V(W)+M_V(S)/2\big).
```

The first inequality is strict if $`m_H>0`$. If equality holds throughout, $`m_H=m_A=0`$, $`m_R=1`$, and the $`R`$ winners alone cover $`F_N`$ up to measure $`o(1)`$. Here $`F_N`$ is the whole circle in the unweighted case.

Apply the [two-time comparison](../grid-remainder/comparison.md#2-two-times) to $`F_N`$ and the $`R`$ winners. We spell out its hypotheses since the set of times is arbitrary here. If $`Z_u`$ counts winners in $`R`$ containing both $`t,t+u`$ at the same lifted center, then

```math
\mathbb E\,1_{F_N\cap(F_N-u)}Z_u
  =\Pr(F_N\cap(F_N-u))\,\mathbb E Z_u+o(1)
```

uniformly in $`u\ge0`$. For the whole circle this is immediate. Otherwise use [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) on $`R\cap W`$, with scaled error intervals $`[-1,1-Nvu]`$ interpreted as empty when reversed. Both time tests are functions of $`Gt`$ modulo one. The $`o(N)`$ other rows cost $`o(1)`$ uniformly. This is exactly the comparison's equation (1). Its remaining argument uses only coverage on $`F_N`$ up to $`o(1)`$, a positive lower bound on $`|F_N|`$ and the product estimate for changes of the original winning intervals. It gives $`m_R>1`$, a contradiction.

For (2), take any fixed $`D`$ and again extract along a subsequence attaining the lower limit, taking the limits in [the horizontal calculation](horizontal.md#1-from-coverage-to-a-lower-bound) as well. Its $`\tau`$ is at most the limiting fraction of $`S_D`$ plus half the limiting winning mass of $`W\cap H`$. Indeed the surviving labels of $`H`$ in $`S`$ at every cutoff $`D'\ge D`$ belong to $`S_D`$, and [the lost-center estimate](horizontal.md#5-comparing-with-the-original-winning-mass) applies also to those in $`W`$. Therefore

```math
1\le m_R+\tau\le\lim\big(M_V(W)+|S_D|/N\big).
```

Let $`D`$ increase. This proves (2).

## 4. Finite checks

Run [the exact checks](check_relative.py) from this directory with Python 3.10 or later.

```sh
python3 -IB check_relative.py
```

The checks cover the lift identities, vertical congruences on the horizontal test, the exclusion of losing centers and the arithmetic of simultaneous prime powers. They do not verify the asymptotic estimates.
