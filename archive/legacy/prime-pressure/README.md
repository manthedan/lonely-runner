# A restriction on excess prime powers in a mixed moment

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We consider a possible failure of the product formula for two sparse winners and a selection from a progression. The primes at which either sparse label exceeds the common prime power of the progression must be sparse even with large weights in their reciprocal sum. We allow arbitrary heights and varying common prime powers.

## 1. The profiles

Use the [moving powers setting](../prime-moving/README.md#2-a-necessary-condition-without-1). In detail, take at most $`N`$ distinct positive integer labels $`w\in W`$ of additive energy $`o(N^3)`$, time uniform modulo $`N!`$ and $`N\to\infty`$. At every center $`n/w`$ elect the least label giving it. Test two sublists of $`W`$ with the election of $`W`$ unchanged. Each count uses a fixed bounded interval for $`N(wt-n)`$, and $`Y`$ counts ordered pairs of hits at distinct centers. Write $`m_1,m_2`$ for limiting single means.

Use a [progression presentation](../pair-incidence/README.md#1-presentations-and-observations) of horizontal dimension at least two. At one fixed layer the speeds in the original indices are $`v_N(j)=s_Nj+h_N`$. Count raw hits with $`N(v_N(j)t-\ell)`$ in a fixed bounded interval $`J`$, a fixed condition $`m\mid\ell`$ with $`m\ge1`$, and any bit selection of positive labels in a bounded horizontal box. Call this count $`T`$.

Record normalized ranks in $`W`$ in increasing order of valuation at each prime, breaking ties by speed. Put mass $`1/N`$ per label of each tested sublist on the product of these ranks. Pass to weak limits $`\mu_1,\mu_2`$, including convergence of the cut endpoints for

```math
a_p(w)=1_{\{\nu_p(w)>e_{N,p}\}},
  \qquad e_{N,p}=\min\{\nu_p(h_N),\min_i\nu_p(s_{N,i})\}.
```

These bits are well defined almost everywhere on the limiting profiles since the rank marginals are bounded by Lebesgue measure. For restrictions to rectangles of profiles use the discrepancy kernel of [the moving powers theorem](../prime-moving/README.md#2-a-necessary-condition-without-1), with all expectations in the joint limiting law. Thus

```math
\mathbb E[YT]-m_1m_2\,\mathbb E T
  =\int K\,d(\mu_1\otimes\mu_2),
```

and restricting the two sublists restricts the integral to the corresponding rectangle, recomputing the means. We can include any countable collection of additional label bits by the same extraction and product-mass estimate.

**Theorem.** Almost everywhere for product measure on $`\{K\ne0\}`$, **each** profile satisfies, for every $`0<\alpha<1`$,

```math
\sum_p \frac{a_p}{p}\exp\big((\log p)^\alpha\big)<\infty. \tag{1}
```

In particular if almost every profile on one side violates (1) for some exponent, the mixed moment equals the product of the three means. This also gives the product formula in that case for bounded label-dependent intervals by fixed meshes and the unmarked pair bound, as in [the profile result](../marked-profiles/README.md#2-the-restriction). The theorem complements [the sufficient condition with small counts](../prime-growth/README.md). Neither condition covers, for example, the law of independent bits with probabilities $`p^{-1/2}`$.

## 2. Argument

The proof extends the [one-prime transfer](../phase-filter/transfer.md). We move a label high at a prime $`p`$ back to a reduced label by dividing by $`p`$. In the opposite sparse slot we first require the numerator to match the progression at a product $`d`$ of auxiliary primes. This changes the transferred count into a test of the reduced label at time $`dt`$. Covariance between different such dilates can be large. At a shared center each new prime of the second product must already be high on the first label. We use this constraint at all but one of the auxiliary primes. The last prime pays for restricting $`d`$ to a short multiplicative interval.

* [Normalization](normal.md) gives two sublists with positive row and column averages, and reduces the thresholds to fixed powers.
* [Inserting the tests](insert.md) compares discrepancies using conditional numerator measures and bounded second moments for a fixed number of auxiliary primes.
* [Changing the scale](transfer.md) gives the broad count at $`p/d`$, keeping the original common powers and the election masks under control.
* [The covariance bound](bins.md) gives a power of the reciprocal mass of the earlier high primes.
* [The iteration](iteration.md) excludes profiles failing (1).

## 3. Checks

Run [the finite tests](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The density tests cover 30,030 residues with 1,440 product matches and 632 mask comparisons. The transfer tests give 11,188 changes of variables and 22,376 election identities, including 2,100 first-slot and 384 second-slot losses from removing competitors. The 65,536 product comparisons include 16,640 off-diagonal choices with the second numerator prime to its product. The tests check the finite calculations. The limiting arguments are in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
