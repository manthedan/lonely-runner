# Choosing the displacement

[Main results and proof index](README.md)

Use the residual groups of [the reduction](README.md#2-preparing-a-residual-list) and the counts $`X_i`$, indicators $`Z_i`$ and means $`m_i,p_i`$ from [the Fourier estimates](frequencies.md). We pass to limiting laws to distinguish the groups with positive limiting size from the aggregate of small groups.

## 1. The first groups

For $`0\le s'\le1/5`$ choose the first displacement $`\tau`$ with

```math
F_N(\tau)=\sum_{v\in U}\min(v\tau,2/N)=s'.
```

It exists for large $`N`$ by (5), since $`F_N(2/N)=2|U|/N\ge1-4\lambda-o(1)`$. Each mean $`\mathbb E X_i`$ is continuous in $`s'`$ by strict increase of $`F_N`$ before saturation. At zero the maximum mean is at most $`1-2\kappa+o(1)`$, and the means are nonincreasing. By continuity we may therefore choose $`s_N`$ with

```math
s_N=\min(1-\max_i\mathbb E X_i,1/5).
```

Use this displacement unless specified otherwise. The raw midpoint mean is $`2|U|/N-s_N\le2-s_N`$.

Order groups by decreasing $`u_i=2|U_i|/N`$, padding by zeros. Pass to a subsequence with $`s_N\to s\in[2\kappa,1/5]`$, $`u_i\to u_i^*`$ for every fixed index, and limiting means and joint indicator law at these indices, using also displacement zero separately. Now $`m_i,p_i,Z_i`$ for fixed indices denote their limiting versions, and $`A_{ij}=\mathbb E Z_i Z_j`$ for distinct indices.

By [the pair estimates and (14)](frequencies.md#3-pairs-and-replacement-of-two-tests), using the pointwise inequalities

```math
X_i-(X_i)_2/2\le Z_i\le X_i,\qquad (X_i-Z_i)(X_j-Z_j)\ge0
```

before taking limits, we obtain

```math
m_i-m_i^2/2\le p_i\le m_i,\qquad
A_{ij}\ge p_i p_j-(m_i-p_i)(m_j-p_j),\qquad
\mathbb E Z_i Z_j Z_l\le m_i A_{jl}
```

for distinct indices. We also have $`A_{ij}\le m_i p_j`$ by (14). We have made no assertion of independence of the indicators.

For any two fixed distinct groups,

```math
m_i+m_j\le 1+1/1000.
```

Indeed let $`m_i^0,m_j^0`$ be their means at displacement zero, and $`P`$ the limiting probability that both miss there. By (14) and the size bounds, at displacement zero

```math
P\ge\lim \mathbb E[(1-Z_i)(1-X_j)]\ge4\kappa^2.
```

Except on a set of limiting measure at most $`4\lambda`$ by (5), these joint misses require a hit from another group. Apply (14) to the sum of all other counts against $`(1-Z_i)(1-Z_j)`$, expanding the product. It follows that

```math
P-4\lambda\le P(2-m_i^0-m_j^0).
```

Thus $`m_i+m_j\le m_i^0+m_j^0\le1+\lambda/\kappa^2`$ by midpoint containment.

## 2. The tail

Take $`J_N\to\infty`$ so slowly that $`\sum_{i\le J_N}|u_i-u_i^*|\to0`$. The groups up to $`J_N`$ after any fixed prefix have vanishing total size relative to $`N`$ as that prefix grows, uniformly in upper limit. The maximum $`u_i`$ in the tail $`I=\{i>J_N\}`$ tends to zero. Extract also the limit $`t_*`$ of the sum of the means $`\mathbb E X_i`$ over $`I`$ and the joint limiting law of $`T=\sum_{i\in I}Z_i`$ with the fixed groups. This is tight by the first moment bound. In this limit

```math
Z=T+\sum_i Z_i,\qquad
t_*+\sum_i m_i\le K=2-s,\qquad
s=\min(1-\max_i m_i,1/5),
```

where $`Z`$ is the limiting number of persisting groups. Indeed replacing the first $`J_N`$ groups by a fixed prefix costs a probability at most the omitted raw mass, and $`m_i\le u_i^*`$ tends to zero. A largest limiting mean exists, taking the maximum as zero if all vanish.

By [the aggregate estimates](frequencies.md#4-the-aggregate-of-small-groups),

```math
\begin{aligned}
  \mathbb E T &=t_*,&
  \mathbb E (T)_2 &=t_*^2,&
  \mathbb E (T)_3 &\le t_*^3,\\
  \mathbb E Z_i T &=p_i t_*,&
  \mathbb E Z_i Z_j T &= A_{ij} t_*,&
  \mathbb E Z_i (T)_2 &=p_i t_*^2.
\end{aligned} \tag{9}
```

Uniform integrability of the squares allows all the equalities to pass to this limit. The upper bound follows by truncating the nonnegative factorial.

Here is the precise convention for applying [the group count argument](count.md#1-two-bounds-for-the-miss-probability) to (9). Expand all factorials with distinct indices. For $`a`$ slots from the aggregate $`T`$, use $`(T)_a`$. In the comparison sums this is equivalent to including $`L`$ formal entries, each with $`p=m=t_*/L`$, and sending $`L\to\infty`$. For a pair with at least one formal entry use $`A_{ij}=p_i p_j`$. These formal entries only specify numerical sums.

In fact the single and pair sums agree in the limit by (9). For the upper bound on triples by $`m_i A_{jl}`$, three formal entries contribute $`t_*^3`$ in the limit. Two formal entries and one fixed indicator $`Z_i`$ contribute $`p_i t_*^2`$ or $`m_i t_*^2`$ according to which slot provides the mean. Either dominates the actual term. With one formal entry and two fixed indicators the options are $`A_{ij}t_*`$ and $`m_i p_j t_*`$ in either order. The first is exact and the latter dominates by §1. This also gives the required comparison for terms containing a specified first group, in particular for $`\mathbb E(1-Z_1)(Z-Z_1)_2`$ by subtraction. All sums converge by the product bounds, since $`A_{ij}\le m_i p_j`$ and the total mass is bounded.

Consequently the pair sums in (7) and (8) of that argument are read with this convention, where index one is a fixed group of largest limiting mean $`x`$. The substitutions in the bounds apply unchanged. The formal entries contribute their total first mass and zero to all sums of squares or higher powers in the limit. If $`x=0`$, keep a zero first entry, and use $`b_L=t_*/L`$ as upper bound for the other means in the substitutions before taking $`b_L\to0`$. This proves

```math
\Pr(Z=0)\ge11s^2/20.
```

## 3. The last departure

For the same limiting indicators and $`Z=T+\sum_i Z_i`$,

```math
\Pr(Z=0)\le84\lambda+21s^2/40.
```

Use [the last-departure estimate](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval) at the fixed mesh size $`20`$, with $`s_N`$ in place of the fixed parameter. Its weak pair hypothesis holds by (5). The proof uses only this pair condition for the departure and arrival terms. In particular it allows representation (4) without a polynomial bound on the speeds themselves.

In detail, mark displacements at $`F_N`$ values $`js_N/20`$ for $`j=0,\ldots,20`$, and multiply each positive displacement independently by a uniform factor in $`[1,1+\rho]`$ with $`0<\rho<1/20`$. If no initial interval persists through $`\tau`$, either a marked time misses or, at the first step by which all initial intervals have departed, there is a positive increment of departures and at least one arrival. The sum of the 21 miss probabilities costs at most $`84\lambda+o(1)`$ by (5). The expected products of the departure increments and arrival counts sum to at most

```math
\sum_{j=1}^{20}(1/20+\rho)(1+\rho)j s_N^2/20
  +o_\rho(1)
```

by the pair estimates there, including the diagonal. Pass to the limit and let $`\rho\downarrow0`$. By the internal election property in [the midpoint description](frequencies.md#1-majorants-and-polynomials), no persistent raw interval is precisely the event $`Z=0`$.
