# Label information in ordinary prime covers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In a minimizing cover the ordered list of an arbitrarily sparse positive fraction of the labels and lengths determines the exact set of profinite labels of **all** points. We also prove a quantitative result for ordinary time translations. For every large modulus $`d`$ the entropy rate of the labels modulo $`d`$ is sublinear in $`\log d`$. The observation can include their order and their unit time bins. These results use no observations outside the original process.

## 1. Setting

Use the [ordinary setting](../prime-recall/README.md#1-setting). Thus $`X`$ is a stationary point process

```math
(s_i,\lambda_i,\ell_i)\in
\mathbb R\times K\times [a,b],
  \qquad K=\widehat{\mathbb Z},\qquad 0<a\le b<\infty.
```

Its intensity is $`ds\,d\lambda\,\nu(d\ell)`$ with Haar probability on $`K`$ and $`0<c=\nu([a,b])<\infty`$, and the factorial pair intensity is the product square. For every positive integer $`d`$ and $`0\le j<d`$ the original law results from retaining just $`\lambda_i\equiv j\bmod d`$ and applying

```math
(s_i,\lambda_i,\ell_i)\mapsto
(s_i/d,(\lambda_i-j)/d,\ell_i).
```

This property for primes suffices by composition.

Assume the closed intervals of lengths $`\ell_i`$ centered at $`s_i`$ cover the real line almost surely. Thus for each residue modulo $`d`$ its points cover with lengths $`d\ell_i`$ at the original times.

## 2. Results

Use the following rule as in [the witness tiers](../prime-pole/tiers.md#2-tiers-of-witnesses), here in the ordinary process. At step $`k=1,2,\ldots`$ look at every time in every residue cover. Whenever exactly $`k`$ points cover that time and none has been assigned at an earlier step, assign them all to tier $`k`$. Use all witnesses simultaneously, counting the contributors in the full process throughout. Write $`Y`$ for the union of these tiers.

**Theorem 1.** The equivariant selection $`Y`$ covers. If each point of $`X`$ is independently disclosed with probability $`\theta\in(0,1]`$, the sequence of disclosed $`(\lambda_i,\ell_i)`$ in time order determines almost surely the exact sets of labels of the individual tiers of $`Y`$. An unknown finite shift of the index origin is allowed.

**Theorem 2.** For an integer $`d\ge2`$ take the partition $`P_d`$ observing in $`[0,1)`$ the ordered list of $`\lambda\bmod d`$ of all points of $`Y`$ there. Write

```math
h(P_d)=\lim_{n\to\infty}\frac1n
H\bigg(\bigvee_{j=0}^{n-1}T^{-j}P_d\bigg)
```

for its Shannon entropy rate, where $`T`$ subtracts one from all times. Then

```math
h(P_d)=o(\log d). \tag{1}
```

There are no restrictions on the factorization of $`d`$. The same holds with any fixed finite marks recorded as well, or with any jointly stationary sublist of $`Y`$. These rates exist by subadditivity and the finite one-site entropy. Indeed the count in a unit interval has finite entropy by comparison with a geometric law at the same mean, and recording a finite alphabet costs at most its log size per point.

For **any minimizing law** on a given compact allowed length set, we have $`Y=X`$ almost surely. In particular both theorems hold for the full process in that case. Here the minimum is for the mean $`m=\int\ell\,d\nu`$ among laws in §1 with this allowed set and arbitrary $`\nu`$. Existence whenever the class is nonempty follows from [the attainment theorem](../prime-removal/consequences.md#1-a-minimizing-process), under the change to speeds $`2/\ell`$.

The conclusion (1) controls the information in increasing profinite resolution. It does not bound the entropy rate at increasingly fine real-time resolution. The [one-prime result](../prime-pole/README.md#3-a-covering-selection) controls a different action on an enlarged process.

## 3. Proof guide

* [Ordinary tiers](tiers.md) extends the [active-label theorem](../prime-recall/README.md) to the union of all tiers.
* [An arbitrary modulus](modulus.md) tests for the same undisclosed point at successive scales. In the final test we force a projection modulo $`d`$ first, guaranteeing the correct final digit even when $`d`$ has a very rare prime or an arbitrarily large prime power.
* [The entropy estimate](rate.md) bounds the information needed to name the label inside a small list of alternatives. The same alternative must account for the entire sequence of tests.

## 4. Checks

Run the [finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests cover 5,670 successive residue projections, 6,902 forced agreements, 2,160 subset avoidance estimates, 332,472 checks of distinct integers with a prescribed agreement bound, 1,152 covered and 1,162 extra contributions after rounding, and 1,440 candidate list encodings. They check finite steps in the proofs. The limiting comparisons and the entropy argument require independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
