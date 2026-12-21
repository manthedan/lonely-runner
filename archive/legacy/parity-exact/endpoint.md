# Equality at total four

[Main results and proof index](README.md)

Let $`v_i`$ be finitely many nonzero columns with binary marks, generating $`\Gamma`$ of rank three, with positive capacities $`\lambda_i`$ of total four, all line masses strictly below one and all linear plane masses strictly below three. Write $`B_\lambda=\sum_i[0,\lambda_i)v_i`$ and $`S_\lambda=\Gamma\cap\operatorname{int}B_\lambda`$. Use the support convention in [the strict theorem](../parity-limit/selection.md). A strong even selection has an even-mark integral representation supported on the positive real counts. The distinction between interior sites and all supported sites is essential.

## 1. A singleton with no plane of mass above two

Use $`e_1,e_2,e_3,e_1+e_2,e_2+e_3,e_3+e_1`$ with all capacities $`2/3`$. Each line has mass $`2/3`$, and each plane contains at most three columns. Indeed, for a nonzero covector $`(a,b,c)`$, at most three entries of $`(a,b,c,a+b,b+c,c+a)`$ can vanish. Each coordinate of the open sum lies in $`(0,2)`$, and counts all $`1/3`$ give $`(1,1,1)`$. This is the only interior lattice point. It is odd for the character given by the sum of coordinates modulo two. Thus the conclusion of [the strict trace theorem](../lattice-trace/trace.md) fails at equality even when its right side is the whole space. In particular affine dimension two does not follow from interior monochromaticity.

For a singleton on an open set of translates, use capacities $`4/5`$ on the axes and $`8/15`$ on the pair sums. The three widths are $`28/15`$, and the plane masses are at most $`32/15`$. The same counts $`1/3`$ still work. A translation $`z`$ with $`0<z_i<1/10`$ keeps the point by decreasing each axis count by $`z_i`$. The widths exclude every other integral point. In both untranslated examples the supported site $`(1,1,0)`$ is even, as witnessed by taking $`1/2`$ on $`e_1,e_2,e_1+e_2`$ and the integer representation using the pair sum alone.

## 2. What still follows with no strong even selection

Assume there is no strong even selection. The cone is pointed, every supported site has an odd integer representation, and strict ordinary covering gives interior hits. The marks induce a character as in the strict argument. The following two changes suffice for the parts of the strict argument preceding the Boolean count contradiction.

* Every box representation of a nonzero supported site costs strictly more than one. If $`t`$ is one at cost at most one, use the residual capacities $`\lambda_i-t_i>0`$. They have total at least three, with all line masses below one. If some plane has residual mass at least two, take its columns in their generated lattice and scale to total two. Otherwise scale the full residual list to three. In either case [Gao–Geroldinger–Wang–Zeng v5, Theorem 4.1](https://arxiv.org/pdf/2611.24775v5#page=6) gives a nonempty supported ordinary selection. Its upper bounds have strict slack. Perturb $`t`$ if necessary by mixing slightly toward a positive representation on its full minimal face, preserving the joint upper slack. The two supported selections are odd, so adding them is forbidden.
* No plane on which the character is trivial has mass at least two, by the same balanced rank-two theorem. In the ray projection in Section 3 of the strict proof this gives the needed strict off-plane mass above two when both steps are even. The off-ray mass is above three and all off-plane masses above one by hypothesis.

The facet argument and four-point argument of [Sections 4 and 5](../parity-limit/selection.md) now apply. There is a rational linear functional $`w`$ with $`w(x)=1`$ on all nonzero supported sites. The strict upper capacity bound is still essential in this conclusion. It gives no information about an even point that appears only after closing an upper endpoint.

For fixed columns we may assume the capacities rational. Indeed, for each nonempty active set of columns and each possible integral target in a fixed bounded neighborhood of the box, feasibility of a representation with all active counts strictly between the bounds is a finite rational linear condition after elimination. The existence of an even integral representation on the active set is independent of the capacities. There are finitely many such targets. The Boolean combinations of the resulting conditions, the strict subspace inequalities and the equation for total four partition a neighborhood into rational relatively open polyhedra. A nonempty one has a rational point. Any fixed weak or strict comparisons between plane masses and two can be included in this choice.

There is also no loss in merging equal columns. More generally every column is primitive in the lattice generated on its minimal face. If $`v_i=g e`$ with $`g>1`$ integral and $`e`$ in that lattice, replace $`v_i`$ by $`e`$ with capacity $`g\lambda_i`$ and mark $`\chi(e)`$. The body and the cone are unchanged. The generated lattice on every face is unchanged because each face containing $`e`$ contains the minimal face of $`v_i`$. Thus all supported sites and their character are the same. The strict theorem gives a contradiction at the increased total. In particular proportional columns are equal after orienting the cone, and have the same mark. After merging we use $`n`$ for the number of directions.

## 3. A criterion on the complementary capacities

For rational $`\lambda`$ let $`D`$ be a common denominator. For any unit $`a\bmod D`$ put $`\mu_i=\{a\lambda_i\}\in(0,1)`$ and $`R=\sum_i\mu_i`$, an integer. For arbitrarily large primes $`p\equiv a\bmod D`$ by [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf#page=1), take $`k_i=p\lambda_i-\mu_i`$ copies of $`v_i`$.

Under the assumption of Section 2, **$`R\ge4`$ and there is a rational polynomial $`P`$ of degree at most $`R-3`$ taking value one at zero and vanishing at every nonzero supported site of $`B_\mu`$.** In particular the choice $`a=-1`$ gives $`R=n-4`$, so $`n\ge8`$.

Here is the proof. If $`R\le2`$, the ordinary Boolean proof with $`w`$ gives a contradiction because the number of copies is at least $`4p-2`$. Otherwise, if no such $`P`$ exists, finite-dimensional duality yields rational coefficients $`d_y`$ supported on the indicated sites and zero, with $`d_0=1`$, annihilating all polynomials of degree at most $`R-3`$. Exclude finitely many primes for all denominators and saturation indices. In lattice coordinates consider the Laurent polynomial

```math
A(\mathbf t)=
  \left(\sum_y d_y\mathbf t^y\right)
\prod_i(\mathbf t^{v_i}-1)^{k_i}.
```

At $`\mathbf t=1+X`$ its order is at least $`R-2+4p-R=4p-2`$. Indeed the Taylor coefficient of the first factor at multi-index $`\alpha`$ is the signed sum tested against the polynomial $`\prod_j\binom{y_j}{\alpha_j}`$. Multiplying by $`(t_1t_2t_3)^{-1}`$ preserves this order. As in [the lattice coefficient identity](../lattice-trace/trace.md), the coefficients $`c_u`$ of $`A`$ satisfy

```math
\sum_{u\in p\Gamma} c_u=0,\qquad
\sum_{u\in p\Gamma} c_u(u/p)=0\pmod p.
```

Every contributing $`x=u/p\ne0`$ is supported in $`B_\lambda`$. For $`u=y+\sum b_i v_i`$ with $`0\le b_i\le k_i`$, expand $`y`$ on its positive support using both real and integral coefficients. The real counts after division by $`p`$ have strict upper slack since $`k_i+\mu_i=p\lambda_i`$. On the union of the two supports, the integral lattice contains $`u`$ and hence $`u/p`$ by the excluded saturation indices. Pointedness ensures $`c_0=(-1)^{\sum k_i}d_0\ne0`$. Applying $`w`$ to the second equation now contradicts the first.

For $`R=3`$ the required separator is constant, so no nonzero supported residual site could exist. But every residual line mass is below one because the directions are distinct. A residual plane of mass at least two, or the whole configuration if no such plane exists, gives a supported site by the balanced theorem used in Section 2. This completes the proof.

The choice $`a=-1`$ gives precisely the complementary capacities $`1-\lambda_i`$. The same argument permits any unit $`a`$. Pairing $`a`$ and $`-a`$ gives $`4\le R\le n-4`$ for every unit, so at eight directions every unit gives $`R=4`$.
