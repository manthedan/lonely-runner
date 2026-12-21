# Short normal vectors in dimension two

[Main results and proof index](README.md)

**Inverse theorem.** Take $`N`$ tending to infinity and at most $`N`$ distinct nonzero rational two-vectors $`X`$, with $`o(N)`$ on each line through the origin, uniformly. For each ordered triple on distinct lines let $`a=(a_i)`$ be the primitive normal, so $`\sum a_i X_i=0`$. Write

```math
H=\max |a_i|,\qquad
G=\prod_{i<j}\gcd(a_i,a_j),\qquad
W(G)=\exp\sum_{p\mid G}p^{-1/2}.
```

For fixed $`C`$, suppose that $`\gg N^3`$ triples satisfy

```math
H\le C N W(G)^C. \tag{1}
```

Then $`\gg N`$ rows have representations

```math
T X=q/z,\qquad q\in\mathbb Z^2,\quad z\in\mathbb Z_{>0},\quad
z\asymp D,\quad \|Uq\|\le R,\quad D R^2\ll N, \tag{2}
```

with a single $`T\in{\mathrm{GL}}_2(\mathbb Q)`$, a real matrix $`U`$ of absolute determinant one, and common $`D,R`$. The ellipse $`\|Uq\|\le R`$ contains two independent integral vectors. There is no bound on the sizes or denominators in the original coordinates. Here and below the constants can depend on the positive density in the hypothesis.

The supporting comparisons are in [local costs](angular-local.md) and [summation](angular-sum.md). We may work on subsequences. A violation of (2) allows a sequence of counterexamples with fixed hypothesis constants and the constants in (2) allowed to deteriorate to infinity arbitrarily slowly.

## 1. Rectangles of triples

We first find three role lists supporting a dense set of triples from (1) and real projective coordinates with a separation property for the cross pairs. Dense sets of triples here have size $`\gg N^3`$.

Partition the circle of real directions into sufficiently many consecutive intervals of nearly equal population. The hypothesis on each line allows arbitrarily accurate fixed quantiles. Triples with two labels in any one interval cost at most a small fixed multiple of $`N^3`$. Thus we can fix three disjoint intervals supporting a dense set of triples, one vector in each. Mark one cut point between each two consecutive intervals and change coordinates by a real linear map carrying the three cuts to equally spaced points of the projective circle. This is possible by the triply transitive action of projective transformations on the real projective line. The role lists are now in consecutive arcs of length $`\pi/3`$. Bisect each, keeping a choice of halves with a dense set. At most one pair of roles can approach one another, where both lie near one cut from opposite sides. Name the roles $`1,2,3`$ with 2 and 3 this pair if it exists.

If the pair exists, make a further fixed quantile partition of the pooled lists of 2 and 3 by distance to the cut. We can break ties arbitrarily. Keep different quantile blocks with a dense set, renaming 2 as the farther list. Choose a distance $`\alpha`$ intermediate between the two lists, and put $`H_0=\log(1/\alpha)`$. The cuts can be taken off all directions, and the distances are at most $`\pi/6`$. Assign to each row a depth $`h`$ equal to zero in role 1, the log reciprocal of its distance in role 2, and $`H_0`$ in role 3. If no pair exists use $`h=H_0=0`$ throughout. Thus in all cases

```math
a_{ij}:=-\log|\sin\angle(X_i,X_j)|,\qquad
a_{12},a_{13}\ll1,\qquad a_{23}\le h_2+O(1),\quad 0\le h_2\le H_0,
```

in these real coordinates. Two directions in the same role subtend an angle modulo $`\pi`$ of at most $`O(\exp(-\min(h,h')))`$.

We next keep a rectangle of three lists of sizes $`\asymp N`$ on which the uniform law $`\pi`$ of the surviving triples, with marginals $`\mu_i`$, satisfies the following conditions for some fixed $`K`$ and arbitrarily small fixed $`\xi>0`$ chosen after $`K`$.

```math
\mu_i(X)\asymp N^{-1},\qquad
\pi\le K\mu_1\otimes\mu_2\otimes\mu_3,
  \qquad
  \left|\mathbb E_\pi\prod f_i-\prod\mathbb E_{\mu_i} f_i\right|\le\xi
  \quad (|f_i|\le1). \tag{3}
```

To see this, fix $`\xi'`$ sufficiently small in terms of the present density lower bound and $`\xi`$. Whenever a subrectangle has edge count differing from its prediction at current density by more than $`\xi'`$ times the entire rectangle size, split along its sides. One of the at most eight new rectangles has an excess at least $`\xi'/8`$ times the old size. Pass to this rectangle, increasing density by at least $`\xi'/8`$ and retaining at least a fraction $`\xi'/8`$ in each role. At termination the discrepancy bound implies the last estimate of (3) with uniform marginals and $`O(\xi')`$ in place of $`\xi`$, by integrating level sets and using the density lower bound. Discard all labels whose relative degree is below half the current density. This costs $`O(\xi')`$ of each list by the discrepancy bound applied to that set alone. All remaining degrees are bounded below by a fixed positive fraction, and their induced marginals change from the original uniform marginals in total variation by $`O(\xi')`$. This proves (3), with $`K`$ depending only on the initial density lower bound and with slack for subsequent deletions of $`o(N)`$ labels. The size constants can depend also on $`\xi`$.

## 2. Local normalization

Let $`\mu=\sum_i\mu_i/3`$. At a fixed prime $`p`$ minimize over $`M\in{\mathrm{GL}}_2(\mathbb Q_p)`$ the expression

```math
\nu_p(\det M)+3\mathbb E_\mu\log_p^+\|MX\|_p
```

with the maximum norm. To check existence, write $`M`$ in Smith form with exponents $`a\le b`$, up to integral unit matrices on both sides. For any primitive integral $`p`$-adic row $`\ell`$, the bound $`\nu_p(\ell X)\le C_0`$ holds outside at most a tenth of the mass, for some $`C_0`$ uniform in $`\ell`$ at this $`N,p`$.

Indeed the exact zero set is confined to a line, so compactness and finite support suffice. The objective is at least $`a+b+2.7(-a-C_0)_+`$, coercive in the ordered exponents. It is continuous on the compact sets with fixed exponents.

Use the notation $`e,t`$ and the first direction digit of [the local comparison](angular-local.md#1-the-target-comparisons) on $`MX`$. The caps (1) there hold. Multiplication by $`p`$ in both coordinates shows $`\Pr(e>0)\le2/3`$, and division by $`p`$ shows $`\Pr(t>0)\le1/3`$. Division by $`p`$ transverse to a prescribed direction digit $`\ell`$ raises the denominator exponent by one exactly when $`t=0`$ and the digit is not $`\ell`$. This gives the third cap. Multiplication by $`p`$ along $`\ell`$ lowers the exponent by one exactly when $`e>0`$ and the digit is $`\ell`$, giving the fourth cap. We choose coordinates with $`\ell`$ the first axis in each of these tests. For all but finitely many $`p`$ use the identity matrix directly, since off a finite set the rows have zero scalar exponents and distinct rational directions stay distinct.

A single rational matrix $`T`$ realizes all these local changes up to integral left units. Indeed take the rational lattice defined by membership in $`M_p^{-1}\mathbb Z_p^2`$ at every prime and use the inverse of its basis matrix. To check the completions, sandwich the local lattices between $`b\mathbb Z_p^2`$ and $`b^{-1}\mathbb Z_p^2`$ for one common integer $`b`$, then use the Chinese remainder theorem in the finite quotient.

Write $`TX=q/z`$ with $`q,z`$ primitive together and $`z>0`$. Scale the real coordinate change of §1 to a matrix of absolute determinant $`|\det T|`$, and express it as $`UT`$. Set

```math
R_X=\|Uq\|,\qquad \lambda_X=\log(R_X/z),\qquad L_X=\log(zR_X^2).
```

The rows for which the ellipse of radius $`R_X`$ contains no independent integral pair lie on at most one line, by nesting the ellipses. Remove them and update the laws. The local caps persist with uniform $`o(1)`$ errors. We keep $`T,U`$ unchanged.

## 3. The real upper bound

Let $`D_p`$ be $`D`$ of the local comparison for $`TX_i`$. On every surviving triple

```math
\log H+\sum_p D_p\log p=\log\max_i|z_i\det(q_j,q_k)|
  =\sum_i(\log z_i+\lambda_i)-\min_i(\lambda_i+a_{jk}),
```

where $`j,k`$ are opposite $`i`$. In fact division by the gcd of the three signed cross products gives the primitive normal. Three times the last minimum less $`\sum_i\lambda_i`$ is at most $`h_2+O(1)`$ by averaging, and at most $`3h_2-\operatorname{range}(\lambda_i)+O(1)`$ by using the least $`\lambda_i`$. Hence by (1), blending these bounds with weights $`.9,.1`$,

```math
\sum_i L_i\le 3\log N +3C\log W(G)+3\sum_p D_p\log p
  +1.2h_2-.1\operatorname{range}(\lambda_i)+O(1). \tag{4}
```

For a median $`m`$ of $`\lambda_X`$ under $`\mu`$ we have

```math
\mathbb E_\pi\operatorname{range}(\lambda_i)
  \gg_K \sum_i\mathbb E_{\mu_i}|\lambda_i-m|.
```

Indeed at each threshold take the side with smaller sum $`s`$ of the three marginal probabilities. Its hit probability is at least $`s/3`$, and the probability all three are there at most $`K(s/3)^3`$. For $`s`$ small enough in terms of $`K`$ this proves the desired separation across the threshold. For $`s`$ bounded away from zero use (3) with $`\xi`$ sufficiently small, since the split probability for independent marginals is at least $`1-(s/3)^3-(1-s/3)^3`$. Integration over thresholds proves the estimate.

## 4. Witnesses

In each role order the labels by increasing $`R_X`$, using intervals of lengths $`\mu_i(X)`$ to partition $`[0,1]`$. Draw $`X`$ from the role law by a uniform rank $`x`$ in this interval partition. Use $`\zeta=10^{-5}`$.

* With probability $`1-\zeta`$ use a second rank $`y\le x`$ in the same role with subprobability density $`2(1-(x-y)/\zeta)_+/\zeta`$ for $`y\in[0,x]`$, and no witness in the remaining mass. Take its label as $`Y`$.
* With probability $`\zeta`$ take $`Y`$ independently from $`\mu`$.

Use the witness only if $`R_Y\le R_X`$ and the two directions are distinct, otherwise mark it inactive. The joint law of $`X`$ and the witness is bounded by $`O(1/N)`$ times counting measure on the labels of that role times a fixed witness law, for example the equal mixture of $`\mu`$ and a null witness.

For any measurable set of ranks of length $`b`$, the first procedure before checking directions puts both ranks there with probability at least $`b^2/(1+\zeta)`$ conditional on the choice of procedure. By symmetry this mass is the double integral on the set of $`(1-|x-y|/\zeta)_+/\zeta`$. It is the integral of the squared fraction of each sliding interval of length $`\zeta`$ occupied by the set, over a range of length $`1+\zeta`$, so Cauchy gives the claim. The loss for discarding equal directions is $`o(1)`$ by uniform line sparsity and bounded density, even summed over disjoint sets.

Let $`w=\lfloor\min(h_X,h_Y)\rfloor`$ for an active witness in the same role, zero otherwise. Denote expectations in role $`i`$ including the witness by $`\mathbb E_i`$. By integrating over real depth levels and using Cauchy on $`[0,H_0]`$, when $`H_0>0`$ we obtain

```math
\sum_i\mathbb E_i w\ge
  \frac{1-\zeta}{1+\zeta}\left(H_0+\frac{(\mathbb E_2 h_X)^2}{H_0}\right)
  -o(H_0)-O(1)
  \ge 1.6\mathbb E_2 h_X+.1 H_0-O(1).
```

The last bound holds also when $`H_0=0`$.

At each $`p`$ let $`t_p,e_p`$ be the exponents for $`TX`$, let $`t_{Y,p}`$ be the analogous content exponent for $`TY`$, and write $`d_p`$ for the common direction depth of $`X,Y`$. Set $`d_p=t_{Y,p}=0`$ for an inactive witness. We record three nonnegative integer lengths

```math
t'_p\le t_p,\qquad e'_p\le e_p,\qquad d'_p\le d_p
```

chosen as in [summation](angular-sum.md).

The arithmetic saving at this prime is

```math
\kappa_p=t'_p+e'_p+d'_p+\min(t'_p,t_{Y,p}).
```

## 5. Counting candidates

Fix the role, witness with activation flag, lengths at every prime, and two integer records $`w`$ and $`\lfloor\lambda_X-m\rfloor`$. Among rows consistent with these records, those satisfying $`L_X\le L`$ are at most

```math
O\left(\exp(L-w-\sum_p\kappa_p\log p)\right). \tag{5}
```

Indeed, using $`\log R_X=(L_X+\lambda_X)/3`$ and $`\log z=(L_X-2\lambda_X)/3`$ we have upper bounds $`R,Z`$ on $`R_X,z`$ with $`ZR^2\ll e^L`$. There are at most $`Z/\prod p^{e'_p}`$ denominators. Put

```math
b=\prod p^{t'_p},\qquad b'=\prod p^{\min(t'_p,t_{Y,p})},
  \qquad k=\prod p^{d'_p}.
```

Then $`q/b`$ is integral and belongs to a lattice of index $`k`$. At each prime with $`d'_p>0`$ the lattice imposes membership in the line modulo $`p^{d'_p}`$ determined by the primitive direction of $`TY`$, allowing nonunit multiples. Each such condition has the stated prime-power index and the conditions combine by the Chinese remainder theorem.

Apply $`U`$, preserving area. Candidate vectors $`Uq/b`$ belong to a centered rectangle of side lengths $`O(R/b)`$ and $`O(Re^{-w}/b)`$. For an active witness the long axis is along $`Uq_Y`$, with the transverse bound following from §1. If this rectangle contains two independent lattice points, its lattice point count is $`O(R^2 e^{-w}/(kb^2))`$.

For instance rescale to a unit square and count lines parallel to a shortest vector. Their spacing is the new covolume divided by that vector's length, and both that spacing and the length are bounded above by constants by independence.

Otherwise the candidates are collinear. For an active witness the lattice contains $`Uq_Y/b'`$ on the long axis, of length at most $`R/b'`$ and independent of every candidate. For an inactive witness $`b'=k=1,w=0`$, so §2 gives a lattice vector of length at most $`R`$ independent of the candidates. The determinants against this vector are distinct nonzero multiples of $`k`$ of absolute value $`\ll R^2 e^{-w}/(bb')`$, giving the same bound for the number of candidates after division by $`k`$. This bound subsumes the independent case and proves (5), since $`(q,z)`$ determines $`X`$.

## 6. Code lengths and conclusion

For the two integer records use independent probability masses proportional to $`\exp(-\epsilon |n|)`$ on the integers for a sufficiently small fixed $`\epsilon>0`$ depending on $`K`$. For each length at each prime separately take its distribution under the equal mixture of the three joint laws of labels and witnesses. Use their product as the arithmetic record law. Only finitely many factors are nontrivial at each $`N`$. With $`\mathcal L`$ the minus log probability of all records including the two integers but excluding the witness itself, we have

```math
\Pr_i\left(L_X-w-\sum_p\kappa_p\log p+\mathcal L\le\log N-s\right)
  \ll e^{-s}\qquad (s\ge0).
```

Indeed fix each witness and record, apply (5), sum with the probabilities just specified and use joint domination from §4.

Write $`\mathcal L_a`$ for just the arithmetic part. The comparison in [summation](angular-sum.md) gives for an absolute $`c>0`$

```math
(1-c)\sum_i\mathbb E_i\sum_p\kappa_p\log p
  \ge \sum_i\mathbb E_i\mathcal L_a
  +3\mathbb E_\pi\left(C\log W(G)+\sum_p D_p\log p\right)-O(1).
```

Combining the integrated tail bound with (4) therefore gives

```math
c\sum_i\mathbb E_i\sum_p\kappa_p\log p
  +(1-\epsilon)\sum_i\mathbb E_i w+.1\mathbb E_\pi\operatorname{range}(\lambda_i)
  \le 1.2 \mathbb E_2 h_X
  +\epsilon\sum_i\mathbb E_i|\lambda_X-m|+O_\epsilon(1).
```

By §§3–4 and the choice of $`\epsilon`$ this bounds $`H_0`$, the absolute deviation sum, and the expected arithmetic saving by constants. Consequently the mean code lengths are bounded, so the tail estimate gives $`\sum_i\mathbb E_i(\log N-L_X)_+\ll1`$. The reverse deviations are then bounded as well by (4).

Thus on a fixed positive fraction we have both $`|L_X-\log N|\ll1`$ and $`|\lambda_X-m|\ll1`$. Taking $`D=\exp((\log N-2m)/3)`$ and $`R`$ a sufficiently large fixed multiple of $`\exp((\log N+m)/3)`$ gives (2).
