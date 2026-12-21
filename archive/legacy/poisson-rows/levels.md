# Fixed residues of reduced numerators

[Main results and proof index](README.md)

We extend the [conditional Poisson law](README.md#1-the-law) to observations on a fixed longer period. This permits marks which can be read simultaneously at all the labels giving the same center.

## 1. The level

Fix a positive integer $`M`$, and take $`t`$ uniform modulo $`M`$. At a numerator $`n`$ and label $`v`$ put

```math
g_v(n)=\gcd(n,v),\qquad b_v(n)=n/g_v(n)\bmod M.
```

Thus $`b_v(n)`$ at $`n/v`$ gives the numerator of that fraction in lowest terms modulo $`M`$. It is well-defined modulo the time period since adding $`Mv`$ to $`n`$ changes the reduced numerator by a multiple of $`M`$.

Assume [the denominator conditions](README.md#1-the-law). Allow the masks and interval choices to depend jointly on $`g_v(n), b_v(n)`$, still with one permitted label at each center modulo $`M`$. In particular one may use the ordinary residue $`n\bmod M`$.

**Proposition.** There exists $`H\mid G`$ with $`G/H=N^{o(1)}`$ such that the expected conditional total variation conclusion holds given $`Ht`$ **modulo $`M`$**. It also holds for the finite vector of counts of the nonempty sets of colors [recorded at common centers](mixed.md#2-colors-at-a-common-center), each role allowing one permitted label per center. The squares of the individual counts are uniformly integrable.

## 2. Pair means

Use $`t=Mx`$ with $`x`$ uniform modulo one, so in all unmarked formulas the label becomes $`Mv`$. Pair heights are unchanged, and [the weak pair bound](close.md#1-a-linear-scale-observation) holds on the original list. Apply the proof of [the fixed residue estimate](close.md#2-a-pair-estimate-with-fixed-residues) with the following refinement.

At primes outside $`M`$ keep the gcd valuation capped at $`\nu_p(v)`$. At $`p\mid M`$ also keep

```math
n/p^{\min(\nu_p(n),\nu_p(v))}\bmod p^{\nu_p(M)}.
```

These local data together determine the two requested marks. Indeed to divide by the full gcd at $`p`$ use the other prime factors of the gcd as units. The local data are unaffected by multiplying $`n`$ by a unit congruent to one modulo $`p^{\nu_p(M)}`$. For a pair $`Mv,Mw`$, the parameter $`k`$ of the determinant proof is uniform modulo $`M(v,w)`$, so changing the lift changes either numerator by a multiple of its respective full label $`Mv`$ or $`Mw`$. This leaves even the additional local data unchanged. Thus the retained residue of the cofactor $`D/d`$ in that proof suffices, with the same errors and main term. The two label means now use uniform numerators modulo $`Mv`$ and $`Mw`$. Rounding the marked intervals as before proves (4) of [the conditional law](README.md#2-choosing-the-divisor), without any deletions for the weak pair bound.

## 3. Resampling

Construct $`H`$ using the original labels $`v`$. All primes dividing the fixed $`M`$ are eventually inactive. Consequently the active primes for $`Mv`$ are exactly those for $`v`$. Deleting multiples of $`H`$ costs $`o(1)`$ in expected count, and (1) of [the pair observation](close.md#1-a-linear-scale-observation) and the marked pair formula above give the second moment on both lists.

When $`p`$ is inactive write $`r=\nu_p(v)-\nu_p(H)`$. Changing $`x`$ by $`1/p^{\nu_p(H)}`$ adds $`Mv/p^{\nu_p(H)}`$ to the numerator. Unless one of the two numerators at a hit is divisible by $`p^{r+1}`$, their gcd with $`v`$ is unchanged and divides $`v/p^{\nu_p(H)}`$. Hence the reduced numerator is unchanged modulo $`M`$. The cost is thus the same inactive event as before, with frequency $`Mv/p^{r+1}`$ and radius $`R/(Np^{r+1})`$ in phase. This is an integer frequency. The [two elementary projection estimates](README.md#3-projection-estimates) use just the center cap and enclosing intervals, so they and the martingale proof apply without further change.

At a common center with reduced denominator $`a`$ the numerator for any other label $`w`$ giving that center is its reduced numerator times $`w/a`$. The reduced numerator modulo $`M`$ thus serves for all colors at once at the reference label. The color proof carries over.
