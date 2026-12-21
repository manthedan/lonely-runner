# Products of primes and a single opposite bound

[Main results and proof index](README.md)

Use the [two-cap assumptions](README.md#2-two-bounds-with-the-same-anchor) and [the dominant prime result](prime.md), with $`\nu=\mu-2\ge1/2-\delta`$. Write

```math
|b|=qt,\qquad |c|=ps,\qquad
[q]=\sigma,\quad [p]=\pi,\qquad
[t]=v,\quad [s]=g.
```

Thus $`\sigma,\pi\ge A\ge1/2+99\delta`$, and $`v,g\le L\le1/2-199\delta`$. In particular $`p`$ and $`q`$ have multiplicity one, and their exponents exceed those of all possible cofactor primes.

## 1. Cofactor prediction

We show that $`t`$ is specified by $`x,y,p`$ on a further large restriction and that $`\sigma+g\le1-100\delta`$. Use [the pairing lemma](pairing.md#2-an-arbitrary-tag) with $`d=p`$. This is the [cofactor iteration](../prime-cells/iteration.md#2-pairing-at-the-opposite-prime), including the [full-exponent case](../prime-pairs/zero.md), with the new margin.

Suppose $`q`$ is specified by $`x,y,p`$ on a large restriction. Then $`g=0`$ since for $`g>0`$ every such specified divisor has exponent at most $`L`$ by (6) in [the divisor argument](prime.md#1-a-dichotomy-for-all-divisors). Choose the maximal specified $`F`$ to contain $`q`$, which we may do by taking an lcm. The exponent $`\beta=[b/F]+g`$ in the pairing lemma is at most $`v<\nu`$. If positive, the projected graph would contradict the [lower bound $`\alpha\ge\mu-2`$](../coefficient-recovery/consequences.md#1-every-proper-omission) applied at height exponent $`\beta`$. Hence $`\beta=0`$, giving the specification, and $`\sigma+g\le\alpha\le1-100\delta`$.

Otherwise we can assume $`F\mid t`$, writing $`f=[F]`$. We get a graph of exponent

```math
\beta=\alpha+g-f\le1+L<\mu-1
```

and hence $`\beta\le1-100\delta`$ by (4). This also bounds $`\sigma+g`$ since $`f\le v`$. Both new prime exponents are $`\sigma`$, coming from $`q_1,q_2`$, with equal cofactor exponents $`g'=g+v-f`$. If $`v>f`$ then $`g'>0`$. In the new graph the opposite prime $`q_1`$ at $`x,z_1`$ is known from the first edge. Thus a divisor of the new own coefficient $`R_2 S_1`$ specified by $`x,z_1,q_1`$ has exponent at most $`g`$, by the non-specification in the proof of (5). Indeed dividing out its gcd with $`S_1`$ would otherwise specify a positive-exponent divisor of $`R_2`$ by the first edge. The factor $`(p,X)`$ in that lemma is one for large indices since $`p`$ is a large prime.

Repeat the projection with the new opposite prime. The next increase in the common cofactor exponent is at least $`g'-g=v-f`$. Each subsequent increase is at least the preceding one by the same argument. These projections all have $`\beta\le1-100\delta`$ since $`\alpha+g\le1+L<\mu-1`$ applies at each step with the new parameters. Finitely many iterations contradict this upper bound if $`v>f`$. Hence $`f=v`$ and listing the remaining subpower factor gives the specification of $`t`$. Exchange the two roles to obtain the analogous conclusion for $`s`$ and $`\pi+v`$.

## 2. The short slopes needed for the product argument

We verify the part of [the saturation theorem](../one-anchor/saturation.md) needed here, allowing $`\mu\ge5/2-\delta`$. Use its hypotheses with a fixed multiplier exponent

```math
0\le h<H,\qquad
h\le1/2-199\delta\quad\text{or}\quad h\ge1/2+99\delta.
```

There are at most $`N^{2+h+o(1)}`$ distinct records $`x,G,y,z`$. If $`h>0`$ and the exponent $`2+h`$ is attained, the opposite coefficient $`C`$ is specified by $`x,y`$, and $`B`$ by $`x,z`$, on a further family of the same exponent. For $`h=0`$ the count follows just by listing the subpower coefficients at fixed $`x,G,y`$. The congruence and real comparison give at most subpower choices of $`z`$ per coefficient pair.

For $`h>0`$ suppose the exponent is $`2+a`$ with $`a\ge h`$. Use [the short-slope argument](../prime-pairs/short-slopes.md#1-frequent-factors), with its notation $`f_l,f_r`$ and $`f=(f_l+f_r)/2\le h`$. The selection, the reversal of the orientation for even lengths and the path comparison there use only the slope and speed assumptions. In particular they give

```math
k(a-f)+f\le 1+\big(2k(h-f)-\mu\big)_+
```

at every fixed positive integer $`k`$, with interior cost at length two sharpened from $`f`$ to $`\min(f_l,f_r)`$ on moving it to the right. The argument still applies at $`a=h`$, as in [the saturation proof](../one-anchor/saturation.md#1-the-alternative-from-frequent-factors).

If $`a>f`$ take the first $`k`$ with the left side greater than one. Length one is impossible since $`a\le1`$. Length two is impossible since it gives

```math
2a+2\max(f_l,f_r)+\min(f_l,f_r)\le1+4h-\mu,
```

forcing $`h\ge H`$. At $`k\ge3`$ the previous left side is at most one. Thus

```math
\mu\le1-f+k(h-f)\le2+h-3f,\qquad
\mu\le2-2f+(1-f)/(k-1)\le5/2-5f/2.
```

For $`h\le1/2-199\delta`$ the first bound is impossible. For $`h\ge1/2+99\delta`$ we have $`(k-1)(h-f)\le1-f`$, so $`f\ge2h-1\ge198\delta`$ and the second bound is impossible.

We must have $`a=h=f`$. In this case both residuals have exponent zero. Moreover $`f_l=f_r=h`$, since either side has degree at least $`N^{h-o(1)}`$ and specifying the factors at the opposite side determines both coefficients and hence the next label up to subpowers. This is the exceptional factorization in [the saturation proof](../one-anchor/saturation.md#2-eliminating-a-positive-own-factor-in-the-exceptional-case). The argument there pairs at a common opposite factor and produces a two-cap graph with a full own specification if an own factor has positive exponent. Its only required height exclusion is that of such specifications, supplied here by [coefficient recovery](../coefficient-recovery/README.md#1-the-weighted-setting) at every $`\mu>2`$. This gives the claimed opposite specifications.

## 3. The two-prime bound

We apply [the product argument at two cofactors](../one-anchor/anchor-sums.md#1-the-sum-bound-for-multipliers), checking where the changed threshold enters. Suppose $`\pi+\sigma<\mu-1`$ with $`\pi<H`$ after interchanging positions. Both cofactor specifications are available by §1. The proof has the following three comparisons, with $`\sigma`$ in place of the prime exponent denoted by $`\nu`$ there.

* For the two loads at fixed $`x,y,t,s`$ and $`x,z,q,p`$, of sizes $`N^{-g-u+o(1)}`$ and $`N^{-\sigma-r+o(1)}`$, we have $`0\le u\le v`$ and $`r\ge0`$. Pairing at the latter settings gives $`u\le r`$. Its short-slope input uses $`0\le h\le v\le1/2-199\delta`$, covered by §2.
* At the former settings the same-$`p`$ pairs have negligible normalized weight since $`\pi>1/2>v`$. Distinct $`q`$'s would give $`\beta\le1+(2\beta-\mu)_+`$ at $`\beta=\pi+\sigma`$ by $`u\le r`$ and the spacing estimate. This is impossible since $`1<\beta<\mu-1`$.
* For equal $`q`$'s the aggregate pair weight at fixed $`x,G,z_1,z_2`$ is at most $`N^{-\pi+o(1)}`$ by $`u\le r`$. Here §2 with $`h=\pi\ge1/2+99\delta`$ gives the count and then saturation. The resulting specification of $`p_2`$ by $`x,z_1`$ costs $`N^{u-\pi+o(1)}`$ normalized weight per first edge relative to its weight, again impossible.

These steps use only (2), the same speed comparisons and gcds, and the original aggregate bound $`N^{-\alpha+o(1)}`$ at fixed labels from the spacing estimate. This proves $`\pi+\sigma\ge\mu-1`$.

If $`g>0`$, §1 gives the paired graph at $`d=p`$ with both prime exponents $`\sigma`$. Indeed the case of specified $`q`$ was excluded there. Applying the sum bound to that graph gives $`\sigma\ge H`$. The other implication follows symmetrically. Now if $`\pi<H`$, then $`g>0`$ since $`\alpha\ge H`$ and $`v=0`$ by the implication just proved in the other orientation. Hence $`\sigma=\alpha`$ and §1 yields

```math
2\alpha-\pi=\sigma+g\le1-100\delta.
```

Taking twice the lower bound $`\pi\ge\mu-1-\alpha`$ and once the lower bound $`\pi\ge2\alpha-1+100\delta`$ gives $`\pi\ge2\mu/3-1+100\delta/3`$. If $`\pi\ge H`$, use $`H-(2\mu/3-1)=(3-\mu)/6\ge100\delta/3`$, since $`\mu\le1+2\alpha\le3-200\delta`$. This proves (3) in both orientations.

## 4. One bound and distinct values

Suppose the weighted conclusion of [Theorem 1](README.md#1-counting-distinct-values) fails. Take a subsequence giving a large family with (1), and limiting prime exponents. Use [the single-cap quotient proof](../prime-threshold/quotients.md). The only changes are the initial threshold on $`P^+(|c|)`$ and the two graph contradictions there.

Indeed in §1 of that proof a failure to recover the quotient produces a large two-cap graph of exponent $`0<h'\le\alpha`$ at the same $`\mu`$, with both multipliers dividing original values of $`|c|`$ in absolute value. But Theorem 2 requires both largest prime exponents to be at least

```math
\max(\mu-1-h',\ 2\mu/3-1+33\delta),
```

which is impossible by (1). Thus the quotient can be recovered and §2 there gives the second cap at $`x,z`$ and the required gcds. Applying Theorem 2 directly to these original triples contradicts (1) again.

For the count of distinct values, take one witness per value at each pair with weight $`1/\max(|a|,|b|,|c|)`$. As in §3 there, primitivity and $`2\alpha<\mu`$ imply uniqueness up to sign on each triple, and the harmonic sum over multiples of $`n`$ gives the cap. Since these weights are $`N^{-o(1)}/|c|`$, this proves the power saving by contradiction. If the exponents vary over the ranges in the statement, first take a dyadic range for $`D`$, the coefficient height and the largest prime with a large family and then a subsequence with limiting exponents. The fixed gap in (1) persists, allowing a smaller positive $`\epsilon`$.
