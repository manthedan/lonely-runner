# Two faster returns given a slower Poisson miss

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

When a slow list misses a uniform time, it can be difficult to control how many pairs of faster labels hit. We give a one-sided second moment estimate when the slow list has the denominator structure of [Poisson rows](../poisson-rows/README.md). The comparison uses the speeds winning each rational center. In particular it can be used even when the number of labels sharing a center has a long tail.

## 1. Two lists

Let $`N\to\infty`$. Use distinct positive integer speeds, at most $`C N`$ in each of two lists $`H,Y`$ for fixed $`C`$. Time is uniform modulo one. Write

```math
F_S(t)=1_{\{\|ht\|>1/N\ (h\in S)\}},\quad
p_N(S)=\mathbb E F_S,\qquad m(S)=\frac2N\sum_{h\in S}\alpha_h(S)
```

where $`\alpha_h(S)`$ is the fraction of numerators $`n\bmod h`$ winning at $`h`$ in $`S`$. At every distinct center $`n/h\bmod1`$ the least speed giving that center wins.

**Slow list.** For some $`B=B_N>0`$, the values $`h/B`$ on $`H`$ are tight in $`(0,\infty)`$, meaning

```math
\lim_{L\to\infty}\limsup_N
N^{-1}\#\{h\in H:h/B\notin[L^{-1},L]\}=0.
```

Suppose that for a sequence of positive integers $`G\le N^{C'}`$, with $`C'`$ fixed,

```math
d_h=G/\gcd(G,h)\le N^{o(1)}\quad(h\in H),\qquad
\#\{h\in H:d_h\mid D\}=o(N)
  \quad\text{for every positive integer }D=N^{o(1)}. \tag{1}
```

**Faster list.** Suppose

```math
\min_{v\in Y}v/B\longrightarrow\infty,\qquad
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le L N\}
  =o_L(N^2)\quad(L>0\text{ fixed}). \tag{2}
```

At each $`v\in Y`$ retain numerators by a zero-one test depending on $`\gcd(n,v)`$, with at most one retention at each center among all labels. Write $`\alpha_v`$ for the retained fraction. The election can use an arbitrary containing list and then restrict to $`Y`$.

For fixed $`R`$ let the functions $`\Phi_{vw}`$ be nonnegative, bounded by one and supported on $`[-R,R]^2`$. They may vary with $`N`$ and the ordered labels. Allow a uniformly equicontinuous family, or the indicators of arbitrary axis-parallel rectangles times arbitrary coefficients in $`[0,1]`$. Write $`D(t)`$ for the sum of

```math
\Phi_{vw}(N(vt-n),N(wt-n'))
```

over ordered pairs of retained hits at different centers of $`Y`$. Use real lifts. For large $`N`$ only one numerator per label can occur.

**Theorem 1.** Under (1) and (2),

```math
\begin{aligned}
  \mathbb E F_H D &\le p_N(H)\,\mathbb E D+o(1),\\
  \mathbb E D &= N^{-2}\sum_{v,w\in Y}\alpha_v\alpha_w
    \int_{\mathbb R^2}\Phi_{vw}(x,y)\,dx\,dy+o(1).
\end{aligned} \tag{3}
```

The estimate holds with $`H`$ replaced by any fixed finite union of fixed positive integral dilates of its sublists. Indeed (1) persists since $`d_h\mid a\,d_{ah}`$, and the scale and size conditions persist. We need no restrictions on the ordering of the two lists by prime valuations.

An [extension to two assignments and fixed residues](residues.md) allows the two coordinates to use different center elections, and also to record the numerator of each reduced center modulo a fixed integer on the corresponding time period.

## 2. Why many prime choices help

At a pair of hits write $`g=\gcd(v,w)`$, and let $`d=(v n'-w n)/g`$ be the integer displacement. It is nonzero. A prime dividing $`d`$ can be used to lift both hits to a narrower window. When the prime also divides the common factor we have to average over a translation subgroup. Its order can be arbitrarily large.

The proof uses many such primes together. In each of many widely separated bands, a typical displacement has a positive chance of specifying a single usable prime. Holding its approximate size fixed, we can then average over alternative prime choices in the same short interval. Two issues arise.

* Different prime choices can use different roots of the same Poisson point. The [influence estimate](influence.md) bounds how much one point can change an average, using the posterior law of the successive prime choices. The [concentration bound](concentration.md) already gives [an abstract comparison under rational dilations](exchange.md) for a single residual finite coordinate.
* In the runner problem even the set of usable primes depends on **both** fast labels. A [rectangular average](rectangles.md) allows these choices, includes the valuation thresholds that select the surviving slow labels, and allows a weight read at one fast label.

The [lift of a pair](transport.md) arranges that only **one** numerator test needs a weight varying with the product. The other label has the lower valuation or ties throughout the selected blocks. The [projection estimates](projections.md) treat slow labels with lower valuation than either fast label. The [exceptional sets](exception.md) can be charged at the original winning labels. The [assembly](pairs.md) proves (3), without requiring a rate of uniform integrability or any estimate on the heights of the faster labels.

## 3. Finite checks

Run the two standard-library checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_transport.py
python3 -IB check_influence.py
```

* [Transport](check_transport.py) enumerates 375,411 compatibility tests and 32,415 inverse lifts. It also checks 45,962 forward shifts including 5,332 exceptional numerator prescriptions, with the predicted bound on their frequency.
* [Influence and sampling](check_influence.py) checks 3,882 coordinates in finite versions of the posterior calculation, 59,049 leave-one-out tests and 66,429 nontrivial rectangular expansions.

These check finite identities and examples. The asymptotic and measure arguments are written proofs.
