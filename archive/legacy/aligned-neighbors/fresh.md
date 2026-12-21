# A fresh vector subject to one more congruence

[Results](README.md) · [Alignment](alignment.md) · [Comparison](comparison.md)

Use the source data of [Alignment](alignment.md), filling undefined directions with fixed choices in local basis coordinates before reading the lattice representatives as in [Real Flags](../real-flags/observations.md#1-information-in-the-local-frames). We work conditionally on the base and ordinary lattices when computing probabilities. In particular, a direction at one prime can have a specified incidence with the other direction at the same prime in the same factor. The pairs of directions are independent over different primes and indices, with each member separately uniform.

## 1. A single factor

Fix an auxiliary prime $`l`$. Let $`p,q`$ be other primes with $`p<q\le 2p`$, and fix the hyperplanes at $`l,p`$. Suppress the factor index and use $`r`$ for its rank. In (9) suppose the target has a primitive short vector with reduction in the transported $`l`$-hyperplane. Thus some $`w`$ in (9) satisfies

```math
0<|w|<R=\delta q/t^{1/r},\qquad w\in L_p\cap L_l.
```

Here and below $`t=q/p`$. Transport at $`l`$ uses (4) whenever $`p,q\notin J_l`$. In (9) the local condition on $`w`$ at $`l`$ is unchanged since $`q`$ is a unit there.

Suppose $`\lambda_1(L_p)\ge\delta`$. Then $`w\bmod q`$ is nonzero since $`q^{-1}w`$ would otherwise lie in $`L_p`$ with length below $`\delta`$. In addition $`w`$ is primitive in $`L_p`$. A prime divisor of its content could not be $`q`$ and division by any other such prime leaves the same residue line in (9), contradicting target primitivity.

Let $`a_1\le\cdots\le a_r`$ be the successive minima of $`L_p`$. For $`a_r=o(p)`$ the conditional probability of success in the random choice of the line at $`q`$ is at most

```math
\frac{c_r\delta^r}{l}+o(1). \tag{11}
```

Indeed [the primitive count (6)](../sharp-lines/primitive.md#2-the-primitive-count-before-projection) applies in each residue class modulo any fixed integer in $`L_p`$ by the same tiling argument. Retain at $`l`$ only the nonzero residues of the hyperplane, using the isomorphism of reductions with the ordinary lattice. The primitive upper bound is thereby multiplied by $`(l^{r-1}-1)/(l^r-1)\le1/l`$, by including $`l`$ in the finite sieve and then exhausting the other primes. Multiply by the probability of a fixed line, at most $`q^{1-r}`$. The error here tends to zero at fixed $`l,\delta`$ along any such sequence.

In rank two, even if $`a_1`$ is bounded, the conditional probability is at most

```math
\frac{2\delta^2}{l}+o(1). \tag{12}
```

Take a basis beginning with a shortest vector of length $`a_1`$. For the two coefficients $`m,n`$ of $`w`$ choose the sign with $`n>0`$, handling $`n=0`$ separately by at most one primitive line. The orthogonal step of the second basis vector has length $`p/a_1`$. Thus $`n<R a_1/p`$ and at each $`n`$ the allowed $`m`$ lie in an interval of length at most $`2R/a_1`$. The congruence modulo $`l`$ either fixes $`m\bmod l`$ or requires $`l\mid n`$. In either case there are at most

```math
1+2R^2/(lp)+R a_1/p
```

choices including the first line. Multiply by $`1/(q+1)`$. Since $`R^2/p=\delta^2 q`$ and $`a_1\ll\sqrt p`$, this proves (12).

## 2. The empirical estimate

Set $`w_i=c_{r_i}\delta^{r_i}`$ so that $`B=\prod_i w_i`$. Fix $`0<\epsilon<1/4`$ and use uniform prime choices $`p<q\le(1+\epsilon)p`$. For each sample of the frames call $`i`$ old at $`p`$ if $`\lambda_1(L_{i,p})<\delta`$.

For fixed $`\delta,l`$, almost surely for all sufficiently large $`p`$ the following statements hold for (9) with the directions on the sample. The target test uses the transported hyperplane at $`l`$, meaning the ordinary congruence of §1 on the rational representatives in (9).

1. If there is no old index, the fraction of choices satisfying the target test $`E_l`$ is at most $`4 B/l^n`$.
2. Otherwise there is exactly one old index $`i`$. The fraction satisfying $`E_l`$ is at most $`2 B/(w_i l^{n-1})`$. In this case, for any success, a primitive vector $`v_u`$ in $`\Lambda_i`$ satisfies

```math
|v_u|<\delta,\qquad H_p(u)=H_l(u)=1 \tag{13}
```

in the filled data. If the source hyperplanes at $`p,l`$ are both defined then (13) holds with the intrinsic indicators.

For (13), a short vector in $`L_{i,p}`$ gives a short primitive vector there which is primitive in the original lattice for large $`p`$. Indeed any lost primitivity requires a multiple of $`p`$, impossible for bounded length in a fixed lattice. Its image has length below $`2\delta`$ in (9). Therefore it lies on the unique target line in the test, forcing the $`l`$ congruence on that image and giving the result.

For the fractions, by [Sharp Lines, Fractions §1](../sharp-lines/fractions.md#1-the-possible-exception), along any sequence of primes take a subsequence along which the first minimum tends to infinity except at most in one factor. The second minimum tends to infinity in every factor. In particular there is eventually at most one old index, and the last minimum is $`o(p)`$ in every factor except possibly one of rank two. Multiply (11) over the non-old factors, using (12) if needed for one exceptional rank-two factor. Since $`2/c_2<3`$, the resulting products give the claimed upper bounds for the conditional expectations with room to spare. This proves the expectation estimates along the full sequence, by the subsequence argument. The computation at any $`p`$ conditions on the base, ordinary lattices and direction pairs at $`p,l`$ alone. In particular the choices at the different $`q`$ are independent under that conditioning. Hoeffding's inequality as in [Sharp Lines §2](../sharp-lines/fractions.md#2-expected-and-actual-fractions) gives the same bounds for the empirical fractions, since the absolute error tends to zero almost surely and $`l,\delta`$ are fixed.

In the application, for fixed $`l`$, all sufficiently large $`p,q`$ are outside $`J_l`$ on a given sample. The domain of the target hyperplane at $`l`$ then agrees with the source domain by (4) and the local rule cited there. Failures of (9) or of definition of a needed direction at $`p,q`$ are charged separately in the pair measure.
