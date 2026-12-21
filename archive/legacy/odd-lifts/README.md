# A Fourier norm obstruction to clusters of simultaneous hits

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A sufficiently large family of times with many hits forces a lower bound for the integral of the absolute value of **every** short Fourier majorant in the sense specified below. In particular the strict tail estimate from [Joint large values](../joint-large-values/README.md#1-theorem) extends to all the positive power levels there for subsets of a polynomial number of translated arithmetic progressions of bounded total length.

## 1. Statement

Fix $`0<\epsilon<1/10`$, $`C>3`$, $`\kappa>0`$. Use $`H\to\infty`$ and

```math
H^{5/2+\epsilon}\le N\le H^C,\qquad
1\le h\le H,\quad Y=N h,\qquad H^\epsilon\le A\le M\le H,\quad L=M/A.
```

Let $`V\subset[Y/2,Y]`$ have at most $`N`$ positive integer labels and suppose it has no dense progression at tolerance $`\kappa`$ as in [Joint §1](../joint-large-values/README.md#1-theorem). That is, no centered integer progression of rank at most two and volume at most $`N H^\kappa`$ carries at least $`N H^{-\kappa}`$ of its labels. At uniform $`t`$ modulo one count hits $`(v,n)\in V\times\mathbb Z`$ with $`|v t-n|\le1/M`$, using a real lift of $`t`$. Write $`T(t)`$ for this count after deleting all hits at one most populated center $`n/v`$.

Set

```math
\Lambda=\min\left(\frac N{L^2},
  \frac{\sqrt N}{h^{1/4}\sqrt L}\right)
  \ge H^{1/2+\epsilon/2}. \tag{1}
```

**Theorem 1.** For each fixed $`\eta>0`$ there is a $`\delta>0`$, depending only on $`\epsilon,C,\kappa,\eta`$, such that for all sufficiently large $`H`$, if

```math
\Pr\{T(t)\ge H^{-\delta} N/L\}
  \ge H^{-\delta}\frac M{N A^3}, \tag{2}
```

then $`L^3\ge N H^{-\eta}`$. Moreover every nonnegative sequence $`w_v`$ on positive integers with

```math
w_v\ge1\ (v\in V),\qquad w_v=0\ (v>Y H^\delta),\qquad
\sum_v (w_v+w_v^2)\le N H^\delta
```

satisfies

```math
\mathcal W(w):=\int_0^1\left|
\sum_v w_v e^{2\pi i v t}\right|\,dt
  \ge \Lambda H^{-\eta}. \tag{3}
```

Thus we use a majorant on the coefficients. It can have large subsets of its own in progressions.

**Mixed form.** We can drop $`w_v\ge1`$ on $`V`$ if we add the condition

```math
\sum_v w_v 1_{\{\|v t\|\le1/M\}}\ge H^{-\delta} N/L
```

inside the probability in (2). This sum counts all the weighted hits, including any at the same center. In particular the supports of the two counts may be disjoint. The [additive energy reduction](energy.md) applies this form to remove all labels of high additive multiplicity.

**Example.** Suppose $`V`$ is contained in a union of at most $`H^{1/2+\epsilon/3}`$ translated integer arithmetic progressions inside $`[1,Y]`$, with sum of lengths $`O(N)`$ and bounded multiplicity at each label. Then (2) fails for some fixed $`\delta>0`$, with **no** assumption $`L^3\le N H^{-\epsilon}`$. Take $`w`$ counting the progressions and $`\eta=\epsilon/12`$. Each progression contributes $`O(\log H)`$ to the norm by the geometric sum bound $`\min(n,1/\|t\|)`$ for an interval of length $`n`$ and invariance of uniform measure under multiplication by a nonzero integer. Thus (3) fails by (1). The example allows subpower bounds in place of the constants on total length divided by $`N`$ and multiplicity.

The strict upper bound of order $`H^{-\delta'} M/(N A^3)`$ for some $`\delta'>0`$ at level $`A`$ also applies to the Fourier residual in [Joint §2](../joint-large-values/README.md#2-a-fourier-consequence) under the hypotheses of the example, with a possibly smaller saving. Indeed the proof there uses the cluster estimate at $`M/H^\gamma,A/H^\gamma`$ with unchanged $`L`$. Take $`\epsilon'`$ strictly between $`2\epsilon/3`$ and $`\epsilon`$ sufficiently close to $`\epsilon`$ for the fixed arc parameter, and then $`\gamma>0`$ sufficiently small in terms of the new saving and $`\epsilon-\epsilon'`$. The progression count is still smaller by a fixed power than $`H^{1/2+\epsilon'/2}`$.

## 2. Reduction to a graph

As in Joint, write $`\lesssim`$ for an upper bound up to factors $`H^{o(1)}`$, uniformly on the selected sequence, and $`\asymp_*`$ for its two-sided version. If the theorem fails take a sequence with $`\delta\downarrow0`$ and $`H\to\infty`$. By Joint Theorem 1 at any smaller fixed $`\epsilon'>0`$ we have $`L^3\gtrsim N`$. Thus $`L`$ grows by a fixed power and we can assume (3) fails for some $`w`$ with

```math
\sum_v(w_v+w_v^2)\lesssim N,\qquad
\max\{v:w_v>0\}\lesssim Y.
```

We may take $`\eta<\epsilon/4`$ by decreasing it, and work throughout with the mixed form, automatic in the first case. In the rest of the proof we use these bounds and the mixed hit hypothesis before obtaining $`\mathcal W(w)\gtrsim\Lambda`$.

Take the set of times in (2) with both inequalities as the initial event. Use [Joint Transfer §1](../joint-large-values/transfer.md#1-target-times). There is a set $`S`$ of measure $`\gtrsim L/N`$ and lengths $`L_*\asymp_* L`$ at which the count at $`s\in S`$ of hits on $`V`$ at radius $`1/L_*`$ is at least $`N/(4 L B_0)`$ with $`B_0\lesssim1`$.

We can require

```math
\frac{L_*}{L B_0}\bigg/
  \left(1+\frac1N\sum_v w_v\right)\longrightarrow\infty.
```

Indeed $`L_*=L B/4`$ there and the subpower $`B`$ can be taken large enough before choosing the primes. Keep also the two-prime preimages and original coprime hits of that lemma. At each $`s=d t`$ so obtained every weighted hit at the source time $`t`$ gives a hit at $`s`$ at radius $`1/L_*`$ since $`d/M\le1/L_*`$. Thus their total weight there is $`\gtrsim N/L`$, indeed at least $`N/(L B_0)`$ if we use the same lower bound for both counts in the definition of the initial event.

Put $`K=hL^2`$, $`X=Y L`$. Use the first-type samples of [Joint Paths §1](../joint-large-values/paths.md#1-separated-samples-and-occupancy), with $`\asymp_* K`$ representatives $`s\in S`$ at spacing $`\gg 1/X`$. We keep the exclusion of assignments there. Thus no $`\gtrsim K`$ samples can be assigned reduced fractions of denominators $`q\asymp_* Q`$ within $`\lesssim U/X`$ of the sample, using

```math
Q,U\ge1,\quad Q U\lesssim K,\quad
  \lesssim K/(Q U)\text{ denominators}. \tag{4}
```

Indeed one can restrict further to dyadic denominator and actual offset bands or bounded offsets. Thin as there to obtain their (11) with fixed savings. These conclusions use the original $`V`$ throughout. To check the parameter range, the assignment proof uses $`L`$ growing by a fixed power, $`L\le H`$, $`N\ge H^{5/2+\epsilon}`$, with $`L^2/N`$ saving a fixed power in the dual completion. The thinning uses $`K^3/X^2=h L^4/N^2\le H^{-2\epsilon}`$. Neither step needs $`L^3\ll N H^{-\epsilon}`$.

With

```math
F_w(s)=\frac1N\sum_v w_v e^{2\pi i v s}
```

the same nonnegative kernel as in [Joint Assignments §3](../joint-large-values/assignments.md#3-choosing-the-label-weights) now gives

```math
\bigg|\sum_{m\ne0}\phi(m/L_*)F_w(m s)\bigg|\gg1
```

at all our samples. In fact the contribution of the transferred weighted hits after Poisson summation dominates the zero mode by our choice of $`L_*`$. All contributions on the physical side are nonnegative.

Repeat the selection of [Joint Paths §4](../joint-large-values/paths.md#4-from-the-first-to-the-second-type). It gives $`\gtrsim K`$ samples each with $`\gtrsim\ell`$ distinct positive integers $`m\asymp_* L`$ for which

```math
|F_w(m s)|\gtrsim1/\ell,\qquad
1\le\ell\lesssim L. \tag{5}
```

Indeed the sum of squared suprema over cells of length comparable to $`1/X`$ in any dyadic band $`|m|\asymp L_0`$ is $`\lesssim X L_0/N`$. Use the derivative bound as there and Parseval with $`\sum_v w_v^2\lesssim N`$ and subpower divisor counts. Thus the selected band has $`L_0\asymp_*L`$. Conjugation and dyadic splitting of values give (5).

Take the right bins to be intervals of equal length comparable to $`1/Y`$ containing a value $`m s`$ in (5). With $`W=\max(1,\mathcal W(w))`$ their number is at most

```math
\lesssim h\ell\min(\ell,W). \tag{6}
```

The sum of squared suprema of $`F_w`$ is $`\lesssim h`$ by Parseval and differentiation as before. For the first powers of the suprema use

```math
\sum_{\mathrm{bins}}\sup |F_w|\ll Y\int|F_w|+\int|F_w'|
  \lesssim h\mathcal W(w).
```

For the last inequality differentiate a reproducing kernel supported on frequencies of magnitude $`O(Z)`$, where $`Z`$ is an integer of size $`\asymp_*Y`$ bounding the degree. In detail, convolve $`F_w`$ with $`2 K_{2Z}-K_Z`$, with $`K_n(t)=n^{-1}|\sum_{j<n,\ j\ge0}e^{2\pi i j t}|^2`$. Its Fourier coefficients equal one on $`[-Z,Z]`$ and its derivative has integral norm $`O(Z)`$ by differentiating the square and using Cauchy–Schwarz and Parseval. This proves (6).

## 3. Two alternatives

Take a subsequence with limiting exponents for all scales. If $`\ell`$ grows by a positive power, apply the [odd path bound](paths.md#1-data) to the samples with the multiplier choices (5). Its left occupancy hypothesis is [Joint Paths (11)](../joint-large-values/paths.md#1-separated-samples-and-occupancy). The right count (6) gives the parameter

```math
E=\max(1,\ell/W).
```

The lemma gives

```math
\min(\ell,W)=\ell/E\gtrsim\Lambda,
```

as required since $`\Lambda`$ grows by a power. Thus in particular all contributing bands selected in (5) with growing $`\ell`$ require $`\ell\gtrsim\Lambda`$, even for the original $`w=1_V`$.

It remains to exclude $`\ell\lesssim1`$. Keep one multiplier $`m`$ in (5) for each sample. With at most $`\lesssim h`$ right bins, we obtain $`\asymp_*h`$ representatives $`u`$ separated by $`\gg1/Y`$ each having $`\gtrsim L^2`$ distinct preimages

```math
m s=u+j+O(1/Y),\qquad j\in\mathbb Z. \tag{7}
```

This uses spacing at $`s`$ to bound the number of preimages for each $`m,j\bmod m`$ by a subpower, then a constant thinning. Keep one preimage per $`(m,j\bmod m)`$ per bin.

We verify the assignment exclusion of [Joint Paths §1](../joint-large-values/paths.md#1-separated-samples-and-occupancy) for these second-type samples without needing any progression restriction on $`w`$. If $`\gtrsim h`$ of the $`u`$ have approximations with $`Q U\lesssim h`$, offset $`\lesssim U/Y`$ and $`\lesssim h/(Q U)`$ denominators, (7) gives approximations to $`\gtrsim K`$ of the $`s`$ with denominators dividing $`m q`$ and offsets $`\lesssim U/X`$. Their reduced denominators are at most $`\lesssim L Q`$, with $`\lesssim L h/(Q U)`$ distinct choices by divisor counting. Since

```math
L h/(Q U)=K/(L Q U),
```

restricting to a dyadic band contradicts the exclusion (4). Thus the second-type samples may also be thinned as there to satisfy the second-type occupancy estimate. The second-type path conclusion in [Joint Paths §3](../joint-large-values/paths.md#3-choosing-the-path-length) uses only this occupancy, the spacing and the bounds $`h\le H`$, $`N\ge H^{5/2+\epsilon}`$.

Now (7) is the exact input for (14) of [Joint Paths §4](../joint-large-values/paths.md#4-from-the-first-to-the-second-type), using the original preimages under the two primes and the original hits on $`V`$. Follow [Joint Content](../joint-large-values/content.md#1-counting-a-label-only-once). Its application of a path estimate uses the second-type estimate just verified, and all label and divisibility counts are on $`V`$.

Consequently on $`\gtrsim h`$ of the $`u`$ the primitive vectors obey [Joint Prediction §§1–2](../joint-large-values/prediction.md#1-primitive-components). The small-component case is excluded there by the centered progression hypothesis on $`V`$. In all other cases (19) there holds for a scale $`J\lesssim L`$ growing by a fixed power. This is impossible by [Homogeneous amplification §2](../homogeneous-amplification/README.md#2-application-to-predictions), which allows all $`J\lesssim H`$. This proves Theorem 1.

## 4. Checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 18,060 transfers of denominators and 5,624 kernel coefficients. It also checks 26,880 paths with divisor and branch changes, 16,896 minor identities and 664,104 exponent choices. These finite diagnostics leave the asymptotic estimates for separate review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
