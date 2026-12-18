# A gap around one and stability at height $`2.001N`$

**AI-assisted computational preprint for independent review, 18 December 2026.** [Bounded-height index](../README.md)

We use the [earlier explicit height paper](../height-gap/README.md) for its limiting model, separation theorem and passage to ordinary clearance. The present argument uses the measured upper row transfers of [Reflection](../reflection/tail.md) in their unrestricted form from [Below Two](../below-two/averaging.md).

## 1. Statement

Let $`N`$ count the runners including a stationary observer. For a set $`V`$ of distinct positive integer speeds put

```math
D_N(V)=|\{t\in\mathbb R/\mathbb Z:\ \|vt\|>1/N\text{ for all }v\in V\}|,
  \qquad P_g(N)=g\{1,\ldots,N-1\},
```

using normalized circle length. An almost cover is a sequence with $`D_N(V_N)\to0`$.

**Theorem.** Fix

```math
c=1/1000,\qquad C=2+c.
```

If $`|V_N|\le N`$ and only $`o(N)`$ speeds exceed $`CN`$, every almost cover satisfies

```math
\min_{g=1,2}|V_N\triangle P_g(N)|=o(N).
```

The outliers have unrestricted size. The residue digits are unrestricted as well.

**Ordinary clearance.** There exist absolute $`\eta>0,N_0`$ such that if $`N\ge N_0`$, $`|V|=N-1`$ and at most $`\eta N`$ speeds lie outside

```math
\{h+gk:k\in\mathbb Z,\ 0\le k\le CN\}
```

for some integers $`h\ge0,g\ge1`$, then some $`t`$ has $`\|vt\|\ge1/N`$ simultaneously. This includes height at most $`2.001N`$ for sufficiently large $`N`$. Only the height coefficient is explicit.

Indeed a sequence of counterexamples with $`\eta\to0,N\to\infty`$ consists of almost covers. Remove outliers and add all positive terms of the displayed progression. Deletions increase $`D_N`$ by at most $`2/N`$ apiece. The [translation lemma](../replacement.md#9-translation-of-the-progression) gives $`g\mid h`$ eventually and $`h/g=o(N)`$. Consequently all but $`o(N)`$ of the original terms are in $`g\{1,\ldots,\lfloor CN\rfloor\}`$. Remove the exceptions and divide by $`g`$, preserving almost coverage. Our theorem and restoration of the scale and exceptions now give distance $`o(N)`$ from $`P_g(N)`$ or $`P_{2g}(N)`$. The [replacement theorem](../replacement.md#statement) gives ordinary clearance, a contradiction.

## 2. Outline

[Dumitru and Nacu, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.01658v1#page=2) obtain stability at height two and ordinary clearance at a coefficient strictly above two. [Peng, Theorem 1.1 and Lemmas 2.3–2.5](https://arxiv.org/pdf/2612.20846#page=7) also uses compositions of reflections to study clearance above two. The inverse-residue grids in [Alvarez's classification](https://github.com/Gusanidas/lonely-runner-classification) are another starting point. The [earlier explicit result](../height-gap/README.md) gives stability at $`2+10^{-10}`$. Here a displacement at a denominator near one and a count in two orientations increase that coefficient to $`2.001`$. We leave unrestricted stability at height $`7N/3`$ and the general conjecture open.

1. [Columns](columns.md) shows that if a speed near one is missing on an odd label with few prime divisors in a weighted sense, the columns in that grid have extremely small overlap. The mass of speeds conditioned to be primitive to the missing label is controlled by individual above-cap tests.
2. [Propagation](ladder.md) uses two placements of the inverse test and a succession of choices of auxiliary speeds. Any such missing label forces a template. Consequently, outside the template case, a whole interval in an explicit family of residue classes around one must be occupied.
3. [Two orientations](averaging.md) counts the benefit of this full interval in the folded upper grid and the lower grid. In a terminal row either orientation can make the low odd speed unnecessary. This is enough to close the two estimates via the previously established allocation over primes.

## 3. Limiting inputs

Discard the outliers, changing $`D_N`$ by $`o(1)`$. Suppose the theorem fails and go to a subsequence whose two normalized symmetric differences have positive limits. Use the [limiting model](../height-gap/README.md#3-limiting-inputs). A label belongs to

```math
\mathbb R\times G,\qquad G=\prod_p\mathbb Z_p\times K
```

with Lebesgue and probability Haar measure. Here $`K`$ is dual to a countable discrete rational vector space. Use the same symbol for the label and for its real size, according to context. The speed profile $`F\in[0,1]`$ has integral $`M\le1`$ and is supported on sizes in $`[0,C]`$. A label is missing if $`F<1`$, full if $`F=1`$. By [separation, Theorem 2](../height-gap/README.md#1-stability-and-ordinary-clearance) we must have

```math
\int_{0<v<1}(1-F(v))\,dv\ge.075,\qquad
\int_{0<v<2,\ 2\mid v}(1-F(v))\,dv\ge.10. \tag{1}
```

Indeed the limiting mass outside a template is at most its missing mass.

Divisibility and primitivity refer to the profinite coordinates. All assertions in limiting variables are almost everywhere. For finitely many integer linear forms in two variables, take joint limiting marks for membership, conditioned on the two base labels. Any three pairwise nonproportional directions have independent marks with means $`F`$ at their respective labels, allowing a grouped mark of multiples in one direction. See [the conditional mark calculation](../rows.md#4-the-limiting-tests-with-fractional-densities). The primitive grid tests apply almost surely to the marks. Multiplication by an integer $`k\ne0`$ preserves product measure onto its image because the compact index cancels the real expansion. Pullback by nonsingular linear changes in several variables is legitimate by the same fact. These conventions also apply when a division is taken on its indicated congruence class.

Here are the elementary tests used throughout.

* If $`0<h<(1-c)/2`$ or $`C/3<h<1`$, the pair $`h,2h`$ cannot both be absent. In particular $`F(h)+F(2h)\ge1`$. Use the [pure tests](../below-two/rows.md#1-geometry-and-limiting-marks) at $`j=2`$ with the present height.
* For positive primitive $`H,Y`$,

```math
\max(F(H),F(Y),F(H+Y))=1 \tag{2}
```

in either of the following two regions. The ordinary region has $`H+Y<2`$ and $`\min(H,Y)>C-H-Y`$. Only the three stated positions can hit at the inverse fraction of denominator $`H+Y`$. The mixed region has $`Y>C/2`$ and $`H+2Y<3`$. Use the [mixed grid](../below-two/rows.md#1-geometry-and-limiting-marks) on $`YR+HS=1`$, starting at $`R=(1+H)/(Y+2H), S=2R-1`$. We have $`2/3<R<1`$. Increase $`R`$ slightly along the line to ensure $`2R-S>1`$, retaining $`R+S>1`$ and $`0<R,S<1`$. Mixed coefficients are nonnegative. Two copies of $`Y`$ exceed the height and two or more copies of $`H`$ with at most one copy of $`Y`$ are excluded vertically. Independence of the three marks gives (2) in both regions.

Let $`U=U_{210}`$ denote compact labels prime to $`210`$, with Haar probability $`\alpha/3`$ where $`\alpha=24/35`$. Write

```math
\rho(h)=\prod_{p>2,\ p\mid h}(1-1/p),\qquad
e(h)=\sum_{p>2,\ p\mid h}1/p.
```

The following is the intermediate result of the first two steps.

```math
F(q)=1\quad\text{if}\quad
|q-1|<c,\quad q\in U,\quad \rho(q)\ge .90. \tag{3}
```

Given (1), [the final step](averaging.md) shows that (3) is impossible.

## 4. Verification

With Python 3.10 or later and assertions enabled run

```sh
python3 -IB check_mill.py
```

The [checker](check_mill.py) uses only standard Python and the [ordinary rate table](../reflection/ordinary.txt). It verifies the prime estimates, overlap budgets, interval bounds and final constants with exact integer and rational comparisons. The earlier finite proofs used here have their own checkers, in particular [the reflection allocation and potentials](../reflection/check.py). The mathematical reductions and limiting arguments have no formal verification.
