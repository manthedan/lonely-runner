# Projection at a fixed speed

[Main results and proof index](README.md)

Use the [three lists and weights](central.md#1-the-cut) in the proof of (1) there. Refer to $`x,y`$ as the ordinary labels and $`z`$ as the structural label. Its index $`j_z`$ has $`\|Bj_z\|\le T`$ and $`z=bj_z`$. The first two labels are comparable to $`NX`$ and satisfy $`(x,\gamma),(y,\gamma)\le X^{o(1)}`$ uniformly.

## 1. The subspace and its quotient

At each $`x`$ form the lattice and real subspace

```math
\Lambda_x=\{Bj:j\in\mathbb Z^d,\ x\mid b j\},\qquad
K_x=\operatorname{span}_{\mathbb R}\{u\in\Lambda_x:\|u\|\le X^{1/(2d)}\}.
```

The index of $`\Lambda_x`$ in $`B\mathbb Z^d`$ is $`x/(x,\gamma)`$ by the image of the speed map modulo $`x`$. Thus

```math
\det\Lambda_x=x/(N(x,\gamma))\ge X^{1-o(1)}.
```

Consequently $`K_x`$ is proper, since $`d`$ vectors of the size used to generate it have determinant at most $`X^{1/2}`$. We can discard $`z`$ with $`Bj_z\in K_x`$ at a cost $`o(N^2)`$ in weight over all $`x`$, **before selecting the band**. Indeed in a reduced basis of $`B\mathbb Z^d`$ use the usual coordinate box of volume $`O_T(N)`$ with every side tending to infinity. A nonzero real linear condition on the indices fixes at least one coordinate given the others. This excludes $`o(N)`$ labels per $`x`$ uniformly, so use the pair cap. Make the same exclusion at $`y`$.

Write $`\pi_x`$ for orthogonal projection to $`K_x^\perp`$. We record a counting bound on coordinates of $`\pi_x Bj_z`$. As usual [basis reduction](../slope-radial/local.md#4-dual-coordinates) gives lengths comparable to successive minima with product comparable to covolume, and bounds the coordinates in such a basis by fixed multiples of the vector norm divided by these lengths. The subspace $`K_x`$ is spanned by lattice vectors. Its lattice $`K_x\cap B\mathbb Z^d`$ has some covolume $`D_x`$, taking one for dimension zero, and all its successive minima are at most $`X^{1/(2d)}`$. The quotient

```math
\pi_x B\mathbb Z^d
```

is a lattice of covolume $`1/(N D_x)`$ by extending a basis of the primitive sublattice in $`K_x`$. Its largest successive minimum tends uniformly to zero since the images of the original basis columns span. Choose a reduced basis in the quotient, with lengths $`1/T_i`$. Then $`\prod_i T_i\asymp N D_x`$, each $`T_i\to\infty`$ uniformly, and the projected integral coordinates $`k_i`$ of our labels satisfy $`|k_i|\ll_T T_i`$.

For any prescribed $`k_i`$ the number of labels is

```math
\ll_{d,T} N X^{1/2}/T_i. \tag{1}
```

Indeed there are $`O_T(N D_x/T_i)`$ choices of the other quotient coordinates. At each projected point, differences of lifts come from the lattice in $`K_x`$ in a ball of radius $`2T`$. Counting in its reduced basis gives at most $`O_{d,T}(X^{1/2}/D_x)`$ choices by the upper bound on all its minima. This proves (1), including when the subspace has zero dimension.

## 2. A divisibility test

Select [the band (3)](central.md#3-a-band-above-the-very-small-range). For a nonzero integer $`m`$ put

```math
\omega_H(m)=\#\{p\le H:p\mid m\}.
```

We may require

```math
\omega_H(m)\le S^{2100} \tag{2}
```

on every label in all three positions and every **nonzero** projected coordinate of $`z`$ at each of the other two positions. Only the coordinates for the two labels in the triple are tested. This costs $`o(N^2(\log S)^{-100})`$ weight. For a uniform positive integer in any initial interval,

```math
\mathbb E 2^{\omega_H(m)}
  \le\prod_{p\le H}(1+1/p)\ll1+\log H.
```

For labels use the full range $`O_T(N X)`$ and the fact that each label costs at most $`O(N)`$ weight by the pair cap. For projected coordinates use (1) at each $`x`$ and the same argument at $`y`$, again with the pair cap. The factor $`2^{-S^{2100}}`$ from Markov absorbs both $`X`$ and $`X^{1/2}`$ since $`\log X\le S^{2000}`$.

Fix $`x,y`$ and consider any family of congruences

```math
A y+B' z\equiv0\pmod x,\qquad
0<|A|,|B'|\le H^3, \tag{3}
```

where each endpoint $`z`$ has passed the exclusion in §1 and (2) on its projected coordinates at $`x`$. If the family is nonempty, take one solution $`A_0,B_0,z_0`$. Select any nonzero coordinate $`k_0`$ of $`\pi_x Bj_{z_0}`$. For every other solution

```math
B(A_0 B' j_z-A B_0 j_{z_0})\in\Lambda_x.
```

This vector has length at most $`2T H^6\le X^{1/(2d)}`$ eventually, by $`\kappa=1/(100d)`$ and $`H\le X^{2\kappa}`$. Its projection is therefore zero. In the chosen coordinate this gives $`A_0 B' k=A B_0 k_0`$. Hence

```math
B'\mid A D,\qquad D=B_0 k_0\ne0,\qquad
\omega_H(D)\le S^{2100}+O(S). \tag{4}
```

The integer $`D`$ works for all the congruences in (3) at once. It can be of superpolynomial size in $`H`$.

## 3. Lists of possible coefficients

We verify the hypotheses needed from [the divisibility argument along three edges](../slope-path/arithmetic.md#2-weighted-triples). Write $`a,b',c`$ for the original signed coefficients at $`x,y,z`$, so $`a x+b' y+c z=0`$, and use $`u_i,C_i`$ from [the normalized coefficients](central.md#1-the-cut). As in that argument call a positive integer through $`H`$ admissible if its part on primes up to $`\exp((\log S)^2)`$ is at most $`\exp(\sqrt S)`$. The opposite divisor estimates permit restricting to admissible $`C_i`$ at cost $`o(N^2(\log S)^{-100})`$ by the same exponential bound. An integer $`m\ne0`$ with $`\omega_H(m)\le O(S^{2100})`$ has at most $`H^{o(1)}`$ admissible divisors through $`H`$. Indeed the small-prime part has at most $`\exp(\sqrt S)`$ choices. The remaining factors number at most $`S/(\log S)^2`$ with repetition and each has at most $`O(S^{2100})`$ choices.

At fixed $`x,y`$ apply (4) directly with $`A=b',B'=c`$. Since $`(b',c)\mid x`$, we have $`c\mid xD`$, allowing $`H^{o(1)}`$ choices for $`C_z`$ by (2) and (4). Each choice above $`H^\zeta`$ costs at most $`H^{-\zeta}`$ at this pair by the opposite divisor estimate. Let $`\zeta`$ decrease slowly to zero to retain

```math
C_z\le H^{o(1)}. \tag{5}
```

For the second use of (4), fix $`x`$ and take the paths of three edges

```math
y,\ z,\ y',\ z'
```

among our triples containing $`x`$. Write $`b'_i,c_i`$ for the ordinary and structural coefficients at edges $`i=1,2,3`$ other than the coefficient at $`x`$. The three equations modulo $`x`$ give

```math
b'_1 c_2 b'_3 y+c_1 b'_2 c_3 z'\equiv0\pmod x.
```

The endpoint $`z'`$ passed all the tests at this same $`x`$. Thus at fixed $`x,y`$ all paths are covered by (4), which gives

```math
C_{y'}\mid b'_1 b'_3 x D \tag{6}
```

for the normalized second-edge coefficient $`C_{y'}`$, using $`(b'_2,c_2)\mid x`$.

Here is the [path count](../slope-path/arithmetic.md#3-recovering-the-two-ordinary-coefficients) with the new divisibility condition. Fix $`\zeta>0`$. Restrict to triples for which the weight at $`x,y`$ with their value of $`C_y`$ is at most $`H^{-\zeta}`$. If the restricted weight $`M_0`$ is at least $`N^2 H^{-o(1)}`$ on a subsequence, prune in each fixed-$`x`$ graph all vertices of current weighted degree below $`M_0/(4N^2)`$ until stable. This costs at most $`M_0/2`$ over all graphs. The sum of products of weights over paths with repetitions is then at least $`(M_0/2)(M_0/(4N^2))^2`$ by extending each middle edge on both sides.

When $`(C_{y'},b'_1 xD)>H^{\zeta/2}`$, the number of possible gcds after fixing the first edge is $`H^{o(1)}`$ by admissibility and (2), (4). Each costs at most $`H^{-\zeta/2}`$ in second edges by the opposite divisor bound at $`x,z`$ and the third edges cost at most one. Otherwise (6) shows that $`C_{y'}`$ is the product of an integer at most $`H^{\zeta/2}`$ and a divisor of $`b'_3`$. At a fixed third edge there are only $`H^{\zeta/2+o(1)}`$ such choices by the same divisor bound, and each costs at most $`H^{-\zeta}`$ in second edges by the restriction at $`x,y'`$. First edges then cost at most one. The two bounds give at most $`O(N^2 H^{-\zeta/2+o(1)})`$ for the path sum, a contradiction.

Thus the restricted weight saves a fixed power of $`H`$ at fixed $`\zeta`$. Let $`\zeta\downarrow0`$ slowly and use the argument also with $`y`$ as the anchor. By the pair cap we have, up to negligible deletions,

```math
\#\{(C_x,C_y):\text{retained at }x,y\}\le H^{o(1)}. \tag{7}
```

The slowly decreasing choices here and for (5) can be made with total weight loss $`o(N^2(\log S)^{-100})`$.

## 4. Conditional entropy

We give the remaining changes to [the entropy proof](../slope-path/entropy.md). In its popular prime set $`\mathcal P`$ use only primes through $`H`$ dividing at least $`N/S^{2500}`$ labels in one position. By (2) we still have $`|\mathcal P|\le S^{5000}`$ eventually. The cost of pairs sharing a prime **through $`H`$** outside $`\mathcal P`$ is $`O(N^2 S^{-400})`$ since each label involves at most $`S^{2100}`$ such primes. That is enough because $`u_i\le H`$ and its primes divide the two opposite labels.

The [light slope selection](../slope-path/entropy.md#1-prime-supports) and [encoding of the common factors](../slope-path/entropy.md#2-encoding-the-u_i) now apply unchanged. To specify the inputs, every $`u_i`$ is determined by the three labels' valuations on $`\mathcal P`$ via (2) of the central argument, the part of each $`C_i`$ there can be restricted to $`\exp(S^{.1})`$ by the opposite divisor estimate, and the fixed-slope divisor estimate applies on the nonlight positions. The two-row determinants in the encoding estimate are determinants of the **coefficients** of size at most $`2H^2`$. Thus no bound on the untruncated prime counts of the labels enters. With $`\mathcal H`$ denoting Shannon entropy, $`\eta=10^{-6}`$, and $`I`$ the common set of light positions, the cited bound on a portion of weight at least $`N^2(\log S)^{-600}`$ is

```math
\sum_{\{i,j\}}\mathcal H(u_1,u_2,u_3\mid x_i,x_j)
  \le (1-\eta/2)U+o(S),
  \qquad U=\mathbb E\sum_{i\in I}\log u_i.
```

Use probability proportional to weights on this portion.

Given any pair of labels the entropy of the three coefficients is at least $`\mathbb E\log h-O(\log\log S)`$ since each triple has weight at most $`1/h`$ and the coefficients determine the remaining label. For the upper bound, after specifying the $`u_i`$, the signs and $`C_z`$, use (7) at $`x,y`$. At $`x,z`$ specify $`C_x`$ with cost at most $`\mathbb E\log C_x+O(\log S)`$ by reference probabilities proportional to $`1/n`$ on integers through $`H`$. Then $`C_y`$ is an admissible divisor of the known nonzero integer

```math
a x+c z=-b' y.
```

It has just $`H^{o(1)}`$ possibilities. Indeed using **one** retained solution for these data on the right shows that the integer has $`\omega_H`$ at most $`S^{2100}+O(S)`$ by (2). At $`y,z`$ interchange the ordinary positions. The signs and $`C_z`$ cost $`o(S)`$ by (5), so summation gives

```math
3\mathbb E\log h\le
  (1-\eta/2)U+\mathbb E(\log C_x+\log C_y)+o(S).
```

The left side minus the two $`C`$ costs is at least $`U`$ since $`u_i C_i\le h`$ for each position, and at least $`\mathbb E\log h\ge S/2`$ since $`C_x,C_y\le h`$. These two lower bounds give a contradiction. This proves [the small-relation cut](central.md#1-the-cut).
