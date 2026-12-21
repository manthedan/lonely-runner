# Higher valuation exceptions in a mixed third moment

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We extend [the concentrated valuation estimate](../prime-levels/README.md)
to let sparse speeds exceed the chosen prime powers. In one case it
suffices for the proportions divisible by fixed primes $`p`$ to be
$`o(1/p)`$ as $`p`$ grows, even if their sum diverges. For this case we
need a **positive** upper harmonic density of primes dividing the
progression coefficients. There is no fixed positive lower bound on
that density.

## 1. The count and a special case

Use polynomial speed bounds and [the mixed count setup](../prime-levels/README.md#1-the-mixed-count).
Thus $`W`$ is a set of at most $`N`$ distinct positive integer speeds
of additive energy $`o(N^3)`$. At each rational center $`n/w`$ retain
the least speed in $`W`$ giving that center. Use two interval tests for
the scaled errors $`N(wt-n)`$, with separate arbitrary intervals for
each label lying in a fixed bounded range. Write $`Y`$ for the ordered
count at distinct centers and $`m_1,m_2`$ for the limiting single means.

Take a [progression presentation](../free-colors/README.md#1-substitution-lemma)
of horizontal dimension at least two. In a fixed layer the speed is
$`v_N(j)=s_N j+h_N`$ with integral coefficients. Speeds in each fixed
window are polynomially bounded. Let $`T`$ count raw hits on any
selection of positive labels in a fixed horizontal window in this
layer. Use uniformly bounded horizontal weights and arbitrary intervals
in a fixed bounded range for $`N(v_N(j)t-l)`$. One may require $`m\mid l`$
for a fixed positive integer $`m`$. Time is uniform modulo $`N!`$.

**Theorem 1.** Suppose that

```math
\lim_{p\to\infty}p\limsup_N
N^{-1}\#\{w\in W:p\mid w\}=0.
```

Suppose also that a set $`\mathcal D`$ of primes eventually dividing
every coefficient of $`v_N`$ at each fixed prime satisfies

```math
\limsup_{x\to\infty}
  \frac{\sum_{p\le x,\ p\in\mathcal D}1/p}{\log\log x}>0.
```

Then in every joint limiting law with converging means,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{1}
```

An example of the divisibility bounds is a limiting proportion at most
$`1/(p\log\log p)`$ at every sufficiently large prime, with $`\mathcal D`$
containing every hundredth prime in increasing order. There is no
upper bound on the exponent at the exceptional labels.

We use no assumption on shared centers or lower bound on pair heights.
This addresses [(5) in the mixed subcover setup](../mixed-subcover/setup.md#2-counts-and-conditioning).
The [large common divisor estimate](../prime-switch/README.md) can allow
far more exceptional labels given a stronger divisibility hypothesis on
the progression. The present argument gives no general mixed formula
or estimate for the sparse third factorial moment.

## 2. The general estimate

Let $`\mathcal P`$ be a set of primes and let $`\mathcal D\subseteq\mathcal P`$.
For each $`p\in\mathcal P`$ fix a nonnegative integer $`r_p`$ and use
nonnegative integers $`k_{N,p}`$ allowed to vary with $`N`$. Require

```math
\begin{split}
\#\{w\in W:\nu_p(w)<k_{N,p}-r_p\}&=o_p(N),\\
\delta_p&=\limsup_N N^{-1}
\#\{w\in W:\nu_p(w)<k_{N,p}\}.
\end{split} \tag{2}
```

At each $`p\in\mathcal D`$ require $`p^{k_{N,p}+1}`$ to divide all the
coefficients of $`v_N`$ eventually.

**Theorem 2.** For every fixed $`0<\nu<2\log2-1`$ there is a constant
$`\eta>0`$ such that (1) holds under the following conditions. Along a
common sequence $`x\to\infty`$, with $`L=\log\log x`$, require

```math
\begin{split}
\sum_{\substack{p\in\mathcal P\\p\le x}}\frac1p+
  (2\log2-1)\sum_{\substack{p\in\mathcal D\\p\le x}}\frac1p
&\ge (1+\nu)L ,\\
\sum_{\substack{p\in\mathcal P\\p\le x}}\frac{\delta_p}{p}
&=o(L).
\end{split} \tag{3}
```

For $`w\in W`$ put $`b_x(w)=\#\{p\in\mathcal P:p\le x,\ \nu_p(w)>k_{N,p}\}`$.
Use the same sequence to require

```math
\lim_{x\to\infty}\limsup_N
N^{-1}\#\{w\in W:b_x(w)>\eta L\}=0. \tag{4}
```

Thus the upper exceptions are counted at a typical label.
The hypotheses can hold in approximation, with deletion of at most
$`\epsilon N`$ sparse labels on a further subsequence of every subsequence
for each fixed $`\epsilon>0`$, using the original election for (1). The
conclusion also holds with the election within a structural selection
on finitely many layers if each layer meets the hypotheses.

Theorem 1 follows with all primes in $`\mathcal P`$, $`k_{N,p}=r_p=0`$
and a small $`\nu>0`$. Indeed along any sequence $`x\to\infty`$ the upper
limiting mean of $`b_x`$ in units of $`N`$ is $`o(L)`$ by summation, so
(4) follows by Markov's inequality.

## 3. Proof of Theorem 2

Assume the hypotheses directly and use first fixed intervals on
sublists, with a bit selection on the progression. We retain the
contraction and disjoint real frequency bands from
[the concentrated valuation argument](../prime-levels/README.md#3-proof).

* [The projections](blocks.md) give local factors indexed by
  nonnegative integers. At each sparse label only $`\eta L`$ of these
  indices can be positive. On a prime dividing the normalized
  progression value, we isolate a two-dimensional space recording
  two projection outcomes. Their joint probability at index zero
  is $`2/p+O(1/p^2)`$.
* [The exponential estimates](moments.md) control tensor products
  compressed to the allowed number of positive indices. This
  permits a loss of $`\exp(O(\eta\log(2/\eta))L)`$ in estimates of
  positive quadratic forms. In the two-dimensional coordinates
  all but $`\delta L`$ outcomes can be tested along a prescribed
  direction at small norm cost.
* [Summing the intervals](angles.md) bounds the total pairing for
  disjoint real frequency bands. The coefficient in (3) leaves room
  for both the exponential loss and the possible changes of
  direction. Thus the pairing vanishes.

Now [the real tests](../marked-annuli/profiles.md#3-the-real-tests)
give invariance of the original pairing under simultaneous normalized
real dilation. The [physical bound](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables)
sends the pairing to zero as the dilation grows. As in
[the finish of the concentrated case](../prime-levels/README.md#3-proof),
the centered bit and the one-line conditional mean remove constant
and single terms. The common-center subtraction leaves the desired
pair with mean $`m_1m_2`$ given the ordinary data. This proves (1) on
the fixed selections.

For the remaining assertions apply
[the final passage for marked progressions](../marked-annuli/README.md#2-proof).
It uses the proved identity for arbitrary deterministic sublists
and any fixed divisibility on the structural numerator. In particular
these tests handle the proportional competitors in a structural
election, while deletion of $`\epsilon N`$ sparse labels costs
$`O(\sqrt\epsilon)`$ in the conditional pair before integration against
the ordinary enclosing progression count. This proves the theorem.


## 4. Finite checks

Run [the exact tests](check.py) with Python 3.10 or later, assertions
enabled.

~~~sh
python3 -IB check.py
~~~

The script tests 256,275 local centers with 160,480 retained winners,
112 local projections on 725,032 sites, 1,500 damped matrix bounds and
9,375 orientation comparisons. These checks are independent of the
limiting arguments.

OpenAI Codex and collaborating AI agents developed this argument and
the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
