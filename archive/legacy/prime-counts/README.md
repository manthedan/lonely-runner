# Mixed third moments from counts of prime factors

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We prove the mixed third moment of a sparse pair with an arbitrarily
selected progression under a bound on **how many** distinct small
primes divide a typical sparse speed. For primitive progression
coefficients the bound allows $`0.48\log\log x`$ primes up to $`x`$.
The argument works with arbitrary shared centers and arbitrary
correlations between the divisibilities.

## 1. Statement

Use [the mixed count setting](../prime-levels/README.md#1-the-mixed-count).
Thus $`W=W_N`$ contains at most $`N`$ distinct positive integers with
additive energy $`o(N^3)`$. At each rational center $`n/w`$ elect the
least speed in $`W`$ giving that center. For two tests of the scaled
errors $`N(wt-n)`$, use intervals chosen separately at each speed,
all in a fixed bounded range. Denote by $`Y`$ the ordered pair count
on distinct centers and by $`m_1,m_2`$ the limiting single means.

In one fixed layer of a
[progression presentation](../free-colors/README.md#1-substitution-lemma)
of horizontal dimension at least two let $`v_N(j)=s_N j+h_N`$ have
integral coefficients. Count raw hits $`T`$ on any selection of
positive labels of that layer in a fixed horizontal window, again
with arbitrary intervals in a fixed bounded range for $`N(v_N(j)t-l)`$.
Allow uniformly bounded horizontal weights and an optional divisibility
$`m\mid l`$ for fixed $`m\ge1`$. Throughout assume polynomial speed bounds
on $`W`$ and on every fixed progression window, and time uniform modulo
$`N!`$.

Write $`\mathcal P`$ for a set of primes such that at each fixed
$`p\in\mathcal P`$ eventually at least one coefficient of $`v_N`$ is
a unit modulo $`p`$. Require along some sequence $`x\to\infty`$

```math
\sum_{\substack{p\le x\\p\notin\mathcal P}}1/p
  =O(\sqrt{\log\log x}). \tag{1}
```

For example all primes qualify if the coefficient gcd is one.

Put mass $`1/N`$ at each profile
$`(1_{\{p\mid w\}})_{p\in\mathcal P}`$ for $`w\in W`$.
Use any subsequence with a weak limit $`\mu`$ on this compact product.
For a profile $`\xi`$ put $`b_y(\xi)=\sum_{p\in\mathcal P,\ p\le y}\xi_p`$.
We use natural logarithms throughout.

**Theorem 1.** Suppose for $`\mu`$-almost every $`\xi`$,

```math
\limsup_{y\to\infty}\frac{b_y(\xi)}{\log\log y}
  < c_*,
  \qquad   c_*=\sup_{0<t<1}\frac{1-t}{\log(1+1/t)}. \tag{2}
```

Then in every joint limiting law along this subsequence with
converging means,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{3}
```

One can use a structural election on finitely many layers, provided
each satisfies the hypotheses. The result persists in approximation,
with deletion of at most $`\epsilon N`$ sparse labels on a further
subsequence of every subsequence for each $`\epsilon>0`$, keeping the
original election in (3).


Taking $`t=1/3`$ gives $`c_*\ge 2/(3\log 4)>0.48`$. For example
independent Bernoulli profiles of means $`0.48/p`$ on all primes
satisfy (2). Indeed the variance of $`b_y`$ is $`O(\log\log y)`$
and its mean is $`0.48\log\log y+O(1)`$. Apply Chebyshev and
Borel–Cantelli along $`\log\log y=n^2`$, then monotonicity.

To realize this example, let $`d\to\infty`$ sufficiently slowly that
the product $`Q`$ of the first $`d`$ primes is $`N^{o(1)}`$. Round their
product-law cell masses to multiples of $`1/N`$, preserving their
sum and changing each by at most $`1/N`$. Assign these frequencies
of profiles to $`i=1,\ldots,N`$. Choose $`0\le r_i<Q`$ zero at included
primes and one at the others by the Chinese remainder theorem. Use

```math
w_i=Q i^2+r_i.
```

The speeds are distinct and the profiles have the desired limit.
In any additive relation the corresponding sum of signed squares
is $`0`$ or $`\pm1`$. For a prescribed nonzero difference of two of
the squares there are at most $`N^{o(1)}`$ representations by factoring.
The zero difference has $`N`$ representations. Thus the energy is
$`N^{2+o(1)}`$.

This gives an instance of
[(5) in the mixed setup](../mixed-subcover/setup.md#2-counts-and-conditioning)
with infinitely many exceptional prime divisibilities on almost
every profile and no extra divisibility required on the progression.
Compare [the concentrated case](../prime-levels/README.md) and
[the estimate requiring a prime surplus](../prime-exceptions/README.md).
We leave the mixed formula for general sparse lists and the pure
sparse cubic separate.


## 2. Proof

* [Prime products](products.md) bounds products of maps from the
  first nonintegral shell to the integral ball. The squared norm
  involves two products of primes $`d,d'`$ of equal length. Order
  them with $`d\ge d'`$ and count $`d'`$ by an elementary prime bound.
  The number of ways to choose the primes of $`d`$ on the support
  of an elected test is controlled by (2).
* [Exponential moments](moments.md) factors the local exponential of
  the angle score into triangular operators and a middle diagonal.
  The prime product estimate controls the triangular factors. Thus
  we recover the exponential moment of the integral ball, despite
  the nonintegral shells. A normal upper tail gives a test with
  bounded normalization.
* [Application](application.md) proves the vanishing of the marked
  incidence pairing on disjoint real frequency intervals. The
  upper tail is applied on the right and tested on the left. Its
  fixed but arbitrarily large standardized threshold absorbs the
  deficit in (1).

To finish use [the real dilation and limiting passage](../prime-levels/README.md#3-proof).
The disjoint-band vanishing (17) gives simultaneous real dilation
invariance, and the physical count bound sends the pairing to zero
under this dilation. This proves (3) first with a bit selection,
constant intervals on the three sublists and any fixed numerator
divisibility on the structural label. The centered bit and the single
conditional means remove the constant and single terms. The
common-center subtraction leaves precisely the ordered pair used in
(3).

As in [the marked progression theorem](../marked-annuli/README.md#2-proof),
linearity and mesh approximation now give the assertion with general
weights and intervals. The fixed divisibilities test smaller
proportional competitors for the structural election. Finally the
conditional $`L^1`$ error in the ordered pair on deleting
$`\epsilon N`$ sparse labels is $`O(\sqrt\epsilon)`$ by the deletion
bound there. This holds before multiplication by the ordinary full
structural count. Letting $`\epsilon`$ tend to zero thus justifies the
deletion in (16) and the approximation assertion.


## 3. Finite checks

Run [the exact finite tests](check.py) with Python 3.10 or later and
assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script realizes the first two independent divisibility bits on
625 labels with additive energy 1,354,345, bounded by 2,149,789 from
the square differences. It checks 768 lowering norms with 3,328
ordered comparisons, 9,648 binomial estimates and 1,620 triangular
identities on a Taylor polynomial of the exponential. These finite
examples are independent of the limit arguments.

OpenAI Codex and collaborating AI agents developed this argument and
the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
