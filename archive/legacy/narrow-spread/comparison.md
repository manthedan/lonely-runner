# The final comparison

[Theorems](README.md) · [Geometry](geometry.md) · [Projection](projection.md) · [Common divisor](divisors.md)

## 1. Sublists with almost maximal excess

Delete collinear scores as in [the geometry argument](geometry.md#2-removing-collinearity). Suppose (2) fails on a sequence, with excess bounded below by a positive constant. Restrict positions to arbitrary sublists $`X,Y,Z`$ of their given lists, keeping the original scores and radii. In this chapter the letters $`X,Y,Z`$ denote lists. Let

```math
\mu_X=|X|/N,\qquad m_X=\frac2N\sum_{x\in X}r_{1,x}
```

and likewise in the other positions. Write $`S_{XYZ}`$ for the restricted score sum. On sublists of positive size use the ratio

```math
R(X,Y,Z)=\frac{\mathbb E S_{XYZ}-m_Xm_Ym_Z}{\mu_Y\mu_Z}. \tag{15}
```

For empty $`X`$ take this ratio to be zero. By the [first bound in §3](geometry.md#3-majorization-and-slicing),

```math
|R(X,Y,Z)|\le B\mu_X \tag{16}
```

for a fixed $`B`$ depending only on $`C,K`$. It is important that the denominator in (15) contains just the last two densities.

Consider all limiting ratios along subsequences and restrictions on which all three densities have positive limits. They have a finite supremum $`\rho>0`$, since the hypothesized excess and (16) give such a limit on the original lists after extraction. Define

```math
\sigma=\lim_{\epsilon\downarrow0}\inf
\{\lim\mu_X:\ \lim R(X,Y,Z)>\rho-\epsilon\},
```

using these same limiting choices. By (16), $`\sigma\ge\rho/B>0`$.

Choose $`0<\theta<\rho/(100B)`$. There is $`\epsilon_0\in(0,\rho/10)`$ such that every limiting choice with ratio above $`\rho-\epsilon_0`$ satisfies $`\lim\mu_X\ge\sigma-\theta`$. Fix any $`0<\eta<\min(1/10,\rho/(16B))`$ for now. Take a choice with $`\lim\mu_X\le\sigma+\theta`$ and limiting ratio above $`\rho-\epsilon_0\eta^2/4`$. Such choices follow from the definition of $`\sigma`$. Work on this sequence, with further subsequences allowed.

Every restriction of $`Y,Z`$ separately to fractions at least $`\eta`$ has lower limiting ratio with $`X`$ above $`\rho-\epsilon_0/2`$. Indeed (15) is a weighted average over the four subrectangles from the two splits, with weights equal to the products of relative sizes. Pass to a subsequence for limiting weights and ratios with positive weight. Each such ratio is at most $`\rho`$, while subrectangles of vanishing weight give a vanishing contribution by (16). The chosen subrectangle has weight at least $`\eta^2`$. This proves the asserted lower bound. In contrast, (15) is additive under splitting $`X`$.

## 2. Finding the common scale

Choose the largest integer $`G`$ dividing at least an $`\eta`$ fraction of each of $`Y`$ and $`Z`$. It exists since 1 qualifies and the labels are bounded. For a positive integer $`F`$ put $`d_F(v)=F/\gcd(F,v)`$.

There exists a fixed $`J`$ such that, for all large $`N`$, at most $`3\theta N`$ labels $`x\in X`$ have $`d_G(x)>J`$. Otherwise pass to a subsequence with a subset of more than $`3\theta N`$ on which $`d_G(x)\to\infty`$ uniformly. Restrict $`Y,Z`$ to the multiples of $`G`$. On the removed part of $`X`$ the ratio has upper limit at most zero by [projection §3](projection.md#3-consequence-for-the-three-positions), since the two restricted densities have positive lower bounds. Thus the remaining $`X`$ still has lower limiting ratio at least $`\rho-\epsilon_0/2`$. It has density bounded below by (16), yet its upper limiting density is at most $`\sigma-2\theta`$. This contradicts the choice of $`\epsilon_0`$ after taking limits.

Put $`G_0=G/\gcd(G,J!)`$. All but $`3\theta N`$ of $`X`$ consist of multiples of $`G_0`$. There is also a fixed $`J'`$ such that at most a $`2\eta`$ fraction of each of $`Y`$ and $`Z`$ has $`d_{G_0}>J'`$ for all large $`N`$. If this fails for $`Y`$, restrict to a fraction at least $`\eta`$ there with $`d_{G_0}\to\infty`$ uniformly along a subsequence, and restrict $`Z`$ to the multiples of $`G`$. The multiples of $`G_0`$ in $`X`$ have upper limiting ratio at most zero by projection, using $`Y`$ as the exceptional position. The rest have ratio at most $`3B\theta`$ by (16), a contradiction to the lower bound in §1. Interchanging $`Y,Z`$ gives the same conclusion.

Now put

```math
G_1=G_0/\gcd(G_0,J'!).
```

Restrict all lists to its multiples. In each of $`Y,Z`$ we have kept a fraction at least $`1-2\eta`$. By §1 the ratio before restricting $`X`$ has lower limit at least $`\rho-\epsilon_0/2`$. Restricting $`X`$ loses at most $`3B\theta`$ by (16). Thus after all restrictions

```math
\liminf R(X,Y,Z)>\rho/2. \tag{17}
```

All three densities remain bounded below by fixed positive numbers, which may depend on the choices just made.

Divide every label by $`G_1`$. The radii and densities do not change. At new time $`s=G_1 t\bmod1`$ take the scores averaged over the $`G_1`$ lifts of time. This preserves (15), the pair caps and the requirement of different centers. Indeed the old numerator vector differs from the new one by an integer multiple of the divided speed vector, so the primitive normal is unchanged up to sign. The averaged scores still vanish at $`\lambda=0`$.

Use the same letters for these divided lists and put

```math
D=\frac M{N^2G_1}.
```

The labels are now in $`[N^2D,N^2D+CND]`$. We have $`D\to\infty`$. Otherwise on a subsequence the pair sums of a positive-density list have only $`O(N)`$ possible values, violating sparsity by Cauchy–Schwarz. The energy bound is preserved by restriction and common division.

For each integer $`q>G/G_1`$, it is impossible that $`q`$ divide a $`2\eta`$ fraction of both divided lists $`Y,Z`$. It would follow that $`qG_1>G`$ divides at least a $`2\eta(1-2\eta)\ge\eta`$ fraction of both original lists at the start of §2. Since $`G/G_1\le J!J'!`$, condition (11) of [the common divisor estimate](divisors.md#2-two-independently-sampled-labels) holds.

We verify the polynomial size hypothesis needed for that estimate. Apply [the raw high-height theorem, Theorem 2](../central-unbounded/README.md#2-a-raw-estimate) on precisely the family of triples with reduced height $`H>N^3`$, using its parameter $`\xi=1/10`$. The lists are sparse, scores satisfy the raw hypotheses even after averaging lifts, and $`3>82418/29689+1/10`$. Thus the excess over the product terms on this family is at most $`o(1)`$. Since $`\mu_Y,\mu_Z`$ have positive lower bounds, its contribution to (15) has upper limit at most zero.

Put $`\gamma=\rho/(4B)`$. For all large $`N`$ at least a $`\gamma`$ fraction of triples have $`H\le N^3`$. Otherwise their contribution to (15) would be at most $`B\gamma\mu_X\le\rho/4`$ along a subsequence by the individual bound, contradicting (17). By averaging there is $`x\in X`$ such that at least a $`\gamma`$ fraction of pairs in $`Y\times Z`$ have $`H\le N^3`$ with this $`x`$. In each position keep temporarily the sets

```math
Y_*=\{y\in Y:H(x,y)\le N^3\},\qquad
Z_*=\{z\in Z:H(x,z)\le N^3\}
```

where $`H(x,y)`$ is the [pair height](projection.md#1-common-neighbors). Both relative sizes are at least $`\gamma`$ since the pair height is at most the triple height.

For each prime power $`q=p^e\mid x`$ with $`q>Q_0=J!J'!`$, at least one of $`Y_*,Z_*`$ has at most a $`2\eta/\gamma<1/2`$ fraction of multiples of $`q`$. Thus the sum of the two probabilities of missing $`q`$ is at least $`1/2`$. Using independent uniform labels in these two sets,

```math
\begin{aligned}
  \log x
  &\le \log(Q_0!)+
    2\left(\mathbb E_{Y_*}\log\frac{x}{\gcd(x,y)}
    +\mathbb E_{Z_*}\log\frac{x}{\gcd(x,z)}\right)\\
  &\le \log(Q_0!)+12\log N.
\end{aligned}
```

Indeed the prime powers of $`x`$ missing from a label contribute exactly the log of the indicated quotient on summing their $`\log p`$ weights. Since $`N^2D\le x`$, we may take $`A=12`$ in [the common divisor estimate](divisors.md#1-prime-powers-shared-by-many-labels) for all large $`N`$. This argument bounds the common scale without a hypothesis on the original heights.

We may now discard pairs with

```math
d=\gcd(y,z)>D^\alpha,\qquad \alpha=\eta^{1/4},
```

at a cost to (15) at most $`O_{A,C,K}(\alpha)+o(1)`$ by (12) and (16) applied at individual triples. More precisely the expected score on these pairs divided by $`\mu_Y\mu_Z`$ is bounded by $`B_0\mu_X`$ times their fraction. All constants in the leading bound are independent of the retained densities.

## 3. The central contribution

On the remaining pairs the reduced height $`H`$ of each triple in [geometry §3](geometry.md#3-majorization-and-slicing) satisfies

```math
H\ge N^2D/d\ge N^2D^{1-\alpha}.
```

Fix $`\xi>0`$ small, and take $`L`$ as in that chapter. When $`h>LN`$ use the product bound there with error $`\xi/N^3`$. For $`h\le LN`$ do the same on noncentral scores, ignoring triples with no positive scores. Thus it suffices to treat central scores, for which

```math
\|a\|_\infty=h\le LN,\qquad \lambda\ne0.
```

Use $`g`$ from [geometry §2](geometry.md#2-removing-collinearity). With $`\mathbf1=(1,1,1)`$,

```math
g\le |g\lambda|=|\mathbf1\cdot(v\times n)|
  =|\mathbf1\cdot((v-N^2D\mathbf1)\times(n-vt))|
  \le 6CKD. \tag{18}
```

For a fixed $`y,z`$ the displacement $`r`$ of (3) now satisfies $`0<|r|\le C_1ND/d`$ for a fixed $`C_1>0`$ depending only on $`K,C`$. Each value costs at most $`2Kd/(N^3 D)`$ in probability. Values $`|r|\le \epsilon ND/d`$ therefore contribute $`O_{K,K_1}(\epsilon/N^2)`$ per pair to the total expected score, by the cap at $`y,z`$. For other values we have

```math
g\ge\frac{d|r|}{LN}\ge\frac{\epsilon D}{L},
  \qquad \frac{g}{\gcd(g,d)}\mid r
```

by the first component of $`v\times n`$. By (18) and $`d\le D^\alpha`$ this gives a divisor in $`[D^{1-2\alpha},D^{1+2\alpha}]`$ for all large $`N`$ at fixed $`\epsilon,L,\alpha`$.

Take $`\alpha`$ sufficiently small depending on $`A`$. Since $`D\le N^A`$,

```math
\lfloor C_1ND/d\rfloor\ge D^{1+\kappa}
```

for some fixed $`\kappa>0`$ depending only on $`A`$ and all large $`N`$. By [the finite divisor window (13)](divisors.md#3-divisors-of-the-displacement) the upper limiting fraction of displacement values with such a divisor is bounded by a quantity $`\omega_A(\alpha)`$ tending to zero as $`\alpha\downarrow0`$, uniformly for these pairs. Using (3) and the pair cap again bounds the remaining contribution per pair by

```math
O_{C,K,K_1}\big((\omega_A(\alpha)+o(1))/N^2\big).
```

## 4. Conclusion

The product terms over all triples sum to $`m_Xm_Ym_Z`$. Each error $`\xi/N^3`$ costs at most $`\xi`$ in the ratio (15). The other errors in §3 were summed over $`Y,Z`$ with a bound independent of $`X`$. Together with §2 we get

```math
\limsup R(X,Y,Z)
  \le \xi+O_{A,C,K,K_1}(\alpha+\epsilon+\omega_A(\alpha)).
```

Choose $`\xi`$ small and then $`L`$ large, $`\epsilon`$ small and $`\eta`$ small, all using the original $`\rho>0`$. The sublists in §§1–2 can be chosen after these parameters, since the constants in the last bound have no dependence on their densities. This contradicts (17) and proves Theorem 2.
