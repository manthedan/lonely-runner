# Pair estimates and the geometric reduction

[Theorem](README.md) · [Transfer](transfer.md)

All interval endpoints lie in a fixed bounded range. We may round outward to a fixed fine mesh and split each list according to the rounded interval. This leaves fixed intervals in each product of sublists. In the comparison (2), an enlargement by $`\eta`$ at either end changes a single mean by $`O(\eta/N)`$ and the contribution of any one pair by $`O(\eta/N^2)`$. Indeed the pair count below is unchanged in order, and a new intersection has additional length at most $`O(\eta/(N^2 H))`$ per branch. We send the mesh to zero last.

## 1. Costs at a fixed pair

Consider any pair $`x,y`$ in two positions. Write $`D=(x,y)`$. A hit pair at distinct centers has a nonzero integer displacement

```math
l=(x n_y-y n_x)/D,\qquad |l|\ll H/D.
```

There are $`D`$ branches per displacement in a period, each costing $`O(1/(N^2H))`$ in time. This follows by adding multiples of $`(x/D,y/D)`$ to a solution. Thus the pair costs $`O(1/N^2)`$, also when $`x=y`$, in which case there are no distinct centers for large $`N`$.

A requirement $`d\mid n_x`$, $`d\mid x`$ reduces the upper bound to $`O(1/(dN^2))`$. Indeed $`d_0=(d,x/D)`$ must divide $`l`$. There are $`O(H/(D d_0))`$ such nonzero displacements, and at each there are at most $`D d_0/d`$ branches by the linear congruence. This estimate needs no restriction on $`D`$.

Take a sufficiently large subpower $`B`$ of $`H`$, for instance more than $`\log H`$ times the twentieth power of the maximal divisor count of the labels. Discard scores at hits with $`(v,n)>B`$, with total expected cost $`o(1)`$ by the preceding estimate, the divisor bound and the bound on completions of any pair. For later use write

```math
\sqrt{F_v(n)}=\sum_{e\mid(v,n)} b_{v,e},\qquad
\widetilde F_v(n)=
  \left(\sum_{\substack{e\mid(v,n)\\e\le B}} b_{v,e}\right)^2
  =\sum_{\substack{d\mid(v,n)\\d\le B^2}} c_{v,d}. \tag{4}
```

Möbius inversion and taking least common multiples give absolute coefficient sum at most $`\tau(v)^4`$ for the squared mask. It is nonnegative and agrees on retained hits. The difference from the full expansion uses only $`d>B`$. Replacing the masks by (4) thus changes each pair mean by $`o(1/N^2)`$ uniformly, using the numerator bound above even if the other mask is bounded just by its absolute coefficient sum. It changes the single means by $`o(1/N)`$.

For $`D\lesssim1`$ uniformly we have

```math
P(x,y)=m_xm_y+o(1/N^2). \tag{5}
```

To see this, take terms $`d_1,d_2`$ of (4), thus using the labels $`x/d_1,y/d_2`$ and intervals $`I_x/d_1,I_y/d_2`$. Given the phase of the first divided label, the second is uniform on a translate of a grid of size at least $`x/(d_1D)`$. Hence the error in the pair probability allowing all centers is $`O(d_1 D/(Nx))`$. Coincident centers cost $`O(D/(N^2 H))`$ even before the divisibility requirements. The losses on restoring (4) are subpowers on both errors.

For the more general hypothesis in Corollary 2 use [marked pair correlation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). The proof there uses its small-height hypothesis only to discard bounded $`\max(x,y)/(DN)`$. The exceptional large-prime estimate on the union needs no such hypothesis, so one can use just the cross pairs, setting the other tests to zero, and split into boundedly many lists if necessary. For the two orientations of the displacement use as test the overlap of $`I_x/(Nx)`$ and a translate of $`I_y/(Ny)`$, normalized by $`2/(N\max(x,y))`$, with displacement measured in units of $`2/(N\min(x,y))`$. These tests have uniformly bounded support, supremum and variation. Their two integrals give the product of lengths after restoring the normalizations, by integration over all real translations. Thus the sum of the pair means has error $`o(1)`$ relative to the sum of the products, proving the corollary from (2).

## 2. Preliminary exclusions

We may omit $`o(N)`$ labels or $`o(N^2)`$ pairs at expected cost $`o(1)`$ by §1. The number of $`j`$ in the structural box for which $`b\mid s\cdot j`$ is

```math
O(N/b+L_1+L_2+1).
```

Indeed first require $`(s_1,b)\mid j_2`$ and then take one class for $`j_1`$ modulo $`b/(s_1,b)`$. By listing divisors of the other label we can therefore impose $`(x,z),(y,z)\le B`$. We may also discard $`j_z`$ on the axes or of content above $`B`$. The former cost $`O(L_1+L_2)`$ labels and the latter $`O(\sum_{b>B}N/b^2)`$ off the axes.

After the numerator restriction of §1 each center offers at most $`B`$ labels in each role since a label is the product of its numerator gcd and the reduced denominator of the center. Consequently the total score is at most a constant times $`B^2`$ times the square of the number of distinct centers in fixed enclosing intervals. This number has bounded moment of order $`5/2`$ by [the distinct-center bound](../distinct-tails/README.md#1-the-bound). A set of times of measure saving a fixed power can therefore be discarded at cost $`o(1)`$ by Hölder.

## 3. Large common divisors in the ordinary pair

Fix $`\delta>0`$. We bound the portion with $`D=(x,y)\ge H^\delta`$ by the corresponding sum in (2) plus $`o(1)`$. Use $`\nu=\delta/100`$. Call $`D`$ frequent if at least $`N H^{-\nu}`$ labels of $`X\cup Y`$ are multiples of $`D`$. There are $`\lesssim H^\nu`$ frequent divisors and $`\lesssim N^2 H^{-\nu}`$ pairs with infrequent gcd, by listing the divisors of each label. Omit the latter pairs.

For each frequent $`D`$ count all raw hit pairs with this gcd at different centers. When the count exceeds $`H^\nu`$ set all pair indicators for this $`D`$ to zero. Write $`B_{xy}(t)`$ for the clipped indicators. The probability that any clipping occurs is $`O(H^{-\nu})`$ since the sum of the raw counts has bounded mean. By §2 clipping costs $`o(1)`$ in expected retained scores.

Majorize these scores for fixed $`D`$ by

```math
\left(\sum_{(x,y)=D} B_{xy}(t)
\widetilde F_x(n_x)\widetilde F_y(n_y)\right) T_D(t),
```

where $`T_D`$ is the weighted hit count on $`z`$ with $`(D,z)\le B`$, retaining only $`(n_z,z)\le B`$. Expand (4) at $`x,y`$ and group by $`d_1,d_2`$. For each group the factor in parentheses with just those terms is bounded by $`\lesssim H^\nu`$ and measurable in $`D't\bmod 1`$, where

```math
D'=D/(D,d_1d_2).
```

Indeed the common clipping is invariant under translation by $`1/D`$, and on the contributing labels $`x/D',y/D'`$ are multiples of $`d_1,d_2`$, respectively. This follows by comparing prime exponents.

For every eligible $`z`$ we have $`D'/(D',z)\ge H^{\delta-o(1)}`$. These orders divide $`D'`$, so their distinct reciprocals sum to at most $`H^{-\delta+o(1)}`$. The weights in $`T_D`$ sum to at most $`B`$ per center. Divide by $`B`$, split into a bounded number of lists of size at most $`N`$, and apply [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) with exponent $`1/4`$. It gives

```math
\|\mathbb E[T_D\mid D't]-\mathbb E T_D\|_2\lesssim H^{-\delta/4}.
```

Thus we can replace $`T_D`$ by its mean in the integrals at total cost $`\lesssim H^{2\nu-\delta/4}`$, including the subpower choices of $`d_i`$. Recombine the squared masks before dropping the clipping by positivity. Use $`\mathbb E T_D\le\sum_z m_z`$ and restore the original pair means by §1. This proves the comparison claimed for large $`D`$.

## 4. Short rational lifts

By §3, taking $`\delta`$ to zero sufficiently slowly, it remains to prove the estimate on a restriction $`D\le D_0`$ for some $`D_0\lesssim1`$. This cutoff must be kept when charging the comparison. For the splitting into lifts below, a label with $`b v=s\cdot J`$, $`b\le U,\ |J_i|\le U L_i`$, $`b`$ positive integral and $`U\lesssim1`$, has gcd at most a subpower with all but $`o(N)`$ of the labels in any other such list. More precisely for any fixed $`\delta>0`$ all but $`o(N^2)`$ of the pairs of two such lists have gcd below $`H^\delta`$, by the box count in §2 with the extra subpower factors. We specify the order of the reductions to avoid double charging.

At each label in $`X,Y`$ take the least $`U\ge1`$ admitting this representation. Its logarithm to base $`H`$ lies in a fixed compact interval, by primitivity and polynomial bounds. Take limits of the two counting measures with mass $`1/N`$ per label on this interval. By a slow diagonal cutoff, capture the mass at exponent zero in sublists with $`U\lesssim1`$, so that the remaining limiting measures have no atom at zero. Where both roles use the captured sublists apply [the rational enlargement theorem](../box-mesh/README.md#1-results) directly to **all** such pairs before applying §3. The product of means there agrees with the comparison in (2) up to $`o(1)`$, by the box count with a sufficiently large subpower cutoff followed by (5). Omit any positive exponents in the remaining lists below a small fixed $`\omega>0`$ at arbitrarily small limiting cost, taking $`\omega`$ to zero last.

This leaves finitely many rectangles in which at least one role, named $`X`$ after a possible exchange, has **no** solution

```math
b x=s\cdot J,\qquad 1\le b\le H^\omega,\quad
J\in\mathbb Z^2,\quad |J_i|\le H^\omega L_i. \tag{6}
```

Here and below $`b`$ in (6) is integral. At least one ordinary role is still sparse, possibly $`Y`$. Use §3 separately in each rectangle and keep its complementary cutoff $`D\le D_0`$ for [the transfer](transfer.md).
