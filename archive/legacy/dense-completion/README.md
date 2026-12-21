# Completing sparse multiplier graphs at the cubic threshold

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

When a row $`t`$ has two labels $`p,q`$ we have two routes from $`t`$
to $`pqt`$. Counting these coincidences lets us add labels to the
original rows. At a stopping point, a bin containing $`pt`$ predicts
most of the restriction on the other label $`q`$. Entropy then
forces a dense graph.

We use this to strengthen the [weighted triple exclusion](../odd-paths/README.md).
Delaying a bound on squared counts of rational approximants
allows arbitrary fixed polynomial height in the new range.
In particular the shorter obstruction at coefficient exponents
up to $`1/3`$ must lie on the line $`\mu=1+\alpha`$. We do not
exclude that line or settle the unrestricted single-grid question
or the Lonely Runner conjecture.

## 1. A graph lemma

All scales are polynomially bounded in $`N\to\infty`$.
Use $`[x]=\lim\log_N|x|`$ on subsequences, and
$`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`N^{o(1)}`$.
Take

```math
h=N^{b+o(1)},\qquad b>0,\qquad 1\le P,\qquad P^3\lesssim N,
  \qquad Y=Nh,\qquad X=YP,\qquad K=hP^2.
```

Take a set $`\mathcal T`$ of $`\asymp_*K`$ points $`t`$ on the
circle spaced by $`\gtrsim 1/X`$. Require the
[assignment bound](assignments.md#1-an-assignment-ratio)
$`\mathcal A(\mathcal T;X,K)\lesssim N^{-c}`$ for some fixed
$`c>0`$. In other words if a family of arcs about rational
points covers $`\gtrsim K`$ rows, its total cost must exceed
$`K`$ by a fixed power. An assignment with denominator $`d`$
and radius $`U/X`$, $`U\ge1`$, costs $`d U`$ to cover all numerators.

For some $`1\le\ell\lesssim P`$ suppose there are $`\lesssim h\ell^2`$
bins, taken from a partition of the circle into equal bins of
width $`\asymp_*1/Y`$, such that each point $`t`$ admits
$`\gtrsim\ell`$ distinct positive integers $`p\asymp_*P`$ with
$`p t`$ in these bins.

**Lemma 1.** One has $`\ell\lesssim1`$.

In particular $`p,q`$ in the argument need not be primes.
The proof uses [a centered estimate and completion](completion.md)
and [two minimizations and a conditional entropy calculation](entropy.md).
At full degree $`\ell\asymp_*P`$ it uses
[a sequence of lifts before estimating squared counts](assignments.md#3-the-dense-case).
The entropy calculation is adapted from
[the proof with an exponent margin](../fixed-margin/closure.md#1-full-label-degree).
Throughout the argument $`b`$ may be any fixed positive exponent.

## 2. Abstract weighted triples

Use three lists of at most $`N`$ distinct positive integers each,
all of polynomial height. A record consists of one label $`x_i`$
from each list and a primitive integral relation $`a`$ with nonzero
entries and $`a_1>0`$. Put

```math
G=(x_1,x_2,x_3),\qquad D=\max_i x_i/G,\qquad
u_i=(x_j,x_k)/G \quad(\{i,j,k\}=\{1,2,3\}).
```

Require uniformly

```math
[a_i]=\alpha,\qquad [D]=\mu,\qquad
u_i\lesssim1.
```

Use nonnegative weights satisfying, in each position $`i`$ at every
fixed pair of labels in the other two positions,

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim 1/d
  \qquad(d\in\mathbb N,\ d\ge1).
```

**Theorem 2.** Suppose

```math
0<\alpha\le 1/3,\qquad 1+\alpha<\mu.
```

Then the total weight is eventually at most $`N^{2-\xi}`$ for
some fixed $`\xi>0`$.

**Proof.** The two largest labels in a record are comparable up to
subpowers since the three terms sum to zero and all coefficients
have exponent $`\alpha`$. Apply [the sufficient one-list bounds](../relative-heights/inputs.md#3-conditional-range)
at each exponent $`1<\nu\le\mu`$. The verification is
[below](#3-the-one-list-estimates). This proves the theorem.

## 3. The one-list estimates

We check the two inputs of
[Relative Heights §1](../relative-heights/inputs.md#1-one-list)
for every $`1<\nu<\infty`$ and $`0<\alpha\le1/3`$.
Take the notation there. Thus $`Y=Nh`$, $`[h]=\nu-1`$,
$`[M]=\alpha`$, and the mandatory cutoff is zero.

First, the [rational assignment lemma](../power-heights/projection.md)
applies as in the [range verification](../relative-heights/inputs.md#2-available-range)
for each scale $`P`$ with $`0<[P]\le\alpha`$, called $`L`$ there.
It gives the required assignment estimate at $`P=M`$. Indeed
$`K=hP^2=o(Y)`$ and the transformed unequal terms cost
$`\lesssim N^{4j\rho}P^4/N`$, saving a power against $`P^2`$.
For a remaining multiplier length $`T`$ of positive exponent we
may take $`j`$ fixed sufficiently large that $`T^j\gtrsim K`$,
then $`4j\rho<1-2\alpha`$. This also gives assignment exclusion
for both tests used below, including the test using hits.

Next, the [one-list proof through saturation](../power-heights/fourier.md)
gives the cubic upper bound and reduces failure of its power saving
under the energy hypothesis to the ordinary or hit test at such
a scale $`P`$. To clarify the height dependence, with
$`\mu_q=N^{-1}\#\{v\in V:q\mid v\}`$ we have $`q\mu_q\le h`$,
$`\sum_q\mu_q\lesssim1`$. The square bound for the selected center uses
$`(M/Y)\sum_q q\mu_q^2\lesssim M/N`$. At a positive-power
amplitude $`A`$ any one center accounting for at least $`cAN/M`$
hits of radius $`B/M`$ with $`B\lesssim1`$ has denominator at most
$`hM/(cA)`$ and lies within $`2B/(YM)`$ of the time. Its subtraction
is therefore available. The minimum rule gives the required
count after removing the most populated center. There is no
overlap error involving another mandatory center. At subpower
amplitudes the ordinary test holds by the same rule. The raw
tail and projection estimates used for the positive-power
amplitudes allow polynomial labels, and no comparison of $`h`$
with $`M`$ enters these steps.

Now perform [sampling](../power-heights/paths.md#1-sampling),
**omitting the thinning for squared counts**. Here
$`X=YP`$, $`K/X=P/N`$. Squared suprema summed over bins of width
comparable to $`1/X`$ cost $`\lesssim K`$ by Parseval, since the
squared integral of the test and that of its derivative divided
by $`X`$ are both $`\lesssim P/N`$ by divisors of nonzero frequencies.
The test holds on a set of measure $`\gtrsim K/X`$. Thus one can
take $`\asymp_*K`$ separated samples in bins each containing
$`\gtrsim1/X`$ measure of this set.
By [the assignment equivalence](assignments.md#1-an-assignment-ratio)
they have the assignment bound for some fixed $`c>0`$. Indeed
otherwise assignments extend from $`\gtrsim K`$ samples to these
portions of the test set at a cost of a bounded increase of offsets
in units of $`1/X`$, contrary to the assignment lemma.

Continue the dyadic selection of multipliers in that proof.
On $`\gtrsim K`$ samples one obtains $`\gtrsim\ell`$ distinct
positive multipliers $`p\asymp_*P`$ per row with
$`|F(pt)|\gtrsim1/\ell`$, where $`F(s)=N^{-1}\sum_{v\in V}e(vs)`$.
The points $`pt`$ occupy $`\lesssim h\ell^2`$ bins of width
comparable to $`1/Y`$ by the squared supremum bound on $`F`$.
Lemma 1 gives $`\ell\lesssim1`$. Hence
[the fourth moment argument](../power-heights/paths.md#2-repeated-paths)
gives $`\int|F|^4\gtrsim1/N`$, contradicting the energy saving.
This proves both inputs.

## 4. Actual scores

Use [the shorter records in Theorem 1 of Critical Triples](../critical-triples/README.md#1-statement)
after the common division, with $`H=\max_i |a_i|`$. In particular
their weights are proportional to $`N^2`$ times the integrated
scores at actual triples of distinct centers. The scores have
uniformly bounded sum at every time and require

```math
|x_i t-n_i|\le 1/N,\qquad a\cdot n=0.
```

Keep the [positive lower power](../harmonic-projections/README.md)
on $`H`$.

**Corollary 3.** For every fixed $`\epsilon>0`$ the weight on

```math
H\le N^{1/3+o(1)},\qquad D\ge N^{1+\epsilon}H
```

is $`o(N^2)`$. This holds for every prescribed error tending to zero
in the upper exponent of $`H`$. Thus after removal of $`o(N^2)`$
weight we may require $`D=NH N^{o(1)}`$ on this range of $`H`$.

**Proof.** The opposite bounds on
divisors of $`a_i/u_i`$ in Critical Triples imply those of §2,
since $`u_i\lesssim1`$ and $`d\mid a_i`$ requires
$`d/(d,u_i)\mid a_i/u_i`$. Sum over the subpower choices for $`u_i`$.

Suppose there were $`\gg N^2`$ weight on the displayed range.
Normalize that weight and take a subsequential weak limit of
$`(\log_N H,\log_N D)`$. The limit has compact support on

```math
0<\alpha\le1/3,\qquad
\mu\ge1+\alpha+\epsilon.
```

Any point of the support contradicts
Theorem 2. Indeed successively smaller neighborhoods of that
point have fixed positive limiting lower mass. On sufficiently
late instances their restrictions give weight $`\gtrsim N^2`$
with exponents tending uniformly to this point, since
$`|a_i|\asymp_*H`$.
Take $`\epsilon`$ decreasing sufficiently slowly and use $`D\ge NH/2`$
to get the last assertion.

## 5. Finite checks

Run [the diagnostic script](check.py) with Python 3.10 or later
and assertions enabled.

~~~sh
python3 -IB check.py
~~~

It tests the finite cyclic version of the centered projection
estimate on 120 systems with 135,000 residue classes. It checks
the two-label multiplicity on 47,995 fibers, the two routes to a
coarse cell on 25,604 pairs and 81,601 comparisons for completion.
These include 29,358 uses of a multiplier absent from the original
row. It checks 160 entropy comparisons by integer powers,
with 152 strict inequalities in the lower bound for one label
given the other two. It also checks 166,536 compressed and
18,048 lifted assignments, 8,547 denominator reductions and 1,272
comparisons with unique reduced denominators. These are tests of finite steps, independent
of the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments
and checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
