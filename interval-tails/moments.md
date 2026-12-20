# Centered moments and a mixed third moment

[Main results and proof index](README.md)

## 1. From the variance to higher powers

First take the interval case of [Corollary 2](README.md#1-results). Normalize $`w=1`$ as before, so $`0\le\mathbb EY\le M`$. By [Projection Cuts, variance bound (3)](../projection-cuts/scales.md),

```math
\mathbb E|Y-\mathbb EY|^2\ll_\delta M(1+M)^\delta
```

for $`0<\delta<\min(3-p,\epsilon)`$. Up to $`K_0=128\max(1,M)`$ multiply this estimate by $`K_0^{p-2}`$. For the tail above $`K_0`$ sum over $`K=2^j K_0`$, $`j\ge0`$. On $`K\le|Y-\mathbb EY|<2K`$ we have $`Y\ge K/2`$, so (1) bounds the total contribution to the moment by

```math
\ll_{p,\delta} M+B_M M^2 K_0^{p-3+\delta}
  \ll_{p,\delta} M(1+M)^{p-2+\delta}.
```

The last inequality uses boundedness of $`MB_M`$ for $`M\le1`$. Rescaling gives (2).

A function of bounded variation on $`[-1,1]`$ with absolute value at most one is, up to a null set, an integral of signed interval indicators against a positive measure of mass at most one plus its variation. This follows by integrating the increments from its left endpoint. Use the product of these representations, normalizing to probability with a common bound on the mass and padding by empty intervals. In any realization of the intervals, apply (2) separately to each sign and use the triangle inequality. The bound is increasing in the mass $`M`$, and one may use the original upper bound $`w`$ for each sign by the same normalization proof. Integrating the centered counts by Minkowski proves the assertion for real functions. One may also split into real and imaginary parts.

## 2. Sharp powers

At $`w=1`$, one small interval at denominator one gives a centered moment of order $`M`$ for small $`M`$. For large mass take one full interval row of weight one for each integer $`Q\le q\le2Q`$, with $`Q\ge2`$ an integer and common radius $`1/(10Q)`$. Then $`M\asymp Q`$ by the summatory totient estimate. At distance less than $`1/(4Q)`$ from an integer there is no hit. The centered moment is therefore at least of order $`M^{p-1}`$. Thus both powers of the mass in (2) at $`\epsilon=0`$ are necessary. Unbounded third moments at bounded mass were noted in [the tail examples](levels.md#4-necessity-of-the-two-terms).


## 3. Projection at arbitrary heights

Use [Projection Cuts, Theorem 1](../projection-cuts/README.md#1-the-projection-theorem), with the same hypotheses and notation $`N,G,X,\overline X,w,R`$. In particular $`X`$ counts weighted intervals for at most $`N`$ distinct speeds, with total weight at most one at every center. We now have, for $`2\le p<3`$ and $`0<\epsilon<1/p`$,

```math
\|\overline X-\mathbb E X\|_p\ll_{R,p,\epsilon} w^{1/p-\epsilon}. \tag{7}
```

Indeed the [projected rows](../projection-cuts/projection.md#1-repeated-centers) give exactly the local weight bound of the present paper upon using radii $`RG/(Nv)`$ at speed $`v`$, for $`R>0`$. The full mass is at most $`2R`$ and $`w\le1`$. Apply (2) with exponent loss $`p\epsilon`$.

For sharpness let $`N`$ be divisible by four, $`G=N/4`$ and take all speeds in $`[N/2,N]`$ coprime to $`G`$, with primitive numerators and tests $`[-1,1]`$. Restrict to $`G`$ prime. At each speed $`v`$ the projected centers are precisely the primitive fractions of denominator $`v`$, of weight $`1/G`$. Thus $`w=1/G`$. The mean is bounded below by a positive constant by the totient estimate, yet there is no hit for $`0<x<1/(2N)`$ because $`0<vx<1/2`$ and the projected numerator cannot be zero. Hence the norm in (7) is $`\gg_p w^{1/p}`$.

## 4. A product with no truncation

Suppose $`U,V`$ are two counts satisfying the same hypotheses as $`X`$ on their own speed lists. Require only that $`UV`$ be measurable in $`Gt`$ modulo one, for example by using speeds divisible by $`G`$ with rules preserving this periodicity. In fact let $`A`$ be any variable measurable in $`Gt`$ with $`|A|\le UV`$, without requiring $`UV`$ itself to be measurable. Then for $`N>2R`$ and $`0<\epsilon<1/3`$,

```math
\left|\mathbb E[X A]-\mathbb E X\,\mathbb E A\right|
  \ll_{R,\epsilon} w^{1/3-\epsilon}N^\epsilon. \tag{8}
```

To see this, condition on $`Gt`$. Use Hölder with $`p<3`$ close to three for $`\overline X-\mathbb E X`$ and $`s=2p/(p-1)`$ for each other count. By (7) at projection modulus one and the bounded means, $`\|U\|_p+\|V\|_p\ll_{R,p}1`$. Since $`0\le U,V\le N`$, their $`L^s`$ norms are each $`O_{R,p}(N^{1-p/s})`$. Now $`2(1-p/s)=3-p`$. Taking $`p=3-\epsilon`$ in this argument and (7) with loss $`\epsilon`$ proves (8).

Thus a bound $`w\le N^{-\delta}`$ for any fixed $`\delta>0`$ yields factorization with a power saving even for the entire product $`A=UV`$ when measurable. The heights may be arbitrary. This statement allows the two periodic counts to coincide. For mere $`w=o(1)`$ the argument gives no analogous conclusion at the third moment.
