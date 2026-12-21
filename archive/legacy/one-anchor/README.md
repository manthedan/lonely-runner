# Prime factors in short relations with two divisor bounds

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Consider an integer relation $`ax+by+cz=0`$ on three speeds. Use the first position $`x`$ as the common anchor of two divisor estimates. At given $`x,y`$ we control divisors of $`c`$, and at given $`x,z`$ we control divisors of $`b`$. We prove that above normalized speed exponent $`5/2`$, **both $`b`$ and $`c`$ have a large prime factor** outside a set of small weight. We also bound the product of these primes and show how a large cofactor on one side forces a larger prime on the other.

Such relations arise when comparing two completions of a short relation in the Lonely Runner problem. After that comparison the anchor coefficient can vanish, many edges can have the same labels, and there need be no divisor estimate at $`y,z`$. The results here allow all three features. They are arithmetic statements without a coverage assumption.

## 1. Graph and notation

Let $`V=V_N`$ contain at most $`N`$ distinct positive integers bounded by $`N^C`$ for fixed $`C`$. A weighted edge has labels $`x,y,z\in V`$, a positive common divisor $`G`$, and integer coefficients $`a,b,c`$. Allow parallel edges and count their nonnegative weights $`w`$ with multiplicity. The anchor $`x`$ varies across the family. Each fixed $`x,G`$ gives a bipartite graph whose endpoints have labels $`y,z`$. Set

```math
X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad aX+bY+cZ=0.
```

Call $`b,c`$ the two multipliers. We impose the following uniform conditions as $`N\to\infty`$.

* There are exponents $`0<\alpha\le1`$, $`\mu>5/2`$ and a common speed scale $`M`$ with

```math
|a|\le N^{\alpha+o(1)},\qquad |b|,|c|=N^{\alpha+o(1)},\qquad
M/G=N^{\mu+o(1)},\qquad x,y,z\le M N^{o(1)}.
```

If the anchor is slow, meaning that $`\log_N(x/M)`$ has negative limit, both other labels must be fast, with $`y,z=M N^{o(1)}`$. We work on bands with uniform limiting speed exponents.
* Parentheses in divisibility expressions denote greatest common divisors. We require

```math
(X,Y),\ (X,Z),\ (b,c),\ (b,XZ),\ (c,XY)=N^{o(1)}.
```

In particular $`G`$ may be any common divisor meeting these conditions. We allow $`(Y,Z)`$ to be large.
* At the indicated fixed labels, for every positive integer $`n`$ impose the **opposite divisor bounds**

```math
\sum_{\substack{\text{edges at }x,y\\ n\mid c}} w
  \le \frac{N^{o(1)}}n,\qquad
\sum_{\substack{\text{edges at }x,z\\ n\mid b}} w
  \le \frac{N^{o(1)}}n.
```

We call these two bounds caps. Each includes the sum over $`G`$. There is no cap at $`y,z`$.

At $`n=1`$ either bound gives total weight at most $`N^{2+o(1)}`$. Call a family **large** if it has weight at least $`N^{2-o(1)}`$. We write $`[u]`$ for a limiting value of $`\log_N|u|`$ and use $`N^{o(1)}`$ for subpower factors. For any fixed finite collection of nonzero polynomially bounded integers we can take joint dyadic bands and then a subsequence, retaining a large family with uniform limiting exponents. A quantity is **specified** by some data if it belongs to a list of $`N^{o(1)}`$ choices given those data.

## 2. Statements

Use the largest prime factors $`q=P^+(|b|)`$ and $`p=P^+(|c|)`$ and write

```math
|b|=qt,\qquad |c|=ps,\qquad
\nu=[q],\quad\pi=[p],\quad v=[t],\quad g=[s],\qquad
L=2\alpha+1-\mu,\quad A=(\mu-1)/2.
```

**Theorem 1.** On every large family with these limiting exponents,

```math
\boxed{\quad L\ge0,\qquad \min(\pi,\nu)\ge\mu-1-\alpha=\alpha-L .\quad}
```

In particular $`A\le\alpha\le1`$ and both prime exponents exceed $`1/2`$. The primes are distinct by the multiplier gcd bound.

**Theorem 2.** On every such family,

```math
\boxed{\quad \pi+\nu\ge\mu-1,\qquad
  g>0\ \Longrightarrow\ \nu\ge A,\qquad
  v>0\ \Longrightarrow\ \pi\ge A .\quad}
```

Equivalently $`g+v\le L`$, with $`v\le L/2`$ if $`g>0`$ and $`g\le L/2`$ if $`v>0`$. The proof can start with the hypothesis that both prime exponents exceed $`1/2`$.

Together with the height estimate in the [proof of Theorem 2](anchor-sums.md), these results give

```math
\min(\pi,\nu)\ge\max(\mu-1-\alpha,2\mu/3-1).
```

This is the same exponent as in the [earlier theorem with a single opposite divisor bound](../prime-pairs/single.md), which treats primitive relations with stronger speed and coefficient hypotheses. Here we draw no conclusion about prime factors of $`a`$.

**Quantifiers.** For each fixed positive exponent margin, the inequalities hold outside weight at most $`N^{2-\eta}`$ for some $`\eta>0`$ along the sequence. Evaluate the prime exponents at the current $`N`$ for this statement. In the implications take the indicated cofactor at least $`N^\xi`$ for fixed $`\xi>0`$. Indeed, failure of a power saving gives a subsequence with a large family of violations, on which one can take the limiting exponents above. Letting the margins tend to zero sufficiently slowly gives the corresponding $`o(1)`$ losses outside $`o(N^2)`$ weight.

### Application with three divisor bounds

Under the [original weighted triple hypotheses](../high-primes/main.md), let $`G=\gcd(x,y,z)`$, $`M=\max(x,y,z)`$ and $`\mu=\log_N(M/G)>5/2+\delta`$ for fixed $`\delta>0`$. Write $`|i|=p_i s_i`$ using the largest prime factor in each coefficient position $`i=a,b,c`$. For each fixed $`\xi>0`$, outside $`o(N^2)`$ weight,

```math
\boxed{\quad
  \#\{i:s_i\ge N^\xi\}\ge2\quad\Longrightarrow\quad
  \min_i\log_N p_i\ge(\mu-1)/2-o(1).\quad}
```

For any chosen prime we can take a different coefficient with positive cofactor exponent and use the remaining speed as anchor. The initial gcd deletions in the original theorem supply the graph hypotheses, and common dyadic bands suffice for the possibly varying $`M`$. Theorem 2 now applies with the initial primes from that theorem. This improves the corresponding bound $`(4\mu-5)/7`$ in the [earlier prime-pair argument](../prime-pairs/pair-sums.md) by $`(3-\mu)/14`$ in the limiting exponents. If just one cofactor has positive exponent, these inequalities allow its own prime exponent to be below $`A`$.

## 3. Proof map

Both proofs start with [the exclusion lemma](no-own.md). Even with a divisor $`d\mid c`$ of exponent below $`\alpha`$ given, $`x,y,d`$ cannot specify $`b`$ on a large family. The proof extends the [small-height lemma](../prime-cells/small.md) and uses a [two-edge determinant count](../prime-cells/determinants.md) for the complementary range. It also records the [path inequalities for unprimed graphs](../prime-pairs/quotient.md) and their consequences for divisors.

**For Theorem 1**, read the next two steps in order.

1. [Reduction to three primes](anchor.md). An exceptional multiplier would be a product of exactly three primes up to subpower factors. At each endpoint any two of these primes specify a prime of the other multiplier. Projecting ordered pairs at maximal height aligns the two assignments.
2. [Resampling the assignments](arrays.md). Repeated samples at a fixed prime pair give two alternatives for the conditional entropies. Both force all prime exponents to agree. Two final counts use integer slope spacing to exclude the resulting assignments.

**For Theorem 2**, the following two steps also work independently of the preceding two steps when the initial large primes are known.

1. [Equality in the short-slope count](saturation.md). Use the [unweighted slope argument](../prime-pairs/short-slopes.md) with coefficients of exponent $`h`$. If $`0<h<A`$, the count $`N^{2+h+o(1)}`$ forces both opposite coefficients to be specified on a further set of the same size exponent. The chapter also treats $`h\ge A`$.
2. [Pairing at two cofactors](anchor-sums.md). Use [cofactor prediction at a single height](../prime-pairs/zero.md) and the slope result to prove the product bound, including the case of repeated primes. Apply it again to a projected graph from [the iteration](../prime-cells/iteration.md) to get the individual bounds and the uniform consequence. The [common multiple bound across different heights](../prime-pairs/mixed.md) is a separate refinement of the earlier prediction and is unnecessary here.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_anchor.py
python3 -IB check_anchor_models.py
python3 -IB check_anchor_sums.py
```

* [Projection and entropy checks](check_anchor.py) include 7,500 integer eliminations, 192 exact entropy chain rules and 576 conditional inequalities.
* [Finite models](check_anchor_models.py) test 72,960 combinations of exponents and resampling alternatives. Two finite constructions each test 98,304 directed changes of an input. They realize the two alternatives at conditional entropies $`u`$ and $`u/2`$. This illustrates why the strict arithmetic bound in the resampling proof is needed.
* [Slope and prime-pair checks](check_anchor_sums.py) test 6,000 projections with possible modulus losses and 9,600 prime-pair eliminations, including 4,800 cases of equal primes. The exponent grid includes equality in the uniform bound.

These checks cover finite identities, inequalities and examples. The asymptotic arguments require mathematical review.
