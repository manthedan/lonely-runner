# A marked return with growing intervals of multipliers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We extend [the marked incidence pair formula](../marked-fiber/README.md) to groups of the form $`b[1,L]`$ with $`L`$ tending to infinity. The shared centers in one such group have two distinct logarithmic scales. Both can give large Fourier sums at the same detection threshold. Our proof only has to identify a finite character common to the two scales. A mixed moment formula then identifies the conditional covariance.

## 1. Statement

Use the sparse list $`W`$ and observations $`Z`$ of [the marked incidence theorem](../marked-fiber/README.md#1-statement), including its [extension to affine layers and polynomial observations](../marked-fiber/extended.md). Explicitly $`W`$ consists of at most $`N`$ distinct polynomially bounded positive integer speeds with $`E_+(W)=o(N^3)`$, and outside $`o(N^2)`$ pairs

```math
\frac{\max(v,w)}{\gcd(v,w)}\ge N^{\mu-o(1)},\qquad
\mu>b=2.702762943\ldots.
```

Here we use [the four-omission bound](../four-omissions/README.md#1-weighted-triples) with [its moment applications](../four-branches/README.md#2-applications). For a fixed observed layer $`k`$, including $`k=0`$, retain the hypothesis

```math
\sum_{\substack{p:\ s=0\bmod p\\h^T k=0\bmod p}}\frac1p<\infty
\tag{1}
```

on the profinite limiting horizontal row $`s`$ and offsets $`h`$ of the primary factor. Its horizontal dimension can be one. Use uniform time modulo $`N!`$.

Replace the bounded multiplier condition by a partition into groups $`b_i[1,L_i]`$ with positive integral bases and lengths, where $`\min_i L_i\to\infty`$. Require the same negligible cross-group loss as before,

```math
\frac1N\sum_{v\in W}\frac1v\#\{0\le n<v:\ \exists\,w<v
\text{ in another group with }v\mid nw\}=o(1). \tag{2}
```

Take two bounded error intervals $`I,J`$. At each center $`n/v`$ retain only the least speed giving that center. Let $`X_I`$ count winning hits with $`N(vt-n)\in I`$, and put

```math
Y_{I,J}=X_I X_J-X_{I\cap J},\qquad
m_I=\frac{|I|}{\zeta(2)}\lim_N\frac{|W|}N.
```

Use convergent subsequences. Choose a primitive extended column $`c`$ in the observed layer measurably from ordinary data. Reveal the limit $`r`$ of any compact-valued horizontal mark at this column, depending arbitrarily on its horizontal integer index.

**Theorem.** In every such joint limiting law,

```math
\mathbb E[Y_{I,J}\mid Z,c,r]=m_I m_J. \tag{3}
```

The formula also holds for error intervals that depend on a finite group type, a fixed finite interval partition of the normalized multiplier $`a/L_i`$ at $`v=b_i a`$, and finitely many truncated valuations of $`a`$. Use the actual limiting first moments in this case. No bounds on the lengths relative to the number of groups are needed beyond the stated assumptions.

## 2. Proof map

* [The group space](groups.md) computes the conditional Gram matrix using the two scales and the valuations at all primes.
* [The spectral test](spectrum.md) proves singularity and separates the finite characters. It also gives the correlation estimate for the orthogonal complement of the constant frame fiber.
* [The remaining coordinates](proof.md) reduces the covariance to a function of the marked position, horizontal data, vertical divisibilities and polynomial restriction to that line. All these are accessible to [the mixed moment with a single selection](../level-pairs/README.md#1-statements).

The argument does not identify the two real frequencies individually. In particular it does not need a simultaneous real dilation in the algebra of rational dilations.

## 3. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_groups.py
```

[The script](check_groups.py) compares direct elections with the denominator formula in 3,264 cases involving 688,176 matched centers. It checks 7,564 valuation shifts and 2,480 one-prime overlap identities including both infinite tails. These finite checks are independent of the asymptotic proof.
