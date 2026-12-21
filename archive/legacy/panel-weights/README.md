# Conditioning on units at many common primes

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a triple of hits, a large prime lost from the common displacement requires a substantial set of primes among the factors of a relative gcd. We allow a prescribed set of exceptions whose sum of prime reciprocals can tend to infinity. The proof biases the distribution of the numerator at these primes and then removes the bias at two different centers simultaneously.

## 1. Result

Take at most $`CN`$ distinct positive integer labels and a uniform time $`t`$ modulo one. Count a hit at $`x`$ when $`|xt-n_x|\le T/N`$ with integral numerator, using one lift. For three hits $`x,y,z`$ at different centers $`n_v/v`$, use

```math
\begin{aligned}
  G&=(x,y,z),& u&=(x,y)/G,& D_0&=\max(x,y,z)/G,\\
  D_{xy}&=(x n_y-y n_x)/(x,y),&
  d&=\gcd(D_{xy},D_{yz},D_{zx}),& f&=|D_{xy}|/d.
\end{aligned}
```

Here parentheses on integers denote gcd. Take the primitive integral normal $`(a,b,c)`$ of the two rows of labels and numerators with $`c>0`$, and put $`\lambda_*=[a:b]`$.

Fix $`C,T,A,\kappa>0`$ and $`0<\delta<1`$. Take $`P_N\to\infty`$. Write $`p`$ for the largest prime divisor of $`f`$ through $`d^{1-\delta}`$, using one if none exists. At each $`N`$ and for every $`x,y,\lambda_*`$ independently prescribe a set of primes $`\mathcal T`$ with

```math
\sum_{r\in\mathcal T,\ r\le V}\frac1r\le \theta\log\log V+O(1)
  \qquad(V\ge16), \tag{1}
```

where the additive constant is uniform. All prime sums and counts use distinct primes.

**Theorem 1.** There is an absolute $`\theta>0`$ such that, subject to (1), the probability of any triple as above with

```math
\begin{gathered}
D_0\le N^A,\qquad d\ge N^\kappa,\qquad p\ge P_N,\qquad
\sum_{r\in\mathcal T}\frac1r\le\tfrac14\log\log p,\\
\#\{r\mid u:\ r\notin\mathcal T,\ \log\log r\le h\}\le h/10
  \quad\text{for each integer }h\ge\log\log p
\end{gathered} \tag{2}
```

tends to zero.

In particular at a positive-mass obstruction, even after removing arbitrary prescribed exceptions satisfying the two harmonic bounds, the number of remaining factors must exceed a positive fraction of the log-log scale at some scale. The result allows the full set of primes in long ranges growing with that scale. For example fix small $`b>0`$, put $`H_*=\log\log P_N`$, and use the primes with log-log between $`(1-b)H_*`$ and $`H_*`$. By Mertens' estimate this works for every $`b<\min(\theta,1/4)`$. One may include any further prime sets of uniformly bounded reciprocal sum when there is slack in (2).

This complements [Divisor Scales](../divisor-scales/README.md#1-the-test). The present conclusion and that result have different hypotheses on the primes outside the prescribed set. Neither addresses unrestricted supports.

The statement also holds simultaneously over the six orientations, and for expectations of nonnegative scores on these triples when the total score is uniformly integrable, by truncation. It does not establish the single-grid conclusion.

## 2. Proof guide

* [A quantitative estimate](rate.md) bounds the exceptional events later used to return to ordinary measures.
* [Inputs](inputs.md) moves to unit numerators and records the resulting density. [Matching](repeated.md) estimates contributions with repeated direction, including a crossing at the partner prime.
* [Restoration](release.md) applies random shifts to a pair of inputs. [Recovery](recovery.md) controls the multiplicity by comparing current copies at one center and original copies elsewhere.
* [The conclusion](finish.md) uses an earlier block of primes at which two sources of agreement together exceed the available number of prime divisors.

## 3. Exact checks

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) tests 15,540 prefix densities over 60 deactivation steps and 21,156 branches. It checks 96,120 crossings including 38,448 with negative multiplier, with 3,960 successes and 32,040 inverse residue counts. At all 64,080 higher choices the required divisibility fails. The output test compares 2,280 residue weights after 30,248 activations and tests 181,488 shifts on the copies. It includes 19,464 activations with two eligible slots and 28 systems with a higher anchor. All 32,767 nonempty graphs on six primes test the two maxima, with 132,096 small-prime tests and 245,760 partners. Finally 46,656 cases test the inequality on center masses, 31 with equality. These diagnostics do not check the limiting estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
