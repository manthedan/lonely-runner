# Three multiplier estimates

## 1. A fourth moment through the dual length

Use the character and real-frequency normalization of [Blocks §§3–4](../one-grid/blocks.md#3-characters-and-the-real-frequency). Suppose $`A`$ is a positive integer, $`L,U\gtrsim1`$, and $`R=A U`$, in the [power convention](incidences.md#1-a-pair-count). For a smooth function $`\psi`$ on the positive line, supported on $`[H^{-o(1)},H^{o(1)}]`$ with each fixed derivative $`\lesssim1`$, write

```math
\lambda_\chi(\tau)=
  \sum_n\psi(n/L)(n/L)^{i\tau}\chi(n).
```

Here $`n`$ ranges over positive integers and $`\chi`$ over the Dirichlet characters modulo $`A`$, extended by zero off the units. Through a real frequency cutoff $`|\tau|\lesssim U`$, omit the principal character on a sufficiently large subpower interval about zero. Then

```math
\sum_\chi\int |\lambda_\chi(\tau)|^4\,d\tau
  \lesssim L^2 R. \tag{1}
```

This includes the multiplier in (3) of Blocks for the scalar list by incorporating the factor $`(n/L)^{-1/2}`$ in $`\psi`$.

Split by conductor $`f\mid A`$ and remove the extra coprimalities on the primitive character by Möbius inversion. Each shortened sum has length parameter $`M\lesssim L`$ and the same smooth function, with constant factors of modulus at most one. There are subpower many terms and choices of conductor, so it is enough to prove the bound $`\lesssim M^2 f T`$ for the fourth moment on each dyadic band $`1+|\tau|\asymp T`$ with the primitive characters. Nonempty sums have $`M\gtrsim1`$.

The direct fourth moment by (6) of Blocks, allowing all characters modulo $`f`$, is

```math
\lesssim M^2(f T+M^2).
```

It applies also to arbitrary bounded coefficients of size $`\lesssim1`$ in place of $`\psi(n/M)`$, supported on $`n\asymp_*M`$. Thus suppose $`M^2>f T`$. For a primitive character $`\chi_*`$ complete by Poisson summation. Up to a phase of modulus one the sum becomes

```math
\frac M{\sqrt f}\sum_{h\in\mathbb Z}
\overline{\chi_*(h)}
\int_0^\infty\psi(v)v^{i\tau}e(-h M v/f)\,dv,
```

by the primitive Gauss sum. The zero term vanishes if $`f>1`$ and is negligible on the retained frequencies if $`f=1`$, by repeated integration by parts with the principal interval chosen sufficiently large. We may restrict to $`|h|\lesssim Z=f T/M`$ at negligible cost, by the same operation using the linear phase. All such truncations allow a subpower slack by diagonal choice in the fixed derivative orders, keeping two more powers of decay for any summed tails.

On each sign and dyadic range $`|h|\asymp W\lesssim Z`$, change $`v`$ to $`y=|h|v/W`$. With $`x=|h|/W`$ the integral is

```math
x^{-i\tau}\int_0^\infty
x^{-1}\psi(y/x)y^{i\tau}
e(\mp W M y/f)\,dy.
```

For $`1\le x\le2`$ expand $`x^{-1}\psi(y/x)`$ in a Fourier series in $`x`$ after smooth extension with a fixed cutoff inside $`(1/2,3)`$. The sums of the suprema of the coefficients and of their first derivatives in $`y`$ are $`\lesssim1`$, by integration by parts, and the support in $`y`$ stays between reciprocal subpowers.

For each coefficient as amplitude the integral in $`y`$ is bounded by $`\lesssim T^{-1/2}`$ times its supremum plus its derivative supremum, with the factor on both terms. For bounded $`T`$ this is immediate. Otherwise use the second derivative $`-\tau/y^2`$ of the full phase, splitting at absolute first derivative $`\sqrt T`$ and integrating by parts on either side. Thus the $`|h|\asymp W`$ sum has reduced, by the fourth-norm triangle inequality, to ordinary length-$`W`$ sums with twist $`|h|^{-i\tau}`$, coefficients independent of $`\tau`$ and the character, and outside factor $`\lesssim M/\sqrt{f T}`$. Signs contribute only unit factors. The direct fourth moment gives

```math
\lesssim \frac{M^4}{(f T)^2} W^2(f T+W^2)
  \lesssim M^2 f T,
```

since $`W\lesssim Z`$ and $`Z^2<f T`$. Summation proves (1).

## 2. The effect of small projected support

Use $`A=C r`$, $`C,r`$ positive integers, and inputs on the units modulo $`A`$ times the positive real line, with counting measure and Lebesgue measure. Suppose $`F`$ has squared norm $`E`$, is supported at $`v\asymp_*U`$ and the projection of its support to units modulo $`r`$ and the same real coordinate has measure at most $`J`$. The transform is the isometry of [Blocks §3](../one-grid/blocks.md#3-characters-and-the-real-frequency), using $`d\tau/(2\pi)`$ in the frequency variable.

Partition the characters modulo $`A`$ by restriction to the kernel of unit reduction modulo $`r`$. On each coset of this partition write $`E_i`$ for the energy of $`F`$ projected to that coset. For every character in it,

```math
|\widehat F(\chi,\tau)|^2
  \lesssim \frac{J}{r U} E_i. \tag{2}
```

Indeed first project to this coset by the arithmetic Fourier projection on each fiber, so projected support does not grow. The transform takes the inner product with an arithmetic character of magnitude $`1/\sqrt{\varphi(A)}`$ times a real function of magnitude $`1/\sqrt v`$. The original fibers have size $`\varphi(A)/\varphi(r)`$, giving (2) by Cauchy.

For a multiplier $`\lambda`$ supported on the real frequency cutoff consider the squared norm

```math
S=\sum_\chi\int
|\lambda_\chi(\tau)\widehat F(\chi,\tau)|^2
  \frac{d\tau}{2\pi}.
```

For any fixed integer $`j\ge1`$ let $`M_{2j}`$ bound the $`2j`$ moment of $`\lambda`$ on every such coset. Then

```math
S\lesssim E (M_{2j} J/(r U))^{1/j}. \tag{3}
```

In fact Hölder on the coset with weight $`|\widehat F|^2`$ costs $`E_i^{1-1/j}`$ times the $`1/j`$ power of the weighted $`2j`$ moment, and we use (2) in that moment. Sum over the cosets. This applies to any spectral deletion. On the scalar list $`A=r`$ we may take $`M_4\lesssim L^2 r U`$ by (1) for the stated deletions, yielding

```math
S\lesssim E L\sqrt J. \tag{4}
```

On the other lists use the multiplier (3) of Blocks with its permitted weights. If $`L^j\gtrsim r U`$ we have $`M_{2j}\lesssim L^{2j}`$ by (6) there, giving

```math
S\lesssim E L^2(J/(r U))^{1/j}. \tag{5}
```

## 3. Few large multipliers on one coset

Let $`L=H^{l+o(1)}`$, $`l>0`$, and take the multiplier of §1 with any additional coefficient of magnitude $`\lesssim1`$ depending only on the summation index. For $`A_1\mid A`$ consider any coset of the characters lifted from modulo $`A_1`$. Put $`A_1 U\lesssim H^a`$ for fixed $`a`$. For fixed $`\gamma>0`$ and a positive integer $`j`$, suppose

```math
j\gamma<\frac{j l}2-\frac{3a}{16}. \tag{6}
```

Then inside the real frequency cutoff the subset of this coset satisfying

```math
|\lambda_\chi(\tau)|> L H^{-\gamma/2}
```

has total character-frequency measure $`\lesssim H^{j\gamma}`$.

To prove this take the $`j`$th power of the sum at every such pair $`(\chi,\tau)`$. Ignoring a unit phase we have

```math
\left|\sum_{n\asymp_*L^j} a_n \chi(n)n^{i\tau}\right|
  >L^j H^{-j\gamma/2}
```

with common coefficients $`|a_n|\lesssim1`$ by the divisor bound. Take a maximal separated collection, using a sufficiently large subpower separation of the real frequencies within each individual character. The measure in question is bounded by a subpower times the size $`m`$ of this collection. It is enough to bound $`m`$.

For each of these $`m`$ pairs use the vector with entries

```math
W(n/L^j)\overline{\chi(n)}n^{-i\tau},
```

where $`W`$ is smooth with the support and derivative conventions of §1 and is one on the needed range. The Gram matrix has diagonal $`\lesssim L^j`$. Every off-diagonal entry has magnitude

```math
\lesssim L^{j/2} (A_1 U)^{3/16}.
```

Indeed the ratio of any two characters in the coset has conductor dividing $`A_1`$. Apply (4) of [Blocks §3](../one-grid/blocks.md#3-characters-and-the-real-frequency) at length $`L^j`$, with test $`|W(t)|^2 t^{1/2}`$, and frequency given by the difference of the two frequencies. The possible principal integral is negligible for distinct members with the same character by the separation. This does not require any smoothness of the coefficients $`a_n`$.

The Gram matrix norm is at most its maximum absolute row sum. Testing with $`(a_n)`$ of squared norm $`\lesssim L^j`$ yields

```math
m L^{2j} H^{-j\gamma}
  \lesssim L^j\left(L^j+m L^{j/2}(A_1 U)^{3/16}\right).
```

By (6) the term involving $`m`$ on the right is negligible relative to the left. This proves the asserted measure bound.
