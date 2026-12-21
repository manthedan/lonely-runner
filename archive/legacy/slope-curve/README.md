# Extending an irreducible curve on a structural progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The argument improves the two-dimensional bound for [conditional sparse pairs](../slope-patch/README.md#1-statement) from $`113/50`$ to

```math
\mu_*=\frac{3+\sqrt{33}}4=2.18614\ldots.
```

A first determinant gives an algebraic curve through many points on a short progression. We extend that curve to longer intervals using all the linear relations among its monomials. Only then do we force a rational function by a second determinant.

## 1. Statement

Use [the integral reduction](../slope-standard/README.md#1-statement) for at most $`N`$ distinct positive integer speeds of additive energy $`o(N^3)`$. It concerns the product formula for the expected count of ordered pairs of winning hits at distinct centers conditional on ordinary lattice observations. Under failure take the sublist of speeds comparable to $`M`$, the common divisor $`G`$ and the one linear factor of that reduction. Write $`d\ge2`$ for the horizontal dimension and $`\lambda_1`$ for the shortest nonzero length of its horizontal lattice of determinant $`1/N`$. Take limiting exponents

```math
M/G=N^{\mu+o(1)},\qquad \lambda_1=N^{-\sigma+o(1)}.
```

**Theorem.** Failure requires

```math
\mu\le\max\left(\mu_*,\frac{25-12\sigma}{9},3-2\sigma\right).
\tag{1}
```

In dimension two this gives $`\mu\le\mu_*`$, since $`\sigma\ge1/2`$ by Minkowski. The result still leaves a range of possible exponents.

## 2. The starting interval

If (1) fails, then by [the previous bound](../slope-patch/README.md#1-statement),

```math
\mu_*<\mu\le113/50,\qquad
\sigma>\max\left(\frac{25-9\mu}{12},\frac{3-\mu}2\right).
```

Use [the coefficient reduction there](../slope-patch/README.md#2-the-coefficient-problem). Its path comparison still has $`2+0.001<\mu-0.1`$, and the other lower requirement on $`\mu`$ in the reduction is $`\mu>2`$. Thus at each of $`N^{2-o(1)}`$ sparse pairs $`v,w`$ with $`v,w=N^{\mu+o(1)}`$ and $`(v,w)\le N^{o(1)}`$, we have $`N^{\beta-o(1)}`$ distinct sums $`z`$ with

```math
\begin{aligned}
  &(\mu-1)/2\le\beta\le1,\qquad va+wb=cz,\\
  & |a|,|b|\le N^{\beta+o(1)},\qquad c=N^{\beta+o(1)},\qquad
    (a,c)\le N^{o(1)}.
\end{aligned} \tag{2}
```

The $`c`$ at a fixed pair are distinct. The sums are covered by at most $`N^{1-\sigma+o(1)}`$ progressions of length at most $`N^{\sigma+o(1)}`$, with common positive step $`s`$ of polynomial magnitude, and $`(v,s),(w,s)\le N^{o(1)}`$. All list sizes, uniformities and subsequence conventions are as in the coefficient reduction.

Put $`\eta=1-\beta`$, $`E=\mu-2\beta>0`$. Choose

```math
\max\left(\frac{25-9\mu}{12},\frac{3-\mu}{2}\right)
  <t_1<\min(\sigma,1/2).
```

This is possible since $`\mu_* > 19/9`$. In particular $`t_1>\eta`$. We have

```math
3E^2-2\mu\eta-\eta^2
  =11\eta^2+(10\mu-24)\eta+3(\mu-2)^2>0,
```

since the discriminant as a quadratic in $`\eta`$ is $`-16(2\mu^2-3\mu-3)<0`$. Fix $`\eta<\xi<t_0<t_1`$ with $`3E^2>2\mu t_0+t_0^2`$.

On a fixed finite mesh between $`t_0`$ and $`t_1`$, inclusive, choose nested intervals of lengths at most $`\lceil N^t\rceil`$ in the positions of one progression, each with at least $`N^{t-\eta-o(1)}`$ entries of (2). Average first on intervals of length $`\lceil N^{t_1}\rceil`$ and subdivide downwards, exactly as in [the interval argument](../slope-patch/README.md#3-choosing-an-interval-and-two-degrees). Write $`z=z_0+sx`$ with integer positions measured from the left endpoint of the shortest interval.

Apply [mixed monomials](../slope-patch/curve.md#1-mixed-monomials) at $`t_0`$. Its needed inequality is exactly $`3E^2>2\mu t_0+t_0^2`$. We get an irreducible curve of bounded degree and polynomial height through at least $`N^{t_0-\eta-o(1)}`$ points $`(x,a/c)`$ there. The degree bound depends only on the exponents chosen before the mesh. Changing the ordinate to $`y=(v,w)a/c`$ preserves these properties after taking primitive coefficients.

## 3. Extension and degree reduction

The [extension lemma](extension.md) applies with this $`\xi`$ at each successive mesh point. Its positive step size depends only on the degree bound and exponents already fixed, so we use a mesh finer than that step. Even when the chosen interval is enlarged to the left, the absolute value of each position stays within the new length. The lemma puts every entry of (2) on the curve at the next interval, which supplies the number needed for another application. Thus the curve contains at least $`N^{t_1-\eta-o(1)}`$ entries at the largest interval. Change the ordinate back to $`a/c`$.

Use [the regular prime and second determinant](../slope-patch/curve.md#2-a-prime-with-many-regular-points) with $`D=2`$ at $`t_1`$. These two steps only need $`t_1>\eta`$ and

```math
\tfrac52\beta+2t_1<\mu+5(t_1-\eta).
```

Indeed $`3t_1> (25-9\mu)/4\ge 5-5\beta/2-\mu`$. We obtain

```math
a/c=P(x)/Q(x),\qquad \deg P\le2,\quad \deg Q=1
```

on the retained curve apart from boundedly many arguments. As in that proof, the distinct denominators in (2) exclude a constant $`Q`$.

The [leading coefficient argument](../slope-digits/step.md#3-extending-the-interpolation) now applies directly at the largest scale. With initial degree two its coefficient bounds use only $`t_1>\eta`$. It gives nonzero integers $`U,V,L`$ for each of the retained pairs, with

```math
Uv+Vw=Ls,\qquad |U|,|V|\le N^{A+o(1)},\qquad |L|\le N^{C+o(1)},
  \qquad A=2-\beta-2t_1,\quad C=A+t_1.
```

Here $`0<A<C<1`$ and $`2A+2C-\mu<1`$ by $`6t_1>9-3\mu\ge7-4\beta-\mu`$. This contradicts [the fixed-step graph bound](../slope-digits/step.md#1-a-fixed-integer-right-hand-side) and proves (1).

## 4. Finite checks

Run [the exact checks](check_extension.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_extension.py
```

The verifier uses 126 curves with $`Y`$ degrees from one to three, composite $`W`$, and several contents after substitution. It tests 7,812 complementary minor pairs and both transformation rules for the scalar $`h`$. All 126 examples attain the regular prime order exactly. It also checks 22,632 rational instances of the final exponent comparison. These are finite tests of identities used in the argument, which is analytic for all the exponents in the theorem.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
