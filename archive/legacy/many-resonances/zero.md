# Vanishing outside mass

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#1-statement), using the many-direction theorem's proof with different frequency bounds. We detail the changes in the estimates that feed the cubic inequalities. Those inequalities do not depend on the spacing parameters.

## 1. Reduction and the dominant groups

If $`M_V(V\setminus W)=o(1)`$, then $`p_N(W)\le p_N(V)+M_V(V\setminus W)=o(1)`$. By [the reduction to polynomial height](../period-many/README.md#4-reduction-to-polynomial-height), we can pass to an almost-covering sublist and divide through by a common $`c`$ to arrange $`v\le N^{C_*}`$. Indeed after multiplication of the parameters by $`c`$ the orders are unchanged, the $`H_{ij}`$ and $`R_P`$ can only decrease and an almost-covering group lifts to one in $`W`$. By (1) delete $`o(N)`$ speeds at cost $`o(1)`$ in probability to arrange all orders at most $`N^{o(1)}`$. Use $`W_i`$ for the remaining groups. Thus (4) holds with $`S=e_v=1`$.

First we claim that the [dominant group or pair theorem](../period-many/pruning.md) holds under (1) alone, without any of the three further bounds. Indeed after the reduction we need only the present version of [its mixed estimate (2)](../period-many/pruning.md#1-a-mixed-estimate). For a set $`I`$ of one or two indices put $`F_i`$ equal to the miss indicator for $`W_i`$ and

```math
F_u(t)=\prod_{i\in I}F_i(t)F_i(t+u).
```

On the complementary groups taken together elect one interval per center, with the least speed, and let $`X(t)`$ count such intervals containing both $`t`$ and $`t+u`$ about the same real center. For $`0\le u\le4/N`$ we need

```math
\mathbb E F_u X=\mathbb E F_u\,\mathbb E X+o(1)
```

uniformly.

Use [the majorants and frequency estimates](frequencies.md#1-majorants-and-polynomials) for each of the complementary groups, with $`\tau=u`$. Joint election over these groups still gives decreasing gcd masks. Both the polynomial approximations and the majorants can be translated to the same time variable without changing any support or norm bounds. The first line of (12) uses only $`H_*`$ from (1). Also $`\|X\|_2=O(1)`$ since $`X`$ is bounded by the ordinary retained count, which has [bounded second moment](../fixed-height/scales.md). As in [the two-test replacement](frequencies.md#3-pairs-and-replacement-of-two-tests), approximate $`F_i(t)F_i(t+u)`$ in ordinary $`L^2`$ by polynomials obeying (10). This works by [the approximation for joint misses](../period-many/pruning.md#2-replacing-the-tests). The replacement uses the bounded second moment and the vanishing majorant error in $`L^1`$, so it applies here without (5). This proves the claim by [the exclusion of the miss event](../period-many/pruning.md#3-excluding-the-miss-event), including the second application to an almost-covering pair.

Suppose now, seeking a contradiction, that all groups have miss probability bounded below on a subsequence. Order the groups by decreasing $`u_i=2|W_i|/N`$, padding with empty groups. Pass to limits $`u_i^*`$ at every fixed index. By the claim there is an absolute $`\kappa_0>0`$ such that

```math
u_i^*\le1-\kappa_0,\qquad
u_i^*+u_j^*\le1-\kappa_0\quad(i\ne j).
```

Indeed if either bound fails then the specified group or pair leaves at most $`(1/2+\kappa_0)N`$ speeds outside for all sufficiently large indices of the subsequence, where $`\kappa_0`$ is the constant in the dominant group or pair theorem.

## 2. The tail

Use [the first groups and the tail](../period-many/growing.md#1-fixed-groups-and-the-remaining-small-groups), with $`J_N\to\infty`$ so slow that $`\sum_{i\le J_N}|u_i-u_i^*|\to0`$. No grid $`g[1,AN]`$ has $`\gg N`$ members from the tail $`i>J_N`$, for any fixed $`A`$. Otherwise retain $`\gg N`$ of these members $`g a`$ with $`a\gg N`$. Write $`\alpha_i`$ for their number in group $`i`$ divided by $`N`$. Put $`d_i=s_i/\gcd(g,s_i)`$ on the contributing groups. Since $`d_i\mid a\operatorname{den}(ga r_i)`$, the products on the right are multiples of $`d_i`$ of size at most $`N^{1+o(1)}`$, each with at most $`N^{o(1)}`$ possible $`a`$. Thus $`\alpha_i\le N^{o(1)}/d_i`$. As $`\operatorname{lcm}(s_i,s_j)\le g d_i d_j`$ and $`B_i,B_j\gg gN`$, we obtain

```math
H_{ij}\gg N^{2-o(1)}\alpha_i\alpha_j.
```

Summing gives a contradiction since $`\sum_i\alpha_i\gg1`$, $`\max_i\alpha_i=o(1)`$, but $`\sum_{i\ne j}H_{ij}\le nH_*\le N^{2-2\delta+o(1)}`$.

At displacement zero elect one winner per center separately in each first group and jointly in the tail. Follow [the tail reduction](../period-many/many.md#2-counts-and-a-fourier-majorant) on the tail alone, using this grid exclusion. Delete winning length $`o(1)`$ there while preserving the masks to obtain the pair bound in (5) within the tail. Call the retained counts $`C_i`$, their means $`m_i`$, the sum of the tail counts $`Z`$ and its mean $`t_0`$. The joint election leaves distinct centers within the tail. Hence the marked pair estimate gives $`\mathbb E(Z)_2=t_0^2+o(1)`$, while the nonzero-displacement bound gives $`\mathbb E(C_i)_2\le u_i^2`$ for every group.

By [the frequency estimates](frequencies.md#2-frequency-incidences) applied to the majorants on the tail, with the same joint election,

```math
\sum_{i,j,k\text{ distinct in the tail}}\mathbb E C_i C_j C_k
  \le t_0^3+o(1).
```

Consequently [the small-group argument](../period-many/many.md#3-distinct-groups-in-the-third-moment) from (7) there gives uniform integrability of $`Z^2`$ and (3) in [the growing-group proof](../period-many/growing.md#1-fixed-groups-and-the-remaining-small-groups). It also rules out all $`u_i^*=0`$ since the tail would then almost cover and the contradiction from two consecutive counts applies.

## 3. Inputs to the cubic inequalities

For fixed distinct indices $`i,j`$ and uniformly bounded functions $`T_i,T_j`$ of the respective counts we have

```math
\begin{aligned}
  \mathbb E T_i T_j C_k&=m_k\mathbb E T_i T_j+o(1)
  &&(k\ne i,j\ \text{fixed}),\\
  \mathbb E T_i T_j Z&=t_0\mathbb E T_i T_j+o(1),\\
  \mathbb E T_i(Z)_2&=t_0^2\mathbb E T_i+o(1).
\end{aligned}
```

Factors may be omitted. In the first two lines one bounded factor can also be the untruncated count.

Indeed the first two lines for bounded factors follow from the first line of (12), with the same replacement as in §1. The [approximation for bounded functions of the counts](../period-many/finite.md#1-moments) gives the required ordinary $`L^2`$ approximations. As there, the replacement for complex bounded functions uses the one-factor estimate also on $`|T_i|^2`$. To allow a count $`C_i`$, take $`D=C_k`$ or $`Z`$. Then

```math
\mathbb E C_i D\le m_i\mathbb E D+o(1)
```

by majorization and the pair bound of [the frequency calculation](frequencies.md#2-frequency-incidences). Subtracting the identity for $`\min(C_i,L)`$ gives $`\mathbb E(C_i-L)_+ D\le O(1/L)+o_L(1)`$ by the bounded second moment. This proves the extension.

For the last line use the second line of (12) and [the replacement against the tail pair sum](../period-many/growing.md#2-mixed-estimates-with-the-tail). In detail the sum of tail majorant products on distinct indices dominates the sum of $`C_i C_j`$ on those indices. Its mean exceeds that sum's mean by $`o(1)`$ since both are $`t_0^2+o(1)`$ and $`\sum_{i>J_N}\mathbb E(C_i)_2=o(1)`$. It is therefore uniformly integrable along with $`Z^2`$, and (12) for $`|P_i|^2`$ for the approximating polynomial gives the bounded second moment under this weight.

These are the required mixed identities. In [the summation of the cubic inequalities](../period-many/growing.md#3-summing-the-cubic-inequalities) the contribution of first groups beyond a fixed prefix also uses summably small absolute errors on majorant pairs and triples. This is included in [the frequency estimates](frequencies.md#2-frequency-incidences) on all groups, since all the masks used here are decreasing. Thus (7) of that summation holds. [The concluding arithmetic](../period-many/growing.md#4-conclusion) now gives the contradiction, using the strict bounds on $`u_i^*`$ and their pair sums from §1. This proves Theorem 2.
