# Normalization using primes of common agreement

[Statement and proof index](README.md)

Use the stationary process and pair hypotheses of [the basic argument](palm.md). Write $`s_x,\lambda_x`$ for the real and finite coordinates of a point $`x`$. All following statements concern pairs in the product pair law and hence hold at all pairs almost surely.

## 1. Lines defined by prime agreement

Write $`H=\widehat{\mathbb Z}`$ and $`L(P)=\sum_{p\le P}1/p`$. Say a pair $`x,y`$ agrees at $`p`$ if its finite difference belongs to $`p\mathbb Z_p`$ in that coordinate, and let $`A(x,y)`$ be the set of these primes. At every distinct pair the count of these primes up to $`P`$ is $`(1+o(1))L(P)`$. Indeed this holds on each fixed compact denominator window by the variance bound and squeezing between cutoffs of reciprocal sum near successive squares.

Identify prime sets whose symmetric difference has count $`o(L(P))`$ up to $`P`$. The line through $`x,y`$ consists of $`x,y`$ and all points $`z`$ for which $`A(x,z)`$ is identified with $`A(x,y)`$. For any two of its points the same line results. Indeed if $`A(x,z)`$ and $`A(x,w)`$ are identified with $`A(x,y)`$, the agreement set for $`z,w`$ contains their intersection and so is identified with each one by the count just proved. This also proves the converse on changing base. In particular a finite family on one line agrees simultaneously at $`(1+o(1))L(P)`$ primes through $`P`$.

## 2. The joint real and finite shape

For increasing real positions of the base pair, put $`s=s_y-s_x>0`$, $`a=\lambda_y-\lambda_x`$, and record all points on their line in the coordinates

```math
r_z=(s_z-s_x)/s,\qquad b_z=\lambda_z-\lambda_x,
```

retaining the labels. This is a locally finite configuration $`S`$. Write $`S_H`$ for the points with $`b_z\in H`$. Unlike full division by $`a`$, no finite-place poles in ratios pose any problem. An entire infinite sequence of such poles may occur.

**Real scale.** Conditional on the pair endpoints and their labels, the law of $`S`$ depends only on $`a`$ and the two labels. It is independent of the base location and of $`s`$. It is equivariant under simultaneously multiplying $`a`$ and the finite marks by an arbitrary fixed unit in $`\widehat{\mathbb Z}^\times`$.

First translate to center at $`x`$. Under rational dilation $`q>0`$ the pair measure for the difference $`(s,a)`$ and the configuration $`S`$ is invariant when sending $`(s,a)`$ to $`(qs,qa)`$ and multiplying all $`b_z`$ by $`q`$. Indeed the entire line relation is unchanged because finitely many primes do not affect it.

Restrict $`a`$ to $`D^{-1}H`$ for fixed $`D\ge1`$ and test any bounded measurable observation of the pair labels and the line restricted to $`|r_z|\le M`$, $`b_z\in D^{-1}H`$, where finite coordinates are tested only modulo $`mH`$ for an integer $`m`$. Test also $`Da`$ modulo $`mD`$. These generate by exhaustion. Use continuous compactly supported real tests of $`s>0`$.

Use the matching of primes in [§2 of the basic argument](palm.md#2-a-one-variable-ergodicity-argument), with $`p\equiv k\equiv1\bmod mD`$ and $`k/p`$ arbitrarily close to a prescribed $`t>0`$. The normalizing sum $`L=\sum_p1/p`$ diverges and is comparable to $`L(P)`$ through the last whole block ending at $`P`$, with constants allowed to depend on the fixed matching parameters. Insert the usual normalized sum over $`p`$ with $`Da\in pH`$. For each realization only $`o(L)`$ of these primes can fail agreement for any point in the tested finite portion of $`S`$, by §1 and local finiteness. After integration their normalized contribution tends to zero, since the full normalized count is bounded in $`L^2`$ by the independent-coordinate variance bound on $`Da`$.

On the other primes the substitution $`q=k/p`$ retains all tested points with the same finite residues and the same real ratios. Possible extra points on the new side are handled by the reverse argument. If no point on the tested new side fails agreement at $`k`$, all its points pull back into the tested old region. The total normalized error tends to zero since the matching on $`k`$ also has reciprocal sum comparable to $`L(P)`$ and all weights $`k/p`$ are bounded. The real test changes exactly as in the basic argument. Letting the matching tolerance decrease proves invariance under rescaling the real variable alone, with the usual real Haar Jacobian. Thus the law is independent of $`s`$. Matching instead with $`k`$ in a prescribed unit class modulo $`mD`$ proves the unit assertion.

## 3. Changing to any other two points on the projected line

Average over the pair labels and Haar probability $`a\in H`$. The law of $`S_H`$ under this averaging is independent of $`s`$. Temporarily denote this configuration by $`R`$, so $`0,1\in R`$ in the real coordinates. For $`i<j`$ among its real positions write $`T_{ij}R`$ for the change of real coordinates to $`(r-i)/(j-i)`$ and of finite coordinates to $`b-b_i`$, retaining labels. For every nonnegative test $`f`$,

```math
\mathbb E\sum_{i<j\text{ in }R} f(R;i,j)=
  \mathbb E\sum_{i<j\text{ in }R}
  \frac{1}{j-i}\,
f\left(T_{ij}R;\frac{-i}{j-i},\frac{1-i}{j-i}\right).
```

Use the sum over two increasing ordered pairs on a line with all four finite coordinates in $`H`$, permitting shared endpoints. Insert unit-volume real cutoffs on the first location and its positive gap. Swap the two ordered pairs. The projected line is the same by §1. Integration over the new first location gives one and integration over the positive gap gives $`1/(j-i)`$ by §2. The finite-coordinate restrictions were unchanged. This proves the identity, allowing infinite values. In particular one may use the test only for pairs sharing the first point, or successively reanchor at any finite choices inside $`H`$. There is no idèle weight or denominator hypothesis here.

## 4. An exclusion when projected lines are uniformly small

Suppose, for some bounded Borel real-ratio test $`I`$ and some fixed finite $`K`$, that almost surely each increasing pair with positive gap in $`(1,2)`$ and finite coordinates in $`H`$ has at most $`K`$ other points on its projected line with $`r_z\in I`$. Then almost surely every increasing pair has at most $`K`$ such points in the full line, with no finite-coordinate restriction. Consequently these selected ratios are adelic by [the finite selection principle](palm.md#4-finite-normalized-selections-beyond-the-adelic-ratios).

Indeed the assumed upper bound holds simultaneously after all positive rational dilations and a countable dense family of finite translations. If a violating family of $`K+1`$ other points existed anywhere, choose $`D`$ with their finite differences and the base difference in $`D^{-1}H`$. There are arbitrarily large common primes $`p`$ by §1. Apply a dilation $`q=Dk/p`$ with $`k`$ a positive integer selected to give the new base gap in $`(1,2)`$. This is possible for sufficiently large $`p`$. All the new finite differences lie in $`H`$, so a translation from the dense family puts the finite locations in $`H`$. The real ratios are unchanged, giving a contradiction. This argument applies to any equivariant subrelation for which the cap holds on all its realizations in the projected window.
