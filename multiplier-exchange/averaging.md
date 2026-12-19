# Removing the high numerator tests

[Main results and proof index](README.md)

Use [the integral (16)](transport.md#4-the-resulting-weight). Its weight $`H`$ still uses shifted numerator digits of both sparse hits. Their shift depends on the marked column. This dependence must be removed before estimating the broad count.

## 1. A physical weight

Fix $`P`$ and $`\epsilon`$ as in the transfer. We can drop the requirement that the marker be a unit at the occupied primes in (15) at cost $`o(1)`$. Indeed the bound in [the state calculation](transport.md#1-states-and-admissibility) applies on the target as well, with $`P`$ fixed. Retain the convention $`\tau_p=0`$ at nonunits. Keep all the allowed-state tests in (15).

Fix an $`L^1`$ approximation $`k_0`$ of $`k`$ as in [Incidence §3](incidence.md#3-approximation-and-conditioning) on the enlarged windows, with $`0\le k_0\le1`$. Choose the primes in $`S`$ larger than every numerator prime mentioned directly or in the subscripts of its finitely many table bits. Let $`\mathcal L`$ be the list of those bits $`F_{U,e}`$ and also $`F_{\varnothing}`$. The approximation may depend on both labels. Denote by $`\mathcal A`$ the underlying data consisting of the two labels, all the numerator coordinates off $`S`$ and the table rows $`F_{U',e'}`$ with $`S\subset U'`$, together with all the real coordinates and the marker coordinates.

Before restricting either label to winners, the high numerator coordinates on $`S`$ are independent Haar given $`\mathcal A`$, by [the single label laws](incidence.md#1-coordinates-of-the-sparse-hits). Therefore the shifted high coordinates $`N_{i,p}`$ too have these laws. When retaining the first winner, the additional requirement on $`S`$ is simply that $`N_{1,p}`$ be a unit at $`p\mid d`$, since then $`p\mid w_1`$. For the second winner we use the bit $`F_{\varnothing}`$.

For the averaging calculation impose $`\nu_p(N_{2,p})\le1`$ for all $`p\in S`$. Its failure costs $`o(1)`$ in these windows by the same raw bound, and $`H`$ already vanishes there. On this restriction every bit in $`\mathcal L`$ is read from the rows on $`U\cup S`$ by putting the shifted valuations on $`S`$. Indeed the actual valuations and shifted valuations truncated at the powers in $`w_2`$ agree. In particular the values are functions of $`\mathcal A`$ and these binary valuation choices, with no marker data needed.

Now average $`H`$ over the high numerator coordinates with the following finite recipe.

1. At primes in $`S`$ draw the valuations of $`N_{1,p}`$ and $`N_{2,p}`$ with independent Haar laws, requiring units for the first at $`p\mid d`$ and valuation at most one for the second. For the first numerator one may group valuations two and above together. Use the chosen second valuations to read all bits in $`\mathcal L`$ as just described.
2. Condition on the actual values of $`\mathcal L`$, including the winner bit. Take the expectation of (15) without the marker unit restriction. Use zero if this finite conditioning has zero probability.

The result $`H_*`$ uses just label data and finitely many table bits. In detail it uses the valuations of $`d`$ up to the cut at two on $`S`$, the transported first selections and cuts in $`d/L_i`$ for the finitely many ratios, the bits in $`\mathcal L`$ and the finite tables on $`S`$ and on $`U\cup S`$ used in the recipe. It is in $`[0,1]`$ and still zero for $`d/L_i>1/P`$. It makes no reference to the marker or any real error.

On the imposed restriction this recipe is exactly the conditional mean under (10) given $`\mathcal A`$ and $`\mathcal L`$. The extra restriction itself uses just the drawn valuations. The integrand in (16) with $`H`$ removed and $`k`$ replaced by $`k_0`$ is measurable in those conditioning data. Thus replacing $`H`$ by $`H_*`$ there costs only $`o(1)`$ after restoring the omitted states. With the true $`k`$ the additional cost is at most $`2\|k-k_0\|_1/P`$. We can take this arbitrarily small at fixed $`P,\epsilon`$ before choosing the block, since (10) and its bit density were constructed on one countable system. This procedure uses no conditional independence of the marked bit from an arbitrary mask.

## 2. Broadening the marker

Use the physical weighted pair $`Y_*`$ with weight $`a_2 H_*`$ and intervals $`I_1,P I_2`$. Let $`T_P`$ be the original raw selected marker count with interval $`P J`$. By (10) and the single-column density $`\bar r`$, the integral in (16) with $`H_*`$ in place of $`H`$, including its prefactor, is

```math
\frac1P\left(\mathbb E[Y_*T_P]
  -\mathbb E Y_*\,\mathbb E T_P\right). \tag{17}
```

The pair satisfies [the conditional mean (12)](incidence.md#3-approximation-and-conditioning). Its mean is bounded independently of $`P`$, by (10) or the unmarked conditional pair formula, since the first position uses at most $`|W|/P`$ labels and the second interval length has grown by $`P`$. The $`L^{5/4}`$ norm is at most polynomial in $`P`$ uniformly over all the finite weights here. Indeed dominate by the product of the two counts in symmetric enclosing windows. By [the unequal-radius estimate](../ratio-root/unequal.md#1-statement) each has $`L^{5/2}`$ norm $`O(1+P)`$.

The [broad residual estimate](../marked-profiles/broad.md#1-statement) now makes (17) tend to zero as $`P\to\infty`$, uniformly over the choices above. To check uniformity when the norm grows, in [its good-frame calculation](../marked-profiles/broad.md#3-parallel-lines-on-a-good-frame) take the exceptional probability $`O_B(P^{-B})`$ with $`B`$ larger than needed for the polynomial norm and the polynomial full count bound there. Hölder then gives $`o(1)`$ for that term. All remaining terms use only the bounded mean, nonnegativity and (12), independently of the number of tests defining the weight.

Thus at fixed $`P,\epsilon`$ we can bound (11) by a quantity tending to zero with $`P`$, plus $`O(\epsilon)`$, first letting the approximation and block errors tend to zero. The constant in $`O(\epsilon)`$ does not depend on $`P`$. Letting $`\epsilon`$ decrease and $`P`$ increase proves (3).
