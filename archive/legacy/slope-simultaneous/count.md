# A simultaneous count in every dimension

[Main results and proof index](README.md)

For every $`d\ge2`$ the [shape argument](../slope-alias/shape.md) holds with

```math
\|B\|\ll X^{-5/2-\epsilon}.
```

Replace $`1/(2d)`$ there by $`1/2`$, decrease $`\epsilon`$ to be below $`1/100`$ if necessary and set $`\theta=1/2-\epsilon/2`$. The estimates in §1 there continue to hold. In (3) of that proof the power $`3/2-\theta`$ exceeds one, so $`H\gg X^{1/4}`$ on every nonzero alias. This lower bound suffices in its final §5 too. We prove its (7) in the signed count.

## 1. The order of the four positions

Keep the notation and limits of [§§2–3 of the shape argument](../slope-alias/shape.md#2-a-count-at-fixed-target), initially in the **original** order, with $`c_4`$ smallest. Use $`B=B_0`$ as a scalar, $`n=1-y`$, $`a=[\delta]`$, $`h=n-a`$, $`\eta=\alpha_4`$, and $`b_i=\alpha_i+\lambda_i=n-q_i`$ without sorting. Then

```math
\begin{gathered}
u\ge \max(a,n-a),\qquad u\le 1-a,\qquad
e=1+\theta-4y-a-B\ge0,\\
b_i\le B\quad(i\le3),\qquad
\sum_{i\le3}b_i\le 2B,\qquad
\sum_{i\le4}b_i\le 2B+\eta.
\end{gathered}
```

The exponent available in (7) after the factor $`\beta`$ and the denominator exponent $`[m]`$ is

```math
T=3u-a+B+\eta.
```

At a nonzero alias $`j`$ let $`Pj`$ be the integral vector of $`B^{-\top}j`$ in the dual basis, with $`B`$ here denoting the original matrix. The [congruence (3) of the omitted-denominator argument](../slope-alias/free.md#2-rank-one) gives

```math
\beta\beta_*(m/c_i)a_i x_i\equiv Pj\pmod{Q_i}. \tag{1}
```

Indeed the additional target term vanishes here because $`k`$ divides every denominator. Although the matrix entries of $`P`$ may be large, $`Pj`$ has polynomial size in $`X`$ whenever the equation has solutions. This follows from (2) of the shape argument since $`D a^\top/v`$ for the original row has norm $`O(D)`$ and dual coordinates $`O(D T_l)`$, and all scalars in that equation are polynomially bounded. We can discard other $`j`$. Also $`Pj`$ is nonzero since $`P`$ is invertible.

Omit any one position $`r`$. At fixed denominators and alias, determine the other positions successively in any specified order. At position $`i`$ use

```math
m'=\operatorname{lcm}(c_l:l\text{ still unassigned}),\qquad
Q'_i=m'/\operatorname{lcm}(c_l:l\ne i\text{ still unassigned}),
  \qquad \gamma_i=n-[Q'_i].
```

Indeed after subtraction in (4) of the shape proof, division by $`m/m'`$ leaves a target that must be integral, and prescribes $`a_i x_i`$ modulo $`Q'_i`$ since $`(m'/c_i,Q'_i)=1`$. The omitted position then costs $`X^{o(1)}`$ by the divisor bound on a nonzero coordinate of its product. We take further dyadic groups for all these parameters as needed. We have

```math
Q_i\mid Q'_i\mid c_i,\qquad
\sum_{i\ne r}\gamma_i=3n-[m]+[c_r]=B+\eta-\alpha_r. \tag{2}
```

Write $`x_i\parallel Pj`$ when the two vectors are parallel over the rationals. In the signed count the last coordinate $`x_{i,d}`$ is nonzero, since [the Fourier transform of the test](../slope-radial/lifts.md#1-the-signed-count) vanishes on the span of the first $`d-1`$ dual vectors. When at least one position is parallel, let $`w`$ be the oriented primitive generator of this line. For the dyadic lower endpoint $`K`$ of the largest multiplier of $`w`$ allowed by the symmetric coordinate box, put $`\kappa=\min([K],u/d)`$. We have $`K\ll Z T_d\ll ZU^{1/d}`$, so $`[K]\le\kappa+\rho`$. The number of directions is $`O_d(Z^d U/K^d)`$, since $`|w_l|\ll ZT_l/K`$ and all $`ZT_l\gg K`$. Each direction places $`j`$ on a single line by invertibility of $`P`$. Thus in the presence of a parallel position we may charge

```math
e+u-d\kappa \tag{3}
```

for the alias. This includes a charge for $`w`$, which is determined by $`j`$.

We suppress subpower factors and a common exponent allowance of $`20d(\rho+\tau)`$ in the counts. In particular (3) uses at most $`d\rho`$ of this allowance.

## 2. Counting vector and denominator choices

First choose $`m_{\mathrm{base}}=m/\prod_i Q_i`$. Its valuations are the second largest of the four, counting ties. Each $`c_i/Q_i`$ and $`k`$ divides it. Thus all these choices and $`r_0`$, weighted by $`1/k`$, cost at most $`\beta X^{[m]-\sum_i q_i+o(1)}`$. One may always pay $`q_i`$ for the choice of $`Q_i`$, and this is included in the total denominator charge $`[m]`$. At a nonparallel position one may instead recover $`Q_i`$ once $`j`$ and $`x_i`$ are known, saving $`q_i`$.

After the charge $`[m]`$ and the factor $`\beta`$, use the following additional costs for each of the three counted positions.

```math
\begin{array}{ll}
  u+(\gamma_i-a)_+ & \text{nonparallel, with }Q_i\text{ chosen in advance},\\
  u-n+b_i+(\gamma_i-a)_+ & \text{nonparallel, recovering }Q_i,\\
  (\kappa-a+\gamma_i)_+ & \text{parallel}.
\end{array} \tag{4}
```

The first option allows us to preselect $`x_i`$ before choosing $`j`$, so we can constrain the alias by (1). The second allows us to preselect $`x_i`$ and recover $`Q_i`$ after choosing $`j`$, before the successive choices of products. Indeed $`Q_i`$ divides every minor of the two columns $`Pj,x_i`$ by (1). At least one minor is nonzero and of polynomial size, giving $`X^{o(1)}`$ choices of $`Q_i`$.

After all denominators are known, the successive steps at these preselected positions use $`a_i`$ fixed modulo $`Q'_i/g_i`$, where

```math
g_i=\gcd(Q'_i,x_{i,1},\ldots,x_{i,d}).
```

This costs at most $`O(g_i(1+H/Q'_i))`$ choices. In the first option $`g_i`$ divides the already chosen $`c_i`$. In the second it divides $`m_{\mathrm{base}}\gcd((Pj)_1,\ldots,(Pj)_d)`$ by (1) and $`Q'_i/Q_i\mid m_{\mathrm{base}}`$. Thus there are only $`X^{o(1)}`$ choices of $`g_i`$ in either option. Choose it before selecting $`x_i`$ and enforce it afterwards. The condition $`g_i\mid x_{i,d}\ne0`$ limits the box to $`O_d(Z^d U/g_i)`$ vectors, cancelling the extra $`g_i`$.

At a parallel position write $`x_i=l w`$. The product $`a_i l`$ is prescribed modulo $`Q'_i`$ by primitivity of $`w`$. Its absolute value is positive and $`O(HK)`$, giving the last cost by the divisor bound. This proves (4).

## 3. Restrictions on the alias

Suppose a nonparallel position is used with the first option in (4). The aliases allowed by (1) belong to

```math
\mathcal L_i=\{j'\in\mathbb Z^d:Pj'\bmod Q_i\in\langle x_i\rangle\}.
```

The image of this lattice modulo $`Q_i`$ has size at most $`Q_i D\beta_*\le Q_i X^{\tau+o(1)}`$ by [the cyclic kernel calculation](../slope-alias/degrees.md#1-a-first-moment). For two preselected positions the intersection of their lattices has image of size at most $`Q X^{2\tau+o(1)}`$ modulo the product $`Q`$ of their two coprime moduli.

In either case write $`Q`$ for the modulus and $`\mathcal L`$ for the lattice. For $`R\ge1`$, suppose $`\mathcal L\cap[-R,R]^d`$ has span of dimension $`s\ge1`$. Its cardinality is at most

```math
O_d(R^s/Q^{s-1})X^{2\tau+o(1)}. \tag{5}
```

Indeed project onto $`s`$ coordinates injective on the span. The projected lattice has index at least $`Q^{s-1} X^{-2\tau-o(1)}`$ since its image modulo $`Q`$ has size at most $`Q X^{2\tau+o(1)}`$. Triangulate the convex hull of the projected points using every point as a vertex. Each simplex has volume at least this index divided by $`s!`$, proving (5).

In particular if $`e\le q_i`$, one preselection at $`i`$ bounds the alias exponent by $`e`$, taking $`R=X^{e+o(1)}`$ large enough for the alias box. The same cost applies without $`e\le q_i`$ if we count only aliases that are integer multiples of a nonzero vector of $`\mathcal L_i`$ of sup norm at most $`Q_i`$. For each dyadic length $`R\le Q_i`$, (5) permits $`O_d(R)X^{2\tau+o(1)}`$ such vectors, each yielding $`O(X^{e+o(1)}/R)`$ nonzero multiples in the box.

## 4. No parallel positions

Reorder so that $`b_1\le b_2\le b_3\le b_4`$, carrying all the corresponding indices, including the $`\alpha_i`$. Keep $`\eta=\max_i\alpha_i`$. Then $`b_4\ge\eta`$, hence

```math
b_1+b_2+b_3\le 2B,\qquad b_1+b_3\le B+\eta/2,\qquad
b_1+b_2\le4B/3.
```

The middle inequality follows by doubling the left side and using the sum over all four. Thus

```math
q_1+q_2-e\ge1-\theta+2y+a-B/3
  \ge (2-4\theta)/3>0, \tag{6}
```

since $`B\le1+\theta`$.

We compare our upper costs with $`T`$ and show a saving of at least $`1/2-\theta`$. Pay $`\gamma_i`$ in place of $`(\gamma_i-a)_+`$ throughout. When preselecting a single position to count $`j`$ at exponent $`e`$, omitting $`r`$ and recovering the denominators at the other two positions $`i,l`$, the saving by (2) and (4) is at least

```math
T-(e+3u-q_i-q_l+B+\eta-\alpha_r)
  =1-\theta+2y+B+\alpha_r-b_i-b_l. \tag{7}
```

* If $`e\le q_2`$, preselect position two and omit position four. The saving in (7) is at least $`1-\theta-\eta/2\ge1/2-\theta`$. The same argument applies for any $`e`$ on aliases that are integer multiples of a nonzero vector of $`\mathcal L_2`$ of sup norm at most $`Q_2`$, by §3.
* If $`q_2<e\le q_1`$, preselect position one. If some $`r\ne1`$ has $`\alpha_r=\eta`$, omit it. We have $`b_r\ge b_2>B-\theta+3y+a`$. Since $`b_i+b_l\le2B+\eta-b_1-b_r`$, (7) is at least $`1-2\theta+5y+a+b_1`$. Otherwise $`\eta=\alpha_1\le b_1`$. Omit position four. Now $`b_2+b_3\le 2(2B+\eta-b_1)/3\le4B/3`$, so (7) is at least $`(2-4\theta)/3`$.
* Suppose $`e>q_1`$. Remove the aliases covered by the short-vector alternative of the first case. Preselect positions one and two and consider the intersection lattice of §3. If the span of its vectors in the alias box has dimension $`s\ge2`$, (5) gives alias exponent at most

```math
se-(s-1)(q_1+q_2)\le 2e-q_1-q_2
```

by (6). For dimension one the generator of the intersection lattice on the line has sup norm greater than $`Q_2`$ if any aliases remain. This gives exponent at most $`e-q_2\le 2e-q_1-q_2`$ as well. Omit position four and recover the denominator at position three. The saving is at least

```math
\begin{aligned}
  T-(2e-q_1-q_2+3u-q_3+B+\eta-\alpha_4)
  &=3n-a+\alpha_4-2e-(b_1+b_2+b_3)\\
  &\ge 1-2\theta+5y+a.
\end{aligned}
```

## 5. Parallel positions

Return to the original order, with $`c_4`$ smallest. Use (3) to count the aliases and recover denominators at every counted nonparallel position. Initially pay $`\gamma_i`$ for $`(\gamma_i-a)_+`$ and $`\kappa+\gamma_i`$ for each parallel position.

**Exactly one parallel position $`s`$.** Omit a nonparallel position $`r`$, calling the two remaining nonparallel positions $`i,l`$. By (2)–(4) the saving is at least

```math
1-\theta+2y+B+\alpha_r+(d-1)\kappa-b_i-b_l.
```

There is a choice of $`r`$ for which $`b_i+b_l\le B+\alpha_r+1/2`$. Indeed otherwise summing the three strict reverse inequalities gives

```math
3B+\sum_{r\ne s}\alpha_r+3/2
  <2\sum_{i\ne s} b_i\le4B+2\eta-2b_s.
```

If $`\alpha_s=\eta`$, this forces $`B>3/2`$. Otherwise $`B+\eta>3/2`$, whereas the pair excluding a position $`r`$ with $`\alpha_r=\eta`$ has sum at most $`2n\le2`$. Both conclusions are impossible.

**Exactly two parallel positions.** Omit one of the other two so the counted nonparallel position $`i`$ has $`b_i\le B`$. This is possible by §1. The saving is at least

```math
u-\theta+3y+B-b_i+\alpha_r+(d-2)\kappa
  \ge 1/2-\theta
```

since $`u\ge n/2`$.

**At least three parallel positions.** Omit a position $`r`$ leaving three parallel positions. If $`\kappa\ge a`$, the exact last cost in (4) gives saving at least

```math
2u+(d-3)\kappa+3a-1-\theta+4y+B+\alpha_r
  \ge 1/2-\theta,
```

using $`d\ge2`$, $`\kappa\le u/2`$ and $`u\ge n-a`$.

If $`\kappa<a`$, count the first position $`i`$ together with the omitted denominator. Choose $`m_0=\operatorname{lcm}(c_l:l\ne r)`$ and its divisors $`c_l`$ for $`l\ne r`$, $`c_r/Q_r,k,Q_i`$, then $`r_0,j`$. We now know $`w`$. For $`x_i=l w`$, (1) prescribes $`Q_r a_i l`$ modulo $`Q_i/(Q_i,\beta\beta_*)`$ since $`m/c_i=Q_r m_0/c_i`$ and $`(m_0/c_i,Q_i)=1`$. The product has absolute value at most $`O(Q_r HK)`$ and is nonzero. Thus by the divisor bound the cost after subtracting $`q_r`$ already paid in $`[m]`$ is at most

```math
\max(-q_r,\kappa-a+b_i),
```

with at most $`2\tau+\rho`$ of the common allowance. The denominators are now fixed. As $`\gamma_i=b_i`$, (2) and (4) bound the cost at the next two positions by $`B+\eta-\alpha_r-b_i`$. The saving is therefore at least

```math
2u+d\kappa-1-\theta+4y+B+\alpha_r+\min(q_r+b_i,a-\kappa).
```

Here $`B+\alpha_r+q_r\ge n`$ because $`\lambda_r\le\omega\le B`$. Since $`n\ge a`$, the saving is at least

```math
2u+(d-1)\kappa+a-1-\theta+4y
  \ge1-a-\theta+2y\ge1/2-\theta
```

using $`a\le1/2`$.

In every case the margin $`1/2-\theta=\epsilon/2`$ absorbs the common allowances and subpower losses with $`\epsilon/3`$ to spare. This proves (7) of the shape argument, so its final summation and the conditional pair theorem apply with the stated exponent in every dimension $`d\ge2`$.
