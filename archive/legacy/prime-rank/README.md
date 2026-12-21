# How many primes can a finite set of coordinates detect?

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A random finite mark is Haar in each environment. When one restricts it to a residue, the other observed coordinates of the sample change by invertible affine maps, and the new environment has the original distribution. We prove an exact bound on how many primes can have any statistical dependence on those observed coordinates. There is no loss for small probabilities or weak dependences.

## 1. The theorem

Use a finite set $`A`$ of places of $`\mathbb Q`$, allowing the real place. Write

```math
V=\prod_{v\in A} \mathbb Q_v^{r_v},
  \qquad D=\sum_{v\in A}r_v.
```

An environment specifies a probability law $`\mu`$ of $`(X,Y)`$ on $`V\times\widehat{\mathbb Z}`$. Its $`X`$ marginal is absolutely continuous for product Haar measure, and its $`Y`$ marginal is Haar probability. Write $`Y_d=Y\bmod d`$. Use a probability distribution of environments with this property for every positive integer $`d`$.

* Choose $`j\bmod d`$ uniformly. Under conditioning on $`Y_d=j`$, replace $`Y`$ by $`(Y-j)/d`$ and $`X_v`$ by $`G_vX_v+b_v`$ with $`G_v`$ invertible over $`\mathbb Q_v`$. The resulting law has the original distribution of environments.

Here affine maps may depend on the environment and on the chosen residue and use extra randomness. For this proof, it suffices that all bounded measurable statistics invariant under these changes of coordinates on $`X`$ have the same expectation before and after projection.

Call a prime $`p`$ **visible** in the environment if for some $`a\ge1`$ the label $`Y_{p^a}`$ and $`X`$ are dependent in $`\mu`$.

**Theorem 1.** Almost surely at most $`D`$ primes are visible.

In fact almost surely, simultaneously for every finite list $`m_1,\ldots,m_k>1`$ of pairwise coprime integers, there is a nested list of linear observations

```math
Z_0,\ldots,Z_k \tag{1}
```

of $`X`$, with $`Z_0`$ empty. Each adds finitely many linear forms at the individual places to its predecessor. Put $`M_i=m_1\cdots m_i`$. For every $`i`$ the observations have the following properties within $`\mu`$.

1. The conditional probabilities of $`Y_{M_i}`$ given $`X`$ are measurable in $`Z_i`$.
2. The joint law of $`(Z_i,Y_{M_i})`$ is unchanged upon conditioning on any $`Y_d=j`$ with $`(d,M_i)=1`$. This assertion uses the original coordinates.

Thus $`Y_{m_i}`$ is independent of $`Z_{i-1}`$. If it is dependent on $`X`$, at least one local rank must increase at step $`i`$, by property 1. The total rank is at most $`D`$. Applying this to arbitrary finite lists of powers of different primes proves the first assertion from the second.

## 2. Application

In [the hidden coordinate model](../prime-hidden/README.md#2-the-result) of a positive tight real class, consider one of its cosets of rate $`c>0`$, with rational direction space of dimension $`r`$. A typical point in that coset has location $`y`$ of density $`f`$ in $`\mathbb R^{r-1}\times\mathbb A_f^r`$ and finite mark $`Y=F(y)`$. Restricting to a residue modulo $`d`$ sends locations to $`y/d`$ up to translation and changes of bases, preserving the environment law in the sense above. These changes are affine at each individual place. Take as $`X`$ just the coordinates at $`A`$. The marginal is absolutely continuous by the product decomposition of Haar measure. All hypotheses follow from [the residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues), working at fixed $`r`$.

Consequently, in almost every such environment the entire real hidden observation can detect at most $`r-1`$ primes. At any individual finite place it is at most $`r`$. More generally, any set of $`k`$ finite places together with the real place detects at most $`kr+r-1`$ primes, including primes detectable only through a joint observation. This count alone does not specify the visible primes.

## 3. Proof outline

We use [a Fourier selection argument](selection.md). Given a list of observations, subtract the conditional probability of each label given these observations from the corresponding indicator. When this difference is still detectable in $`X`$, a maximizing Fourier coefficient gives an additional direction. The distribution of all the selected linear observations jointly with the labels is preserved exactly under all remaining residue restrictions. We prove this by a further maximization using a countable collection of Fourier coefficients. The [iteration](iteration.md) keeps compact families of maximizing directions and fixes their local ranks at each step.

## 4. Finite checks

Run [the diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

Over three-dimensional binary vectors the script performs 8,232 primary Fourier tests including 846 maximizing equality cases, and 8,232 tests of the joint moments including 6,321 equality cases. It recovers 16 images from the Fourier moduli of 512 maps and checks 10,752 affine character changes. These tests concern the finite identities. The local-field compactness and the iteration require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
