# Rare upper valuation classes at a triple of returns

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a prime, two labels can both have higher valuation than the third. When both labels are in a sufficiently rare upper valuation class, we show that such a prime cannot be large, up to a range depending on the common displacement. No height bound on the labels is needed. There is also a weaker result without the class hypothesis that compares all prime scales at once.

## 1. The results

Use a list $`V`$ of at most $`CN`$ distinct positive integers, with $`C,T>0`$ fixed and $`N\to\infty`$. For uniform $`t`$ modulo one, a hit at width $`s`$ means

```math
|vt-n_v|\le s/N,\qquad v\in V,\ n_v\in\mathbb Z.
```

Use real lifts and call $`n_v/v`$ its center. The statements below concern width $`T`$. For three hits $`x,y,z`$ at different centers define

```math
D_{xy}=\frac{x n_y-y n_x}{(x,y)},\qquad
d=(D_{xy},D_{yz},D_{zx}),\qquad u=\frac{(x,y)}{(x,y,z)},
```

using parentheses for positive gcd. Write $`P^+(d)`$ for the largest prime factor of $`d`$, using one if there is none. Put $`\nu_p(v)`$ for the valuation at a prime $`p`$.

**Theorem 1.** For arbitrary $`P_N,H_N\to\infty`$ and fixed $`\eta>0`$, in probability,

```math
\max_{\substack{x,y,z\text{ as above}\\P^+(d)\ge H_N}}
\ \sum_{\substack{p\mid u\\p\ge P_N}}p^{-\eta}
  \longrightarrow0. \tag{1}
```

Use zero for empty maxima. Here and below sums and counts over primes use distinct primes.

Thus the subpower count in [GCD Digits](../gcd-digits/README.md#1-a-count-at-any-height) extends simultaneously to all sufficiently large cutoffs, however far above $`d`$. Indeed for $`V_0\ge P_N`$, the contribution of primes in $`[\sqrt {V_0},V_0]`$ is $`o(V_0^\eta)`$ in number uniformly by (1) at cutoff $`\sqrt {P_N}`$. For a count through $`V_0`$ one can instead apply (1) from $`P_N^{\min(\eta/2,1/2)}`$, since the smaller primes are then trivially negligible.

For the stronger result fix $`0<a\le1/2`$ and $`\kappa>1-2a`$. Let $`X,Y\subseteq V`$. For each prime $`p`$ choose a positive integer $`e_p`$ with

```math
\begin{aligned}
  X_p&=\{x\in X:\nu_p(x)\ge e_p\},\qquad
    Y_p=\{y\in Y:\nu_p(y)\ge e_p\},\\
  &\hspace{8mm}|X_p|,\ |Y_p|\ \le Np^{-a}.
\end{aligned} \tag{2}
```

**Theorem 2.** For every $`P_N\to\infty`$ the probability tends to zero that there is even one triple as above and one prime with

```math
p\ge P_N,\quad p\mid u,\quad
x\in X_p,\quad y\in Y_p,\qquad P^+(d)\ge p^\kappa. \tag{3}
```

The valuation of $`z`$ may exceed $`e_p`$. It need only be below both anchor levels.

In particular take $`X=Y=V`$ and the least possible threshold at each prime. For $`p\mid u`$, membership of the two anchors then says exactly that **at most $`Np^{-a}`$ labels in the full list have valuation at least the smaller anchor level**. All six orientations may be tested together.

The results leave open the case of dense upper classes. They do not prove the single-grid statement or the Lonely Runner conjecture.

## 2. Main steps

* [Activations](activations.md) gives the weighted form of GCD Digits and the criterion on conditional probabilities that we need.
* [Changing widths](widths.md) records two changes of variables, including which labels have bounded ranks after a change.
* [Counts on reduced rows](keys.md) examines a list of primes specified at the row of one anchor. Any sufficiently large qualifying prime in this list requires many repetitions of the denominator obtained on dividing by a prime.
* [Restricting the lists](lists.md) iterates the last step until the repetitions are numerous relative to the possible list size.
* [Choosing a smaller width](scale.md) and [the last count](images.md) use the small list of possible denominators with high multiplicity. At the new width a prime in the list at one anchor usually has that anchor strictly above both of the other labels. Dividing this anchor is then possible with little ambiguity.

## 3. Finite checks

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) tests 1,297 activation systems including a certain singleton and checks 18,483 nested probabilities. Its lists have 3,311 records at 650 keys, 571 repeated, with 1,327 adjusted records and 821 one-step and 2,407 two-step division tests.

For 459 choices of levels, labels, digits and numerators, it tests 5,463 translated branches of (6). There are 4,737 individual denominator increases among the tested cases. On 2,916 broadening branches, 1,827 keep a full denominator and 585 lose exactly the required factor. It checks 630 pairs of different digits giving different centers. Finally 18,200 tests of the inequalities in (16) and (22) include 350 upper endpoints and 9,275 on the first branch of the formula for $`\theta`$, with the mean term giving the larger of the two exponent bounds in every case. The diagnostics do not prove the asymptotic assertions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
