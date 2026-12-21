# A Fourier character may see only part of the prime power

[Main results and proof index](../../README.md)

**Supplement to [the prime-direction theorem](../) and [its extension to thirteen and nineteen](../small/).** This removes the condition that the character have the entire power of the prime in its order.

## 1. Result

Use normalized measures and Fourier coefficients. Let $`G=\mathbf Z/n`$, with $`7\mid n`$, and $`A=-A\subseteq G`$. A triple $`x,y,x+y\in A`$ is primitive if $`\gcd(x,y,n)=1`$. Write $`1\le a\le\nu_p(n)`$ for the exponent of the prime $`p`$ in the order of a chosen character $`\chi`$.

**Theorem 1.** Suppose every prime divisor of $`n`$ is one modulo three, and $`A`$ has no primitive triple. If for some $`p\ge13`$ and some such character

```math
|\widehat{1_A}(\chi)|\ge .14,
```

then $`|A|\le(n-1)/3`$.

**Theorem 2.** Suppose $`n\to\infty`$, with each fixed prime two modulo three and the prime three eventually absent. Let $`p\ge13`$ be fixed, and let $`A`$ have density at least $`1/3-o(1)`$ and $`o(n^2)`$ primitive triples. If there are characters as above with

```math
\liminf |\widehat{1_A}(\chi)|\ge .14,
```

then there are surjections $`\psi:G\to\mathbf Z/m`$, with $`m\to\infty`$ and $`\nu_p(m)=a`$, such that

```math
\mu\left(A\mathbin\triangle\psi^{-1}(I_m)\right)\to0,\qquad
I_m=\{j\bmod m:m/3<j<2m/3\}.
```

Here $`a`$ need not be fixed in the sequence.

## 2. Main changes to the proof

The case $`a=\nu_p(n)`$ is in the parent results. Write $`P`$ for the subgroup of order $`p^{\nu_p(n)-a}`$ and use

```math
G\longrightarrow G_0=G/P\longrightarrow H=G_0/(\text{subgroup of order }p).
```

Every prime test for primitivity factors through $`G_0`$. Call $`p`$ simple if $`a=1`$ and repeated otherwise. These terms refer to $`G_0`$, even when $`p^2\mid n`$.

1. [Rows at a threshold](project.md). Above a point of $`G_0`$ we observe the density in its fiber. In a row of $`p`$ such points take the subset with density above a common uniform threshold. The rank argument extends by first averaging over $`P`$. For the pair arguments, any one point in the fiber at a marker allows complementary thresholds in the two other rows.
2. [A character and its angles](angles.md). For a repeated prime, the median rows suffice. For a simple prime, attach an odd cyclic coordinate $`\theta`$ and use the threshold $`1-(2-1/p)\|\theta\|`$. Three such thresholds on a zero-sum triple have sum at least $`1+1/p`$, the required value by Kneser's theorem in $`P`$. This permits the lifting argument. Reflection symmetry makes the resulting character independent of the added coordinate.
3. [Additional estimates at thirteen](thirteen.md). A first angular bound for the enlarged group puts all relevant rows in one arc. One can then return to complementary thresholds and obtain the same stronger angular bound as at thirteen without projection.

## 3. Applying the vacancy estimate

In the exact theorem suppose for contradiction that $`\mu A\ge1/3`$. For the sequential theorem first apply the [same removal and symmetry reduction](../#2-proof-through-the-angular-estimate) as in the main proof. Work on subsequences with simplicity or repetition fixed, taking limits of the finitely many densities in the argument as necessary.

The linked arguments furnish a homomorphism $`\phi:G_0\to\mathbf R/p\mathbf Z`$ taking value one on a generator of the order-$`p`$ subgroup. Compose with the projection from $`G`$. The order $`m`$ of $`\phi/p`$ has $`\nu_p(m)=a`$. The angular bounds hold at **all points** of $`A`$ over the specified labels of $`H`$, and the bounds on exceptional mass refer to normalized counting measure on $`G`$. In particular, a bound on the expected size of a row at a uniform threshold divided by $`p`$ is exactly a bound on the mass in $`G`$.

This supplies the angular and row estimates for the [common vacancy argument](../../all-primes/vacancy.md), with these same visible exponents. Its last section gives the sequential conclusion for the original character, including sequences where the exponent varies.

The only additional finite check, beyond those in the parent papers, is the integer calculation at thirteen. Run from this folder with a C++ compiler.

`c++ -std=c++17 -O2 synthetic.cpp -o synthetic`

`./synthetic`
