# Odd paths for weighted triples above the linear threshold

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We extend the [weighted triple bound](../relative-heights/README.md)
to closed upper ranges including coefficient exponent $`1/5`$ at
quadratic height. The new count uses paths with different endpoint
scales. At a critical exponent where an odd path also loses its
saving, we can lift the graph to a finer scale.

## 1. Statement

Take three lists of at most $`N`$ distinct positive integers each,
of polynomial height. Use $`[z]=\lim\log_N |z|`$ for a limiting
exponent, uniformly over records. Write $`\lesssim,\gtrsim,\asymp_*`$
allowing uniform factors $`N^{o(1)}`$.

A record consists of one label $`x_i`$ from each list and a primitive
integer triple $`a`$ with $`a_1>0`$ and $`\sum_i a_i x_i=0`$. Put
$`g=(x_1,x_2,x_3)`$. As in the earlier bound assume

```math
[a_i]=\alpha>0,\qquad [\max x_i/g]=\mu>1+\alpha,\qquad
(x_i,x_j)\lesssim g\quad(i\ne j),
```

with the two largest labels comparable up to subpowers. Use
nonnegative weights $`w(x,a)`$, with the following bound in each
position at every fixed pair of labels in the other two
positions and every positive integer $`d`$.

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim1/d.
```

**Theorem 1.** If, for some integer $`J\ge4`$,

```math
\alpha\le 1/J,\qquad
\mu\le \min\left(3-\frac5J,3-\frac6{J+1}\right),
```

the total weight is eventually at most $`N^{2-\xi}`$ for some
$`\xi>0`$. In particular the upper ranges include $`\alpha\le1/4`$
with $`\mu\le7/4`$, and $`\alpha\le1/5`$ with $`\mu\le2`$.

For fixed $`J`$, a fixed polynomial speed bound and any fixed lower
bounds $`\alpha\ge\epsilon,\ \mu-1-\alpha\ge\epsilon>0`$, both upper
bounds can even be increased by some fixed $`\delta>0`$. This follows
by compactness. Otherwise take an offending sequence of exponent
pairs converging to an allowed pair. From the corresponding families
take successively larger instances with all exponent errors tending
to zero and weight at least $`N^{2-o(1)}`$. This contradicts the
result at the limiting exponents.

The theorem applies to weighted short relations by the same
[conversion of the divisor bounds](../power-heights/README.md#1-statement).
It leaves open the exact linear threshold $`\mu=1+\alpha`$ and
many other exponent ranges. It does not settle the unrestricted
single-grid question or the Lonely Runner conjecture.

## 2. Reduction

Use [the sufficient one-list bounds](../relative-heights/inputs.md#3-conditional-range)
at each speed exponent $`1<\nu\le\mu`$. The assignment and cubic
estimates, and the reduction of failure of a power saving to the
[graph in the path proof](../power-heights/paths.md#1-sampling),
apply through the end of its §1. Indeed by
[the range checks](../relative-heights/inputs.md#2-available-range)
these steps use $`\alpha<1/2`$, the zero mandatory cutoff and
$`\nu-3+4\alpha<0`$, which here is at most $`-1/J`$.
The graph thus obtained satisfies exactly [the graph data](setup.md)
with $`0<[L]\le\alpha`$ and $`b=\nu-1`$. Here we may restrict to
$`e=[\ell]>0`$, since when $`\ell`$ is subpower the fourth moment
argument at the end of [the path proof](../power-heights/paths.md#2-repeated-paths)
already contradicts the input energy saving.

## 3. Lengths

We show these graph data are impossible. Take $`R,B,S`$ from
[Setup §1](setup.md#1-graph-data) and $`s=[S],f=[B]`$.
Thus $`0<s\le1/J`$.
If $`s<1/(J+1)`$, the earlier
[choice of the even length](../relative-heights/inputs.md#2-available-range)
works directly since $`b\le2-6/(J+1)<2-6/\lceil1/s\rceil`$.

Suppose $`1/(J+1)\le s<1/J`$.
Choose the first $`k\ge2`$ with

```math
b<2(k-1)s+(k-2)f.
```

If $`k\le J-1`$, all three numbers in (3) of Setup are negative.
Indeed the second is at most $`Js-1`$, and the third is at most
$`3s-1`$ by minimality. At $`k=J-1`$ the displayed right side is at
least $`2(J-2)/(J+1)\ge b`$. Thus the only case left here is
$`s=1/(J+1)`$, $`f=0`$, $`b=2-6/(J+1)`$, since $`J-1\ge3`$.

If $`s=1/J`$, necessarily $`f=0`$ because $`[L]\le1/J`$. The same least
$`k`$ rule excludes $`b<2-6/J`$, with $`k\le J-2`$.

In both remaining cases write $`j=1/s\in\{J,J+1\}`$. We have

```math
2-6s\le b\le2-5s,\qquad f=0,\qquad e\le s.
```

The [dense graph lift](dense.md) handles $`e=s`$. For $`e<s`$ use
[the odd path](odd.md) with $`k=j-2`$. The first two numbers of
(4) are at most $`e-s`$, the third at most $`3s-1`$, and the fourth
at most $`3(e-s)`$. This rules out the graph and proves the theorem.

## 4. Finite checks

With Python 3 and assertions enabled, run

~~~sh
python3 -IB check_counts.py
python3 -IB check_paths.py
~~~

[Counts](check_counts.py) tests the compression inequalities on
480 finite systems with 9,972 retained clusters. It also checks
the exponent comparisons in 1,432 even, 8,482 odd and 80 dense cases.
[Paths](check_paths.py) verifies 6,104 odd paths with 12,208 prefix
recoveries and tests 30,924 coefficient rows in rational planes,
including 13,192 cases with unequal row and plane denominators.
These are checks of finite identities and do not certify the
asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments
and checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
