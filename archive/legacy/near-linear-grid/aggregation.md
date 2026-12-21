# Aggregation over rational planes

[Main results and proof index](README.md)

We combine [the exterior estimates](exterior.md) with [the rational plane estimates](../rational-planes/README.md), cited as Planes below. A sparse list W consists of $`O(N)`$ distinct positive integers $`\le N^{4/3+o(1)}`$, has additive energy $`o(N^3)`$ and obeys the grid exclusion of [geometry §1](geometry.md#1-boxes-grids-and-maps) for some fixed $`\kappa>0`$. Write $`\mathbb E`$ for time average modulo one and use the winner and error conventions of [Transfer §1](../centered-rank-two/transfer.md). In particular a sublist can have the inherited winner masks of a given containing list.

## 1. Statements

The following bounds hold for W.

1. For each fixed $`q>0`$ and integer $`k\ge1`$, write $`X_q`$ for the count of winners in W at radius $`1/(qN)`$, allowing elections in a containing list. With $`w_N=2|W|/N`$,

```math
\mathbb E[(X_q)_2\min((X_q-2)_+,k)]
  \le w_N^3/q^3+o(1). \tag{1}
```

2. For $`|W|\le N`$, elect within W and suppose $`w_N\to w`$, $`\mathbb E X_1\to m\ge1`$. Then for every fixed $`k\ge8`$,

```math
\limsup_N\mathbb E[(X_1)_2\min((X_1-2)_+,k)]
  \le w^3-6(m-1)(w-m). \tag{2}
```

3. With two winning roles from W (sublists allowed with the original masks) and one raw observed role, [the transfer bound](../centered-rank-two/transfer.md#1-statement) holds with **grid exclusion** in place of rank-two exclusion on an arbitrary selected observed role. That is, the expected sum of any admissible pair-capped scores is at most

```math
m_1m_2m_3+o(1), \tag{3}
```

for the three single means as in that statement. The observed role is selected from one fixed layer in a fixed bounded lattice window as there. Its full set of positive labels is denoted by P. Use either a grid-excluded selection S, P itself, or $`P\setminus S`$, with a common interval in the third role for the latter two cases. Bounding windows have null boundary and the stated speed bound in every fixed enlargement. Reversing all signs for negative labels is permitted.

We always mean the falling factorial by $`(x)_j`$. The implicit error in each assertion need only vanish for each fixed choice of the displayed parameters, interval bounds and pair cap.

## 2. Taking the large planar parts

For a box G with lengths $`M_i`$ define $`G[D]`$ to be the set of integers represented by rational rows of norm at most D in its length coordinates, with individual denominator at most D. A planar part is any subset in $`G[D]`$ where G has volume at most $`N^{1+o(1)}`$, $`D=N^{o(1)}`$. Consider only integer steps and positive integer lengths as in geometry §1.

After subsequence selection write a sequence of nested remainders

```math
V_0=W,\qquad W_j\subseteq V_{j-1},\qquad V_j=V_{j-1}\setminus W_j.
```

Here each $`W_j`$ is a planar part on some $`G_j`$ of positive limiting size divided by N. Choose this limiting size $`\beta_{j-1}`$ maximal among further subsequences and planar parts of $`V_{j-1}`$. Indeed take the supremum of upper limits and diagonalize, admitting volumes and denominator and norm bounds with exponent excess tending to zero. A positive supremum is attained this way. A zero supremum ends the construction. For an infinite choice diagonalize over all fixed stages. We have $`\beta_K\to0`$ since the sizes are summable, with $`\beta_K=0`$ upon termination. All fixed-stage maximality statements continue to hold on further subsequences.

By maximality for any fixed $`j`$,

```math
|V_j\cap G_j[N^{o(1)}]|=o(N) \tag{4}
```

for any subpower enlargement, as one could add this intersection to the extracted part. Moreover for any fixed $`\eta>0`$ and K, some $`\rho>0`$ has the following two properties eventually:

```math
\begin{aligned}
  |V_j\cap G_j[N^{2\rho}]|&\le\eta N &&(1\le j\le K),\\
  |V_K\cap G[N^{2\rho}]|&\le (\beta_K+\eta)N
  &&(\operatorname{vol}(G)\le N^{1+2\rho}).
\end{aligned} \tag{5}
```

Here K is always a stage reached by the construction. Otherwise taking tolerances tending to zero gives a contradiction to (4) or the choice of $`\beta_K`$.

The data on every fixed $`G_j`$ satisfy the hypotheses of Planes after subpower enlargement. To see this fix the denominator of the rational rows and a dyadic band on $`N^{1-o(1)}`$ labels of $`W_j`$. Multiplying by the denominator gives an occupied integral box with lengths enlarged by subpowers. Grid exclusion persists on these multiplied labels as explained in exterior §3. Thus both steps are nonzero and geometry (1) gives

```math
M_1 M_2=N^{1+o(1)},\qquad
N^{\kappa-o(1)}\le\frac{\max_i |u_i| M_i}{Ng}\le N^{O(1)}
```

for $`g=\gcd(u_1,u_2)`$. Relabel axes so $`M_1\le M_2`$ and use positive steps by changing coordinate signs. The longer axis alone, even with the original subpower expansion and denominators, has at most $`N^{1-\kappa+o(1)}`$ labels of W. Indeed at each fixed denominator d it lies within the grid of step $`|u_2|/(d,u_2)`$ and length $`N^{1+o(1)}`$.

Hence in taking each maximal part we may omit all these labels, keeping their total negligible and (4) valid. Every label in a part is therefore shifted in the sense of Planes. We can increase both lengths by any further subpower factor when needed for its rational representation bounds.

When electing within W, the difference between the means for the internal election of $`W_j`$ and for its winners in W tends to zero. Indeed at a rational center lost to a smaller competitor, write that competitor divided by the label v in lowest terms $`a/b`$. Then $`b\mid v`$ and b divides the numerator at v. For $`b>D_N`$ with $`D_N=N^{o(1)}`$ sufficiently large this costs $`o(1)`$ in expected count, by $`\sum_{b\mid v,\ b>D_N}1/b\le\tau(v)/D_N`$ uniformly over polynomial v. For smaller b, a competitor lying in $`V_j`$ belongs to a subpower enlargement of $`G_j`$ and its eligible label set is $`o(N)`$ by (4). A lost internal winner entails a hit of such a smaller competitor, distinct lost centers requiring distinct hits. This costs $`o(1)`$ too. If instead the competitor lies in an earlier $`W_i`$, v itself belongs to $`V_i\cap G_i[N^{o(1)}]`$ and the same conclusion follows.

## 3. Products meeting different parts

Fix K and consider the parts $`W_1,\ldots,W_K,V_K`$. We use three consequences of exterior §1. They apply at any fixed interval and cap bounds, and after restrictions to sublists and any of the allowed inherited masks.

**A prescribed part and a later list.** Suppose one role comes from $`W_j`$ and a second ordinary role from $`V_j`$. Take either another ordinary role under grid exclusion or an observed role consisting of the full positive labels in any union of slices. In the latter case the two ordinary roles are sparse. For an ordinary third role we have the upper bound by the product of the three means plus $`o(1)`$. For an observed role we allow an arbitrarily small additional error if each used slice meets the grid containment in exterior case 3 at a sufficiently small fixed size exponent chosen after that error.

Indeed choose $`\rho`$ as in (5) at any fixed $`\eta>0`$. Use the one assigned piece for the role in $`W_j`$. Split the role from $`V_j`$ greedily at exponent $`\epsilon`$, small enough after $`\rho`$ and the desired exterior error.

Each greedy piece has at least $`N^{1-\epsilon}`$ labels on one centered box of volume at most $`N^{1+\epsilon}`$. There are $`O(N^\epsilon)`$ such pieces. The remainder satisfies a fixed rank-two exclusion, so exterior case 1 gives its product bound. For incompatible pieces use exterior case 2 directly, taking $`\epsilon`$ strictly below its permitted size exponent. All pieces compatible with $`G_j`$ at distortion $`N^\rho`$ lie in $`G_j[N^{2\rho}]`$, and by (5) have at most $`\eta N`$ labels in total. Their cost is $`O(\eta)`$ by the pair cap: any fixed pair of labels at distinct centers costs $`O(1/N^2)`$ in probability by the elementary interval bound. The products of means sum to at most the product on the full roles. In the ordinary case send the exterior error and $`\eta`$ to zero. In the observed case fix them sufficiently small and take the slice grid lengths at the exponent allowed by exterior case 2.

This argument applies equally if the second ordinary role is an arbitrary grid-excluded list U with $`|U\cap G_j[N^{o(1)}]|=o(N)`$ for every subpower enlargement. Indeed the first inequality of (5) for U in place of $`V_j`$ follows by diagonalization. Use this extension only when all three roles are ordinary.

**Two roles from the tail.** If two ordinary roles come from $`V_K`$ instead, the same upper bound holds with extra error $`O(\beta_K)`$, uniform in K. Split both roles greedily. Apply exterior case 1 on the whole product with the first remainder, then on the remaining portion with the second remainder. Use case 2 on incompatible pairs of boxes. For each fixed label in the first assigned piece, all compatible partners are in its box enlarged by $`N^{2\rho}`$ in norm and denominator. The second inequality of (5), taking $`\epsilon<\rho`$, bounds them by $`(\beta_K+\eta)N`$. The claimed cost follows by the pair cap, and the argument again permits either type of third role with the corresponding qualifications and errors above.

**Two roles in a single $`W_j`$ and an observed role.** We also have the product bound (3) with its $`o(1)`$ error in this case. We prove this separately in §4.

## 4. An observed layer against a planar part

Use one fixed enlarged presentation window containing every index needed for the smooth approximation and all the observed labels. Take its absolute speeds, omitting zero. If along a subsequence $`\gg N`$ of these labels have rational representations in $`G_j`$ of subpower norm and denominator, [Planes, transfer §1](../rational-planes/transfer.md#1-lifting-a-presentation) lifts the whole layer after a subpower enlargement of the lengths. Here one sign retains positive density, so one can use the original signed rows by changing signs. The required offset subgroup need only contain the layer being used and may be taken to be generated by it. The labels are distinct on that layer on every fixed enlargement. The mixed theorem [Planes §3](../rational-planes/README.md#3-mixed-estimate) gives (3) directly, allowing the original containing election and arbitrary selections in the third role.

It therefore suffices to work when this enlarged window meets each subpower enlargement of $`G_j`$ in $`o(N)`$ labels, by further subsequences. For a grid-excluded selection as third role, the extension in §3 applies, using one sparse role and that selection as the two assigned roles. We are left with a full window or the complement of such a selection S, with common interval in that role.

Fix $`\eta>0`$ and $`\rho>0`$ small enough that all enlarged-window labels in $`G_j[N^{2\rho}]`$ number at most $`\eta N`$ eventually, by diagonalization. Let $`\epsilon_*`$ be a permitted size exponent in exterior case 3, taken below $`\rho`$ and below half the grid exponent of S when needed. We separate the slices into two types. Write the signed label on one fixed slice as

```math
v_0+\sum_{i=1}^d b_i j_i,\qquad |j_i|\le C L_i,
```

using only the polynomially long coordinates of [Windows](../centered-rank-two/windows.md).

On a first-type slice some grid $`a[1,N^{1+\epsilon_1}]`$ contains at least $`N^{1-\epsilon_1}`$ absolute labels of the enlarged slice, for $`\epsilon_1>0`$ fixed sufficiently small after $`\epsilon_*`$. The whole enlarged slice, after absolute values and omission of zero, then lies in some $`a_s[1,N^{1+\epsilon_*}]`$. Indeed take $`\epsilon_1`$ smaller than all positive side exponents. In each direction a fiber has $`L_i N^{-\epsilon_1-o(1)}`$ selected points. By the [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) there is $`q_i\le N^{\epsilon_1+o(1)}`$ for which all $`q_i k b_i`$, $`|k|\le2CL_i`$, are multiples of a of size at most $`a N^{1+2\epsilon_1+o(1)}`$. Using a selected point as origin and $`q=\prod_i q_i`$ shows that $`q v`$ is a multiple of a of size at most $`a N^{1+(d+2)\epsilon_1+o(1)}`$ throughout the slice. Thus $`a_s=a/(a,q)`$ works for sufficiently small $`\epsilon_1`$. The upper bound $`a_s\le N^{1/3+o(1)}`$ follows since the full slice has $`N^{1-o(1)}`$ distinct absolute labels and speeds $`\le N^{4/3+o(1)}`$.

All other slices combined have a grid exclusion with exponent $`\epsilon_1/2`$, since there are only subpower many slices. Thus §3 with ordinary roles applies to the required third list on them. On the first-type slices the intersection with S is negligible by its grid exclusion and the choice of $`\epsilon_*`$. Hence it suffices to use all positive labels there, increasing the proposed product by $`o(1)`$. Where $`a_s[1,N]`$ has a lift into $`G_j`$ at tolerance $`N^\rho`$, all labels of that slice are in $`G_j[N^{2\rho}]`$. They cost $`O(\eta)`$ by the pair cap.

For the other first-type slices use exterior case 3 in aggregate with the same assigned $`G_j`$ on both sparse roles. This yields the required product bound on sending its prescribed error and $`\eta`$ to zero. The enlarged window may be a fixed rectangular box throughout, chosen before these tolerances, since all smooth approximations to the original window can be supported in it.

## 5. The three conclusions

For (3) separate the two W roles by the fixed parts of §3. For both roles in a single planar part use §4. For the other products a grid-excluded selection in the third role is already ordinary. For a full window or a complement, prescribe an arbitrarily small error at each of these finitely many products. Choose a common small grid length exponent $`\epsilon_*`$ allowed for observed roles in §3 at those prescribed errors, also below half the grid exponent of S when applicable. Split the full window into the two types of slices of §4, taking $`\epsilon_1`$ sufficiently small for this $`\epsilon_*`$. Use the observed estimates of §3 on the first type, where all positive labels can be used as in §4. Use the ordinary estimates on the second type at its fixed grid exponent $`\epsilon_1/2`$. The only additional error beyond the prescribed errors is $`O(\beta_K)`$ for the two-tail contribution, whose constant comes from the original pointwise pair cap and is independent of these exponents. The products of means on disjoint pieces add to the full product. Send the prescribed errors to zero at fixed K, and then K to infinity, or take the final K if the process stopped. This proves (3).

For (1) give each ordered triple of distinct winners score $`\min(1,k/(X_q-2))`$ when $`X_q\ge3`$. This has pair caps k. Split according to all three labels. Any product meeting at least two parts uses the earliest and one later part as the first case of §3 with three ordinary roles. Its cost is at most the product of the original winner means in those parts, plus $`o(1)`$. The product with all roles in the tail has the same bound with extra $`O_k(\beta_K)`$, with constant also depending on q and the list size bound. Within one assigned part $`W_j`$ use the centered raw estimate [Planes §2](../rational-planes/README.md#2-centered-estimate) with radius parameter $`1/q`$. This costs at most $`(2|W_j|/(qN))^3+o(1)`$, since the scores satisfy the raw requirements. Replacing all other winner means by their raw bounds gives (1).

For (2) write $`m_j`$ for the limit of the mean on $`W_j`$ with the election in W, and $`w_j=\lim2|W_j|/N`$, taking subsequences as needed. The same $`m_j`$ holds for the local election by §2. The score with all labels from $`W_j`$ is bounded pointwise after summing by the capped expression at its **local** count. Indeed first use that the total count dominates the number of its winners in $`W_j`$, then that this number is no larger than the local count, and use that the capped expression is nondecreasing. Therefore by (1) on that part and by [Planes (4)](../rational-planes/README.md#2-centered-estimate) its upper limit is at most

```math
U_j=\min(w_j^3,w_j^3-6(m_j-1)(w_j-m_j)).
```

For all other products retain the winner means as in (1). Thus the upper limit in (2) is at most

```math
m^3+\sum_{j\le K}(U_j-m_j^3)+O_k(\beta_K).
```

Write $`r_j=w_j-m_j`$, $`r=w-m`$. We have $`\sum_{j\le K} r_j\le r`$, and

```math
U_j-m_j^3
  = r_j\big(3+3(m_j-1)_+^2+3m_j r_j+r_j^2\big)
  \quad\text{if }m_j\ge1,
```

with the right side an upper bound for $`m_j\le1`$ since $`3m_j^2\le3`$. As $`1\le m`$ and $`m_j\le m`$, summing gives an upper bound of $`r(3+3(m-1)^2+3mr+r^2)`$ for the correction, which is $`w^3-m^3-6(m-1)r`$. Sending K to the limit proves (2).
