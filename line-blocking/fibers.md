# Commuting variations of polynomial coefficients

[Main results and proof index](README.md)

This chapter uses the rational coefficient groups of [Nilpotent coefficients §1](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice). It applies at any fixed level and with any number of degrees. We include the details of the quotient calculation since the variations will act on chosen representatives.

## 1. Restricting a polynomial to a line

In frame coordinates $`X\in F=\mathbb R^r`$, use the group $`U=\exp\mathfrak u`$ of polynomial maps with pointwise multiplication,

```math
\mathfrak u=\bigoplus_{b\ge1}\mathcal P_b(F)\otimes V_b,
```

where $`\mathcal P_b`$ denotes homogeneous polynomials of degree $`b`$ and only finitely many terms are nonzero. Use rational bases in the $`V_b`$ adapted to the lower central spaces of $`\mathfrak u`$. In each lower central space there are again full polynomial modules, with the appropriate subspaces of $`V_b`$. We take coordinates of monomials in the logarithm divided by $`D=mL`$, with $`L`$ as in the cited construction and $`m\ge1`$ the level. The lattice $`\Lambda`$ is given by integral coordinates.

For a primitive $`c\in\mathbb Z^r`$, restriction $`R_c`$ to $`X=u c`$ maps this group onto the one-variable group $`U'`$ of logarithms $`\sum_b u^b Z_b`$ with $`Z_b\in V_b`$. Indeed take an integral linear form $`\ell`$ with $`\ell(c)=1`$ and substitute $`u=\ell(X)`$ for a section. These are homomorphisms by pointwise multiplication. The section also shows the image of $`\Lambda`$ is the full corresponding lattice $`\Lambda'`$ of $`U'`$. Hence $`R_c`$ gives a map

```math
U/\Lambda\longrightarrow U'/\Lambda'
```

carrying Haar probability to Haar probability. Here we keep the entire polynomial on that line, so several multiples can be read jointly.

Group logarithm coordinates into blocks in order of increasing lower central depth. The output block of a product is the sum of the input blocks plus a polynomial in earlier blocks only, by the bracket law. Reduction by right multiplication by lattice elements can be done successively in the same order. Thus each representative has a unique reduction to coordinates in $`[0,1)`$, and Lebesgue probability on this cube maps to Haar probability by triangular invariance under left translations. For any **fixed** $`w\in U`$, take a Haar point, lift it to this cube as $`g`$, and use $`g w\Lambda`$. This too has Haar law. Indeed each output block is the corresponding input block plus a function of earlier blocks and $`w`$, taken modulo one. This argument uses the fixed choice of lift and requires no right action on the quotient. All the same facts hold on $`U'`$, since its lower central spaces are the images by restriction. If an observation passed to a lower central quotient, we simply pull it back to the full group.

## 2. A plane of samples

Let $`c_1,\ldots,c_k`$ be primitive integral vectors on pairwise distinct rational lines. Choose integral linear forms $`\ell_1,\ell_2`$ such that

```math
(a_i,b_i)=(\ell_1(c_i),\ell_2(c_i))
```

are nonzero and pairwise nonproportional. This avoids finitely many proper algebraic sets, since each independent pair can be mapped to independent vectors. The property persists modulo every sufficiently large prime $`p`$.

Form a random polynomial $`W(X)=\sum_b W_b(X)`$ with values in the ambient nilpotent Lie algebra. In $`W_b`$ take all monomials of degree $`b-1`$ in $`X`$, each with independent coefficients uniform in $`\{0,\ldots,p-1\}`$ in every basis coordinate of $`V_b`$. In particular $`W_b`$ is constant for $`b=1`$. Both

```math
D\ell_1 W,\qquad D\ell_2 W
```

belong to $`\mathfrak u`$, their exponentials lie in $`\Lambda`$ and they commute, since their bracket vanishes pointwise. Let $`g`$ be an independent Haar lift to the cube. For $`(s,t)\in\mathbb F_p^2`$ take

```math
g_{s,t}=g\exp\!\left(\frac{D}{p}(s\ell_1+t\ell_2)W\right)\Lambda.
```

Commutativity gives independence of the integer representatives of $`s,t`$. By §1 each point has Haar law. On line $`i`$ this observation depends only on $`j=a_i s+b_i t\bmod p`$. In fact it equals

```math
Y_{i,j}=(R_{c_i}g)
\exp\!\left(\frac{D j}{p}\sum_b u^b W_b(c_i)\right)\Lambda'. \tag{1}
```

The exponential here uses the formal variable $`u`$ of $`U'`$. Changing $`j`$ by $`p`$ adds an integral lattice logarithm in the same commuting direction.

## 3. Dispersion of the individual samples

For fixed $`i`$ and distinct residues $`j,j'`$ the joint law of $`Y_{i,j},Y_{i,j'}`$ tends to product Haar as $`p\to\infty`$, uniformly in these residues. To see this, use the two reduced cubes of §1, and consider any one lower central block. Conditional on all earlier blocks of $`g,W`$, the paired entries at this block are

```math
A+\frac{j}{p}Z+\alpha,\qquad
A+\frac{j'}{p}Z+\alpha'
\pmod 1,
```

where $`\alpha,\alpha'`$ are fixed by that conditioning and the chosen residues. Here $`A`$ comes from the corresponding logarithm block of $`g`$ by restriction to the line. It is uniform modulo one in the target block since the restriction matrix is integral with an integral right inverse.
Independently, $`Z`$ consists of the corresponding entries of the $`W_b(c_i)`$, uniform modulo $`p`$ since $`c_i`$ is nonzero modulo $`p`$ and every degree $`b-1`$ has a monomial nonzero there.

For any nonconstant torus character on the pair of cubes take its deepest nonzero block, with frequencies $`\nu,\nu'`$ there. Integration forces both $`\nu+\nu'=0`$ and $`(j-j')\nu=0\bmod p`$. For large $`p`$ this is impossible for the fixed frequencies, proving the claim for trigonometric polynomials. Both marginals are exactly Haar, so approximation in $`L^1`$ on the cubes by bounded trigonometric polynomials proves convergence against products of any two fixed bounded measurable functions.

Consequently, for a measurable $`f_i:U'/\Lambda'\to[0,1]`$ of Haar mean $`w_i`$,

```math
\frac1p\sum_{j\in\mathbb F_p} f_i(Y_{i,j})
\ \longrightarrow\ w_i
  \quad\text{in probability}. \tag{2}
```

Indeed the mean is exact and the variance tends to zero by the paired calculation and a diagonal contribution of at most $`1/p`$.

## 4. Avoidance

Define for a finite or countable list of numbers $`w_i\in[0,1]`$

```math
\Phi(w)=(1-b)_+(1-s+b)_+,\qquad
s=\sum_i w_i,\qquad b=\max\{\sup_i w_i,s/2\}
```

with value zero if the sum diverges and empty supremum taken as zero.

**Lemma.** For the finite family of lines above and any such measurable $`f_i`$,

```math
\int_{U/\Lambda}\prod_i(1-f_i(R_{c_i}z))\,dz
\ \ge\ \Phi(w). \tag{3}
```

Conditionally on $`g,W`$, include each $`j\in\mathbb F_p`$ in $`A_i`$ by an independent coin of bias $`f_i(Y_{i,j})`$, making all coins independent across the lines too. Then $`|A_i|/p\to w_i`$ in probability by (2), since the additional conditional variance is at most $`1/p`$. For fixed $`(s,t)`$, the conditional probability of being missed by the resulting strips with forms $`a_i s+b_i t`$ is exactly

```math
\prod_i (1-f_i(R_{c_i}g_{s,t})).
```

Thus the expected missed fraction equals the left side of (3) by the Haar marginal of each plane sample. Apply [the finite plane estimate](finite.md) and send $`p\to\infty`$. Take the larger of the two normalized right sides. It is bounded and tends in probability to $`\Phi(w)`$, using $`(1-v)(1-s+v)=(1-s/2)^2-(v-s/2)^2`$ when $`v=\max_i w_i\le s/2`$ and $`s<2`$, proving the lemma.

One may use several groups with independent Haar laws, each line belonging to just one group and distinct within its group. Choose $`\ell_1,\ell_2`$ separately on each space so all the resulting pairs are nonzero and mutually nonproportional across the whole list. This uses the same avoidance of finitely many proper algebraic sets as in §2. Sample each group independently with the same plane parameters $`(s,t)`$. Each point now has product Haar law and the one-line calculations are unchanged, proving (3) for the product.
