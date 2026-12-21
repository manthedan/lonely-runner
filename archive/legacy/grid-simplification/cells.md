# Farey cells and a fixed degree

[Main results and proof index](README.md)

Use $`C,T,p`$ from [the statement](README.md#1-the-bounded-grid). We show how to evaluate the probability of a miss after [cutting the multiplicity](short.md). Each cell needs at most $`p+1`$ different directions. The only higher-order Fourier input is the inverse theorem for $`U^p`$.

## 1. Smooth multiples

Write each positive integer $`j\le CN`$ uniquely as $`j=m u`$, where $`m`$ has all prime factors at most $`T`$ and $`u`$ has none of these factors. Include $`1`$ among both possible factors. Group the indices with the same $`u`$. The available multipliers are

```math
I(u)=\{m\le CN/u: m\ge1,\ \text{all prime factors of }m\text{ are at most }T\}.
```

Use $`1/N`$ per root $`u`$. For any fixed $`D`$, having $`I(u)`$ equal to a specified subset $`I`$ of $`[1,D]`$ is an interval condition on $`u`$, using the next allowed multiplier after $`\max I`$. The number of indices in all groups where $`\max I(u)>D`$ is at most

```math
C N \sum_{m:\,\text{prime factors}\le T}\min(1/D,1/m)
  =\epsilon_D N,\qquad
\epsilon_D\longrightarrow0. \tag{2}
```

Indeed these roots satisfy $`u<CN/D`$, and the reciprocal sum is a product of finitely many convergent series.

At a root with $`I(u)=I`$ write $`\omega(u)\subseteq I`$ for its observed pattern, given by membership in $`H`$ of the corresponding multiples. For every possible $`I`$ and $`\omega\subseteq I`$ take the indicator of this class and this pattern on $`[1,CN]\cap\mathbb Z`$, with value zero off its root class.

After passing to a subsequence these functions have simultaneous decompositions

```math
f_{I,\omega}=g_{I,\omega}+r_{I,\omega}.
```

The $`g_{I,\omega}`$ are structured of degree at most $`p-1`$. We may take the vector $`(g_{I,\omega})_{\omega\subseteq I}`$ in the probability simplex on class $`I`$ and zero elsewhere. Each residual has normalized correlation $`o(1)`$ with every sequence of fixed complexity of degree at most $`p-1`$.

Here and below we use the [single-variable nilsequence convention](../nil/inputs.md#1-one-integer-variable). As in [the box decomposition](../ray-colors/colors.md#2-approximation-on-the-box), bounded fixed products, Lipschitz combinations, fixed congruences and interval cutoffs preserve structure. They preserve the degree bound since $`p-1\ge1`$. For a cutoff use a rescaled circle coordinate and $`L^2`$ approximation from continuous functions. The same argument gives a decomposition using only this degree. In detail, for one bounded real indicator, minimize the limiting upper mean squared error among candidate fixed-complexity real approximations and further subsequences. One may clip to $`[0,1]`$. Choose successive approximations and nested subsequences approaching the current infimum to within $`1/j`$ at step $`j`$, taking limits of all preceding errors. The infima increase to a common limit of the errors. On a diagonal subsequence the approximations are Cauchy in limiting $`L^2`$ by applying the infimum bound to their midpoints. Taking their diagonal sufficiently slowly gives a structured function with the claimed residual property. Otherwise adding a small real multiple of a correlating real or imaginary test to a sufficiently late fixed approximation, on a further subsequence, improves the limiting error by a fixed amount.

Proceed through the countably many functions by further subsequences and a diagonal. Take the joint index limit of these approximations and indicators, with the class bits. Each limiting $`g_{I,\omega}`$ is the conditional mean of $`f_{I,\omega}`$ given all the structured variables by residual cancellation against finite products and continuous approximation. In particular the simplex and support conditions hold in the limit. Projecting to the simplex on the class and setting the entries to zero elsewhere changes each vector by $`o(1)`$ in $`L^2`$, preserving all properties. Retain the joint limiting laws. In fact on any further joint extension by other structured tests of the same degree the conditional mean assertion persists.

## 2. Cells

Put $`M=\lfloor CN\rfloor`$. For consecutive reduced fractions $`a/j<b/l`$ in the Farey list of order $`M`$, including $`0/1,1/1`$, one has

```math
b j-a l=1,\quad j+l>M.
```

Each ordered coprime pair $`j,l\le M`$ with $`j+l>M`$ occurs once. To recall the elementary proof, next to a reduced $`a/j<1`$ take the largest positive $`l\le M`$ satisfying $`al\equiv-1\bmod j`$. Then $`l>M-j`$ and $`b=(1+al)/j\le l`$. Any intermediate fraction has denominator at least $`j+l`$ by unimodularity. Conversely recover $`0\le a<j`$ from the congruence for a prescribed pair.

At

```math
t=a/j+\frac{z}{jl},\qquad 0<z<1,
```

write $`(v,n)=m(\alpha(j,a)+\beta(l,b))`$ with $`\gcd(\alpha,\beta)=1`$ and $`m>0`$. For a positive speed, $`m`$ is precisely the multiplicity. With $`x=j/N`$, $`y=l/N`$, the root horizontal and scaled error coordinates are

```math
h=\alpha x+\beta y,\qquad e=\alpha z/y-\beta(1-z)/x.
```

A candidate line has $`0<h\le C`$ and $`|e|\le1`$. The possible multiples for the cut test are those with

```math
1\le m\le T,\qquad m h\le C,\qquad m|e|\le1.
```

The determinant of the map from $`(\alpha,\beta)`$ to $`(h,e)`$ is $`-1`$. For two distinct candidate lines the absolute determinant is therefore a positive integer $`<2C`$ off null boundaries. In fact there are at most $`p+1`$ candidates by [the rectangle estimate](rectangle.md) applied to the image lattice in coordinates $`(h/C,e)`$, of covolume $`1/C`$.

Restrict to $`x,y\ge\xi`$ for a small fixed $`\xi>0`$. The omitted intervals have total measure $`O_C(\xi)`$ since for $`j<\xi N`$ there are at most $`j`$ choices of $`l`$, all $`\gg_C N`$, each contributing $`1/(jl)`$, and conversely. The candidate pairs now range over a fixed finite set by the determinant formula. The active primitive pairs and the sets of possible multiples are constant on regions cut out by finitely many polynomial inequalities in $`x,y,z`$, with null boundaries. Here we ignore equalities on boundaries, costing $`o(1)`$ in the integrated count. Indeed a bounded Riemann integrable weight on this compact range is approximable in the normalized sums with $`z`$ integrated by finite sums of box indicators, using upper and lower sums. Include the bounded density $`1/(xy)`$ arising from $`dt=dz/(jl)`$, using $`1/N^2`$ per pair of denominators. This justifies the generic count of candidates also when $`2C`$ is an integer.

For each candidate take its root index

```math
i=\alpha j+\beta l=c u,\qquad
c\text{ with all prime factors }\le T.
```

Here $`u`$ is the corresponding root of §1. All possible multiples $`m i`$ belong to this same group. Require $`\max I(u)\le D`$ at every candidate. This loses at most $`2\epsilon_D`$ in total time by (2), since every such candidate has a hit at its index in the full box.

## 3. Replacing each line by its conditional probability

Keep $`\xi,D`$ fixed. Work only in the retained region of §2. For a candidate $`i=c u`$ the absence of selected hits of multiplicity at most $`T`$ there means that the pattern avoids all $`m c`$ with $`m`$ possible on the line. Set

```math
w_i(u)=\sum_{\substack{\omega\subseteq I(u)\\
\omega\text{ avoids all such }m c}}g_{I(u),\omega}(u).
```

We claim that the measure of times in this region missing the cut list equals the integral of $`\prod_i w_i(u_i)`$ on the same region, up to $`o(1)`$. The product runs over the candidate lines, using one if there are none.

To prove this, fix all candidate pairs, possible multiples, $`c`$ and $`I`$ at each position. These have finitely many choices. The conditions for $`c`$ involve only fixed congruences and those for $`I`$ add interval cuts. Expand the original miss indicators in the $`f_{I,\omega}`$. By multilinearity we need cancellation for a product with one distinguished residual at a form

```math
u_i=(\alpha j+\beta l)/c
```

and arbitrary bounded factors of the other forms. A repeated value at some particular pair $`(j,l)`$ does not change nonproportionality of the forms. All real weights are Riemann integrable functions of $`(x,y,z)`$ as above, except for the fixed congruences and $`\gcd(j,l)=1`$. Testing coprimality only up to a fixed prime limit $`A`$ costs $`O_{C,\xi}(1/A)`$, by summing the number of pairs divisible by each larger prime. We may thus use fixed congruences and send $`A`$ to infinity at the end.

Change integer coordinates to two independent primitive forms $`i_1,i_2`$, using the distinguished one first and another candidate second. If there is only one candidate append any independent integral form with trivial factor. The new coordinates range in a box of side $`O_{C,\xi}(N)`$ subject to fixed congruences from the determinant and all imposed levels. Split into residue classes. Approximate the real weights in the coordinates $`(i_1/N,i_2/N,z)`$ by rectangles as in §2, then integrate $`z`$. Thus the two box cutoffs and both residue conditions can be absorbed into the first two functions. In particular they do not raise the number of forms.

For clarity we detail the finite-group cancellation. Use the variables $`i_1,i_2`$ in a prime cyclic group of order $`P\asymp N`$, the constant large enough in terms of all fixed forms and boxes. Encode each further linear form by its integer numerator after expressing it in these variables, clearing its fixed denominator. On the resulting bounded range of that numerator the desired factor is a bounded function of the integer numerator alone. It may be defined as zero if divisibility fails. The first two factors have their box restrictions built in, so taking $`P`$ larger than twice all ranges gives the original sum up to bounded normalization, with no wraparound. Every pair of forms is nonproportional modulo $`P`$ for large $`N`$.

The first factor, the residual evaluated at $`i_1/c`$ with its fixed congruence and interval constraints, has $`U^p`$ norm tending to zero. Otherwise [Manners, Theorem 1.1.2](https://arxiv.org/pdf/1811.00718#page=2) supplies a correlation bounded away from zero with a fixed-complexity nilsequence of degree at most $`p-1`$. By [the cyclic comparison](../nil/inputs.md#2-cyclic-groups) the restriction to $`i_1=c u`$ is an allowed test at $`u`$. The cutoffs preserve cancellation by §1, contradicting the residual property.

Apply [the repeated Cauchy argument](../ray-colors/colors.md#3-cancellation-on-a-line) to the at most $`p`$ remaining factors. For each use translations in its kernel with distinguished coordinate equal to the translation parameter. Cauchy removes that factor and all its translates while taking one further multiplicative difference of the distinguished factor. Pad with constant factors if needed to take $`p`$ differences. This bounds the normalized sum in absolute value by the first factor's $`U^p`$ norm. Hence each residual term tends to zero, proving the claim.

In particular if $`H`$ almost covers, then for each fixed $`\xi,D`$,

```math
\int_{\mathrm{retained}}\prod_i w_i(u_i)\,dt=o(1), \tag{3}
```

by [the multiplicity cutoff](short.md). All terms of the product are nonnegative.
