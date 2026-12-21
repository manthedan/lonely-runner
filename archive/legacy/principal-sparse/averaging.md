# Averages at a marked point

[Main results and proof index](README.md)

Fix one primitive decomposition and use the marked incidence measures of [Position and residue](marginal.md#1-primitive-incidences). We keep the position $`w=(A j,z)`$, layer $`k`$, residue $`\eta`$ and the original mark $`\chi_N(j)`$. We work either with the multiplier $`f_N`$ or with the constant one.

## 1. What has to be averaged

Fix a principal level $`m`$ for a continuous test $`G`$ of the position, residue and uncolored observations. Use compact position support, away from the origin in the homogeneous layer. One can start with compact frame support and then use bounded continuous tests by exhaustion. We describe the function $`\bar G`$ of position, residue and static data that will replace $`G`$.

* If the incidence is in a moving factor, average all active columns of the static factors over their tori. Then average the moving factors using the Haar primitive incidence fiber in the given factor at the prescribed position and residue, and ordinary independent Haar measures in the other moving factors. We use [the fiber description](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit).
* If the incidence is in a static factor, its layer must involve an active column. Indeed otherwise $`|v_0|/B\to0`$ uniformly on bounded horizontal positions, impossible for the marked labels. Use a fixed unimodular change among the active columns in this factor making the active layer coefficients $`(l_0,0,\ldots,0)`$ for an integer $`l_0\ge1`$. In this case use residue $`\eta\bmod m_0`$ and static data at level $`m_0=l_0m`$. The first active column, called the distinguished column, is determined at level $`m`$ by these data and the point. Average the other active columns over their tori and all moving factors over their ordinary Haar measures.

To check the determination in the second case, take a local linear frame $`L_0`$ at level $`m_0`$ and lifts $`Y_0`$ of the inactive columns at that level. If their layer coefficients are $`k_0`$, the distinguished column at level $`m`$ is

```math
Y_1=(w-L_0\eta-Y_0 k_0)/l_0
\pmod{m\Lambda}. \tag{12}
```

Here $`\eta`$ in the formula is any integral representative of the linear and vertical coordinates. At finite $`N`$ this follows by changing the original frame by an element of the principal kernel at level $`m_0`$. The base coefficients then still agree with $`(j,n)`$ modulo $`m_0`$, including the changes from inactive column lifts. Changing representatives in (12) changes the result only by $`m\Lambda`$. Hence the formula passes to the limiting incidence and is continuous in local frames. In the moving case set $`m_0=m`$ and keep $`\eta`$ at level $`m`$.

Call every active column except the distinguished one free. In the moving case they are all free. The [next chapter](offsets.md) shows that replacing the test by its average over the free columns has no effect on the limiting marked integral, even with the multiplier $`f_N`$. We show here how to average over the moving factors after that replacement.

## 2. A prime identity

Write $`I_N(G)`$ for the integral with respect to the marked primitive incidence measure, including the multiplier $`f_N(t)`$. The same notation with $`f_N=1`$ will also be used. Let $`l`$ be the gcd of the components of $`k`$ for a nonzero layer, and one on the zero layer. Choose primes $`p\equiv1\pmod{l m_0}`$ throughout. This includes the congruence required for the nonzero-layer mixing in [Incidence §3](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber). Let $`J_p=\operatorname{diag}(I_d,p)`$ in the factor with the point. At each original point evaluate the test at the transformed observations at time $`pt`$, with position $`J_p w`$, old residue unchanged and multiplier $`f_N(pt)`$. Set the result to zero if the transformed point ceases to be primitive. Denote this integral at the original time by $`I_{N,p}(G)`$. The original mark $`\chi_N(j)`$ is unchanged. With $`H_P=\sum_{p\le P}1/p`$ on the allowed primes,

```math
\left|I_N(G)-\frac1{H_P}\sum_{p\le P} I_{N,p}(G)\right|
  \ll_G H_P^{-1/2}. \tag{13}
```

Here $`P`$ is fixed first, $`N`$ sufficiently large, and $`H_P\to\infty`$ by Dirichlet's theorem as in [the unweighted calculation](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence). We detail the change of variables because the multiplier is an extra observation at the target.

For each marked $`j`$ let $`v_0`$ be its row speed. At a given target vertical integer $`n\bmod T_N v_0`$, since $`p\mid T_N`$ for large $`N`$, the map $`t\mapsto pt`$ modulo $`T_N`$ gives $`p`$ preimages if $`p\mid n`$, and none otherwise. Each preimage of a primitive target is primitive, since a divisor of $`j,k`$ divides $`v_0`$ and the changed vertical integer is multiplied by $`p`$ up to a multiple of $`T_N v_0`$. The height Jacobian gives $`1/p`$. The old residues are preserved, and the multiplier has exactly its target value. Thus the discrepancy per target integer is controlled by the absolute value of

```math
H_P^{-1}\sum_{p\le P}(\mathbf1_{p\mid n}-1/p).
```

After discarding primitivity in this upper bound, averaging over all target integers gives at most $`H_P^{-1/2}`$ by the Chinese remainder theorem and Cauchy–Schwarz. There are $`O(N)`$ marked columns $`j`$, each giving weight $`O_G(1/N)`$ before the discrepancy, proving (13).

## 3. Averaging over moving factors

Suppose all free active columns have been averaged out. In the static incidence case substitute (12). By continuous approximation it suffices to work with products

```math
a_0(w,\eta,\mathcal D)\,b_0(w,\eta,\text{moving observations}).
```

Only fixed levels of $`\mathcal D`$ are used. The notation for $`b_0`$ includes the chosen primitive point if the incidence is moving. Indeed after the substitution the coordinates of the two groups of observations are separate apart from $`w,\eta`$. On compact charts finite sums of products are dense by the algebra of continuous functions separating points. Cutoffs and the unmarked incidence bound justify exhaustion. The same approximation applies to the indicated fiber averages by integration under the unmarked product law. All tests have bounded position support.

Subtract from $`b_0`$ its average at the prescribed position and residue as in §1. We prove that the resulting centered integral is zero in the limit. The centered test remains bounded with bounded position support, although its support in frames need no longer be compact. The fiber averages of compact continuous tests are continuous in position charts, as recalled in [Incidence §4](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence).

At a new prime the transformed observations in a moving factor use the extra line attached to the vertical direction modulo $`p`$. In the Haar model these lines are independent uniform lines at the different primes and factors, given the old data. For an incidence in a moving factor, the same holds on summing over unmarked primitive points in the old frame. Both the choice of each point and its residue are already data in that frame. In a static incidence the preservation of primitivity at the target is automatic since $`p`$ does not divide the layer content.

At fixed $`p`$, split the transformed centered moving test into its conditional mean over the new moving lines and its difference from that mean. For the conditional mean, take absolute values and discard the marks and the bounded other multipliers at the cost of their sup norms. In upper limit this gives the corresponding unmarked Haar incidence integral. The prime operations are continuous on local frames at the needed levels, and full point counts on compact position windows are uniformly integrable. We claim that this costs $`o(1/p)`$ as $`p`$ increases.

Indeed for a moving incidence the conditional mean of a centered test tends to zero in $`L^2`$ of the source incidence fiber, for each fixed target position $`(x,z')`$ and residue, by [Incidence §3](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber) and [§6](../progressions/incidence.md#6-other-independent-observation-factors). For a static incidence we just need the ordinary Haar mixing of the moving prime correspondences, [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). The product assertion follows by approximation with products and contraction. Integrate the resulting bounded $`o(1)`$ over target positions with $`z'=p z`$, giving the factor $`1/p`$. If there are no moving factors in a static incidence, the centered term is already zero.

For the difference from the conditional mean, sum at each source point over a dyadic block $`Q\le p<2Q`$, possibly partial. Take the absolute value of this sum before dropping the mark $`\chi_N(j)`$. Only positions with $`|z|\le K/Q`$ contribute for a fixed $`K`$. For this fixed block the unmarked bound passes to the joint limit of all the required observations and $`f_N(pt)`$ by uniform integrability, exactly as for the mean. Conditional on the static data at all the needed levels, the indicators, the old moving data and the given unmarked point, the new moving lines are still independent and uniform by [the local flow](flow.md#3-the-static-coordinates). The multiplier

```math
f_p\,a_0(J_p w,\eta,\mathcal D\text{ transformed at }p)
```

is fixed under this conditioning. The transformed static data use no moving lines. The differences are therefore conditionally centered independent bounded variables, so the conditional expected absolute value of their sum with these multipliers is $`O_G(\sqrt Q)`$. The unmarked incidence mass of the source window is $`O_G(1/Q)`$. The cost per block is $`O_G(Q^{-1/2})`$, summable.

Use (13), taking $`N\to\infty`$ for each fixed cutoff before letting the cutoff increase. The centered moving test contributes zero. Together with the [free-column calculation](offsets.md), this reduces the marked integral to the test $`\bar G(w,\eta,\mathcal D)`$ described in §1.
