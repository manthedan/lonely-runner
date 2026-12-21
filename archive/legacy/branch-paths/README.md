# Rational branches beyond the cubic threshold

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A coarse rational approximation to a bin need not specify the
branch of the multiplication map leading to it. We allow a
power loss in the possible branches at first. After lifting these
approximations to the incoming rows, we use separation of
distinct reduced fractions to show that the branch ambiguity
comes from a common divisor at the row. This gives a fixed
margin beyond $`1/3`$ in [the weighted triple theorem](../dense-completion/README.md#2-abstract-weighted-triples).

## 1. Results

Fix an integer $`m\ge4`$ and write

```math
\sigma=10^{-5}m^{-4},\qquad \alpha_m=1/(3-\sigma).
```

Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors
$`N^{o(1)}`$ as $`N\to\infty`$. We write $`[u]`$ for the limiting
exponent $`\lim\log_N |u|`$, passing to subsequences to take limits.

Use three lists each of at most $`N`$ distinct positive integers,
all polynomially bounded. A record consists of one label $`x_i`$
in each list and a primitive integral relation
$`\sum_i a_i x_i=0`$ with $`a_i\ne0`$ and $`a_1>0`$. Use

```math
G=\gcd(x_1,x_2,x_3),\qquad
D=\max_i x_i/G,\qquad u_i=\gcd(x_j,x_k)/G
  \quad(\{i,j,k\}=\{1,2,3\}).
```

Assume $`u_i\lesssim1`$ and
$`[a_i]=\alpha`$, $`[D]=\mu`$ uniformly. Give the records nonnegative
weights satisfying, at each fixed pair in the other positions,

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim 1/d
  \qquad(d\in\mathbb N,\ d\ge1).
```

**Theorem 1.** Suppose

```math
0<\alpha\le\alpha_m,\qquad
1+\alpha<\mu\le1+(m-2)/3.
```

There exists a fixed $`\xi>0`$ such that the total weight is
eventually at most $`N^{2-\xi}`$.

**Corollary 2.** In the [actual shorter records](../dense-completion/README.md#4-actual-scores)
put $`H=\max_i|a_i|`$. Then for every fixed $`\epsilon>0`$, the weight
on

```math
H\le N^{\alpha_5+o(1)},\qquad D\ge N^{1+\epsilon}H
```

is $`o(N^2)`$. Thus one may impose $`D=NH N^{o(1)}`$ after deleting
$`o(N^2)`$ weight in this height range.

Indeed [pairing](../pairing/README.md#2-consequences-for-the-single-grid-question)
permits imposing $`D\le N^{1+o(1)}H^2`$. Since $`2\alpha_5<1`$ this
fits $`m=5`$. Apply the same conversion of divisor bounds and
compactness argument as in the cited actual-score result,
using Theorem 1.

These results leave open the case $`\mu=1+\alpha`$, larger
coefficient exponents and the unrestricted single-grid question.
They do not resolve the Lonely Runner conjecture.

## 2. Graph form

Use [the assignment ratio](../dense-completion/assignments.md#1-an-assignment-ratio).
Take positive scales

```math
0<[h]\le (m-2)/3,\qquad 1\le P,\qquad [P]\le\alpha_m,
  \qquad Y=Nh,\quad X=YP,\quad K=hP^2.
```

Take $`\asymp_* K`$ rows $`x\in\mathcal T`$ on the circle spaced by
$`\gtrsim 1/X`$ and assume that for some fixed $`c>0`$

```math
\mathcal A(\mathcal T;X,K)\lesssim N^{-c}. \tag{1}
```

Thus in particular one cannot cover $`\gtrsim K`$ rows by a family
of arcs of total cost $`\lesssim K`$, where radius $`U/X`$ about
all rationals of denominator $`d`$ costs $`dU`$ for $`U\ge1`$.

For $`1\le\ell\lesssim P`$ suppose every row has $`\gtrsim\ell`$
distinct positive integer labels $`p\asymp_* P`$ with $`p x`$ in
a fixed collection $`\mathcal Y`$ of $`\lesssim h\ell^2`$ bins.
Take these bins from an equal partition of the circle of width
$`\asymp_*1/Y`$.

**Lemma 3.** One has $`\ell\lesssim1`$.

**Proof of Theorem 1 given Lemma 3.** Apply
[the one-list verification](../dense-completion/README.md#3-the-one-list-estimates)
with Lemma 3 in place of its graph lemma. The graph has
$`[h]=\nu-1`$ with $`1<\nu\le\mu`$, and $`0<[P]\le\alpha`$.
All comparisons before the graph and after it hold for
$`\alpha<1/2`$. In particular $`K/Y=P^2/N`$ saves a power, the
dual completion still permits $`4j\rho<1-2\alpha`$, and no
mandatory center is needed. Hence both one-list estimates
hold and [the conditional range theorem](../relative-heights/inputs.md#3-conditional-range)
gives the conclusion.

## 3. Proof guide

* [The graph at minimal scales](incidence.md) has degree close to
  full, by the completion argument.
* [Rational candidates](branches.md) organize the edges into classes,
  following [the fixed margin proof](../fixed-margin/classes.md).
  We allow small prime factors in the labels and prime powers
  shared between them.
* [Lifting tuples](tuples.md) makes the cost of these classes
  explicit. [Paths at fine resolution](fine.md) produce a
  common rational denominator with sufficient concentration.
* [Recovering branches](closure.md) uses an elementary bound on
  intersections of arcs at different denominators at both the
  row and bin resolutions. A final path inside a fixed denominator
  contradicts (1).

## 4. Finite checks

Run [the script](check.py) on Python 3.10 or later with assertions
enabled.

~~~sh
python3 -IB check.py
~~~

It checks (11) in 5,184 systems, including 1,796 with no possible
overlap by spacing. It tests 4,096 branch systems including
3,232 with shared prime powers, and 73,728 projections with
27,657 nontrivial denominator defects. It checks the path
multiplicity computation on 7,371 alternating paths and obtains
equality in the gcd bound on 1,260 of them. The numerical
inequalities for $`4\le m\le256`$ are also tested. The proof is
independent of these finite tests.

OpenAI Codex and collaborating AI agents developed these arguments
and checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
