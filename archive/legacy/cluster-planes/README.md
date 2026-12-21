# Simultaneous high counts after deleting one center

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At levels growing by a fixed power, attaining the cubic tail bound up to subpower losses has a common geometric characterization. There must be one centered progression of rank two containing a large part of every list. It must stay proper under dilation roughly by the height of the level. Each list must supply many labels off the long axis. Conversely, these conditions suffice.

## 1. The characterization

Write $`\lesssim`$ and $`\asymp_*`$ for comparisons allowing factors $`N^{o(1)}`$ as $`N\to\infty`$, uniform over the data at each instance. Use the absolute exponent $`\alpha>4/11`$ of [Active Lifts](../active-lifts/README.md#1-results), with $`\alpha<.37`$. Fix $`0<\epsilon<1/10`$, $`C>3`$ and a positive integer $`k`$. Assume

```math
H^{1/\alpha}\le N\le H^C,\qquad 1\le h_i\le H,\qquad
H^\epsilon\le A_i\le M_i\le H,\qquad 1\le i\le k.
```

Put

```math
Y_i=Nh_i,\qquad L_i=M_i/A_i,\qquad
\sigma_i=L_i/(N A_i^2)=M_i/(N A_i^3),\qquad
\sigma=\left(\prod_{i=1}^k\sigma_i\right)^{1/k}.
```

Write $`h=\max_i h_i`$, $`A=\max_i A_i`$, $`M=\max_i M_i`$.

Take any sets $`V_i\subset[Y_i/2,Y_i]`$ of at most $`N`$ positive integers each. At time $`t`$ uniform modulo one use a real lift. A hit for role $`i`$ is $`(v,n)\in V_i\times\mathbb Z`$ with $`|vt-n|\le1/M_i`$. Its center is $`n/v`$. Let $`T_i(t)`$ count hits after deleting all hits at one most populated center in that role. Use zero if there are no hits.

Write

```math
P(a,b;I,J)=\{a x+b y: x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\}
```

for nonzero integer steps $`a,b`$ and real lengths $`I\ge J\ge1`$. A dilation by $`R`$ replaces $`I,J`$ by $`RI,RJ`$. Proper means that all indicated pairs have distinct images.

**Theorem 1.** The following two conditions on sequences of such data are equivalent.

1. There exist measurable sets $`E`$ of times with

```math
|E|\gtrsim\sigma,\qquad
T_i(t)\gtrsim N/L_i
  \quad(t\in E,\ 1\le i\le k). \tag{1}
```

2. All the scales satisfy

```math
A_i\asymp_* A,\qquad M_i\asymp_* M,\qquad h_i\asymp_* h,
  \qquad h\gtrsim A. \tag{2}
```

There is one progression $`P(a,b;I,J)`$ with

```math
I J\asymp_* N,\qquad
\max(|a|I,|b|J)\lesssim N h \tag{3}
```

proper after dilation by some $`R\asymp_* A`$. For each $`i`$ the progression contains $`\gtrsim N`$ labels of $`V_i`$ represented with $`y\ne0`$.

The result includes $`k=1`$. In particular, for several lists it suffices to exclude a **common** progression of the indicated type. One need not exclude dense progressions separately within each list. All comparisons in (1) allow subpower losses, including the threshold. Properness on a dilation by a factor $`\asymp_*A`$ permits a subpower reduction in this factor.

**Proof guide.** [Individual concentration](concentration.md) uses the high tail bound from Double Angles in the extended range. A count of lattice points yields a rational plane and a large Fourier value on an enlarged box. [Simultaneous values](common.md) force (2) and align all the boxes in a single rational plane.
An integer change of generators and the deletion of one center yield the stated progression and the condition on $`y`$. For [the converse](converse.md), a large sieve estimate on the long coordinate supplies many simultaneous hits on most branches of selected prime denominators. The rational planes make the contributions disjoint across these primes.

## 2. Implications

For fixed $`\kappa>0`$, a quantitative exclusion suffices to save a power in (1). For example, suppose that for every progression with

```math
I J\le N H^\kappa,\qquad
\max(|a|I,|b|J)\le N h H^\kappa,
```

proper at dilation $`\max(1,A H^{-\kappa})`$, some list has fewer than $`N H^{-\kappa}`$ labels in it with $`y\ne0`$. Then there is a fixed $`\delta>0`$ such that eventually

```math
\Pr\left\{ T_i(t)\ge H^{-\delta}N/L_i
\text{ for all }i\right\}
  \le H^{-\delta}\sigma. \tag{4}
```

Indeed failure of any uniform saving gives a sequence as in (1) by letting $`\delta`$ tend to zero. The progression from Theorem 1 contradicts the exclusion. Likewise a power discrepancy between corresponding scales, or $`h\le A H^{-\kappa}`$, suffices by (2).

[Application to the Fourier residual](residual.md) gives the necessary conditions at large levels of the smooth multiplier sums. The results leave the general single-grid assertion and the Lonely Runner conjecture open.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [checks](check.py) exercise 5,982 configurations of rank two, 176,470 lattice points for the common basis, 1,575 translated boxes, 135 branch comparisons and 12,600 rows in residue calculations.

OpenAI Codex and collaborating AI agents developed these proofs and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
