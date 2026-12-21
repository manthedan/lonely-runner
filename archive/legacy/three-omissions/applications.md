# Applications to pair heights and moments

[Main results and proof index](README.md)

## 1. At the endpoint

All conclusions in [the fourth-stage applications](../fourth-stage/applications.md) hold with $`\widehat b`$ from [the five-prime bound](recovery.md) in place of $`b`$, keeping all other hypotheses. The key point is that for a large weighted family at limiting triple height $`\mu=\widehat b`$ we have $`\alpha=1`$. Thus the [qualitative displacement argument](../fourth-stage/displacement.md#1-the-qualitative-endpoint) applies as written. For actual hits with an absolute completion cap at the designated pair it gives negligible central weight for $`D\ge N^{\widehat b-o(1)}`$ and $`h\ge N^\lambda`$ for each fixed $`\lambda>0`$. Indeed the complementary divisor has exponent $`\widehat b-2>1/2`$, and the required divisor itself has exponent $`1+o(1)`$.

The cited applications use precisely this estimate for the positive-power deletion and $`\widehat b>5/2`$ in the remaining comparisons. In particular the following substitutions are valid.

* In [the dense equation dichotomy](../dense-equations/README.md#1-the-dichotomy) and its additive consequences use $`\widehat b`$ throughout, including in the implications for long paths and divisor paths.
* In [the conditional results](../fourth-stage/applications.md#2-conditional-moments) on three centers, joint moments, marked pairs, arbitrary index colors, shorter colors and gaps use the test of $`o(N^2)`$ pairs of height below $`N^{\widehat b-\eta_N}`$ for some $`\eta_N\downarrow0`$. Retain the scope of each test, in particular the full-list condition for gaps. The planar remainder alternatives also use the new exponent.

For both theorems and the growing-union conclusion of [mixed third moments](../level-pairs/README.md) use any fixed $`\mu>\widehat b`$ in their pair condition. This still requires a strict margin. In [the common modular box argument](../level-pairs/collapse.md#2-two-lists-in-a-common-modular-box) the required hypothesis on the modulus is now $`[M]>\widehat b\sigma`$ by [the new lifting theorem](modular.md).
With $`\sigma=1-\theta`$ this follows from $`\mu-\theta>\widehat b(1-\theta)`$. The other uses of the old exponent are covered by the conditional and central estimates above. The explicit tests at $`2.70`$ in the affine and cutoff arguments hold since $`\widehat b>2.70`$.

These substitutions also give the [strict sparse mass bound](../dilation-mean/README.md) with $`\widehat b`$ in place of the fourth-stage exponent. In the proof by prime dilations the conditional moments apply to unions of finitely many fixed dilates, which preserve the pair condition up to fixed factors. The strictness argument uses the same conditional estimates, and the other small-pair exclusions hold since $`\widehat b>2`$.

## 2. Quantitative almost-cover estimates

The conclusions of [the fourth-stage almost-cover theorem](../fourth-stage/README.md#2-almost-covers) hold with upper height cutoff $`N^{\widehat b-\epsilon}`$ and the following constants.

| $`\epsilon`$ | $`\delta_{\mathrm{pair}}`$ | $`\delta_{\mathrm{weight}}`$ |
| --- | --- | --- |
| $`2^{-52}`$ | $`.000199`$ | $`.00000122`$ |
| $`2^{-60}`$ | $`.001640`$ | $`.00001012`$ |
| $`2^{-77}`$ | $`.002827`$ | $`.00001745`$ |
| $`2^{-81}`$ | $`.002942`$ | $`.00001816`$ |

For the raw weights and all $`0<\epsilon\le2^{-13}`$ the bound for the upper tail becomes

```math
\sum_{D>N^{\widehat b-\epsilon}} w
  \le\left(47\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}
  +o(1)\right)N^2,\qquad
\theta=1-\frac{1+\log\log 2}{\log 2}.
```

Use the notation of the [earlier quantitative calculation](../fourth-stage/displacement.md#2-a-quantitative-version-for-the-raw-weights). On any large family in the indicated tail, after its displacement cuts,

```math
\begin{aligned}
  \widehat b-\epsilon\le\mu&\le\widehat b,&\quad
  0\le1-\alpha&\le1.861(\widehat b-\mu),\\
  [f]&=\alpha,&
  .7040<[|k|]&=\mu-1-\alpha<.7043.
\end{aligned}
```

Use the same cofactor inequalities. The prime exponent is at least $`\min((\mu-1)/2,2\alpha-1)>.852`$, and the cofactor exponent is at most $`\max((2\alpha+1-\mu)/2,1-\alpha)<.148`$. Thus, after negligible deletions by passing to limiting exponents, take

```math
\begin{aligned}
  &1-1.8615\epsilon\le\log_N f\le1+.0005\epsilon,\\
  &p_0=.852,\qquad H_0=.148,\qquad
    \lambda=.7040,\qquad R_0=.7043.
\end{aligned}
```

The harmonic factor $`1+\log2+.57(R_0/H_0-2)`$ is below $`3.27`$.

Compare the [walk bound (2)](../tangent-rank/endpoint.md#2-repeated-visits-to-the-minimum) with that used in the fourth-stage calculation at $`2\epsilon`$. For each fixed $`K`$ the walk expectation there is nonnegative and increasing in $`y=w2^K/H_0`$. The new parameter $`y`$ is smaller since $`1.862/.148<2\cdot1.410/.1451`$. The factors on the smooth and walk terms increase by at most $`1.04`$ since

```math
\frac{.148/.7040}{.1451/.7098}<1.04,\qquad
  \frac{3.27\cdot .148^2/(.7040\cdot.852)}
{3.350\cdot.1451^2/(.7098\cdot.8549)}<1.04.
```

We may therefore multiply the old numerical upper bounds by $`1.04`$, including bounds obtained by truncating the subtractions after comparing the full expectations.

For $`\epsilon\le2^{-14}`$ the old uniform bound gives the new one since $`1.04\cdot38\cdot1.063\cdot(14/13)^{3/2}<47`$, using $`2^\theta<1.063`$. For $`2^{-14}<\epsilon\le2^{-13}`$ use the old bound $`.134`$ at $`K=10,\ \epsilon_{\mathrm{old}}=2^{-13}`$ and allow a further factor two for doubling this old width, by the nonnegative affine expectation. We have $`2\cdot1.04\cdot .134\cdot(14\log2)^{3/2}1.063^{14}<47`$.

For the four rows let $`A=.0946540,.0502879,.0137679,.0102268`$ respectively be the strict upper bounds for $`32T(2\epsilon)`$ in the fourth-stage calculation. As in [the displacement projections](../branches/endpoint.md#4-from-displacements-to-pairs-and-triples), the table follows from

```math
\max(32\delta_{\mathrm{pair}},96\cdot27\cdot2\delta_{\mathrm{weight}})
  < 13/124-32/2^{20}-1.04A.
```

The raw tail follows by the first-pair displacement bound $`1/(2R)`$ there. All the numerical comparisons are included in the [rational checks](check_constants.py).
