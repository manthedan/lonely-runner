# [THM_TRANSVERSE_MASKS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Let the forms be $`L_0=x`$ and $`y+jx`$ with $`j`$ in any subset of $`\{0,\ldots,5\}`$. Let their measurable unary functions $`f_i:\widehat{\mathbb Z}\to[0,1]`$ satisfy

```math
f_0(x)<1\quad\Longrightarrow\quad \sum_{i\ne0} f_i(L_i)\ge1
```

on almost every primitive pair. For unrestricted Haar means set $`\eta=\sum_i\int f_i-1`$. Then $`\eta\ge0`$, and with an absolute implicit constant,

```math
\min_{M\in\mathcal M}\|f_0-M\|_1\ll\eta,\qquad
\mathcal M=\{0,\ \mathbf1_{(x,6)=1},\ \mathbf1_{2\nmid x},\ 1\}. \tag{1}
```

In particular every transverse row of THM_FRAME_MASS in a cell with total real ray mass one has a deterministic activation mask from this list. Indeed take that row as $`x`$ and sign the others to have second coefficient one. Their pair determinants have magnitude at most five, allowing the indicated indexing after a shear. Every mask occurs under this implication alone. For mask zero take one other function full. For the two middle masks use the same mask at $`y,y+x`$ or just $`y`$, respectively. Unused functions vanish.

Step 2 [low primes]. First work over $`\mathbb Z_2\times\mathbb Z_3\times\mathbb Z_5`$. Let $`B=\sum_{i\ne0}\int f_i`$ there. As in THM_FRAME_MASS Steps 2–3, $`f_0=1`$ a.e. on $`\{D>B\}`$, where $`D=\prod_{p\mid30,\ p\mid x}(1-1/p)`$. Thus $`\eta\ge0`$ and $`\|f_0-\mathbf1_{D>B}\|_1\le\eta`$. If $`\eta<1/400`$, the exact cumulative table there allows only the four masks in (1) and one extra possibility, the odd inputs excluding multiples of 15. The extra possibility requires $`8/15\le B\le8/15+\eta`$.

Step 3 [excludes the extra mask]. On primitive pairs modulo 30 use the following weights, with Haar lifts. Give weight $`5/12`$ to each pair with $`x=15`$ and $`(y,15)=1`$. For $`(x,30)=2`$ and odd $`y`$, use weights $`(1,2,3,3,3,2,1)/12`$ according as $`y/x`$ modulo 15 is $`1,\ldots,7`$. Use zero elsewhere. The total is $`50/3`$. The weight at any $`x`$ is at most $`20/3`$, and over each residue of any $`y+jx`$ the weight is at most one. Indeed after multiplying weights by 12 the second group contributes at most $`7,10,12,0`$ to an odd output of gcd $`1,3,5,15`$ with 15 respectively, by listing $`j=0,\ldots,5`$. The first group contributes five only on outputs coprime to 15. The transverse_masks oracle checks all 180 output sums.

Step 4 [uses 2–3]. The extra mask vanishes on all charged $`x`$. Integrating the weaker implication $`f_0+\sum_{i\ne0}f_i\ge1`$ would give

```math
50/3\le 30B+(20/3)30\eta\le16+230\eta,
```

impossible for $`\eta<1/400`$. Thus (1) holds at these three primes, with constant 400 including larger errors.

Step 5 [concentration rule]. Suppose a random collection of sections $`F`$ takes values in $`[0,1]`$ and $`X`$ denotes the integral of the section in its internal variable. Suppose

```math
\mathbb E\min_{M\in\mathcal M}\|F-M\|_1\ll e,\qquad
\operatorname{Var}(X)\ll e.
```

Then a single mask satisfies $`\mathbb E\|F-M\|_1\ll e`$. Take the mean $`\theta`$ of a minimizing mask in each realization, breaking ties by a fixed order. Then $`\mathbb E|\theta-\mathbb EX|^2\ll e`$. Any mask except the one with mean closest to $`\mathbb EX`$ has distance at least $`1/12`$ in mean, giving the result. A mask on extra coordinates always means its pullback.

Step 6 [prime 7]. Work on the places through 7. Add zero functions if needed, and index the seven forms by $`i\in\mathbb F_7`$, starting with the distinguished one. Use coordinates modulo 7 in which their reductions are nonzero multiples of $`a+i b`$, taking $`b`$ in the unused direction and absorbing those multipliers in the indexing and residue argument. More explicitly, each row is a unique nonzero multiple of $`a+i b`$ for a distinct $`i`$, with $`a`$ the distinguished row. Let $`m_i(t)`$ be the mean of that function conditional on $`a+i b=t`$, over lower primes and all higher digits at 7. For all $`(a,b)\ne0`$,

```math
S(a,b)=\sum_i m_i(a+i b)\ge1.
```

Indeed freeze the entire 7-adic pair, use Step 4 on the remaining primes and then average. For each fixed $`b\ne0`$ the average over $`a`$ is $`1+\eta`$, hence $`S(a,b)\le1+7\eta`$ there.

Step 7 [uses 4–6]. Conditional on one such cell with $`b\ne0`$, the individual low mean values before averaging over the 7-adic lifts are pairwise independent, since every pair of distinct directions is invertible at 7. Their sum lies in $`[1,7]`$ and has variance at most $`42\eta`$. Thus the variance of the distinguished low mean is at most this much, and its expected mask error is at most $`2800\eta`$. Apply Step 5. For each first digit $`t`$ at the distinguished input a fixed mask approximates its whole section within $`O(\eta)`$ in $`L^1`$, since that marginal is just conditional Haar on the residue.

Step 8 [uses 6–7]. These seven masks must agree for sufficiently small $`\eta`$. Otherwise let $`\eta\to0`$, fixing the seven choices and taking a limit of the 49 numbers $`m_i(t)`$. In the limit $`S=1`$ for $`b\ne0`$. Put $`T(t)=\sum_i m_i(t)`$. Summing over the six such points with $`a+i b=t`$ gives $`7m_i(t)+7-\sum_s m_i(s)-T(t)=6`$. In particular

```math
m_i(t)=m_i(0)+d(t),\qquad d(t)=(T(t)-T(0))/7,\qquad
T(0)+\sum_{t\ne0}d(t)=1.
```

At $`b=0,\ t\ne0`$ we have $`T(t)\ge1`$. Thus $`7d(t)\ge\sum_{s\ne0}d(s)`$ for all six $`t`$. Summing shows this last sum is nonnegative. Nonconstant choices require all six $`d(t)>0`$ and hence at least $`1/6`$ since the distinguished means are discrete. This forces every $`d(t)=1/6`$ and $`T(0)=0`$, impossible since $`1/6`$ is not a mask mean. This proves (1) through 7 by an absolute constant, increasing it for errors bounded away from zero.

Step 9 [remaining primes, uses THM_PROJECTIVE_MARGINAL Steps 1–4]. At every $`p\ge11`$ use the independent tilted primitive laws there. Every single marginal is Haar, and any pair of distinct rows has joint density at most $`p/(p-1)`$ against product Haar. The joint law $`\nu`$ of such a pair therefore has maximal correlation at most $`1/(p-1)`$. Indeed $`p\,{\mathrm{Haar}}-(p-1)\nu`$ is a probability coupling with the same marginals. Apply Cauchy to centered functions there. The product over the high places has maximal correlation at most $`1/10`$ for any such pair. On finite products decompose into orthogonal tensor components indexed by the coordinates carrying a centered factor. Different index sets have zero cross terms, and the conditional expectation operator on each nonempty set has norm bounded by the product of the individual bounds, by applying them one coordinate at a time. Approximate by cylinders.

Step 10 [uses 5,8,9]. Freeze the high places to apply Step 8 by absolute continuity. The means $`X_i`$ on the remaining primes have sum $`S`$ in $`[1,7]`$, expectation $`1+\eta`$, and

```math
6\eta\ge \operatorname{Var}(S)\ge (1-6/10)\sum_i\operatorname{Var}(X_i).
```

Use Step 5 for the distinguished function. The transfer back to unrestricted Haar is exact by its single marginal. This proves (1) with no finiteness assumption on conductors.


Step 11 [exact replay]. The transverse_masks oracle checks 2,304 primitive cases for the four examples, 72 positive charges, 180 output weights, 2,401 incidence identities for the seven directions and 16,384 candidate mean arrays of the distinguished row.
