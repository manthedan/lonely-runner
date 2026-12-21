# Sparse winner pairs and a selected progression with many common prime divisors

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

This note removes the bounded-group hypothesis in [the earlier mixed third moment](../marked-completion/README.md) at all prime exponents. All shared centers in the sparse list are allowed. The argument uses the signs of the projections of a prime-adic annulus and a tensor estimate with unequal weights on the two sides.

## 1. Theorem

Take $`W=W_N`$ of at most $`N`$ distinct positive integer speeds, bounded by a fixed power of $`N`$, with additive energy $`o(N^3)`$. At each center $`n/w`$ elect the least speed of $`W`$ having that center. Use the count $`X_I`$ of elected hits with

```math
N(wt-n)\in I_w
```

for arbitrary intervals $`I_w`$ in a fixed bounded range, allowing empty intervals. Write $`m_I`$ for the limiting mean and $`Y_{I,J}=X_I X_J-X_{I\cap J}`$ for the ordered count on distinct centers. Take uniform time on the period $`N!`$ and work in joint limiting laws.

Use a presentation of [the conditional single mean with two lines](../free-colors/README.md#1-substitution-lemma) in horizontal dimension $`d\ge2`$, with polynomial speed bounds on fixed windows. In one fixed layer write $`v_N(j)=s_N j+h_N`$ for the speed at original horizontal index $`j`$, with integral coefficients. Assume there is a set of primes $`\mathcal P`$ such that

```math
\limsup_{x\to\infty}\frac{\sum_{p\le x,\ p\in\mathcal P}1/p}
{\log\log x}=1.
```

For each $`p\in\mathcal P`$ fix a positive integer $`a_p`$ and assume $`p^{a_p}`$ divides every coefficient of $`v_N`$ eventually. On the sparse list suppose

```math
\lim_{\substack{p\to\infty\\p\in\mathcal P}}
  \limsup_{N\to\infty}\frac1N\#\{w\in W:p^{a_p}\mid w\}=0.
\tag{1}
```

These comparisons may hold in approximation. For each $`\epsilon>0`$ one may pass to a further subsequence of every subsequence and discard at most $`\epsilon N`$ sparse labels, with $`\mathcal P`$ depending on the choice. The desired counts keep the original election.

Take $`T_f`$ to be a raw count on any selection of the positive labels in a fixed horizontal window of the layer, with bounded deterministic horizontal weights and arbitrary uniformly bounded scaled error intervals. A fixed divisibility $`m\mid n`$ on its numerator is allowed.

**Theorem.** Under these hypotheses, in every joint limiting law,

```math
\mathbb E[Y_{I,J}T_f]=m_I m_J\,\mathbb E T_f.
```

This also holds for a count using the election within a selection in finitely many layers of one presentation, if each layer satisfies the hypotheses.

For example, one can multiply a progression by a growing primorial and take a sparse list with limiting divisibility densities $`O(1/p)`$, without imposing any partition of its shared rational centers. The theorem needs no lower bound on reduced pair heights. It gives an instance of (5) of [the mixed subcover setup](../mixed-subcover/setup.md#2-counts-and-conditioning). It leaves unrestricted prime profiles and the sparse cubic inequality separate.

## 2. Proof

* [Incidence](incidence.md) subtracts the common-center kernel from a conditional covariance and bounds the resulting form by two. All affine copies are represented by limiting Gram matrices.
* [Profiles](profiles.md) reduces a failure to two sublists where at each indicated large prime a common exponent $`e_p<a_p`$ occurs outside a proportion $`O(1/p)`$ of either list. The remaining task is independence of disjoint bands in one real logarithmic frequency.
* [Symbols](symbols.md) proves a tensor estimate with decay exponent $`\sqrt2-3/2<0`$ on these bands. [Annuli](annuli.md) realizes the matrices by local prime projections after inserting designated terms. The indices carry arbitrary multiplicity and may be unbounded.
* [Realization](realization.md) transfers these calculations to the limiting Gram spaces of the actual counts. Translation averages at the typical exponents handle all smaller valuations simultaneously. [Insertion bounds](insertions.md) shows that the changes cost $`o(1)`$, including simultaneous dilations that enlarge the real error windows.

Here is the last step. First impose (1) directly. The vanishing of the form (14) proved in [Insertion bounds §4](insertions.md#4-summation) applies to two sparse error intervals constant within the respective sublists, with a common finite factor $`1_{m\widehat{\mathbb Z}}(l)`$ and a fixed vertical interval. In that expression, the two terms with a single sparse count have zero contribution by [the single mean with a line color](../free-colors/README.md#1-substitution-lemma), conditioning first on the ordinary data with the column chosen. The constant term vanishes by the definition of $`\bar r`$. The remaining difference $`X_I X_J-S_{I,J}`$ is exactly $`Y_{I,J}`$, since the election is common. Its conditional mean before observing $`r`$ is $`m_I m_J`$ by the same conditional theorem. Hence the desired formula follows on integrating over all columns, with $`r`$ recording the selection.

Use linearity for bounded horizontal weights. Arbitrary intervals follow by fixed mesh approximation from inside and outside on all three lists. In each sparse position one splits into fixed sublists for each mesh, retaining the election. Single mean errors are $`O(\text{mesh})`$ by the raw label count and bounded size of the structural window. All products are dominated in the limiting law by the unmarked ordinary full window times the enclosing sparse pair, which is integrable by its conditional mean and the single-column intensity. Thus the bounding inequalities in joint extractions give the theorem.

For the election among structural labels use [the passage to line winners](../step-separation/moments.md#3-structural-winners). At a candidate with a smaller rational multiple $`a/b`$ in lowest terms, the availability of that competitor on its line is a deterministic horizontal selection together with $`b\mid n`$ at the candidate. Excluding finitely many such competitors uses the raw formula with least common multiples by inclusion-exclusion. Common centers at independent columns disappear in the limiting law. Domination by the unmarked bounding windows as above gives the identity on exhaustion.

Finally the [deletion estimate](../relative-allocation/application.md#4-the-mixed-identity) applies to the approximation version. A changed sparse hit is witnessed by a removed original winner at the enclosing radius. The enclosing count on the removed labels has conditional second moment $`O(\epsilon)`$ given the ordinary data, by comparison with its fresh election. Thus the conditional $`L^1`$ change in each sparse pair is $`O(\sqrt\epsilon)`$ by Cauchy–Schwarz. Multiply by the ordinary full structural count and integrate, then send $`\epsilon`$ to zero.

## 3. Finite checks

Run the following with Python 3.10 or later and assertions enabled.

* [The local symbol check](check_symbols.py) tests the two matrix expansions at rational parameters and the exponent margin.
* [The shell check](check_shells.py) tests the two prime projection formulas and the exact election after changing one or more shells.
* [The exponent check](check_baselines.py) tests the election after changing a shell at a higher power and the order of projection and replacement on finite residue classes.

The proofs of the Hilbert space passages and the estimates are independent of these checks.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
