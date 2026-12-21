# Necessary divisibility conditions for a marked third moment discrepancy

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider two sparse winners and one selected return from a progression. We show that a discrepancy from the product of the means can occur only on pairs of profiles with rather few common large prime powers relative to the progression. At primes where the normalized horizontal row varies there is a restriction on the individual profiles too. The powers used in these tests can grow with the list size.

## 1. Counts and profiles

Use a list $`W=W_N`$ of at most $`N`$ distinct positive integers of polynomial size with additive energy $`o(N^3)`$. At every rational center $`n/w`$ elect the least speed of $`W`$ with that center. In each of two positions choose a sublist of $`W`$, retaining this election, and count elected hits with $`N(wt-n)`$ in prescribed intervals in a fixed bounded range, allowed to depend on the speed, position and $`N`$. Write $`X_i`$ for the counts and $`Y`$ for their product restricted to distinct centers. Take time uniform modulo $`N!`$ and work in joint limiting laws with limiting single means $`m_i`$. These means are finite.

Take a presentation of the [two-line theorem](../free-colors/README.md#1-substitution-lemma) with horizontal dimension $`d\ge2`$ and polynomially bounded speeds in fixed windows. At a fixed layer use a bounded horizontal box of positive volume and write the speeds as

```math
v_N(j)=s_N j+h_N
```

at the original horizontal indices $`j`$, with integral row and offset. Omit the zero index on the zero layer. Take a raw count $`T`$ on any selection of these columns by deterministic horizontal bits, including any desired sign restriction. Require $`N(v_N(j)t-n)\in J`$ for a fixed bounded interval $`J`$, and allow a fixed positive integer $`m`$ with $`m\mid n`$. We study

```math
\Delta=\mathbb E[YT]-m_1m_2\mathbb E T.
```

For each prime $`p`$ put $`e=e_{N,p}`$ equal to the minimum $`p`$-adic valuation of the coefficients of $`v_N`$, including the offset, with zero coefficients given valuation infinity. Record

```math
a_p(w)=1_{\{p^{e+1}\mid w\}},\qquad
u_p(j)=1_{\{p^{e+1}\mid v_N(j)\}}.
```

Write $`a,b`$ for the two sparse profiles and $`u`$ for the progression profile. Pass to a subsequence on which for each fixed $`p`$ the normalized coefficients $`p^{-e}(s_N,h_N)`$ stabilize modulo $`p`$. Write $`\mathcal P`$ for the primes at which the stabilized horizontal row is nonzero modulo $`p`$. Let $`\theta`$ be the product law with $`u_p`$ of mean $`1/p`$ on $`\mathcal P`$, and $`u_p=0`$ at all other primes. This is the limiting profile law in the full horizontal box, by the shrinking mesh on fixed residue classes and the Chinese remainder theorem.

Put mass $`1/N`$ at each sparse label's profile in its position and take weak limits $`\mu_1,\mu_2`$ on the compact product of the bit spaces. Include in the joint limit all restrictions of the two sublists and the selected progression to cylinders of their respective profiles. Fix the original election and recompute each mean on the indicated restriction. Write $`\Delta(A,B,C)`$ for the resulting discrepancy on any three such cylinders.

## 2. The restriction

**Theorem.** There is a bounded measurable kernel $`K`$ with

```math
\Delta(A,B,C)=
  \int_{A\times B\times C} K(a,b,u)\,d\mu_1(a)\,d\mu_2(b)\,d\theta(u).
```

Almost everywhere for this product measure where $`K\ne0`$ we have

```math
\sum_p\frac{\log p}{p}a_p b_p<\infty,\qquad
\sum_{p\in\mathcal P}\frac{a_p+b_p}{p}<\infty. \tag{1}
```

Furthermore, only finitely many $`p`$ have $`u_p=1`$ and $`a_p\ne b_p`$ there.

One may also record, on each sparse profile, any countable collection of extra sequences of bits

```math
c_p(w)=1_{\{p^{f_{N,p}}\mid w\}},
  \qquad 0\le f_{N,p}\le e_{N,p}.
```

With the extended cylinder tests the same conclusions hold, and for each such sequence the two additional profiles $`c,c'`$ satisfy

```math
\sum_p\frac{\log p}{p}|c_p-c'_p|<\infty. \tag{2}
```

For example, if almost every sparse profile in the first position has $`\sum_{p\in\mathcal P}a_p/p=\infty`$, the marked third moment equals the product of the three means, with no hypothesis on divisibility of the second position. Also, any infinite family with divergent sum of $`(\log p)/p`$ where almost all labels in both positions pass the higher divisibility test at each prime suffices, regardless of the horizontal row modulo these primes. More generally the identity follows whenever the allowed pairs in (1) and (2) have product measure zero. This includes arbitrary bounded scaled intervals depending on the progression label, by grouping endpoints on a fixed mesh and then refining it. For this last assertion, bound the change by the pair times the full count on enclosing mesh errors for each group. Each such horizontal selection has the identity by the fixed-interval assertion, so summing costs $`O(\text{mesh size})`$.

The restriction concerns the **limiting law**. It does not give a general product formula for arbitrary selections or imply the single-grid almost-cover theorem.

## 3. Proof

By [the conditional moment theorem](../slope-colors/README.md#1-statement), given ordinary data $`Y`$ has mean $`m_1m_2`$. This holds for every pair of sublist restrictions. The unselected count on a progression cylinder, retaining $`J`$ and $`m`$, is ordinary. Indeed for fixed primes the bits are read from fixed congruence levels, even for varying $`e_{N,p}`$. Its limiting mean is the horizontal volume times $`|J|\theta(C)/m`$, by [uniform integrability of the full count](../progressions/incidence.md#1-conditional-counts) and the horizontal Riemann sums. Therefore

```math
|\Delta(A,B,C)|\ll\mu_1(A)\mu_2(B)\theta(C).
```

The discrepancy is separately additive. Refining to finite cylinder partitions gives a bounded functional on $`L^1`$ simple cylinder functions, hence the asserted kernel by density and duality.

The remaining arguments have three parts.

1. [A broad vertical interval](broad.md) gives power decay for the residual color sum against a sparse pair. It uses conditional independence along rational planes after a determinant-one change of scale.
2. [Two shift estimates](shifts.md) apply this decay when both sparse labels pass the higher test and the progression label fails. In the opposite-bit case the one-digit estimate uses only a first conditional marked mean in addition to second moments.
3. [From rectangles to profiles](support.md) uses weighted first-hit expansions to obtain (1) and (2) for the signed kernel.

## 4. Checks

Run [the finite test](check.py) with Python 3.10 or later and assertions enabled. It checks the election inequalities, averaging of shifted numerator restrictions, and the expansion bounds on finite products. The proof is independent of this test.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
