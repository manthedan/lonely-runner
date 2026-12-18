# Polynomial approximation and testing on the cyclic group

[Main results and proof index](README.md)

## 1. Conventions

Let $`G=\mathbb Z/P\mathbb Z`$ for a prime $`P`$. We consider functions on $`G^j`$ obtained as periodic nilsequences.
Here $`\Psi(n)=F(g(n)\Gamma)`$ on $`\mathbb Z^j`$. We use the [nilmanifold conventions](../nil/inputs.md#1-one-integer-variable) with connected simply connected nilpotent group $`H`$, lattice $`\Gamma`$ and rational Mal'cev coordinates. The coset $`g(n)\Gamma`$ is periodic of period $`P`$ in each variable. The bounds cover the dimension, rationality of the basis, coordinate polynomial degrees and Lipschitz norm including the supremum of $`F`$ on $`H/\Gamma`$. Polynomial coefficients can be arbitrary real numbers.

These conventions allow any fixed finite product and bounded Lipschitz combination of the prime cyclic nilsequences used in [the inverse theorem](../nil/inputs.md#2-cyclic-groups) after affine substitutions in integer variables. Indeed the lift to the integers by [Manners, Proposition C.17](https://arxiv.org/pdf/1811.00718#page=123) has bounded coordinate degrees. The coset, which is the original polynomial map on the cyclic group, remains periodic under such substitutions. No periodicity is required of the output on the group before passing to the quotient.

To justify the filtration convention, take the lower central filtration with each positive step repeated a fixed number of times at least the coordinate degree bound in a basis adapted to the lower central filtration. By [Green and Tao, Proposition A.10](https://arxiv.org/pdf/0709.3562#page=59) such an adapted basis has bounded complexity. All lower central subspaces are rational with bounded data by the bracket bounds. Polynomial degrees in the adapted coordinates are bounded since coordinate changes are polynomial of bounded degree by nilpotence. Then [Lemma 6.7](https://arxiv.org/pdf/0709.3562#page=31) gives polynomiality for the repeated filtration. All changes of metric needed for fixed rational data preserve bounded Lipschitz norms on the compact quotients. Equivalently one can work with the finite list of possible structures at bounded dimension and rationality, in which the structure constants and integral coordinate lattices are fixed.

## 2. Approximation

Take $`|f|\le1`$ on $`G`$ and fix $`l\ge2`$. For any fixed $`\epsilon'>0`$ write $`f=g+h`$, with $`|g|\le1`$, $`\|h\|_{U^l}\le\epsilon'`$ and $`g`$ a bounded-complexity periodic nilsequence as in Section 1. Complexity can depend on $`l`$ and $`\epsilon'`$ only. Indeed the [cyclic inverse theorem of Manners](https://arxiv.org/pdf/1811.00718#page=2), in the [nilsequence convention](../nil/inputs.md#2-cyclic-groups), gives such a decomposition by energy increment. Start at $`g=0`$. If the residual has $`U^l`$ norm above the target, apply the theorem to $`(f-g)/2`$. After rotating the output phase we have a test $`T`$, $`|T|\le1`$, of bounded complexity with $`\Re\langle f-g,T\rangle\ge c>0`$ for fixed $`c`$. Replace $`g`$ by the projection of $`g+cT`$ onto the closed unit disk pointwise. The squared $`L^2`$ error drops by at least $`c^2`$. This Lipschitz operation on a product of nilmanifolds preserves bounded complexity and periodicity, and only a bounded number of iterations occurs.

## 3. Testing by a nilsequence

Fix a complexity bound as in Section 1. There is a fixed $`r\ge2`$ such that for each $`\eta>0`$,

```math
\left|\mathbb E_{n\in G} f(n)\Psi(n)\right|
  \le\eta+C_\eta\|f\|_{U^r} \tag{4}
```

for $`|f|\le1`$ and any periodic nilsequence $`\Psi`$ of this complexity. Here and below $`C_\eta`$ may depend on the complexity bound. We give the compactness details to make the uniformity in the coefficients explicit.

Take an adapted filtration $`H_\bullet`$ as in Section 1, of degree $`\le r-1`$, and consider tuples in $`H`$ indexed by subsets $`S\subseteq\{1,\ldots,r\}`$. Require that each coordinate of weight $`i`$ be the restriction of a real polynomial of total degree $`\le i`$ on the Boolean cube. This is a closed subgroup. Indeed the coordinate polynomials extend the tuple to a polynomial map on $`\mathbb Z^r`$ by GT Lemma 6.7, and these maps form a group by [GT Proposition 6.2](https://arxiv.org/pdf/0709.3562#page=28). The coordinate conditions are closed linear constraints in the chart.

The coordinatewise image of this subgroup in $`(H/\Gamma)^{2^r}`$ is compact. To see this, reduce the vertices in increasing order of $`|S|`$. At vertex $`S`$, coordinates of weight $`i<|S|`$ are bounded in terms of earlier ones by the alternating sum identity on its face of subsets. For higher coordinates, right multiply every vertex containing $`S`$ by one common element of $`\Gamma\cap H_{|S|}`$ to reduce those coordinates at $`S`$ into $`[0,1)`$. This can be done by successive integral powers of the ordered Mal'cev generators, since multiplying on the right by the generator for one coordinate preserves earlier coordinates and adds one to that coordinate. This tuple of multipliers belongs to our subgroup, since the indicator of containing $`S`$ has degree $`|S|`$. Already treated vertices are unchanged. Thus bounded lifts exist and the image is compact by closedness of the lifted conditions.

The image tuple is determined by its vertices other than $`\varnothing`$. Indeed if two lifts agree modulo $`\Gamma`$ there, their pointwise quotient, in the order $`a^{-1}b`$, belongs to $`\Gamma`$ at those vertices. The alternating sum on the full cube vanishes for every coordinate of the quotient. Thus the remaining vertex has integral coordinates too. By compactness, the missing vertex depends continuously on the other ones.

Now $`F`$ at the missing vertex can be approximated within $`\eta`$ by finite sums of products of continuous functions of separate remaining vertices by Stone–Weierstrass. We may bound the sum of the products of supremum norms in terms of $`\eta`$ and the given complexity only. Indeed bounded Lipschitz tests admit a finite net in uniform norm on each of the finitely many compact quotients. Substitute the tuples from $`g(n+\sum_{i\in S}h_i)`$ with $`n,h_i\in G`$, using integer lifts and periodicity. These tuples meet the conditions by affine substitution. Average over $`n,h_i`$. The Gowers Cauchy–Schwarz inequality on the resulting cubes bounds each product against $`f(n)`$ by $`\|f\|_{U^r}`$ times the product of those supremum norms, proving (4).
