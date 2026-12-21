# Simultaneous large prime counts in a mixed moment

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For two sparse hits and a selection from a progression we test large prime powers on both sparse labels, at *different* primes of comparable size. We get a power saving in the product of the two counts of exceptional primes. There is no restriction on heights. The proof uses the matrices of a single selection seen through two independently chosen congruence coordinates of a lattice.

## 1. The result

Take the [mixed counts and profiles](../prime-pressure/README.md#1-the-profiles). Thus $`N\to\infty`$, time is uniform modulo $`N!`$, and $`W`$ has at most $`N`$ distinct positive integer labels with additive energy $`o(N^3)`$. At each rational center $`n/w`$ elect the least label giving it. In each of two positions test a sublist retaining this election, with scaled error $`N(wt-n)`$ in a fixed bounded interval. Let $`Y`$ count ordered tested pairs at distinct centers, with limiting single means $`m_1,m_2`$.

Use one fixed layer $`v_N(j)=s_Nj+h_N`$ of a [progression presentation](../pair-incidence/README.md#1-presentations-and-observations) in horizontal dimension $`d\ge2`$. In a bounded horizontal box take any bit selection on the original indices, retaining only positive labels. Count raw selected hits $`T`$ with $`N(v_N(j)t-\ell)`$ in a fixed bounded interval $`J`$ and $`m\mid\ell`$ for fixed $`m\ge1`$.

At every prime $`p`$ let

```math
k_p=k_{N,p}=\min(\nu_p(h_N),\min_i\nu_p(s_{N,i})),\qquad
a_p(w)=1_{\{\nu_p(w)>k_p\}},\qquad H_P(w)=\sum_{P\le p<2P}a_p(w).
```

Use infinite valuation at zero. Record at least the bits $`a_p`$ on the sparse profiles, giving each label mass $`1/N`$. Pass to weak limits $`\mu_1,\mu_2`$ of these profiles on the two sublists, including any countable list of extra bits. Use the [bounded discrepancy kernel](../prime-moving/README.md#2-a-necessary-condition-without-1) in joint limiting laws. Thus

```math
\mathbb E[YT]-m_1m_2\,\mathbb E T
  =\int K\,d(\mu_1\otimes\mu_2).
```

Restricting each sparse position restricts the corresponding integration variable and recomputes the means.

**Theorem 1.** For some $`\epsilon>0`$ depending only on $`d`$, almost everywhere for product measure on $`\{K\ne0\}`$,

```math
\sum_{P=2^h,\ h\ge1}
P^{-2+\epsilon} H_P(x)H_P(y)<\infty. \tag{1}
```

In particular the product formula holds if almost every pair of profiles has $`P^{1-o(1)}`$ high primes on **each** label along a common unbounded sequence of dyadic $`P`$. The same implication holds for bounded label-dependent intervals by fixed meshes as in [the profile estimate](../marked-profiles/README.md). The series in (1) can diverge even when each separate [weighted reciprocal sum](../prime-pressure/README.md#1-the-profiles) converges, for example at counts of order $`P\exp(-\log P/\log\log P)`$ on both sides. The [general mixed identity](../prime-mixed/README.md) resolves both sides by another method. Here we give a separate matrix proof of the averaged estimate below.

## 2. An averaged estimate

Fix $`P`$ large before $`N\to\infty`$. For ordered distinct primes $`p,q\in[P,2P)`$ restrict the first position to labels high at $`q`$ and the second to labels high at $`p`$. Take arbitrary further sublists in each term, possibly depending on both primes. Write $`\Delta_{p,q}`$ for the resulting discrepancy, with single means changed accordingly.

**Theorem 2.** For some $`c>0`$ depending only on $`d`$,

```math
P^{-2}\sum_{p\ne q}|\Delta_{p,q}|\ll P^{-c}. \tag{2}
```

Constants may depend also on the fixed enclosing intervals, horizontal box and $`m`$.

* [Two tests](transfer.md) gives a matrix on residue classes modulo $`p`$ and $`q`$ after multiplying time by $`pq`$. The sparse tests on its two sides have uniform bounds, including when $`k_p,k_q`$ vary.
* [The finite calculation](forms.md) and [four columns](cycles.md) estimate a fourth moment for random affine and linear forms on a box.
* [Averaging over the levels](levels.md) gives a uniform matrix bound for all weights with small Fourier sums, allowing dependence of the weights on the chosen forms.
* [Application to the frame](application.md) uses conditional independence on a plane and proves (2).

## 3. Passage to the support

Here is the deduction of Theorem 1. Put $`\theta=\min(c,1)/8`$. Use the event

```math
E_P=\{H_P(x)\ge P^{1-\theta}\}\times
\{H_P(y)\ge P^{1-\theta}\}.
```

For any cylinder rectangle $`Q`$ we have

```math
\left|\int_{Q\cap E_P}K\right|
  \ll P^{2\theta-c}+P^{2\theta-1}. \tag{3}
```

Indeed insert in each position the sum of its high indicators divided by the count there. The equal-prime terms cost $`O(P^{2\theta-1})`$ by boundedness. The remaining terms follow from (2), using each of the two bounded factors $`P^{1-\theta}/H_P`$ as a mixture of indicators by integration of its superlevel sets. All the restrictions are still on individual positions.

Apply the [weighted first-hit argument](../marked-profiles/support.md#1-a-weighted-first-hit-argument) to the rectangles $`E_{2^h}`$ with one sufficiently small fixed $`0<\lambda<1`$. More explicitly, expand

```math
1-\prod_{h_0\le h\le h_1}(1-\lambda1_{E_{2^h}})
  =\sum_{h=h_0}^{h_1}\lambda1_{E_{2^h}}
\prod_{h_0\le j<h}(1-\lambda1_{E_{2^j}}).
```

The integral against $`K1_Q`$ tends uniformly to zero as $`h_0\to\infty`$, since expansion of each preceding product costs at most $`(1+\lambda)^h`$ in (3). Taking $`h_1\to\infty`$ first gives zero integral of $`K1_Q`$ on the event of infinitely many $`E_{2^h}`$. Vary $`Q`$ to see that this occurs only where $`K=0`$, up to null sets. Elsewhere one count is eventually below the threshold in each block, giving (1) with $`\epsilon=\theta/2`$.

## 4. Checks

Run [the exact checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 120,528 choices of representatives, 241,056 mask comparisons and 1,134 common centers. In dimension three it checks 23,976 rank-three quadruples by enumeration of pairs of forms, with 18,192 exclusions and 5,784 positive counts. It tests 16,101 pairs of nonzero differences including 555 parallel pairs. The two compressed trace calculations agree in 960 tests, with 7,127 index deletions and 686 positive traces. These calculations check the finite identities. The asymptotic estimates are proved in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
