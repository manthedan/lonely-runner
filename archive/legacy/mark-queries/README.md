# Observing all the recurring points

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In an all-prime process with product factorial pairs, separate the points having a recurring real gap from the others. Observing the entire first list preserves the conditional intensity of the remaining points given the real Kronecker factor. We prove this by comparing conditional entropies at two nearby scales. It applies also when the recurring points have positive entropy.

## 1. Statement for all-prime processes

Use the [ordinary setting](../prime-locality/recurrent.md#1-ordinary-process). On $`\mathbb R\times K`$ with $`K=\widehat{\mathbb Z}`$ take a real stationary simple marked process $`X`$ of finite positive intensity, with marks in a standard Borel space. Its first intensity is $`ds\,d\lambda\,\alpha(dx)`$ and its ordered distinct pair intensity is the product. Assume for each prime $`p`$ and residue $`0\le j<p`$ that keeping $`\lambda\equiv j\bmod p`$ and applying

```math
(s,\lambda,x)\mapsto(s/p,(\lambda-j)/p,x)
```

preserves its law. In each real ergodic component a nonzero atom in the displacement measure of the unmarked real times per unit length of roots is called a recurring real gap. Let $`Y`$ consist of points in such pairs, $`Z=X-Y`$, and take $`\mathcal K`$ to be the real Kronecker factor including the real component.

**Theorem 1.** As random measures including the extra marks,

```math
\mathbb E[Z\mid \mathcal K,Y]
  =\mathbb E[Z\mid \mathcal K]
  =ds\,d\lambda\,\alpha_Z(dx), \tag{1}
```

where $`\alpha_Z`$ is the component intensity measure on marks. Thus for every bounded observation of **all** of $`Y`$ the conditional mixed moment against a count in $`Z`$ factors given $`\mathcal K`$. Independence of the two lists is a stronger question.

This strengthens the [single-query result](../prime-locality/recurrent.md#3-querying-the-atoms). It also holds on the full extension used there. See [Application](application.md) for the passage to the ordinary law and the consequence for covering.

In particular, in any interval cover of mean at most two with lengths bounded above and bounded away from zero, the residual points alone contribute mean at least $`1+1/2048`$ in almost every component. [Corollary 3](application.md#2-consequence-for-a-cover) gives the uniform bound.

## 2. A carrier theorem

On $`G=\mathbb R\times\mathbb A_f`$ write $`dg`$ for Haar measure with $`[0,1]\times K`$ of volume one. Use a probability law with the symmetries of all translations and simultaneous dilations by positive rationals. These preserve $`dg`$. Take a standard Borel observation $`B`$ with the same actions, a simple point process $`C`$ determined by $`B`$ and a finite-alphabet state at each site of $`C`$. Write $`W`$ for this collection of states. All data transform equivariantly, with the states carried along. Let $`Z_0`$ be a nonnegative locally finite random measure on $`G`$ with the same symmetries. Assume

```math
\mathbb E[Z_0\mid B]=c_B\,dg \tag{2}
```

for a bounded nonnegative invariant function of $`B`$. For every rectangle $`D`$ given by a bounded real interval times a translate of $`q K`$ for positive rational $`q`$ assume

```math
\mathbb E C(D)^2\le C_0(|D|+|D|^2),\qquad
\mathbb E \left|Z_0(D)-c_B\operatorname{vol}(D)\right|^2\le C_0 |D|. \tag{3}
```

**Theorem 2.** Under these hypotheses $`\mathbb E[Z_0\mid B,W]=c_B\,dg`$. The result holds simultaneously for increasing carrier lists and refinements of the finite state alphabet by martingale convergence. There is no independence assumption among the states.

Theorem 2 is trivial on $`c_B=0`$ by nonnegativity. Restrict the law to any positive-probability event $`c_B\ge\epsilon`$, with $`\epsilon>0`$. The symmetries and (2) persist, and (3) holds with an enlarged constant. Use the restricted law as $`\mathbb P`$ throughout the proof.

## 3. Proof outline

* [Selection](selection.md) samples a point of $`Z_0`$ using its mass on a long interval. Its prime digits are jointly uniform given $`B`$. If the claimed intensity fails, observing the states on its residue modulo $`r`$ supplies at least order $`P/\log P`$ information about the digits for primes near $`P`$. Here $`r`$ is any one of many much smaller primes.
* [Comparison](comparison.md) adds these gains for a large constant times $`\log P`$ choices of $`r`$. Revealing all the digits costs only $`O(P)`$ information in total. The repeated use of sites in several residue classes has lower order cost. The remaining expense is controlled by the drop in the entropy per unit time over a polylogarithmic change of the length. Along a suitable sequence this drop is $`o(1/\log P)`$, which gives the contradiction.
* [Application](application.md) deduces Theorem 1 from Theorem 2.

## 4. Checks

Run [the finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 2,880 residue words, 14,400 lifted positions and 20,160 tests on the smaller residue. It compares the interval averages on 141,372 pairs with 36,652 output positions. A finite ternary model checks the chronological probability comparisons in multiplicative form with exact fractions on 18,900 state occurrences, including 3,780 repeated uses, in eight information comparisons. The coverage calculation uses 729 count triples and 65,536 possible sets of missed times. These checks test finite steps. The entropy limit and the process arguments use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
