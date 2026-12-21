# The mixed third moment at arbitrary heights

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Two sparse winners at distinct centers and one arbitrary selection in a progression layer have the product first moment. We prove this with no height, prime profile or bounded multiplicity condition. The argument uses conditional independence of the progression colors across a full layer and simultaneous changes of scale at many sets of primes.

## 1. The theorem

Let $`N\to\infty`$ and take time uniform modulo $`N!`$. For a list $`W=W_N`$ of at most $`N`$ distinct positive integers suppose

```math
\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

At each center $`n/w`$ elect its least label in $`W`$. At each of two positions take a sublist with this election unchanged, and test

```math
N(wt-n)\in I_{i,w}.
```

These intervals are in a fixed bounded range and may depend on $`N`$. Write $`Y`$ for the number of ordered pairs of these hits with distinct centers, $`m_1,m_2`$ for the limiting single means.

Take a [progression presentation](../pair-incidence/README.md#1-presentations-and-observations) in horizontal dimension $`d\ge2`$. At one fixed layer write its speeds as $`v_N(j)=s_Nj+h_N`$ in original horizontal indices. In a bounded horizontal box take any selection on those indices retaining positive labels only. Take the raw count $`T`$ on the selection with uniformly bounded horizontal weights and tests

```math
N(v_N(j)t-\ell)\in J_j,\qquad m\mid\ell,
```

for intervals in a fixed bounded range and optional fixed divisibility $`m\ge1`$.

**Theorem.** In the joint limiting laws,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{1}
```

The same extension as for [the earlier mixed identity](../marked-annuli/README.md#2-proof) holds to elections within selections on finitely many layers of the presentation and approximations by small sparse deletions.

This proves the selected-layer identity (5) in [the mixed subcover setup](../mixed-subcover/setup.md#2-counts-and-conditioning). The expectation in (1) is in the limiting law. The proof does not give uniform integrability for the finite products or the purely sparse cubic estimate.

## 2. Method

* [Equal valuations](setup.md) reduces to profiles for which each sparse label has the common valuation of the progression at all but a set of primes of finite reciprocal sum. We center the bit selection using the [full layer color theorem](../prime-colors/README.md).
* [Several primes at once](transfer.md) changes time by a multiplier $`n`$ and averages $`n`$ translates. Each tested pair now has a set $`S`$ of primes where the two normalized numerator digits agree. Only products of primes in $`S`$ can occur, and the marker must have the same digits at the primes of that product.
* [Counting choices](choices.md) weights the multipliers by $`w^{\omega(n)}/n`$ on the squarefree products of a finite pool, for a large constant $`w`$. In the upper bound for the transferred integral this increases the likely size of $`S`$. The weight is then spread over many choices even within a single dyadic interval and with $`\omega(n)`$ fixed.
* [Cancellation](cancellation.md) handles the fact that the pair record can depend on the marker colors. First remove the columns that could be used at two choices of multiplier. The remaining centered sums have exponential concentration given the ordinary and polynomial observations. There are few enough possible records to make the bound simultaneous. The last step pays for the exception by [the distinct-center tail bound](../ratio-root/unequal.md#1-statement).

The counting method is related to [the multiplication of a recurring lag](../prime-lags/transport.md#3-summing-in-the-larger-window). Here we count many possible restrictions of a pair and use distinct column observations in those restrictions.


## 3. Checks

Run [the exact checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests the change of representative 141,960 times, including 395,220 digit comparisons and 3,034 source and 67,080 target election losses. It verifies 192 product tilts with 10,350 dyadic groups and 12,288 choices. The shared-column test covers 19 groups with 1,419 column settings, 957 comparisons and 219,692 single matches. The last test verifies 1,458 grouped moment comparisons using 46,656 sign choices. These diagnostics concern the finite formulas. The limiting arguments require the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
