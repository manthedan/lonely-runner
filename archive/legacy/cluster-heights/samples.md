# From raw counts to congruences

[Main results and proof index](README.md)

**Proposition 2.** In the one-role notation of [Theorem 1](README.md#1-the-result), suppose

```math
|E|\gtrsim L/(N A^2),\qquad T(t)\gtrsim N/L\quad(t\in E).
```

Some centered progression of rank at most two and volume $`\lesssim N`$ contains $`\gtrsim N`$ labels of $`V`$. Here allow zero lengths and steps in (3), with integer lengths and volume $`(2I+1)(2J+1)`$. No properness or step bound is asserted yet.

We prove this by adapting [Joint large values](../joint-large-values/README.md). We specify the scale checks since $`M`$ may be much larger than the multipliers in the graph.

Suppose the claim fails. Pass to a subsequence and fix a positive exponent tolerance such that the volume upper bound and the label lower bound cannot both hold even allowing this loss. Thus on no subsequence does a translated arithmetic progression of length $`\lesssim N`$ contain $`\gtrsim N`$ labels. Such a progression fits in a centered one of rank two using the translation as an additional generator. Take limits of exponents after further restriction. Then $`[h]>0`$, since otherwise the whole label interval fits in a centered progression of volume $`\lesssim N`$ and $`|V|\gtrsim N`$ by the [raw tail bound](../raw-center-tail/tail.md#1-statement). Indeed the probability in the hypothesis is bounded above by $`\lesssim(|V|/N)^2 L/(N A^2)`$ since $`A`$ grows by a fixed power and all scales are polynomial.

## 1. Projection by two primes

Put $`\beta=2/3-\epsilon`$. Take $`\omega>0`$ with $`\omega<\epsilon/20`$. Use

```math
P=N^\omega,\quad K_0=N/(L B_0),\quad D=A/B,\quad L_*=L B/4
```

with $`1\le B_0\lesssim1`$ chosen so $`T\ge K_0`$ on $`E`$, and $`B\lesssim1`$ with $`B/B_0\to\infty`$.

By [Joint, Transfer §1](../joint-large-values/transfer.md#1-target-times), there is a measurable set $`S`$ of measure $`\gtrsim L/N`$ with these two properties for each $`s\in S`$.

* At least $`K_0/2`$ hits at radius $`1/L_*`$ survive any one center deletion.
* For primes $`p\in[P,2P]`$, $`r\in[D/P,2D/P]`$, some integer $`k`$ and $`t\in E`$, we have $`s=pr t-k`$, with $`\gtrsim N/L`$ hits at $`t`$ coprime in the label to $`pr`$.

Indeed, the two prime intervals are disjoint with both scales growing by powers, and the labels and displacements have polynomial size. Thus the projection and divisor count there still bound $`A^2 K_0^2 |E|`$ by $`\lesssim\int_S X_* T_*`$, with $`X_*,T_*`$ the target counts before and after deletion. The variance and raw tail bounds used to obtain the measure lower bound apply since $`N/L`$ grows by a power and the target mean is $`o(K_0)`$.

If $`[L]=0`$, we are done by [Transfer §§2–3](../joint-large-values/transfer.md#2-a-version-of-the-row-inverse). There are $`\gtrsim h`$ points $`s`$ separated at $`1/Y`$ in $`S`$, with $`\|v(s+k)/p\|\le r/M\lesssim1/P`$ for $`\gtrsim N`$ labels at each. The centered row inverse there needs only polynomial scales and $`[P]>0`$. Hence suppose $`[L]>0`$.

## 2. One large Fourier value

Take $`X=Y L`$, $`K=h L^2`$ and write $`F(u)=N^{-1}\sum_{v\in V} e^{2\pi i u v}`$. Use the first samples of [Joint, Paths §1](../joint-large-values/paths.md#1-separated-samples-and-occupancy). There are $`\asymp_*K`$ points $`s\in S`$, separated by $`\gg1/X`$, each in a cell of length comparable to $`1/X`$ containing measure $`\gtrsim1/X`$ of $`S`$.

The sampling argument uses a nonnegative test on hits, giving a smooth sum of $`F(m s)`$ for $`0<|m|\ll L_*`$ of magnitude $`\gtrsim1`$ on $`S`$. For each dyadic band $`|m|\asymp L_0`$ the sum of squared suprema over all cells is $`\lesssim X L_0/N`$ by Parseval for the sum and its derivative, since $`m v`$ has subpower multiplicity and size $`\lesssim X`$. Thus $`\lesssim K`$ cells meet $`S`$, as needed for sampling.

For every finite family $`\mathcal D`$ of positive integer denominators $`d`$ and real $`U\ge1`$, the number of samples within $`U/X`$ of some fraction with denominator $`d`$ for some $`(d,U)\in\mathcal D`$ is

```math
\lesssim N^{-c}\left(K+\sum_{(d,U)\in\mathcal D}dU\right) \tag{4}
```

for some fixed $`c>0`$. Indeed, apply the [many-hit assignment estimate](../prime-multipliers/assignment.md#2-sources-of-the-assignment-condition) with scales $`L,L_*`$ in place of $`P,P_0`$ there. Its hypotheses hold by $`[h]>0`$, $`0<[L]<1/2`$, absence of the translated progressions and $`K_0 L_*/N\to\infty`$. If $`Y/2`$ is a label, remove it first to use the half-open interval in that estimate. This costs at most one hit. Enlarge the arcs by a constant factor to include the corresponding cells. Multiplying the measure bound by $`X`$ and using the measure lower bounds per cell proves (4).

Use [Paths §4](../joint-large-values/paths.md#4-from-the-first-to-the-second-type). The preceding band bound forces $`L_0\asymp_*L`$ for a band contributing $`\gtrsim1`$ at $`\gtrsim K`$ samples. Dyadically split the magnitudes there, using conjugation for negative multipliers. At $`\gtrsim K`$ samples there are $`\gtrsim\ell`$ positive multipliers $`m\asymp_*L`$ with $`|F(m s)|\gtrsim 1/\ell`$ for some common $`1\le\ell\lesssim L`$. Their images lie in a total of $`\lesssim h\ell^2`$ equal partition bins of length comparable to $`1/Y`$ by the squared supremum bound for $`F`$.

The graph conclusion is $`\ell\lesssim1`$. Indeed, the retained samples still satisfy (4). For the first, second and fourth lines of the table use [Branch Parity, Lemma 3](../branch-parity/README.md#2-graph-form) with paths of lengths $`5,4,3`$ respectively. The height limits on $`[h]`$ there are $`11/14,5/11,1/8`$, and the strict multiplier limits on $`[L]`$ are $`5/14,4/11,3/8`$. For the third line use [Active Lifts, Theorem 1](../active-lifts/README.md#1-results).

## 3. At the large values

Choose one multiplier at each such sample. As in Paths §4 we obtain $`\asymp_*h`$ points $`u`$ with $`|F(u)|\gtrsim1`$, spaced by $`\gg1/Y`$, each receiving $`\gtrsim L^2`$ of the samples through

```math
m s=u+j+O(1/Y),\qquad m\asymp_*L
```

in distinct settings $`(m,j\bmod m)`$. Indeed, a bin of width comparable to $`1/Y`$ can receive at most subpower many samples at each setting by spacing, and there are $`\lesssim L^2`$ possible settings. Thus the average over occupied bins forces the claim, allowing constant thinning for spacing.

These second samples may be thinned for the squared occupation estimate [Paths (11)](../joint-large-values/paths.md#1-separated-samples-and-occupancy) at $`X=Y,K=h`$, using $`N`$ as the base for the power savings. To verify the inputs, the first part of [Joint, Assignments Lemma 3](../joint-large-values/assignments.md#2-assignments) at these scales needs only the absence of translated progressions, polynomial heights and $`K/X=1/N`$. The offset parameter in that argument satisfies $`U\lesssim h\ll Y`$. Its continuous prohibition applies to the separated samples by extending each to an interval of length $`\gtrsim1/Y`$ using $`|F'|\ll Y`$. The other hypothesis for the thinning is the power saving in $`K^3/X^2=h/N^2`$.

The path argument [Paths §§2–3](../joint-large-values/paths.md#2-repeated-multiplier-choices) remains valid at the second type for multipliers $`P'\lesssim h`$. In fact the comparison in that argument works whenever $`h\le N^{1-\epsilon}`$. In the notation there take $`0<\theta<\epsilon/10`$ and the first $`k'\ge1`$ with

```math
D'=R S_0^{k'}\ge \sqrt h N^\theta.
```

Here $`S_0=P'/(R B')`$ grows by a power in the case to be excluded, $`R,B'\gtrsim1`$, and $`k'`$ can be fixed after passage to a subsequence. If $`k'=1`$ then $`D'\lesssim P'`$. Otherwise $`S_0\lesssim\sqrt h N^\theta`$ by minimality, so in both cases $`D'\lesssim h N^{2\theta}`$. The three ratios in Paths (13) are therefore at most

```math
\lesssim N^{-2\theta},\qquad
  \lesssim h N^{2\theta}/N,\qquad
  \lesssim h N^{4\theta}/N,
```

respectively. They all save powers. Use $`H=N`$ in the pruning and repetition argument there, where the multiplier upper bound $`P'\lesssim H`$ suffices. This verifies the second use of Paths, Lemma 4.

## 4. Extra congruences

For a retained setting write $`s=pr t-k`$ as in §1. Each of its $`\gtrsim N/L`$ designated hits $`(v,n')`$ at $`t`$ gives

```math
n=mpr n'-(j+mk)v,\qquad |n-u v|\lesssim1,
  \qquad m\mid n+jv,\qquad p\nmid v,\qquad
p^{1+\nu_p(m)}\mid n+(j+mk)v.
```

Indeed $`mpr/M\lesssim1`$. This is exactly Paths (14), with bounded $`1+\nu_p(m)`$ since $`[p]=\omega`$.

Apply [Joint, Content §§1–4](../joint-large-values/content.md). For clarity, a fixed pair $`(v,n)`$ of content $`c=\gcd(v,n)`$ occurs in $`\lesssim L`$ incidences by summing $`\gcd(c,m)`$ over $`m\lesssim L`$. Thus a dyadic content band retaining $`\gtrsim N L`$ incidences supplies $`\gtrsim N`$ pairs at that sample. A band of positive exponent doing this at $`\gtrsim h`$ samples has scale $`\lesssim h`$ by the planar area and shortest line argument of Content §2. Content §3 would then violate precisely the second path test just verified, with $`P'=\ell`$ at that scale. Thus we have $`\gtrsim h`$ samples each with $`\gtrsim N L`$ incidences of subpower content, which one may fix per sample together with $`(m,c)`$.

In addition we may discard incidences with $`p^2\mid m`$. There are $`\lesssim L/P`$ values of $`m`$ divisible by the square of any prime in $`[P,2P]`$. For each such $`m`$ and each vector $`(v,n)`$ of the fixed subpower content, only $`\lesssim1`$ residues of $`j`$ are possible. Thus this deletion costs $`\lesssim N L/P`$ per sample.

As in [Joint, Prediction §1](../joint-large-values/prediction.md#1-primitive-components), use the primitive vectors $`(v/c,n/c)`$ in the centered parallelogram $`|x_1|\le Y`$, $`|x_2-u x_1|\lesssim1`$ of area $`\lesssim N^{1+\beta}`$. A list of predictions is read at each direction modulo $`q=m/(m,c)`$, with exponent $`a=1+\nu_p(q)\le2`$ at the predicted prime. The divisor decomposition into primitive functions there gives (8) of [Predicting one extra digit](prediction.md#1-parameters-and-conclusion) on each dyadic interval $`[J,2J)`$, $`J\lesssim L`$. To obtain (9), sum over compatible predictions **before** taking absolute values. Indeed, for each vector the sum over dyadic intervals of these signed sums is the original nonnegative count divided by $`L`$. Its sum over the vectors is $`\gtrsim N`$ by the incidence bound. There are logarithmically many intervals, with each signed sum $`\lesssim1`$ pointwise by (8). Hence (9) holds at some common $`J`$ at $`\gtrsim h`$ samples. The prediction lemma yields $`J\lesssim1`$.

By [Joint, Prediction §2](../joint-large-values/prediction.md#2-small-components), each such sample gives a fixed prediction $`(p,a,b)`$ compatible with $`\gtrsim N`$ primitive vectors. Hence $`\|v(u+b)/p\|\lesssim1/P`$ for $`\gtrsim N`$ labels there. The same centered row inverse as in §1 forces the claimed progression. This contradiction proves Proposition 2.
