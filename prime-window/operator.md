# Smooth multipliers on a prime divisor window

[Main results and proof index](README.md)

These estimates concern the operator of [Speed-energy](../speed-energy/operators.md). We use its notation except that $`r`$ denotes the modulus, $`\mathscr D=rU`$ its product with the real scale and $`\mathcal P=(r/T)\|g\|_2^2`$. Let $`D\ge1`$ and let $`\mathcal D`$ be **any** subset of the primes in $`[D,2D]`$ coprime to $`r`$. Multiply the smooth coefficients at $`n`$ by

```math
c_n=\sum_{\pi\in\mathcal D,\ \pi\mid n}a_\pi,
  \qquad |a_\pi|\lesssim1.
```

All scales are polynomially bounded in $`H`$, and $`\lesssim`$ absorbs $`H^{o(1)}`$. As before use compact smooth weights $`\psi`$ supported away from zero with uniform bounds to every fixed order. The input has compact real support in a fixed interval inside $`(0,\infty)`$. Use $`r=1`$ only for $`U\ge H^\eta`$ for a fixed $`\eta>0`$. The real angular variable $`t`$ is of order one with fixed sign when $`U>1`$, and on a bounded interval when $`U=1`$. We allow an error smaller than any prescribed fixed negative power.

## 1. Individual estimates

For $`S`$ angular points separated by $`\gg1/U`$ within each residue, with $`|G|\ge\delta`$, and $`m=\|g\|_1`$, we have

```math
\begin{aligned}
  S\delta^2&\lesssim
    \frac{\mathcal P T}L
    \left(1+\frac{S^{3/4}}{\mathscr D^{1/4}}+
    \frac{SD}{\sqrt{\mathscr D}}\right),\\
  \sum_{c\in U_r} U\int|G(c,t)|^2\,dt
  &\lesssim \frac TL\left(\mathcal P+
    m^{3/2}\mathcal P^{1/4}\frac{\sqrt{\mathscr D}}{T^{3/4}}+
    m^2\frac{D\sqrt{\mathscr D}}T\right).
\end{aligned} \tag{1}
```

Either estimate also holds with its last summand removed and a factor $`D`$ multiplying its entire right side. Indeed, for a fixed $`\pi`$ write $`n=\pi n'`$. Use the ordinary estimates with length $`L/\pi`$ and change the unit coordinate of the input by the permutation $`b\mapsto \pi b`$. Summing with weights $`a_\pi/\pi`$ costs a subpower by Cauchy. One may always assume $`D\ll L`$.

To prove (1), use the congruence lattice and the unrestricted lattice in [the hybrid estimate](../speed-energy/hybrid.md#2-a-smooth-estimate-without-the-area-term), in coordinates $`(x,U(xt_i-yt_j))`$, with comparable norm

```math
\max(|x|,|y|,U|xt_i-yt_j|).
```

When $`U=1`$ use $`(x,y)`$ directly as there. Write $`\Lambda`$ for the congruence lattice $`x a_i=y a_j\bmod r`$, and $`\lambda`$ for its shortest nonzero length. The transformed covolume is comparable to $`\mathscr D`$. For prime pairs use the intersection of each lattice with the conditions $`\pi\mid x`$, $`\pi'\mid y`$, including $`\pi=\pi'`$. The congruence lattice still has index $`r`$ in the unrestricted one, since the two primes are coprime to $`r`$ and the two residues are units. Thus the smooth cell comparison has exactly the same subtraction and area cancellation. Its contribution costs

```math
O(L/\lambda_{\pi,\pi'})
```

where $`\lambda_{\pi,\pi'}`$ is the new minimum in $`\Lambda`$. The unrestricted minimum is at least $`\lambda_{\pi,\pi'}/r`$ by scaling. If $`r=1`$, use the decay of the area instead. In particular any prescribed negligible error may be made small enough to sum over both primes.

We claim

```math
\sum_{\pi,\pi'\in\mathcal D}\frac1{\lambda_{\pi,\pi'}}
  \lesssim \frac1\lambda+\frac{D}{\sqrt{\mathscr D}}. \tag{2}
```

Shortest vectors on either axis have length $`\gg D\mathscr D`$ since the remaining coordinate is divisible by its prime and $`r`$, and the real coordinate gives the factor $`U`$. For the others, at lengths in $`[X,2X]`$, the number of prime pairs is

```math
\lesssim \min(D^2,X/\lambda+X^2/\mathscr D).
```

Indeed each nonaxial vector occurs for at most a subpower number of pairs by divisors. Count nonzero vectors of the original lattice by a reduced basis. All shortest lengths are polynomial by the coordinate axis vectors. Divide by $`X`$ and sum dyadically, switching between $`X/\mathscr D`$ and $`D^2/X`$ at $`D\sqrt{\mathscr D}`$. This proves (2).

Now use the proof of [the two-sided estimates](../speed-energy/operators.md#the-estimates). The first term of (2) contributes the ordinary estimates by the inverse length sums. The additional terms arise from $`S^2`$ pairs in the angular calculation and total mass $`m^2`$ in the physical calculation, with the two respective prefactors $`\mathcal P T/L`$ before dividing by $`S`$ and $`\mathscr D/L`$. This gives (1). Both of the unsubtracted product counts of that chapter also apply, since $`|c_n|\lesssim1`$ for every nonzero multiplier.

## 2. Pointwise and positive bounds

Write $`K`$ for the normalized inner kernel at a phase $`\theta`$. The smooth estimate for each prime by Poisson summation gives, for every fixed $`B>0`$,

```math
|K(\theta)|\lesssim
\sum_{\pi\in\mathcal D}\frac1\pi
(1+(L/\pi)\|\pi\theta\|)^{-B}. \tag{3}
```

If $`D=H^{\gamma+o(1)}`$ and $`L=H^{\ell+o(1)}`$ with $`\ell>2\gamma>0`$, then outside $`\|\theta\|\le H^{o(1)}/L`$ the bound in (3) is $`\lesssim1/D`$. In fact distinct fractions of nonzero numerator with these prime denominators are separated modulo one by $`\gg1/D^2`$, so only one prime can contribute there. Use any small fixed power in the window first, with sufficiently large $`B`$, then decrease this power slowly. Thus at a level of subpower size, integrating $`K`$ against an input of at most subpower first norm, we recover the same physical witness as in [Energy-exponent §3](../energy-exponent/rational.md#3-when-the-projected-average-is-large).

A second application does not require $`\ell>2\gamma`$. Let $`W=H^\zeta`$ with $`0<\zeta<\ell-\gamma`$. Define

```math
J=\left\lfloor \frac{L H^{-\epsilon'}}{200DW}\right\rfloor,
  \qquad
K_+(\theta)=
  \sum_{\pi\in\mathcal D}\frac1\pi
\mathbb E_{\substack{W\le a\le2W\\(a,r)=1}}
  \left|\frac1J\sum_{b=1}^J\mathrm e(ab\pi\theta)\right|^2.
```

Here $`\epsilon'\downarrow0`$ sufficiently slowly and $`\mathrm e(x)=\exp(2\pi i x)`$. The number of admissible $`a`$ is $`W H^{o(1)}`$ by inclusion-exclusion. On $`\|\pi\theta\|\le\pi H^{\epsilon'}/L`$ every one of the corresponding squares is bounded below by an absolute constant. Consequently $`|K|\lesssim K_+`$ up to any prescribed negligible error.

The constant coefficient costs $`\lesssim1/J`$. Each other coefficient is $`\lesssim1/L`$ by divisor counting, and its index has a factorization up to sign

```math
n=a\cdot(\pi b),\qquad W\le a\le2W,\quad
(a,r)=1,\quad 1\le b<J,\quad n\ll L. \tag{4}
```

When the desired level is $`H^{-p'+o(1)}`$ and $`\ell-\gamma-\zeta>p'`$, the constant term can be dropped against any input of at most subpower first norm. Thus every use of a factored positive test in [Four-thirds](../four-thirds/raw.md#1-a-positive-majorant) or [Speed-energy](../speed-energy/operators.md#excluding-saturation-by-a-positive-kernel) goes through under this restriction. In the latter calculation the short factor needs no coprimality. There one may alternatively use (4) directly on the original nonzero multipliers with factor $`\pi`$ and length exponent $`\gamma`$, whenever $`0<\gamma<\min(p'/2,\ell-p')`$. Indeed all subsequent upper bounds enlarge the available factor sets to ordinary intervals and use only their lengths, divisor multiplicities and the absolute coefficient estimates.

## 3. A character estimate

If $`g`$ has exact conductor $`r`$ we have

```math
\sum_{c\in U_r} U\int |G(c,t)|^2\,dt
  \lesssim  \frac{T\mathcal P}L D\mathscr D^{1/3}. \tag{5}
```

For $`r>1`$, apply [Below-four §4](../below-four/finite.md#4-the-projected-level) to the smooth operator of length $`L/\pi`$ after the unit permutation used in §1. For $`r=1`$ we explain the additional step. In the smooth real operator of length $`Z=L/\pi`$, subtract the continuous average with $`n/Z`$ replaced by a positive real variable integrated against Lebesgue measure. In physical coordinates the inner kernel subtracted is the Fourier transform of $`\psi`$ at $`Utx`$, so it costs a negligible error uniformly on the prescribed high band. The [Mellin proof](../energy-height/finite.md#5-an-estimate-from-characters) now applies with $`r=1`$. On the logarithmic line its multiplier is

```math
\sum_{n\ge1}\psi(n/Z)(n/Z)^{-1/2+iv}
  - Z\int_0^\infty\psi(y)y^{-1/2+iv}\,dy.
```

The second term is exactly the residue of the pole in the contour shift for $`\zeta(s-iv)`$. The remaining integral on the critical line gives $`\lesssim\sqrt Z (1+|v|)^{1/6+o(1)}`$ by the same [Petrow–Young bound](https://arxiv.org/pdf/1908.10346#page=1) at conductor one. The isometry, first derivative bound and Plancherel in that proof give (5) as before.
