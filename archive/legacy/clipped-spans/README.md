# A speed restriction from missing a whole time interval

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider a possible almost cover at radius $`1/N`$ with few pairs of low reduced height. Split it into a structural part on progressions and a remainder of low additive energy. We give a restriction on how fast the remainder can run. It applies when coincidences of centers in that remainder are negligible or can be accounted for by groups of bounded ratios.

In particular, if the speeds all lie between $`B`$ and $`169B/30`$, almost coverage with negligible loss at shared centers forces many pairs of low reduced height. The speeds in this application can be arbitrarily large. The [shifted interval method](../shifted-spans/README.md) gives a stronger corollary for every fixed speed ratio and arbitrary coincidences. The bound below concerns the finer distribution of the winning mass within the remainder.

## 1. The result

Use at most $`N`$ distinct positive integers $`V=S\sqcup W`$ of size at most $`N^A`$, for fixed $`A`$ and $`N\to\infty`$. Assume

```math
\begin{aligned}
  p_N(V)&=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V)\to0,\\
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3),\\
  \#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}&=o(N^2),\qquad
    H(v,w)=\max(v,w)/\gcd(v,w).
\end{aligned} \tag{1}
```

Here time is uniform modulo one, $`\|\cdot\|`$ is distance to an integer, $`\eta_N\to0`$ and $`\mu>b_*`$ for the [five-prime exponent](../three-omissions/README.md#1-weighted-triples) $`b_*=2.704189443\ldots`$. In particular $`\mu=2.7042`$ works.

Suppose that to within any fixed error $`\epsilon N`$, the structural list $`S`$ lies in a bounded number of generalized arithmetic progressions of bounded rank and volume $`O(N)`$, allowing arbitrary selections and constants depending on $`\epsilon`$.

A speed $`v`$ wins a rational center $`n/v\bmod1`$ when it is the least speed giving that center. Denote by $`\omega_v`$ its fraction of winning numerators, electing separately in $`W`$ and $`S`$. Assume the [bounded groups hypothesis](../dilation-groups/README.md#1-theorem) on $`W`$, including its approximation version. Explicitly, up to discarding $`\epsilon N`$ labels for any fixed $`\epsilon>0`$, one can divide $`W`$ into groups whose labels are $`b_c a`$, with $`b_c`$ a positive integer depending on the group and $`a`$ from a fixed finite set. The sum over remaining labels of the fractions of numerators at which a smaller label from another remaining group shares the center must be $`o(N)`$. For both approximation hypotheses it suffices to have the descriptions on a further subsequence of each subsequence. Singleton groups suffice when

```math
\sum_{v\in W}(1-\omega_v)=o(N).
```

**Theorem.** Let $`B=B_N>0`$ satisfy $`\max S\le B`$ and $`\max W=O(B)`$. Then

```math
\boxed{\limsup_N
  \frac{\sum_{v\in W}\omega_v\,\min(v/B,5/13)}
  {\sum_{v\in W}\omega_v}<\frac{30}{169}.} \tag{2}
```

In particular more than $`19/169`$ of the winning mass of $`W`$ comes from speeds below $`B/5`$ for all sufficiently large $`N`$.

**Corollary.** For fixed $`\mu>b_*`$ there exist $`\delta>0`$ and $`N_0`$ with the following property. Suppose $`N\ge N_0`$, $`|V|\le N`$, $`\max V\le(169/30)\min V`$ and $`p_N(V)<\delta`$, with no bound on the absolute speeds. Either

```math
\#\{(v,w)\in V^2:H(v,w)\le N^{\mu-\delta}\}\ge\delta N^2,
```

or, electing now in the whole list, the sum of the fractions of lost numerators is at least $`\delta N`$.

Indeed, otherwise extract counterexamples with $`\delta\downarrow0`$ and $`N\to\infty`$. Use [fixed height](../fixed-height/README.md) to obtain a sublist still almost covering whose speeds become polynomially bounded after dividing by the common gcd. The ratio bound persists. Loss fractions can only decrease on a sublist, and dividing by the common gcd does not change them. Split this list into $`S,W`$ by [the energy decomposition](../progressions/README.md#1-separating-the-speeds). Hypotheses (1) hold and singleton groups suffice. Take $`B`$ equal to the new maximum. Each term averaged in (2) is at least $`30/169`$, a contradiction.

## 2. A local span inequality

Take an extraction on which the means and the following finite measure have limits,

```math
\sigma=\lim |S|/N,\qquad
\nu=\lim\frac2N\sum_{v\in W}\omega_v\delta_{v/B},
  \qquad m=\int d\nu.
```

Use weak convergence on $`[0,C]`$ with $`C\ge1`$ fixed and $`v\le C B`$. Put

```math
b(\lambda)=\int\min(1,\lambda u)\,d\nu(u).
```

For every $`\lambda>0`$ with $`(1+\lambda)\sigma<1`$ we will show

```math
1\le m-b(\lambda)+b(\lambda)^2/2. \tag{3}
```

This uses a pointwise version of [the span calculation](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion). In units $`1/(NB)`$ of time, an interval from a speed with $`u=v/B`$ has radius $`a=1/u`$. Its core has radius $`(a-\lambda)_+`$, with a zero-length core regarded as empty. If intervals cover $`[-\lambda,\lambda]`$ and zero belongs to no core, one can charge the point to an overlapping pair whose centers straddle zero. The [local argument](local.md) gives the precise tests and handles an atom at $`u=0`$.

The issue is that the list $`W`$ is not assumed to cover. We apply [a simultaneous absence test](local.md#1-a-common-event) to the structural list at many integer multiples of a common time. In a limiting probability law we can miss $`S`$ throughout every one of these time intervals with probability bounded below. On that event, the sparse intervals must cover. Choose the multipliers from a multiplicative Følner sequence. The [dilation averages](../dilation-groups/README.md#1-theorem) control the first and second factorial moments even on this common event. The mean core cost is at most $`m-b(\lambda)`$ and the mean cost of all eligible pairs is at most $`b(\lambda)^2/2`$. This gives (3).

## 3. From the span inequality to the speed bound

The [strict sparse mass bound](../dilation-mean/README.md#1-the-theorem) gives $`m>1`$. The [two-shift bound](../coupled-mass/README.md) gives $`2\sigma>5/9`$. Since $`m\le2(1-\sigma)`$, we have

```math
1<m<13/9,\qquad 1/\sigma-1\ge m/(2-m)=:\lambda_*.
```

Apply (3) on $`[0,\lambda_*]`$ by continuity. Since $`b(0)=0`$, the smaller root of the quadratic bounds $`b(\lambda_*)`$ from above,

```math
b(\lambda_*)\le 1-\sqrt{3-2m}.
```

Consequently

```math
\frac1m\int\min(u,5/13)\,d\nu(u)
  \le \frac{b(\lambda_*)}{m\lambda_*}
  \le \frac{(2-m)(1-\sqrt{3-2m})}{m^2}<\frac{30}{169}.
```

The first inequality uses $`1/\lambda_*>5/13`$. For the last put $`z=\sqrt{3-2m}>1/3`$. After clearing denominators the strict sign follows from

```math
15(3-z^2)^2-169(1+z^2)(1-z)
  =(3z-1)(5z^3+58z^2-67z+34)>0
```

since the quadratic $`58z^2-67z+34`$ has negative discriminant. Taking an extraction attaining the upper limit proves (2).

## 4. Finite checks

Run [the local checks](check_spans.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_spans.py
```

They verify 8,000 clipped areas, 13,761 finite interval covers and 3,001 cases of the polynomial identity. These illustrate the deterministic part of the proof.
