# Ordinary lines containing many records

[Projected records](records.md#4-projective-triples) · [Rational values](values.md)

## 1. A prime case of the line argument

In [Records §4](records.md#4-projective-triples) take the projective points at each retained endpoint pair. The modulus is $`p^\sharp\asymp_* P`$, with one $`p`$ per such prime. Prescribe the line with coefficient triple $`(c_p(v_0),c_p(v_2),1)`$ modulo that prime. The actual incidences chosen there are matches by (16). We use the proof of [Line Sieve](../line-sieve/README.md#1-the-result) with prime moduli and the inequalities (18) in place of its stated range.

Choose a fixed $`\epsilon>0`$ sufficiently small that, with $`d=1-\eta+\epsilon`$ and $`b_0=m-d-\epsilon`$,

```math
m>3d+\epsilon,\qquad b_0>1-\eta,\qquad 2b_0>m.
```

This is possible by (18).

Except for a fixed power saving in points, each point lies on a rational line containing at least $`P^{b_0}`$ points of the set at that endpoint pair. Indeed otherwise we may select on a subsequence $`\asymp_*P^m`$ exceptional points at a single endpoint pair per instance. Each has $`\gtrsim P^\eta`$ actual incidences. Apply the [homogeneous determinant criterion (1)](../line-sieve/valuation.md#2-a-dimension-criterion) with $`e=d`$, $`u=\eta`$, $`g=1`$. There is one group per prime, the rows of the determinant giving actual incidences at that prime. Both strict inequalities follow from $`\eta>1/2`$ and $`d>1-\eta`$. Thus the exceptional points are on a nonzero homogeneous polynomial of degree $`\asymp_*P^d`$.

On the nonlinear components [the curve bound (3)](../line-sieve/curves.md) allows at most

```math
\lesssim P^{3d+\epsilon}+P^{d+1-\eta}
```

points. Its proof for large degrees uses only the height bound. In bounded degree the inequality on match count $`U`$ for $`n`$ points on one component is $`U^2\lesssim P(U+n^2)`$ after excluding subpower many bad moduli, and $`U\gtrsim n P^\eta`$. These imply $`n\lesssim P^{1-\eta}`$ since $`\eta>1/2`$ as needed. The two terms displayed above save powers compared to $`P^m`$. Hence some line contains $`\gtrsim P^{m-d}`$ exceptional points, a contradiction since such a line is defined over the rationals.

## 2. Agreement of lines

Assign each nonexceptional point to one such line. The total memberships in the lines of size at least $`P^{b_0}`$ is $`\lesssim P^m`$. Indeed, if their number is $`L`$ and total memberships $`S`$, Cauchy–Schwarz over points gives $`S^2\lesssim P^m(S+L^2)`$ since two lines share at most one point. Absorb the second term by $`S\ge L P^{b_0}`$ and $`2b_0>m`$.

Discard exceptional points and all their actual incidences, using the upper bound $`\lesssim P^\eta`$ per point. Also discard any actual incidence where the assigned line does not reduce to the prescribed line modulo $`p^\sharp`$. These deletions cost a vanishing fraction. In detail, on a line of size $`n\ge P^{b_0}`$ each of the latter discarded incidences forces a specified residue direction at its prime, the intersection point of two different lines. Two distinct rational points can share such incidences at only subpower many primes, by applying the divisor bound to a nonzero two by two minor of polynomial size.

Cauchy–Schwarz over primes therefore bounds such discarded incidences on the line by $`\lesssim P+n\sqrt P`$. This saves a fixed power against $`nP^\eta`$ since $`b_0>1-\eta`$ and $`\eta>1/2`$. Summing over all the lines proves the assertion. We have used no upper bound on additional matches outside our actual incidence relation.

Discard paths left with too few incidences. By the prior common scales and negligible deletions, we keep $`\gtrsim P R P^{-2\tau}(P\ell)^2`$ incidences and $`\gtrsim P^\eta`$ auxiliary labels per remaining projected path. Each retained incidence has the following property. The rational line assigned to the path reduces modulo its auxiliary prime to the prescribed line.

We use this property to [fix rational values at the three coarse bins](values.md).
