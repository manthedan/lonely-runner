# Grids, translates and planar parts

[Main results and proof index](README.md)

Use the normalized labels of [Classes](classes.md) and write P for the relative parameter H there. Thus subpower means $`P^{o(1)}`$. Let V combine all the labels in the current problem, and use the numerator $`a_v`$ in every structural test. Its multiplicity in V is subpower. We can assume distinct physical labels even across W and the observed list in the mixed problem, up to an $`o(N)`$ deletion. Indeed the observed box has difference set of size $`O(N)`$, so any $`\gg N`$ labels in it would have additive energy $`\gg N^3`$ by Cauchy–Schwarz.

Fix $`\varepsilon>0`$. Use the maximal classes of W and the observed-list conclusion of Classes §3, with passage to subsequences throughout. Keep a fixed finite number of classes, omitting at most $`(\varepsilon+o(1))N`$ W labels from the remaining classes. If the observation is at a class of its own include that step too, identifying it with any compatible fixed step as in that chapter. We may include the matching W class as an additional fixed class if necessary. Denote the resulting lists by $`A_i`$ with corresponding steps $`b_i`$, and the remaining labels by D. Indices of retained fixed classes may be reordered. For each $`A_i`$ keep the partition into the common-divisor part $`T_i`$ and the diffuse part, including any observed labels there in $`T_i`$.

By Classes §§1–3 the list D is separated in measure from itself, the different fixed classes are separated in measure from one another and from D, and their steps have pairwise reduced heights at least $`P^\theta`$ for some fixed $`\theta>0`$. Recall that separation in measure means $`o(N^2)`$ pairs at every threshold $`NP^{o(1)}`$. The cross assertions follow also directly from the inverse in that chapter on the union. Each fixed class meets the remainder at its own step in $`o(N)`$ labels even after subpower enlargement. These facts hold after further restrictions.

## 1. A separated grid list and ordinary labels

As in [the grid splitting](../near-linear-pairs/aggregation.md#2-separating-grid-pieces-from-other-labels), split D into B on subpower many grids of length $`NP^{o(1)}`$ and an ordinary list O satisfying the fixed grid exclusion in [Exterior §1](exterior.md#1-the-configurations), up to at most $`\varepsilon N`$ further deletions. Indeed maximize the limiting relative size on such a union by diagonalization. In the remainder at each small fixed $`\kappa>0`$ take disjoint pieces of size at least $`NP^{-\kappa}`$ on grids of length $`NP^\kappa`$ until none remain. There are $`O(P^\kappa)`$ pieces. If this exceeded the allowance infinitely often for every small $`\kappa`$, choosing $`\kappa\downarrow0`$ would contradict maximality. Use label counts including multiplicities here and below.

We record the pair omission for the steps a assigned to B. At any prescribed tolerance $`\delta>0`$, some fixed $`\theta'>0`$ ensures that for any step b the total number of assigned labels at steps a with $`H(a,b)\le P^{\theta'}`$ is at most $`\delta N`$ eventually. Otherwise take the exponent decreasing to zero, and those labels would have pairwise heights at most $`NP^{o(1)}`$, contradicting separation.

For each assigned step a let $`D_a`$ be the union of all intersections of O with translates of $`a[-NP^\rho,NP^\rho]`$ containing at least $`NP^{-\rho}`$ labels, with $`0<\rho<\theta'/10`$. Each $`D_a`$ lies in $`O(P^\rho)`$ translates with triple radius, using a maximal disjoint family of qualifying progressions. For two steps a,b with $`H(a,b)>P^{\theta'}`$ each pair of enlarged translates intersects in $`O(1+NP^{\rho-\theta'})`$ distinct integers by lcm spacing. Hence all such intersections over steps contain in total $`o(N)`$ labels, including subpower multiplicities since $`P\le N^{1/3+o(1)}`$. Each other label has offending steps of pairwise heights $`\le P^{\theta'}`$. Omitting all its pairs with B at those steps costs at most $`\delta N`$ pairs. The remaining products have the translate exclusion against B, on the union of partners paired with each piece, at total omission $`O(\delta N^2)+o(N^2)`$.

For the fixed steps $`b_i`$ split O into $`L_i`$ aligned at $`b_i`$ as in Exterior §1, and $`L_0`$ with translate exclusion against every fixed step. Each $`L_i`$ also has translate exclusion at every other fixed step. The cost is at most $`\varepsilon N`$ more deletions. Indeed extract successively a maximal limiting portion in subpower many translates at each fixed step, just as in the grid splitting. A fixed translate gap in the final remainder follows by the same greedy test with a share of the allowance per step. At a different step the lcm spacing bound and the subpower multiplicity give the gap directly on each $`L_i`$.

## 2. Planes at each fixed step

Fix $`i>0`$, $`b=b_i`$. On $`L_i`$ take maximal parts in

```math
C_u(D')=\{(p u+r b)/d:\quad
|p|,d\le D',\quad d\ge1,\quad |r|\le ND',\
p,r,d\in\mathbb Z\},
```

where $`D'`$ is subpower and u a positive integer. These are rational enlargements of centered boxes with steps $`(u,b)`$ and lengths $`(1,N)`$. In succession extract a part of largest positive limiting size divided by N over all further subsequences, stopping if the supremum is zero. Call the parts $`W_{ij}`$, with center $`u_{ij}`$, allowing both W and observed labels in such a part. We may require $`p\ne0`$ because $`p=0`$ gives only subpower many grids of length $`NP^{o(1)}`$. Solving the equation at any of the other labels for u permits that label's numerator as the new center at a subpower cost, so all $`u_{ij}\le NP^{1+o(1)}`$. Positive suprema are attained by a diagonal selection. For an infinite extraction retain all fixed stages by diagonalization. Write $`R_{ij}`$ for the remainder after j parts and $`\beta_{ij}`$ for the largest limiting relative size available in it, zero at termination. Then $`\beta_{ij}\to0`$ as j increases by summability, or is zero at the last stage.

For any fixed J reached and $`\delta>0`$, some $`\sigma>0`$ gives eventually

```math
\begin{split}
\#\{v\in R_{ij}:a_v\in C_{u_{ij}}(P^\sigma)\}&\le\delta N
  \quad(1\le j\le J),\\
  \sup_u\#\{v\in R_{iJ}:a_v\in C_u(P^\sigma)\}
&\le(\beta_{iJ}+\delta)N.
\end{split} \tag{1}
```

Otherwise let $`\sigma\downarrow0`$ and contradict the respective maximality assertions. The same negligible intersection at each fixed $`u_{ij}`$ with subpower allowances holds for all ordinary labels outside $`L_i`$. Indeed $`C_u(P^{o(1)})`$ is contained in subpower many translates at b, by splitting indices modulo d, so use their translate exclusion.

At each fixed part, set $`g=(u_{ij},b)`$, $`A=u_{ij}/g`$, $`B=b/g`$. The assigned rows divided also by $`d_v`$ give the representation in [Planes §1](planes.md#1-data-and-conclusions), shifted by $`p\ne0`$. The entire class $`A_i`$ has axis rows there, with subpower denominators and long coordinates of magnitude $`\le NP^{o(1)}`$. Enlarge both lengths by subpowers as needed. The lower bound of Planes (1) holds with some fixed exponent. Indeed if $`\max(u_{ij},Nb)/(Ng)\le P^{\kappa/2}`$, all assigned numerators at any one row denominator d lie on the grid of step $`g/(g,d)`$ and length $`\le NP^{\kappa/2+o(1)}`$, contradicting the ordinary exclusion at $`\kappa`$ since there are subpower many denominators. The upper bounds follow from the bounds on the center and step.

Choose fixed truncations $`J_i`$ so that $`\sum_i\beta_{iJ_i}\le\varepsilon`$, and write

```math
O_0=L_0\sqcup\bigsqcup_i R_{iJ_i}.
```

Order the finitely many retained $`W_{ij}`$ in increasing j for each i and arbitrarily between steps. Each such part's rational box at any subpower enlargement meets the union of later ordinary parts, including $`O_0`$, in $`o(N)`$ labels.

## 3. The other ordinary labels

Apply the same maximal-part procedure on $`O_0`$, allowing any centered box with two integer steps and volume $`\le NP^{o(1)}`$. The enlargement $`B[D']`$ of a box B means rational rows of normalized norm and common denominator per row at most $`D'`$ as in [Exterior §1](exterior.md#1-the-configurations). Use subpower $`D'`$. Retain finitely many parts $`W_j'`$ in boxes $`B_j`$, with remainders $`R_j'`$ and last remainder R of maximal remaining relative size $`\beta\le\varepsilon`$. As in (1) for each $`\delta>0`$ some $`\sigma>0`$ gives

```math
\begin{split}
\#\{v\in R_j':a_v\in B_j[P^\sigma]\} &\le \delta N,\\
  \sup_{B:\ \operatorname{vol}B\le NP^\sigma}
\#\{v\in R:a_v\in B[P^\sigma]\} &\le(\beta+\delta)N.
\end{split} \tag{2}
```

The procedure and (2) follow by the same diagonal argument, now including the exponent in the volume bound. Append these parts in order after the $`W_{ij}`$, with R last. Again each retained box enlarged by any subpower meets the union of later ordinary parts in $`o(N)`$ labels.

Each fixed $`W_j'`$ also satisfies Planes (1), after enlarging the shorter and longer lengths by subpowers and omitting $`o(N)`$ labels on the longer axis by ordinary exclusion. Here are the bounds on the actual steps $`(u_1,u_2)`$ of $`B_j`$ with lengths $`M_1,M_2`$. Fix a common denominator of the assigned rows retaining $`NP^{-o(1)}`$ labels, and multiply by it to get an occupied integral box of volume $`\le NP^{o(1)}`$ with these same steps. It has at least $`NP^{-o(1)}`$ distinct values by the subpower multiplicity. Thus $`M_1M_2=NP^{o(1)}`$. Both steps are nonzero by ordinary exclusion. For each length at least a fixed positive power of P, a fiber has $`M_iP^{-o(1)}`$ distinct indices. Its extreme points give $`|u_i|M_i\le NP^{1+o(1)}`$ by the numerator bound. When a length is subpower, an occupied nonzero index there exists by the exclusion at the other step. The bound on the other term gives the same estimate. These cases suffice after subsequences. Taking $`g=(u_1,u_2)`$ the bound $`\max_i|u_i|M_i/(Ng)\ge P^{\kappa/2}`$ follows as in §2 from ordinary exclusion. We can also take $`g\le P^{1+o(1)}`$ by the number of distinct multiples after clearing denominators. Use absolute steps by reflecting coordinates. Dividing the assigned rows by the additional $`d_v`$ now gives the required representation of physical labels.

## 4. Election changes

In the centered problem elect internally on all remaining W labels after the deletions. Upon restricting further to a retained ordinary plane part, the change of its winning mean tends to zero. The same holds on each fixed class and on its common-divisor part by [Class moments](class-moments.md), and hence on the union of a retained aligned part with its corresponding axis class.

Indeed at a center lost by a label v to a smaller label u, the reduced numerator of $`v/u`$ divides $`m_v`$. On all but negligible winning length we have $`(a_v,m_v)\le \exp((\log\log P)^3)`$ by [Lifts §5](lifts.md#5-election-losses-between-denominator-ranges). Since

```math
\frac{v}{(v,u)}
  =\frac{a_v}{(a_v,a_u)}\frac{d_u}{(d_v,d_u)},
```

the reduced numerator, and hence both entries of $`v/u`$, are subpower. The same holds for $`a_v/a_u`$. Loss to a competitor on B then forces v to lie on subpower many grids of length $`NP^{o(1)}`$, impossible for more than $`o(N)`$ ordinary labels by their grid exclusion. Between ordinary parts the later label must lie in the subpower enlargement of the earlier box, with $`o(N)`$ possibilities by §§2–3. If the competitor belongs to this negligible set, charge the lost internal winners to its hits, one distinct hit for each lost center. Loss between a fixed class and any outside list is negligible by Class moments, also when taking only a sublist of either side. This proves the claim.
