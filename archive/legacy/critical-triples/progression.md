# What one progression position forces

[Theorems](README.md) · [The two ranges](finish.md)

Here we strengthen [the slope path test](../slope-path/README.md#1-statements) to require only large **height** of the ordinary pair, allowing one of its reduced entries to be small. We also give the associated exponent bound when the pair gcd can be large.

## 1. The conclusion

Use the scores of [Theorem 1](README.md#1-statement) in the normalized polynomial list and write $`x,y,z`$ for any permutation of the three roles. Suppose the third role lies in one integer generalized arithmetic progression of bounded rank and volume $`N^{1+o(1)}`$. It is enough to have representations $`z=L j_z`$ with $`L`$ a fixed integral row of bounded length for each $`N`$ and $`j_z`$ integral column vectors, such that every square minor of the matrix of rows $`j_z^\top`$ is at most $`N^{1+o(1)}`$ in absolute value. For a progression include one constant coordinate with the digits.

On a restriction still carrying $`\gg N^2`$ weight, we have for some fixed $`\eta>0`$

```math
h\ge N^\eta,\qquad D=Nh N^{o(1)}. \tag{24}
```

In fact one may start with any restriction of weight $`\gg N^2`$ where this progression condition holds. In particular (24) is available in the mixed comparison of [the reduction](reduction.md#1-a-positive-excess), since a retained layer is in a progression of bounded rank and volume $`O(N)`$.

The quadratic case already satisfies (24). In the shorter case each triple has one prescribed normal $`(a,b,c)`$, with $`ax+by+cz=0`$ and $`h`$ its height. We will retain the weight assertions and other properties of Theorem 1, decreasing the constant in (2) if needed by multiplying all scores by a fixed positive constant.

## 2. One large reduced entry at subpower height

We show that $`h=N^{o(1)}`$ cannot carry $`\gg N^2`$ weight in this setting. In fact for this part we only need the hypotheses of [Slope path, Theorem 1](../slope-path/README.md#1-statements), replacing its minimum on the reduced entries by their maximum and permitting the above minor bounds.

Orient the ordinary pair so that $`x/\gcd(x,y)\ge N^{1+\beta}`$ on the family in question for fixed $`\beta>0`$. If $`y/\gcd(x,y)\ge N^{1+\beta/2}`$ too, use the cited theorem. Its [determinant proof](../slope-path/arithmetic.md#1-common-divisors-from-a-determinant) permits minors $`N^{1+o(1)}`$, since their use in the fixed number of blocks gives the very same upper bound $`N^{K+1+o(1)}`$. No other step uses the volume. Otherwise

```math
y/x\le N^{-\beta/2}.
```

We explain the change to the entropy comparison.

Use [the reduction to a band](../slope-path/README.md#2-reduction-to-one-band) and [the path argument](../slope-path/arithmetic.md), denoting its parameters by $`S,H=e^S`$ and $`B_0=\log S`$. The exclusion of very small relations requires all pair heights large, which follows there just from $`H(x,y)\ge N^{1+\beta}`$ by solving the equation with subpower coefficients. The opposition and fixed-slope bounds are those from actual central scores by [the primitive congruence calculation](../xi/test.md#2-a-fixed-slope-and-the-vector-bound). Write $`C_x=|a|/u_x,C_y=|b|/u_y,C_z=|c|/u_z`$ with the same indexing convention as (2). At each fixed $`x,y`$ we obtain

```math
C_z\le H^{o(1)},\qquad
\#\{\text{retained } C_y\}\le H^{o(1)}.
```

Indeed the determinant for $`b y+c z\equiv0\bmod x`$ and the paths of length three with anchor $`x`$ use only $`x/\gcd(x,y)`$ large. We stop before applying the reverse argument with anchor $`y`$.

Use [the prime supports and conditional entropy estimate (1)](../slope-path/entropy.md#2-encoding-the-u_i), which require only the weight, congruence and slope bounds at all pairs. At each pair the entropy of the coefficients conditional on the two labels is at least $`\mathbb E\log h-O(\log B_0)`$ as there. For the upper estimates, specify $`u_x,u_y,u_z`$ first with the aggregate cost of that estimate. At all pairs the signs and $`C_z`$ together cost $`o(S)`$. The additional costs are as follows.

* At $`x,y`$ use the short list for $`C_y`$ and specify $`C_x`$, at cost $`\mathbb E\log C_x+o(S)`$ using weights proportional to $`1/n`$ through $`H`$.
* At $`x,z`$ the ratio $`a/c`$ is determined by the labels. Indeed

```math
|a/c+z/x|\le H y/x\le H N^{-\beta/2}.
```

Distinct fractions of height at most $`H`$ are at least $`H^{-2}`$ apart. Since $`c`$ is already known this gives $`a`$. The value $`C_y`$ divides the known nonzero integer $`a x+c z`$, so it costs $`o(S)`$ by the admissible-divisor count in [the arithmetic argument](../slope-path/arithmetic.md#2-weighted-triples).
* At $`y,z`$ specify $`C_y`$ at cost $`\mathbb E\log C_y+o(S)`$. Now $`C_x`$ divides $`b y+c z`$ and likewise costs $`o(S)`$.

Thus the sum of the additional costs is unchanged from [the final entropy comparison](../slope-path/entropy.md#3-counting-the-remaining-coefficients), which gives the contradiction. The large-height conclusion suffices when the ordinary speeds differ by a power, even if the smaller reduced entry is bounded.

## 3. Positive-exponent heights at a pair

By §2 we can impose $`h\ge N^\eta`$ for some fixed $`\eta>0`$ on a positive proportion of the weight, using a slow diagonal choice otherwise. The lower bound $`D\ge Nh/2`$ holds by (23). Suppose that for some fixed $`\xi>0`$ we have $`D\ge Nh N^\xi`$ on weight $`\gg N^2`$. Pigeonhole dyadic ranges of $`D,h`$ and pass to limiting exponents. Retain weight $`N^{2-o(1)}`$ with

```math
h=N^{\alpha+o(1)},\qquad D=N^{\mu+o(1)},\qquad
\mu\ge 1+\alpha+\xi,\quad\alpha\ge\eta.
```

Take $`x\ge y`$ by splitting and orienting the ordinary pair. Some fixed $`x,y`$ has weight $`N^{-o(1)}`$. Put $`q=\gcd(x,y)`$, $`X=x/q`$ and $`Y=y/q`$. Then $`X=N^{\mu+o(1)}`$ by (3). Keep one value of $`u_z=q/G`$ retaining weight $`N^{-o(1)}`$, so $`G`$ is now fixed on these triples. Choose signs with $`c>0`$. We have

```math
t=c/u_z=N^{\alpha+o(1)},\qquad
bY\equiv -t(z/G)\pmod X.
```

The weight with $`m\mid t`$ is at most $`1/m`$ by (2). Thus $`\gcd(t,x)\le N^{o(1)}`$ outside a negligible proportion of this weight by the polynomial divisor bound on $`x`$, first imposing this with any fixed positive exponent. Also $`\gcd(t,b)\mid x`$ by primitivity, so $`\gcd(t,b)\le N^{o(1)}`$. Each $`t`$ has weight at most $`1/t`$, leaving $`N^{\alpha+o(1)}`$ choices. Keep one example of each.

Use the integral lattice of columns $`j`$ with $`G\mid L j`$. It has full rank since it contains $`G\mathbb Z^d`$ in the fixed dimension $`d`$. In a triangular column Hermite basis $`U`$ the entries above the diagonal in row $`i`$ may be taken in $`[0,U_{ii})`$. Thus $`U`$ is a positive integer diagonal times a unit upper triangular matrix with off-diagonal entries bounded by one. Its inverse has bounded entries in fixed dimension by the finite geometric series for the strictly upper triangular part. Consequently the transformed integral columns $`k_z=U^{-1}j_z`$ still have all the stated minor bounds by Cauchy–Binet. We have $`z/G=(L U/G) k_z`$ with integral coefficient row.

Now $`b\equiv t L'k_z\bmod X`$ for an integral row $`L'`$ fixed at this pair, by inverting $`Y`$. Apply [the determinant with one dense coordinate](../slope-sieve/sieve.md#1-the-congruence) with modulus $`X`$, dense variable $`t`$, minor exponent one and size bound $`|b|\le N^{\alpha+o(1)}`$. This gives $`\mu\le1+\alpha`$, a contradiction. Sending $`\xi`$ slowly to zero proves (24).
