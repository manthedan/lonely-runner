# Projective ratios of rational samples

[Main results and proof index](README.md)

Write $`H(r)=\max(|u|,|v|)`$ for a rational number $`r=u/v`$ in lowest terms. Let $`F`$ be the field of rational sequences of height $`N^{O(1)}`$ taken modulo a fixed nonprincipal ultrafilter as $`N\to\infty`$. Let $`K`$ be the subfield of sequences of height $`N^{o(1)}`$. All estimates here are along this ultrafilter. Call an element of $`K`$ small.

## 1. From a projective chart to an affine one

**Lemma.** Suppose there are infinitely many distinct points

```math
\theta_i=a_i/x_i,\qquad z_i=1/\theta_i=x_i/a_i,
```

where $`a_i`$ is a nonzero small integer and $`x_i`$ is a nonzero integer of polynomial size. If every projective cross ratio of four of the $`\theta_i`$ is small, then every ratio

```math
\frac{z_i-z_j}{z_i-z_k} \tag{1}
```

on three distinct points is small.

The argument uses only arbitrarily many fixed points at a time. It also applies if a specified triple extends to such sets of every fixed finite size.

**Proof.** Inversion preserves cross ratios. Choose three fixed $`z`$'s and let

```math
U\longmapsto\frac{AU+B}{CU+D}
```

send $`\infty,0,1`$ respectively to them. This is a fractional linear map with integral entries of polynomial size and $`AD-BC\ne0`$. For example, for $`z_1,z_2,z_3`$ take $`D=1`$, $`C=(z_3-z_2)/(z_1-z_3)`$, $`A=z_1 C`$ and $`B=z_2`$, then clear denominators. The required polynomial bound depends only on the three anchors. Each preimage is a projective point $`[u_i:v_i]`$ represented by coprime small integers since, except at the anchors, the preimage is a cross ratio. Thus

```math
x_i(Cu_i+Dv_i)=a_i(Au_i+Bv_i).
```

Put $`g=\gcd(C,D)`$, $`(C',D')=(C,D)/g`$ and $`E_i=C'u_i+D'v_i\ne0`$. For different indices,

```math
\gcd(E_i,E_j)\mid u_i v_j-u_j v_i
```

by taking the two linear combinations that extract $`C'`$ and $`D'`$ times this determinant. Also

```math
E_i\mid a_i(AD'-BC').
```

Indeed $`E_i`$ divides $`a_i(Au_i+Bv_i)`$, hence divides $`a_i(AD'-BC')`$ times either coordinate of the primitive pair $`(u_i,v_i)`$.

For any fixed $`L`$ points these divisibilities give

```math
\prod_{i=1}^L |E_i|
  \le |AD'-BC'|\prod_{i=1}^L |a_i|
\prod_{1\le i<j\le L}\gcd(E_i,E_j)
  \le N^{O(1)+o_L(1)}. \tag{2}
```

For the first inequality, the product is bounded by the least common multiple times the product of all pair gcds, as seen prime by prime. The exponent in $`O(1)`$ depends only on the anchors. If $`\max(|C'|,|D'|)\ge N^\delta`$ for some fixed $`\delta>0`$, then every pair of distinct indices satisfies

```math
\max(|E_i|,|E_j|)\ge N^{\delta-o(1)}
```

by solving the two independent linear equations. Thus at least $`L-1`$ terms in the product are this large, contradicting (2) for sufficiently large fixed $`L`$. Hence $`C',D'`$ are small. The difference formula now gives

```math
\frac{z_i-z_j}{z_i-z_k}
  =\frac{u_i v_j-u_j v_i}{u_i v_k-u_k v_i}\frac{E_k}{E_j}
\in K
```

as claimed.

## 2. A triple with a prescribed relation

Suppose three of the points have integer labels $`x,y,z`$ of maximum absolute value $`N^{\mu+o(1)}`$ with $`\mu>2`$, common gcd $`N^{o(1)}`$, and a primitive integral relation of height $`N^{1+o(1)}`$. Then the small-cross-ratio hypothesis is impossible.

Indeed (1) gives a nonzero linear relation over $`K`$ among $`x/a,y/b,z/c`$ for the associated small numerators $`a,b,c`$. Clearing the small denominators gives a nonzero integral relation of height $`N^{o(1)}`$ among $`x,y,z`$. It is independent of the prescribed relation by primitivity and the height gap. The cross product of the two relation vectors is a nonzero integer multiple of $`(x,y,z)/\gcd(x,y,z)`$, yet has height at most $`N^{1+o(1)}`$. This is a contradiction. Only the common gcd on this triple is used. Neither a within-list gcd bound nor a residue condition on the other labels is needed.

There is a second version for triples outside the original relation family. Assume

```math
\frac{\max(|x|,|y|,|z|)}{\gcd(x,y,z)}\ge N^{1+\xi}
```

for some fixed $`\xi>0`$, and suppose integers $`A,B,C`$ of magnitude at most $`N^{1+o(1)}`$ satisfy

```math
xA+yB+zC=0,\qquad aA+bB+cC\ne0.
```

Again the small-cross-ratio hypothesis is impossible. Indeed (1) gives

```math
u x/a+v y/b+w z/c=0,\qquad u+v+w=0
```

with $`u,v,w\in K`$ not all zero. This relation vector annihilates $`(a,b,c)`$ and the given relation vector does not, so they are independent. Clearing the small denominators gives the same contradiction by the cross product. This version requires neither primitivity nor a lower bound on the coefficient sizes.

An extra point at $`0`$ immediately gives (1) by inversion for any three finite nonzero points using that fourth point. For an extra point at $`\infty`$ the triple ratio $`(\theta_i-\theta_j)/(\theta_i-\theta_k)`$ itself is small. Under the stronger pairwise gcd bound $`N^{o(1)}`$ this is already impossible for three points containing one polynomially large label. To see it, permute the points to make $`x_k`$ large and write

```math
\frac{\theta_i-\theta_j}{\theta_i-\theta_k}
  =\frac{x_k(a_i x_j-a_j x_i)}{x_j(a_i x_k-a_k x_i)}.
```

Only a divisor of size at most $`|a_k|\gcd(x_k,x_i)\gcd(x_k,x_j)`$ can cancel from $`x_k`$.

## 3. Quadratic differential criterion

The same conclusion holds if instead of assuming small cross ratios one knows that for every $`K`$-derivation $`\partial:F\to F`$ there is a polynomial $`f_\partial`$ over $`F`$ of degree at most two such that

```math
\partial\theta_i=f_\partial(\theta_i)
```

for every sampled point. Indeed write $`f_\partial(T)=b_0+b_1 T+b_2 T^2`$. Then

```math
\frac{\partial(\theta_i-\theta_j)}{\theta_i-\theta_j}
  = b_1+b_2(\theta_i+\theta_j).
```

The four terms cancel in the logarithmic derivative of a cross ratio. An element killed by all these derivations is algebraic over $`K`$. Otherwise it extends to a transcendence basis, on which one may differentiate with respect to this element and extend uniquely through the algebraic extension in characteristic zero by differentiating minimal polynomials. Finally $`K`$ is relatively algebraically closed in $`F`$. A rational root of any nonzero fixed-degree polynomial over $`K`$, after taking out a power of the variable and clearing denominators, has small height by the rational root theorem.
