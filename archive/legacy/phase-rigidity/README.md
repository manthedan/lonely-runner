# Nearly constant characters at a residual pair

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [digit bound](../phase-digits/README.md) gives a logarithmic list at a typical prime of agreement between two points. When the first point has no recurring real gap we can save every fixed power of the iterated logarithm in that bound. The improvement implies rigidity of the conditional singular measure under a sequence of characters.

## 1. Setting

Use the [joint phase experiment](../phase-joint/README.md#1-result) for a stationary all-prime process with product factorial pairs. Work on its ordered full extension, with fixed positive rate thresholds, fixed ranks, and a fixed finite list of cosets whose phases have independent Haar law in almost every real ergodic component. One coset suffices. Take ordered distinct pairs with first point in the residual process, meaning it has no recurring real gap. Count per unit of first time, in the ordinary finite cell $`K=\widehat{\mathbb Z}`$, on any fixed real gap window $`|s|\le R`$. The usual preserved selections of pairs are allowed.

Fix one of these cosets and write $`\Phi`$ for its phase at the first point. Retain as data $`z`$ the real ergodic component $`\omega`$, the first label $`j\in K`$, the displacement $`(s,a)\in\mathbb R\times K`$, optionally the two extra marks, and the phases of any of the other cosets. Write $`\nu`$ for the measure of the data. By [conditional phase transport](../phase-joint/tests.md#1-transport-with-additional-observations), the conditional law of $`\Phi`$ given $`z`$ is

```math
\nu_z=\alpha_z m_{\mathrm{Haar}}+\sigma_z, \tag{1}
```

where $`\sigma_z`$ is singular for Haar.

Use any measurable basis of the [intrinsic lattice](../phase-spans/lattice.md#1-an-ordinary-estimate-at-a-prime) $`\Gamma=\Gamma(\omega)`$ of rank $`r`$ to write phase representatives

```math
x=(x_\infty,x_f)\in [0,1)^r\times K^r.
```

For an agreement prime $`p`$, meaning $`a\in pK`$, take the [digit](../phase-digits/place.md#2-the-digit-at-a-pair)

```math
Y_p(x)=\gamma_p(x_l)\in\mathbb F_l.
```

Here $`l=l_p\in[p/2,2p]`$ is prime and $`\gamma_p`$ is a nonzero linear form modulo $`l`$. These choices depend only on $`\omega,p,j\bmod p`$, and we count a failure of the rule there as a failure in the assertions below.

## 2. Results

On $`d\nu(z)\,d\sigma_z(x)`$, normalized if nonzero, sample a uniform agreement prime $`p\le T`$. An empty set counts as a failure. Write $`\bar\sigma_z=\sigma_z/(1-\alpha_z)`$ on the data of positive singular mass.

**Theorem 1.** For every fixed $`A>0`$ and $`\epsilon>0`$ there is $`C<\infty`$ such that, except for probability of upper limit at most $`\epsilon`$ as $`T\to\infty`$, there is a list chosen from $`z,p`$ of size at most

```math
C\log p/(\log\log p)^A
```

containing the value $`Y_p(x)`$. We may discard all primes below 3.

**Theorem 2.** For every fixed $`A>0`$ and $`\eta>0`$ the following holds with probability tending to one. There are at least

```math
l\exp\big(-\log l/(\log\log l)^A\big)
```

nonzero rational rows $`w`$ of denominator exactly $`l`$ in the chosen basis, satisfying

```math
|w|_\infty\le \eta,\qquad
  \left|\int\chi_w\,d\bar\sigma_z\right|\ge1-\eta. \tag{2}
```

Here $`|w|_\infty`$ is the maximum absolute value of its real entries and $`\chi_w`$ is its character on the phase group. One can use distinct classes of rows modulo $`\mathbb Z^r`$.

In particular for almost every $`z`$,

```math
\sup_{w\ne0}|\widehat{\nu_z}(w)|=1-\alpha_z.
```

If the right side is positive, one may approach it along a sequence of characters with real rows tending to zero and distinct prime denominators. Up to scalar phases these characters converge to one in $`L^2(\bar\sigma_z)`$. The results still allow singular measures.

## 3. Proof guide

* [Exchange](exchange.md) substitutes a product of several primes for $`p`$. Each additional factor supplies another logarithmic sum. A loss of bounded multiplicity in this substitution is essential.
* [Multiplicity](multiplicity.md) rules out coincidences by testing the largest prime at which two products differ. All smaller factors together allow the logarithm of this prime to vary only in a short interval. We can exclude marked primes in such intervals by the [rare-prime test](../phase-spans/rarity.md#2-removing-a-small-reciprocal-sum).
* [Concentration](concentration.md) proves Theorem 1 by conditional Parseval and Theorem 2 by simultaneous approximation.

## 4. Checks

Run the [finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

They test 45,375 residue maps and weights on 1,365 target cells. On 699,840 choices of dual rows and products they check 646 equal pullbacks giving 742 new prime marks. The branching test checks all 65,535 nonempty families of binary strings of length four. Finally there are 2,025 Parseval identities checked by integral polynomials and 324 simultaneous approximation tests producing 24,806 nonzero row differences. These are finite checks of parts of the proof. They do not verify the probability limits.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
