# Bounded relations in three dense planar sets

[Main results and proof index](README.md)

**Box lemma.** In a centered integer box

```math
[-L_1,L_1]\times[-L_2,L_2],\qquad
L_1\ge L_2\ge1,\qquad M=L_1 L_2\to\infty,
```

take three sets of nonzero vectors, not necessarily disjoint. Suppose $`\gg M^3`$ triples, one vector from each set, have pairwise distinct directions. Then for some bounded nonzero integers $`a_1,a_2,a_3`$,

```math
a_1 X_1+a_2 X_2+a_3 X_3=0 \tag{1}
```

on $`\gg M^2`$ triples with pairwise distinct directions. The constants depend only on the density lower bound.

The sets need not have any overlap, and no congruence or regularity assumption is made. A proof on subsequences suffices. Indeed if the lemma failed, we could take a sequence on which the maximum count divided by $`M^2`$ tends to zero at each fixed bound on the coefficients.

If both side lengths grow, take $`d=2`$ and all three sets. Otherwise we can take $`L_2`$ bounded, fix one second coordinate $`j_i`$ per role still supporting $`\gg M^3`$ of the triples, and take $`d=1`$, recording the first coordinates of those rows. At least two $`j_i`$ are nonzero. We now seek (1) on the growing coordinates for coefficients satisfying also

```math
\sum_i a_i j_i=0 \quad\text{if }d=1. \tag{2}
```

On the growing coordinates write $`\Lambda=\prod_{j\le d}L_j\asymp M`$, $`x/L=(x_j/L_j)_{j\le d}`$ and $`f_{i,N}`$ for the three indicator functions on $`\mathbb Z^d`$, using $`N`$ as sequence index. Their sums are $`\gg\Lambda`$.

Whenever the coefficients in (1) are fixed nonzero integers, tuples on a single line cost $`o(\Lambda^2)`$ in the count. For $`d=2`$ this follows since each line contains $`O(L_1)=o(\Lambda)`$ vectors, and two positions determine the third. For $`d=1`$ use two positions with $`j_i\ne0`$. On a common direction, one of these positions determines the other. Thus after imposing (2) we can disregard the direction test.

## 1. Keeping the linear frequencies

We construct an additive model for the normalized three-variable counts along this sequence. Its space is

```math
\mathcal A=\mathbb R^d\times\widehat{\mathbb Z}^{\,d}\times G,
  \qquad \widehat{\mathbb Z}=\prod_p\mathbb Z_p,
```

with product measure, Lebesgue in the first variable and Haar probability in the others. The compact metrizable group $`G`$ will be the group of homomorphisms $`\Gamma\to\mathbb R/\mathbb Z`$ with pointwise convergence, where $`\Gamma`$ is a countable rational vector space with discrete topology. Multiplication by every nonzero integer, indeed by every nonzero rational, is an automorphism of $`G`$. We allow the trivial $`G`$.

For some such space and measurable $`0\le f_i\le1`$ supported on the real box $`[-1,1]^d`$ with positive integrals, the following identity holds on a common subsequence. Let $`a=(a_i)`$ be **any** primitive integral triple with nonzero entries, and $`U`$ a $`3\times2`$ integral matrix whose columns are a basis of its integer kernel. Let $`U_i`$ denote row $`i`$. Then

```math
\lim_N\Lambda^{-2}\sum_{\sum a_i x_i=0}\prod_i f_{i,N}(x_i)
  =\int_{\mathcal A^2}\prod_i f_i(U_i(s,t))\,ds\,dt. \tag{3}
```

To prove (3), record a countable list of frequency sequences $`\lambda_N\in\mathbb R^d`$. For every integer $`m\ge1`$ use the grid in $`[0,1)^d`$ with denominators $`\lceil C_d m L_j\rceil`$ in the respective coordinates. Record all frequencies on the grid at which

```math
\max_i \left|\Lambda^{-1}\sum_x f_{i,N}(x)
\exp(2\pi i\lambda_N\cdot x)\right|\ge1/m.
```

There are $`O_d(m^{d+2})`$ by orthogonality, so we may list them in that many slots, padding with zero. With $`C_d`$ sufficiently large, frequencies with maximum at least $`2/m`$ lie within $`O_d(1/(mL_j))`$ modulo one in each coordinate of a recorded frequency, by the box support and the Lipschitz bound on exponentials.

Pass to a subsequence on which every formal rational linear combination $`\lambda_N`$ of the listed sequences satisfies one of the following alternatives.
* For some fixed rational vector $`b`$, every $`L_j(\lambda_{N,j}-b_j)`$ has a finite limit.
* For every fixed rational vector $`b`$, $`\max_j L_j|\lambda_{N,j}-b_j|\to\infty`$.

This uses only countably many choices by diagonalization. The first class forms a rational subspace. Take the quotient $`\Gamma`$ by it and choose representatives $`\lambda_N(\gamma)`$ rational-linearly in $`\gamma\in\Gamma`$, using a basis. Define

```math
\Phi_N(x)=(x/L,\ x,\ g_N(x)),\qquad
g_N(x)(\gamma)=\lambda_N(\gamma)\cdot x\bmod 1.
```

Here the middle coordinate uses the natural residue embedding. These maps are additive.

Counting measure under $`\Phi_N`$, divided by $`\Lambda`$, converges on continuous compactly supported tests to the measure of $`\mathcal A`$. Indeed use real subboxes and characters on the compact factors. For $`\gamma\ne0`$, after adding any fixed rational frequency at least one component has distance from integers times the corresponding $`L_j`$ tending to infinity in the maximum. This follows from the second alternative since all representatives used here stay bounded. A geometric sum gives cancellation. When $`\gamma=0`$ one just counts fixed residues. The characters on the last factor used here are evaluation at fixed $`\gamma`$, followed by the exponential. They separate points, so the tests suffice by Stone–Weierstrass. The same convergence holds for two independent arguments.

Extract the three subsequential limits with weights $`f_{i,N}`$. They are dominated by the underlying measure, hence have densities $`f_i`$ as asserted. Approximate each $`f_i`$ in $`L^1`$ with error $`\epsilon`$ by continuous $`0\le g_i\le1`$ supported on the real box $`[-2,2]^d`$. Then

```math
\limsup_N\sup_\lambda\left|\Lambda^{-1}
\sum_x (f_{i,N}(x)-g_i(\Phi_N x)) e^{2\pi i\lambda\cdot x}\right|
  \le\epsilon. \tag{4}
```

In fact any sequence of frequencies giving a larger lower bound on a subsequence can be taken in $`[0,1)^d`$. If the first summand has transform bounded away from zero, the grid property and another subsequence place these frequencies within bounded scaled distance, modulo one, of a single recorded sequence. Otherwise we can take that transform tending to zero. Approximate $`g_i`$ uniformly on a fixed real compact box by a finite sum of products of continuous real-variable tests and compact characters, using a real cutoff for the support. By the same geometric sums, nonvanishing then forces a bounded scaled distance to some
$`\lambda_N(\gamma)+b`$, modulo one, for a fixed $`\gamma`$ and rational $`b`$.

In either case, by the choice of representatives, the frequencies are $`\lambda_N(\gamma)+b`$ up to integral vectors and a remainder whose scaled components we may take convergent. The transform difference therefore tends to an integral of $`f_i-g_i`$ against a character of $`\mathcal A`$, proving (4).

Now telescope the left side of (3) to the continuous approximants. Each replacement costs $`O_d(\epsilon)`$ in upper limit, by writing the constraint as a torus integral, using (4) on the difference and Cauchy and Parseval on the other factors. Multiplication on the frequency torus by any $`a_i`$ preserves Haar measure. For the approximants the assertion follows from the kernel parametrization and convergence for two arguments. Their integrands have compact real support in $`(s,t)`$ since any two rows of $`U`$ are independent.

On the right of (3) the cost of replacement is $`O_{a,d}(\epsilon)`$. Indeed on any fixed bounded real domain of $`(s,t)`$ each real projection has bounded density. At the compact factors each marginal is Haar on the image of $`U_i`$, a subgroup of finite index by the descriptions of $`G`$ and $`\widehat{\mathbb Z}`$. Letting $`\epsilon\downarrow0`$ proves (3). In particular the integral does not depend on the versions of the $`f_i`$ chosen.

## 2. Choosing coefficients in the full two-coordinate case

First consider $`d=2`$, or $`d=1`$ with all three $`j_i\ne0`$. Put

```math
\mathcal B=\mathbb R^d\times\widehat{\mathbb Z}^{\,d},
  \qquad g_i(y)=\int_G f_i(y,z)\,dz.
```

Here and below we reuse $`g_i`$ for these averages. Take $`\eta>0`$ with $`B_i=\{g_i>\eta\}`$ of positive measure for every $`i`$.

Choose independently $`y_i=(u_i,v_i)`$ from $`B_i`$ with normalized restricted measure. In the case $`d=1`$, append $`j_i`$ to $`u_i`$ and to each $`p`$-adic component of $`v_i`$ when forming the following two-vector determinants. Almost surely:

* The three signed complementary real determinants are all nonzero. Normalize their vector $`a^\infty`$ to maximum norm one.
* For every prime $`p`$ the corresponding $`p`$-adic determinants are nonzero. Divide all three by their common power of $`p`$ to make a primitive vector $`a^p\in\mathbb Z_p^3`$. For all but finitely many $`p`$, at most one entry of $`a^p`$ is divisible by $`p`$.

To see the last assertion, for $`d=2`$ two vanishing minors modulo $`p`$ require either a zero common column or that the two remaining columns lie on the line of the common column. For uniform independent columns this costs $`O(p^{-2})`$. For $`d=1`$ and $`p\nmid j_1j_2j_3`$ it requires equality of the three first entries divided respectively by the $`j_i`$, with the same bound. The restricted laws have bounded densities in the profinite variables. Sum over primes. Nonvanishing before reduction follows from the zero measure of a nontrivial polynomial equation over each field, also by direct conditioning.

We may also require the $`y_i`$ to have relative density tending to one in $`B_i`$ in the neighborhoods

```math
|u-u_i|_\infty\le r=2^{-n},\qquad v\equiv v_i\bmod Q,\qquad Q=n!,
\tag{5}
```

along a common subsequence $`n\to\infty`$. Indeed averaging over the centered neighborhoods converges in $`L^1`$ to the indicator, by translation continuity, so some subsequence works almost everywhere. Fix such points.

For each sufficiently large fixed $`n`$ there exist primitive integral triples $`a`$ satisfying (2) when applicable, with $`H=\max|a_i|\to\infty`$,

```math
\frac aH\to a^\infty,\qquad
a\equiv a^p\bmod p^{\nu_p(Q)}\quad(p\le n),
  \qquad \gcd(a_i,a_j)\le C_*\quad(i\ne j), \tag{6}
```

where $`C_*`$ is independent of $`n`$. Here and below gcds ignore signs.

Indeed work in $`\mathbb Z^3`$ for $`d=2`$ and in the rank-two saturated lattice of (2) otherwise. Its integral basis is also a basis of the corresponding $`p`$-adic kernel by first dividing the coefficient row by its content and completing the primitive row to a unimodular matrix. The prescriptions modulo $`Q`$ give one nonempty congruence class by the Chinese remainder theorem. They bound the prime-power parts of the pair gcds through $`n`$ by a fixed constant in product, since only finitely many primes have two entries divisible by $`p`$ in $`a^p`$, and we may assume $`n!`$ includes sufficiently high powers of each of these primes. They give primitivity through $`n`$.

Request additionally that no pair of entries be divisible by a common prime $`p>n`$. For this use an arbitrary small fixed open box in basis coordinates about the coordinates of $`a^\infty`$, scaled by a parameter $`T\to\infty`$. Keep the box sufficiently small for all three entries to have fixed nonzero signs. Among the congruence class, any fixed $`p>n`$ eliminates at most $`3/p^2+o(1)`$ of the choices because every pair of coordinate forms is independent modulo $`p`$, taking $`n`$ larger than all fixed exceptional primes.
The tail over $`p>P`$ costs $`O_{\mathrm{box},Q}(1/P)`$ in upper limit. Before imposing the congruence class and writing $`k`$ for the rank, any such $`p`$ costs $`O_{\mathrm{box}}(T^{k-2}(1+T/p)^2)`$ by choosing two pivot coordinates last. Only primes $`O(T)`$ occur. Letting $`P\to\infty`$ shows that the total removed proportion in upper limit is at most $`3\sum_{p>n}p^{-2}<1`$. Shrinking the box along a sequence proves (6).

## 3. Positive count at some fixed relation

For triples from (6), use the measure in (3) multiplied by $`H^d`$. Its real projection onto the kernel is a constant multiple of Lebesgue measure on the two free vectors, the third determined by the relation. If the third vector is eliminated, the multiplier is $`(H/|a_3|)^d`$. Indeed the first two rows of $`U`$ have determinant of absolute value $`|a_3|`$, by the integral basis property. This multiplier and its analogues are bounded above and away from zero along (6).

At the profinite group the induced distribution is Haar probability on the kernel, since primitivity splits the equation integrally. Projection onto the $`i`$th argument has density at most $`C_*^d`$ relative to Haar. In fact the image is $`\gcd(a_j,a_k)\widehat{\mathbb Z}^{\,d}`$, since $`a_i`$ is coprime to that gcd. Conditional on the three prescribed residue classes of (5), which are compatible by (6), the same density bound holds relative to uniform measure in each class. Indeed after choosing one lift of the residues in the kernel we can subtract it and divide by $`Q`$, recovering the same kernel. The conditioning event has probability $`Q^{-2d}`$.

In the real kernel the three boxes of (5) together have scaled measure $`\gg r^{2d}`$ for all sufficiently large $`H`$ at fixed $`n`$. Indeed the centers solve the limiting linear relation. Restrict the first two arguments to sufficiently small constant fractions of their boxes to ensure the third is in its box too. The conditional density in any one real box is bounded relative to uniform measure there, by the pair projection formula with that argument free. All these constants are independent of $`n`$.

By (5) choose $`n`$ large and then fixed. The conditional probability of all three $`\mathcal B`$ arguments lying in their $`B_i`$ when restricted to these neighborhoods is at least $`1/2`$. It follows that the integral in (3) with $`f_i`$ replaced by $`g_i`$, multiplied by $`H^d`$, has positive lower limit along (6).

This conclusion holds also for the original densities. To see this, approximate them on $`\mathcal A`$ in $`L^1`$, by bounded continuous functions of fixed compact real support with finite character expansions in $`G`$. One can keep a common bound of two by first making an approximation between zero and one and then a uniform approximation with a cutoff. In the scaled integral the error of this replacement is bounded by a constant times the sum of the $`L^1`$ errors, uniformly along (6). This follows from the real pair projections, the profinite marginal bounds and surjectivity of each single projection in $`G`$.

For fixed approximants, the three character expansions integrate to just the product of their constant terms for all sufficiently large $`H`$. A surviving tuple $`(\gamma_i)`$ must satisfy $`U^{\mathsf t}(\gamma_i)=0`$ in $`\Gamma^2`$, so it has the form $`(a_i\gamma)`$ for some $`\gamma\in\Gamma`$. A nonzero tuple fixes the rational projective class of $`a`$ and is therefore impossible for primitive $`a`$ of growing height in this finite test. Letting the approximation error go to zero proves the claim. In particular we can fix **one** integral tuple $`a`$ with positive integral in (3) before returning to the limit in $`N`$.

## 4. When exactly one transverse coordinate is zero

It remains to treat $`d=1`$ with $`j_1=0`$, $`j_2j_3\ne0`$. Write $`(b,c)`$ for a primitive perpendicular to $`(j_2,j_3)`$, so $`b,c\ne0`$. Use coefficients

```math
(a,mb,mc),\qquad m>0,\quad \gcd(a,m)=1.
```

We give a separate argument since $`m`$ can be large, so no uniform bound on the first profinite projection is available.

For $`x\in\mathcal A`$, let $`H(x)`$ be the density at $`x`$ of $`b x_2+c x_3`$ for the product inputs $`f_2,f_3`$. This is a continuous nonnegative function of positive integral. Multiplication by each of $`b,c`$ is injective on $`\mathcal A`$, preserves the measure on its image in the change of variables formula, and has open image. Indeed the real dilation cancels the profinite index and the last factor is carried by an automorphism. Thus the two pushed densities are compactly supported and bounded, and their convolution has the stated properties by translation continuity in $`L^2`$.

For $`a\ne0`$ the right side of (3) is

```math
\int_{\mathcal A} f_1(m t) H(-a t)\,dt.
```

Indeed for $`b b'+c c'=1`$ an integral parametrization of the kernel is
$`(m t,-ab't+c s,-ac't-b s)`$. It is a basis since the first argument of each integral solution is a multiple of $`m`$. The change from $`(x_2,x_3)`$ to their combination and one complementary coordinate is unimodular. It preserves measure in all factors. The almost-everywhere density formula thus obtained suffices also at $`-a t`$ by the open embedding property.

Take an open product

```math
I\times(r+Q\widehat{\mathbb Z})\times O
```

where $`H`$ is bounded below by a positive constant. Here $`I`$ can be a bounded real interval not meeting zero, $`r`$ an integer, $`Q\ge1`$ an integer, and $`O`$ a nonempty open set in $`G`$.

We specify a positive-measure subset $`E`$ in the first two coordinates $`(u,v)`$ of the first role on which

```math
\int_G f_1(u,v,z)\mathbf1_O(\lambda z)\,dz>0 \tag{7}
```

for every nonzero rational $`\lambda`$ outside a fixed finite set. Start with $`\int_G f_1(u,v,z)\,dz>\eta`$ for some fixed $`\eta>0`$. Choose a nonnegative continuous minorant of $`\mathbf1_O`$ of positive integral and a uniform finite character approximation with error much smaller than $`\eta`$ times this integral. Outside a fixed finite list of frequencies we can require every Fourier coefficient of $`f_1(u,v,\cdot)`$ to be smaller than any prescribed positive tolerance on a positive-measure subset, by Bessel and exhaustion of $`\Gamma`$. Choose that tolerance in terms of the finite approximation. Each of its nonzero frequencies multiplied by $`\lambda`$ avoids the exceptional frequencies except at finitely many values of $`\lambda`$. This proves (7).

Restrict $`E`$, keeping positive measure, so that $`\lambda u\in I`$ for all $`\lambda`$ in one bounded open interval $`J`$ away from zero. For each prime $`p\mid Q`$ fix the finite valuation $`t_p=\nu_p(v)`$ on this subset. Write

```math
d_p=\min(\nu_p(r),\nu_p(Q)),\quad
m_0=\prod_{p\mid Q}p^{(t_p-d_p)_+},
```

taking $`\nu_p(0)=\infty`$. Fix also the residue of $`v/m_0\bmod Q`$ by a further restriction. Each step uses only countably many alternatives.

For arbitrarily large primes $`P\nmid Q`$ a positive-measure part of this final $`E`$ has $`P\mid v`$. Indeed almost every profinite integer has prime divisors of unbounded size, by independence and divergence of the sum of prime reciprocals. Take $`m=P m_0`$ and on the corresponding part choose $`a`$ satisfying

```math
-a(v/m)\equiv r\bmod Q,\qquad
\gcd(a,m)=1,\qquad -a/m\in J.
```

To check existence, at $`p\mid Q`$ the valuation of $`v/m`$ is $`\min(t_p,d_p)`$, so the congruence is soluble and allows $`a`$ a unit whenever $`p\mid m_0`$. Use one such class modulo $`Q`$. For large $`P`$ it gives arbitrarily many candidates in the specified real range, of which only boundedly many are divisible by $`P`$. We can ensure also that $`-a/m`$ avoids the finite exceptional set of (7).

Thus $`m t`$ in the first two coordinates can range over a set of positive measure in $`E`$ with $`-a t`$ in the prescribed first two parts of the product. On $`G`$ the change from $`t`$ to $`m t`$ is an automorphism and (7) applies. The integral is positive, completing the box lemma.
