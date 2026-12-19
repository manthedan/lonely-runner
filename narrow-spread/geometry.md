# The geometry of three hits

[Theorems](README.md) · [Projection](projection.md)

## 1. A pair at different centers

For labels $`y,z`$ put $`d=\gcd(y,z)`$. Use the signed integer displacement

```math
r=\frac{z n_y-y n_z}{d}.
```

Different centers require $`r\ne0`$. For a fixed $`r`$, the integer numerator solutions are one translate of $`(y/d,z/d)\mathbb Z`$, giving exactly $`d`$ lifts per unit of time. At each lift the overlap length is the convolution of the indicators of the centered intervals of radii $`r_{2,y}/(Ny),r_{3,z}/(Nz)`$, evaluated at $`d r/(yz)`$. This formula uses a real lift and periodizes on passing to the circle. For the radii here there is a unique numerator per label at each hit, up to a null boundary set. Consequently

```math
|r|\le\frac{K(y+z)}{Nd},\qquad
\Pr(\text{pair at a prescribed }r)\le\frac{2K d}{N\max(y,z)}. \tag{3}
```

The convolution is even and nonincreasing on the positive axis. The sum on the nonzero mesh is therefore at most its integral divided by the mesh size, by integrating towards zero from every mesh point. Multiplying by the $`d`$ lifts gives the upper bound

```math
\Pr(\text{pair at different centers})
  \le (2r_{2,y}/N)(2r_{3,z}/N). \tag{4}
```

These arguments also cover $`y=z`$, when no such pair occurs.

## 2. Removing collinearity

Use $`v=(x,y,z)`$, $`n=(n_x,n_y,n_z)`$, and the sup norm on vectors. At three different centers $`v\times n`$ has no zero entry. Let $`g`$ be the gcd of its absolute entries and put

```math
a=(v\times n)/g,\qquad \lambda=a_1+a_2+a_3.
```

Delete all scores with $`\lambda=0`$ at a total cost $`o(1)`$ by [the affine triple estimate, Theorem 2](../affine-triples/README.md#2-three-simultaneous-returns). Use $`u=(1,1,1)`$ and divide the scores by $`\max(1,K_1)`$ there. Each list is sparse by inclusion. Carry this deletion through all later restrictions.

For each triple of labels use a shortest nonzero integral relation $`b\cdot v=0`$ and put $`h=\|b\|_\infty`$. If positive score remains for this triple at any time, then

```math
h\ge c N \tag{5}
```

for $`c>0`$ depending only on $`C,K`$. In fact if $`3Kh/N<1`$, then $`b\cdot n`$ is an integer of magnitude below one, hence zero. Now $`b=\pm a`$ since $`b`$ is primitive. But $`|\sum b_i|\le 3Ch/N`$ by (1) and the relation. This would also give $`\lambda=0`$ if $`3Ch/N<1`$.

## 3. Majorization and slicing

Write

```math
H=\frac{\max(x,y,z)}{\gcd(x,y,z)},\qquad
P_v=(2r_{1,x})(2r_{2,y})(2r_{3,z}).
```

After the deletion in §2, the following bounds hold at each fixed triple.

* Its expected score is at most $`B_0/N^3`$ with $`B_0`$ depending only on $`C,K`$.
* Given $`\xi>0`$, take $`L`$ sufficiently large depending on $`C,K,\xi`$. On $`h>LN`$ its expected score is at most $`(P_v+\xi)/N^3`$.
* At fixed $`L`$ on $`cN\le h\le LN`$ with $`H/N^2\to\infty`$ uniformly, the expected score on **noncentral** hits $`b\cdot n\ne0`$ is at most $`(P_v+\xi)/N^3`$ for all large $`N`$.

Here are details. In the scaled errors $`u=N(vt-n)`$ majorize each interval by an even nonnegative smooth function nonincreasing on $`[0,\infty)`$, obtained by enlarging by $`\epsilon`$ on each side and convolving with a smooth even probability bump of radius $`\epsilon`$, nonincreasing on $`[0,\infty)`$. Write $`\Psi`$ for their product. It has integral $`P_v+O_K(\epsilon)`$ for $`0<\epsilon<1`$. The smoothness and support bounds are uniform at fixed $`\epsilon,K`$. The stated monotonicity of convolutions follows by decomposing even decreasing functions into centered interval indicators with nonnegative weights.

For a smooth compactly supported $`\Phi`$ on $`\mathbb R^3`$ the integral over time of its periodization at $`N(vt-n)`$, summed over $`n\in\mathbb Z^3`$, is

```math
N^{-3}\sum_{k\in\mathbb Z^3:\,k\cdot v=0}\widehat\Phi(k/N),
  \qquad \widehat\Phi(w)=\int\Phi(u)e^{-2\pi i w\cdot u}\,du. \tag{6}
```

This follows by Fourier series and integration over time. By (5) the scaled frequencies are $`c`$-separated. Their number up to norm $`R`$ is $`O_c((1+R)^3)`$ by packing. Their Fourier tails tend uniformly to zero for families with the indicated uniform smoothness and support bounds. Taking $`\Phi=\Psi`$ proves the first bound with $`\epsilon`$ fixed, and the second by taking $`\epsilon`$ small then $`L`$ large.

For the last bound take

```math
\Phi(u)=\Psi(u)\chi(b\cdot u/N)
```

where $`0\le\chi\le1`$ is smooth, vanishes at zero and equals one for $`|s|\ge1`$. This majorizes the noncentral tests, with uniform smoothness for fixed $`L,\epsilon,K`$. Any relation $`k`$ independent of $`b`$ has $`\|k\|_\infty\ge H/(2h)`$ since $`b\times k`$ is a nonzero integral multiple of the primitive speed vector. Thus the terms independent of $`b`$ in (6) cost $`o(N^{-3})`$.

For the remaining terms let $`s(u')`$ be the density of $`u'=b\cdot u/N`$ for the measure $`\Psi(u)\,du`$. It is smooth with compact support, even and nonincreasing on the positive axis by convolution. A zero coordinate of $`b`$ just gives a constant factor from that coordinate. Poisson summation on the line gives

```math
\sum_{j\in\mathbb Z}\widehat\Phi(jb/N)
  =\sum_{k\in\mathbb Z\setminus\{0\}}s(k)
  \le\int s=\int\Psi.
```

The inequality uses the same inward integration as (4). Taking $`\epsilon`$ small proves the last bound. The central hits left over have $`b=\pm a`$ and in particular $`h=\|a\|_\infty`$.
