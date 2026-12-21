# Two uses of the path products

[Main results and proof index](README.md)

Here we finish [Regularity (4)](regular.md#2-a-band-and-the-recovery-question). We work with the divided integer labels and graph of [Regularity §3](regular.md#3-freezing-and-paths), in one order of the roles. In particular the weight lower bound before constructing paths is $`N^2 H^{-o(1)}`$, the total weight through each starting pair is at most one, $`H=e^T=P^{o(1)}`$, and all labels are at most $`NP^{1+o(1)}`$.

## 1. The determinant test

We verify the criterion in [Growing §1](growing.md#1-statement). Clear the two individual denominators in a pair, splitting into subpower many products. Orient the pair with a row u of two nonzero entries first, allowing a union of both choices. For a common box of lengths $`I,J\ge1`$, write $`L=IJ\le NP^{o(1)}`$ and $`\|u\|=\max(|u_1|/I,|u_2|/J)`$. The number of such u with

```math
(u_1,u_2)>P^{1/10}\quad\text{or}\quad
\|u\|<P^{-1/10}
```

is $`O(LP^{-1/10})`$. Indeed sum $`4L/q^2`$ over common divisors $`q>P^{1/10}`$ and count the nonzero entries in the smaller box. For any remaining u and fixed determinant the other possible integral rows differ by multiples of the primitive vector $`u/(u_1,u_2)`$, of norm at least $`P^{-1/5}`$. There are $`O(P^{1/5})`$ possibilities. The determinant has magnitude $`O(L)`$. Apply [Regularity (1)–(2)](regular.md#1-typical-labels-and-pairs) to its nonzero values with $`A=10`$. For each product, only $`O(L^2P^{-1/10})`$ pairs need removal. All numerator multipliers of size $`P^{o(1)}`$ can increase the truncated divisor count by at most $`P^{o(1)}`$, and reducing a fraction cannot increase it. This proves (4) of Growing.

## 2. An exact equation at the anchor

Suppose the rational values in (3) of Growing are available at this anchor position on the selected graph. We only need the divisor test (4) there on the starting side. Take any occupied starting copy where this test holds, which exists by the weight lower bound and the bound of one at each pair. Let $`v_0,\ldots,v_m`$ be a path from it with successive factors $`F_0,\ldots,F_m`$. Use $`\beta=1`$ in Regularity §3. Write $`n_v=t_v/(x,v)`$. Each edge satisfies

```math
b'n_y+c'n_z=\frac{b t_y+c t_z}{g u_y u_z}=0.
```

Thus by telescoping the rational equalities, with $`m`$ even,

```math
S F_0 M_{v_0} t_{v_0}=R F_m M_{v_m} t_{v_m}.
```

Here $`M_v=x/(x,v)`$ and S and R are the departing and arriving products. Divide by $`M_*`$, clear the two denominators and use (5)–(6) of Regularity to get

```math
\frac{R}{(S,R)}
\ \bigm|\ F_0\frac{M_{v_0}}{M_*}
\operatorname{num}(t_{v_0})\operatorname{den}(t_{v_m}).
```

All prime factors of R are $`\le P^{20}`$. The divisor test at the start and the subpower bounds on all the other factors, including $`(S,R)`$, allow only $`P^{o(1)}`$ different R even when the endpoint varies. Each costs at most $`P^{-1+o(1)}`$ weight, contradicting the lower bound $`P^{-o(1)}`$ from this copy. This proves the required recovery in the first hypothesis of Growing.

## 3. Equations with shorter coefficients

For the second hypothesis of Growing the divided labels at a position are the original numerators multiplied by a common integer $`c_i\le D^3`$. Ordinary grid exclusion passes to these labels. Indeed the pullback of $`a[1,L]`$ consists of multiples of $`a/(a,c_i)`$ with indices at most L. Grid steps are multiplied by $`c_i`$. For (5) of Growing, a translate at the multiplied grid step $`c_i a`$ pulls back in role j to a progression with step $`c_i a/(c_i a,c_j)`$. This is in subpower many translates at a, with index lengths increased by at most a subpower factor. Hence a fixed smaller exponent in that condition survives.

For **any** $`N^2P^{-o(1)}`$ distinct occupied starting pairs take one occupied copy at each. Keep a common dyadic band for $`M_{v_0}`$, still with $`N^2 P^{-o(1)}`$ pairs. We have

```math
M_{v_0}=NP^{\alpha+o(1)},\qquad
\lambda\le\alpha\le1
```

after taking a subsequence, by pair heights, comparability within $`H^4`$, and the label upper bound. Thus there were only $`O(1+\log P)`$ bands. Choose small fixed $`\tau_0>0`$ as below and take $`\beta=\alpha/(1+\tau_0)`$ in Regularity §3. The chosen paths over all these starts have weight at least $`N^2P^{-o(1)}`$.

This time set $`n_v=v/(x,v)`$. At an edge, $`M_*`$ divides $`x/(g u_yu_z)`$ since $`M_y=x/(g u_z)`$, $`M_z=x/(g u_y)`$ and $`u_y,u_z`$ are coprime. Hence $`b'n_y+c'n_z\equiv0\bmod M_*`$ by the original relation. Inductively

```math
S F_0 n_{v_0}-R F_m n_{v_m}=C M_*
```

for integral C. For this induction multiply the previous congruence by the next departing residual and substitute the next edge congruence on the right, switching sign at each step. No factor is cancelled modulo $`M_*`$. Put

```math
A_1=-C,\qquad A_2=S F_0 M_{v_0}/M_*,
  \qquad A_3=-R F_m M_{v_m}/M_*.
```

As in [Freeze-short §5](../filtered-winners/freeze-short.md#5-producing-equations-at-the-endpoints), these give

```math
A_1 x+A_2 v_0+A_3 v_m=0,\qquad
|A_i|\le P^{\beta+o(1)},\qquad (A_2,A_3)\le P^{o(1)},\qquad
A_2A_3\ne0. \tag{1}
```

Indeed $`M_v/M_*`$ is subpower and $`n_v`$ is within $`H^4`$ of $`M_v`$ in ratio for every neighbor. When $`C=0`$ the divisor $`|A_3|/(A_2,A_3)`$ of $`v_0`$ has only $`P^{o(1)}`$ choices by Regularity (2). Consequently $`A_3`$ and then its signed divisor R have only $`P^{o(1)}`$ choices. This costs at most $`P^{-\beta+o(1)}`$ per start. Discard these paths. Each specific record $`(x,v_0,v_m,A_1,A_2,A_3)`$ also has weight at most $`P^{-\beta+o(1)}`$ by $`R\mid A_3`$ and the unique starting copy.

Fix $`g'=(x,v_0,v_m)`$. Then

```math
x/g'=[M_{v_0},M_{v_m}]=NP^{\alpha+o(1)}
```

by (5) of Regularity. The divided labels at both endpoints are comparable to this up to $`H^4`$. In particular $`g'\le P^{1+o(1)}`$. For $`q\le P^2`$ let $`n_q`$ be the number of labels in all three lists divisible by q. By Regularity (2), $`\sum_{q\le P^2} n_q\le NP^{o(1)}`$. The weight for a given $`g'`$ is at most $`n_{g'}^2`$ by the bound of one per start. For sufficiently slowly decreasing $`\eta>0`$ the total where $`n_{g'}<NP^{-\eta}`$ is negligible relative to our lower bound, by summing $`NP^{-\eta}n_{g'}`$. There remain subpower many choices. Fix one $`g'`$ and three dyadic bands for the labels divided by $`g'`$, still keeping weight $`N^2P^{-o(1)}`$. In each grid position of the records fix the assigned piece, allowing different pieces at the two endpoints. This costs another subpower.

Each of the three roles in the records now uses $`NP^{-o(1)}`$ labels. For x and the initial endpoint this follows from the bound per starting pair. For the final endpoint read walks backwards, dropping all restrictions. The first sum of weights over incident edges across all copies of $`(x,v_m)`$ is at most one by unique assignment, and later steps from each copy have the same bound. This proves the corresponding bound at each final pair.

Division by $`g'`$ makes the three labels primitive. By the record estimate there are at least $`N^2 X^{1-o(1)}`$ distinct records with these labels and the original coefficients, where

```math
X=P^{\beta+o(1)}\ge\max|A_i|,\qquad
v_i/g'\in(N h_i/2,N h_i],\qquad h_i=X^{1+\tau_0+o(1)}. \tag{2}
```

All $`A_i\ne0`$ and their common gcd is subpower by (1). We may take the lists in these bands to consist only of the labels used.

## 4. Applying the shorter equation estimates

After division by $`g'`$ the ordinary exclusion is inherited by multiplication back. In a grid of step a before division there are $`NP^{-o(1)}`$ labels divisible by $`g'`$, so $`g'/(a,g')=P^{o(1)}`$ by counting multiples. The new step $`a'=a/(a,g')`$ satisfies $`a'=h_i P^{o(1)}`$ by the band and distinctness. Each ordinary and grid pairing of §3 thus retains its translate exclusion with a fixed smaller exponent, since multiplication by $`g'`$ changes $`a'`$ to a subpower integral multiple of a. The first and last edges give the pairing condition for both endpoints, even if the assigned pieces differ. Two grid steps after division have reduced ratio height at least $`X^{\tau_0-o(1)}`$, since their gcd divides the gcd of two divided labels in a record, hence divides the opposite coefficient by primitivity.

The following cases each contradict (2).

1. One or both starting positions are grid roles.
2. Both starting positions are ordinary, and in one of the two starting lists restricted to the chosen pairs no centered box of rank at most two and volume $`\le NP^\epsilon`$ contains $`NP^{-\epsilon}`$ of its labels, for some fixed $`\epsilon>0`$.
3. Both starting positions are ordinary, restricted to assigned centered rank-two boxes of volume $`NP^{o(1)}`$ that fail compatibility at distortion $`P^\rho`$ for some fixed $`\rho>0`$. Use the rational compatibility of [Geometry §1](../near-linear-grid/geometry.md#1-boxes-grids-and-maps).

In case 2 the exclusion passes to the divided labels by multiplication back. In case 3 use [Geometry §4](../near-linear-grid/geometry.md#4-dividing-out-a-common-factor) with subpower relative to P. More explicitly, for each starting box take the lattice of representations giving multiples of $`g'`$, with each axis normalized by its length. There are $`NP^{-o(1)}`$ occupied points of bounded norm, spanning the plane by ordinary grid exclusion. A reduced basis has bounded lengths, and taking coordinate bounds comparable to the reciprocals of its orthogonalized lengths gives a new box containing these points. Its volume is comparable to the original volume divided by the index of the lattice. Hence the index is subpower. The basis matrix in the original integer coordinates and its inverse have subpower denominators and bounded or subpower distortion between these boxes, by the basis bounds and Cramer's rule. Dividing the new steps by $`g'`$ now gives integral boxes. Compatibility at subpower distortion in the new boxes would give the same in the old ones.

If $`\log N/\log P\to\infty`$, apply [the relative shorter count](../relative-exterior/README.md#3-shorter-equations) in configurations 3, 1 and 2 respectively with multiplier X. All positive gaps may be decreased by fixed amounts since $`\beta\ge\lambda/(1+\tau_0)>0`$. Any fixed sufficiently small $`\tau_0`$ works.

Otherwise pass to $`P=N^{\omega+o(1)}`$, $`0<\omega\le1/3`$. Apply [the shorter count with grids](../near-linear-pairs/growing.md#3-conclusion) in case 1 and [the ordinary shorter count](../near-linear-grid/shorter.md#1-conclusions) in cases 2–3. Choose the ordinary gap $`\kappa_0`$ in N sufficiently small compared to the inherited ordinary and translate exponents, $`\omega\lambda`$ and $`.01`$, then choose $`\tau_0`$ as in those estimates. Their required interval for the limiting size exponent holds since

```math
3(1+\tau_0)\le\lim\log_X N=(1+\tau_0)/(\omega\alpha)
  <200/\kappa_0.
```

In case 1 use the translate parameter smaller than both the inherited clearance and $`\tau_0/10`$ as there. In every case (2) contradicts the saving $`O(N^2 X^{1-c})`$ for some fixed $`c>0`$. For lists of $`O(N)`$ labels one can first split into a bounded number of lists of size at most N.

## 5. The remaining ordinary starting pairs

If both starting positions are ordinary, apply the concentration argument of [Growing §§3–4](../near-linear-grid/growing.md#3-concentrating-starts-on-compatible-pairs) to the weights of the graph in Regularity §3. We give details of the two scales here. For each sufficiently small fixed $`\epsilon>0`$ greedily split each starting list into disjoint pieces of size at least $`NP^{-\epsilon}`$ in centered boxes of volume $`\le NP^\epsilon`$ until the remainder has the exclusion in case 2. The boxes have rank two by the grid exclusion. Starts in either remainder have negligible fraction of the graph weight, since otherwise there are at least $`N^2 P^{-o(1)}`$ of those starts, each with weight at most one, contradicting case 2.

For each fixed $`\rho>0`$ and all sufficiently small fixed $`\epsilon>0`$, less than a quarter of the graph weight is eventually on pairs of pieces that fail compatibility at distortion $`P^\rho`$. Otherwise take $`\epsilon\to0`$ along a subsequence with such a failure. Fixing the pair of pieces costs only $`P^{2\epsilon+o(1)}`$ there, still allowing $`N^2P^{-o(1)}`$ distinct starts, contradicting case 3. By a slow diagonal choice retain edges of at least half the graph weight with each starting label assigned to a unique box and both boxes compatible at subpower distortion. This retains at least $`N^2H^{-o(1)}`$ weight. We did not fix one denominator or one pair of boxes at this last step.

Every occupied box has the kernel gap of [Geometry §1](../near-linear-grid/geometry.md#1-boxes-grids-and-maps) relative to P. Indeed for each box take a dyadic band $`[Y/2,Y]`$ of $`NP^{-o(1)}`$ assigned labels. One may use the union of the bands with $`N\le Y\le NP^{1+o(1)}`$, by ordinary exclusion at step one. For integer steps $`u_1,u_2`$ and lengths $`I,J`$, we have $`IJ=NP^{o(1)}`$. Also $`\max(|u_1|I,|u_2|J)\ge Y/4`$ and $`(u_1,u_2)\le (Y/N)P^{-\kappa'}`$ for a fixed inherited exponent $`\kappa'>0`$, by exclusion at the gcd. Thus every nonzero integral kernel vector has norm at least $`P^{\kappa'-o(1)}`$. Clearing boundedly many subpower denominators preserves uniqueness of subpower rational lifts.

Fix an anchor x. In its box use the assigned row X for x and the rational lift Y of each neighboring y by compatibility. Define the row of a neighboring z by

```math
Z=-(aX+bY)/c.
```

It has subpower norm and denominator. Uniqueness shows consistency over the retained edges at x. By pair heights neither Y nor Z is proportional to X, since any nonzero coordinate would then give ratio height $`\le NP^{o(1)}`$. Set $`t_y=\det(X,Y)`$ and $`t_z=\det(X,Z)`$. These satisfy Growing (3). For (4) use §1 on all the subpower many pairs of assigned boxes, choosing one compatibility matrix on each pair. Rows from distinct labels are distinct. Anchor rows with a zero coordinate occur on at most $`O(P^{o(1)}NP^{-\kappa'})`$ labels by ordinary exclusion at each step. They and the exceptional pairs in §1 cost negligible weight by the bound of one per start.

On this retained family repeat [Regularity §3](regular.md#3-freezing-and-paths), including the local copy pruning. The original low loads remain low after restriction. The rational values are consistent under all further pruning. Now §2 gives the contradiction. This proves Regularity (4) for this order and hence for every order, completing the argument.
