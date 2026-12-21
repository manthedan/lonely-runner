# Perturbing the singular law

[Main results and proof index](README.md)

Start with the [input law](input.md#3-a-singular-input-law). At integer stage $`P`$ choose $`\eta=1/(100P)`$ and a parameter $`L\ge2`$ to be chosen after $`P`$. Given the input, make the following changes independently of each other. Use primes on variables to denote the new data.

We require two different bounds. For fixed $`P`$ the profinite and coefficient laws given the input will have bounded density, with no dependence on $`L`$. For the **old active primitive columns** we need the following stronger estimate, uniform in both parameters,

```math
\mathbb E\sum_{c\ {\mathrm{active,\ primitive}}}
\delta_{(x'_c,J'_c,Z'_c)}
\ \le\ C w(x)\,d\sigma,\qquad x'_c\ge\delta/2.
\tag{1}
```

The whole sum must be controlled. Bounds on individual summands with the same constant would lose a factor growing with height.

## 1. Profinite change

Add to $`\alpha`$ a uniform pair in $`(P!\widehat{\mathbb Z})^2`$ and condition the result to be primitive at every prime. The acceptance probability is at least $`\prod_p(1-1/p^2)>0`$, since all pairs are primitive at primes up to $`P`$ and uniform independently above $`P`$. Thus the new pair has bounded density for fixed $`P`$. Its restriction $`J'_c`$ at a primitive $`c`$ is dominated by a fixed constant times uniform measure on $`J_c+P!\widehat{\mathbb Z}`$. This comparison kernel is the same for all primitive columns and preserves Haar probability on the one profinite variable.

## 2. Polynomial coefficients

At the $`P`$th finite stage use [the Lie algebra of coefficient polynomials](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice). In degree $`b`$ fix a basis for the coefficient directions $`V_b`$. The full polynomial space of degree $`b`$ in two variables occurs with each such direction. Change the two variables to the physical coordinates $`(x,y)=Bc`$, an invertible linear change. In each direction of degree $`b`$ independently take the polynomial

```math
\sum_{i=0}^b \xi_i x^{b-i}y^i.
```

Use independent uniform variables $`\xi_0\in[-h,h]`$ and $`\xi_i\in[-h e,h e]`$ for $`i>0`$. Here $`h,e>0`$ may depend on $`P`$ and $`e\le1`$. Write $`M=\max(1,\sum_b\dim V_b)`$. Choose $`e`$ small enough that in every degree

```math
e\sum_{i=1}^b\delta^{-i}\le1/M.
```

Exponentiate the polynomial in all directions together and multiply the input coefficient point on the left. Use $`h`$ small enough to move the projections to the first $`P`$ stages by at most $`1/P`$ in fixed compatible metrics, possible by compactness. Complete all higher stages using conditional Haar probability. This produces a law of $`z'`$ of bounded density with respect to compatible Haar probability for fixed $`P`$, uniformly over the input. Indeed the change of polynomial coordinates varies over a compact family of invertible maps. The finite-stage translations have bounded densities of compact support in the group. Reducing to the quotient uses boundedly many lattice translates on compact sets, taking the original point in a fixed compact set of representatives. The conditional completion preserves the density bound. Empty coefficient spaces require no change.

For an active column $`c`$ the value in each direction is supported in

```math
[-(1+1/M)h x_c^b,\ (1+1/M)h x_c^b]
```

with density at most $`1/(2h x_c^b)`$ by the term $`\xi_0`$. Thus the restricted translation is dominated by at most $`(1+1/M)^M<3`$ times the law using independent uniforms on the displayed intervals. Restriction commutes with exponential and group multiplication. This comparison depends only on $`x_c`$ and gives a kernel on $`Z_c`$ preserving one-variable Haar probability at that stage.

For primitive $`c`$ the completion induces exactly the one-variable Haar completion of the restriction, by [the restriction-fiber argument](../shifted-diagonal/comparison.md#1-absolutely-continuous-approximations). More explicitly, at a finer stage the conditional Haar law restricted onto the finer one-variable space depends on the coarser point only through its restriction. The finer restriction kernel maps onto the coarser kernel by lifting and correcting with the integral section from a linear form taking value one at $`c`$. The kernels act transitively on restriction fibers since restriction also maps the lattices onto the corresponding lattices. Hence the conditional law is the usual one-variable completion by disintegrating Haar probability. Equivalently this follows with the canonical invariant fiber laws at every base point, obtained by translating the fiber over the identity. This proves the comparison for a kernel on $`\mathcal V`$ preserving $`\nu`$ at each given horizontal coordinate, with the same absolute factor.

Applying these two comparisons to [the input sum](input.md#3-a-singular-input-law) proves the measure bound (1) before changing $`x_c`$. Indeed for given $`x_c`$ both comparison kernels are independent of the column and preserve the product of the two reference probabilities.

## 3. Real change

Take independent uniform real parameters

```math
1-2\eta\le a\le1-\eta,\qquad |b|\le\eta\delta/8,\qquad
|u|\le\eta/(4L)
```

and change every column by

```math
x'=a x+b y,\qquad y'=y/a+u x'.
```

These are smooth coordinates on an open part of the determinant-one group. Together with the preceding changes this makes the joint law absolutely continuous as required in [the marking input](input.md#2-the-marking-input). For any active column

```math
(1-3\eta)x\le x'\le x
```

and the density of $`x'`$ is at most $`1/(\eta x)`$ by varying $`a`$. Thus the previous bound passes to (1), since uniformly for $`t>0`$

```math
\int_t^{t/(1-3\eta)}\frac{w(x)}{\eta x}\,dx\ll w(t).
```

For each fixed column the three new coordinates converge to the original ones as $`P\to\infty`$, uniformly for $`L\ge2`$, in the real, profinite and inverse limit topologies.

If $`0<x'\le L`$ and $`|y'|\le1`$, then $`|y|\le(1-\eta)(1+\eta/4)<1`$. By [the gap in horizontal coordinates](input.md#1-controlling-individual-labels), positivity of $`x'`$ implies $`x>0`$. Thus **every new candidate up to height $`L`$ was active in the original strict window**, even at a contact.

## 4. Far beyond the cutoff

For fixed $`P`$ the expected number of selected points with $`x'>L`$, $`|y'|\le1`$ tends to zero as $`L\to\infty`$. We give a bound using the finite first moment implied by the main hypothesis.

On $`H<x'\le2H`$ with $`H=2^jL`$, $`j\ge0`$, the original coordinates satisfy

```math
|y|\le1+\eta H/(2L),\qquad H/2\le x\le4H.
```

There are $`O_\delta(H^2/L)`$ possible vectors by unit-square counting. For any one of them, varying $`a`$ gives a density in $`x'`$ of at most $`2/(\eta H)`$. Then varying $`u`$ gives probability at most $`4L/(\eta H)`$ of $`|y'|\le1`$.

Given the input, the changed marks have density bounded in terms of $`P`$ relative to the unrestricted product of Haar measures for a profinite pair and the coefficient point. For $`c=g d`$ with $`d`$ primitive, restriction of this reference law gives a density at most $`g`$ relative to $`dJ\,d\nu`$. The first coordinate is uniform on $`g\widehat{\mathbb Z}`$ and the second is Haar since $`T_g`$ preserves $`\nu`$. We have $`g=O_\delta(H)`$ by the compact frame bound. Integrating the conditional hit probability $`G(x',J'_c,Z'_c)`$ from [the marking input](input.md#2-the-marking-input), the expected count in the shell is at most

```math
C_P\frac{H^2}{L}\frac{1}{H}\frac{L}{H}
H\int_H^{2H} F(t)\,dt.
```

The constants can depend on all the fixed data. Summing gives a bound by $`C_P\int_L^\infty t F(t)\,dt`$ as claimed.
