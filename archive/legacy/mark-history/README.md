# Ordinary time entropy of the points with recurring gaps

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For the points with recurring real gaps we prove equality of two entropy rates. One uses integer shifts in real time and the other allows denominators at any one prime. In a law of minimum mean coverage, the entire recurring process has zero ordinary entropy. Observing an arbitrarily thin random sample of the full configuration in the remote past recovers that process, without identifying which sampled points have recurring gaps.

## 1. The two actions

Use the [stationary all-prime process](../prime-locality/recurrent.md#1-ordinary-process) on $`\mathbb R\times K`$, $`K=\widehat{\mathbb Z}`$, with extra marks in a standard Borel space. Thus the intensity is $`ds\,d\lambda\,\alpha(dx)`$ with Haar probability on $`K`$ and $`\alpha`$ finite. The ordered distinct pair intensity is its product square. At every prime $`p`$ and residue $`0\le i<p`$, keeping $`\lambda\equiv i\bmod p`$ and sending $`(s,\lambda)`$ to $`(s/p,(\lambda-i)/p)`$ preserves the law, keeping the extra marks. Use the entire marked process $`X`$. Write $`Y`$ for its points having some recurring real gap and $`Z`$ for the rest, retaining all marks. A real gap recurs when it is a nonzero atom of the real displacement measure per unit time in the real ergodic component.

Use the [full extension](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) after a common independent Haar shift in $`K`$. On

```math
G=\mathbb R\times\mathbb A_f
```

this is stationary under all translations and invariant under positive rational dilations. The choices $`Y,Z`$ are consistent on the nested regions of the extension. For a prime $`p`$ let $`X_p,Y_p`$ denote the extensions restricted to

```math
G_p=\mathbb R\times\mathbb Q_p
\times\prod_{\ell\ne p}\mathbb Z_\ell.
```

The acting group $`L_p=\mathbb Z[1/p]`$ translates the real and $`p`$-adic coordinates diagonally, leaving the others fixed. Write $`h_p`$ for entropy per site under this group and $`h`$ for entropy under ordinary integer shifts in real time. Use the [entropy conventions](../prime-entropy/entropy.md#1-rates) with the same choice of logarithms throughout. Infinite entropy is allowed.

**Theorem 1.** For every prime $`p`$,

```math
h(Y)=h_p(Y_p)\le h_p(X_p). \tag{1}
```

Assume further that the points carry closed covering intervals of lengths in a prescribed compact subset of $`(0,\infty)`$ and that their lengths are the extra marks. In a [minimizing ordinary law](../prime-pole/README.md#3-a-covering-selection) for the mean coverage with that allowed length set, $`h(Y)=0`$.

**Corollary 2.** In such a minimizing law independently disclose each point of $`X`$ with any fixed probability $`\theta>0`$, including its time, finite label and length. For every real cutoff, observing just the disclosed points before the cutoff determines the entire process $`Y`$ almost surely. The same holds with the future in place of the past.

## 2. The source of the entropy

Use the ordinary process, with no covering assumption. Write $`\mathcal K`$ for the real Kronecker factor, including the real ergodic component, and $`\Pi(X)`$ for the Pinsker factor of the real unit shift. The latter is the largest factor of zero entropy for that shift. The [candidate positions](../prime-pairwise/recurrent.md#1-setting-and-conclusion) are the atoms on positions of $`\mathbb E[Y\mid\mathcal K]`$. They are countable, with finite expected counts on bounded windows at any fixed positive atom threshold. Almost surely they include all $`Y`$ points. At each candidate $`a`$ let $`M_a`$ give the extra mark of the actual $`Y`$ point there, or a distinct absence symbol. Put

```math
P_a=\mathcal L(M_a\mid\Pi(X)),
  \qquad D=[0,1)\times K.
```

Use any measurable enumeration of the candidates from $`\mathcal K`$. Write $`H(P_a)`$ for the Shannon entropy of the law, defined for general marks as the supremum over finite partitions.

**Theorem 3.** Given $`\Pi(X)`$ all the $`M_a`$ are independent. Both the positions and the laws $`P_a`$ are known from $`\Pi(Y)`$, the unit-shift Pinsker factor of $`Y`$ alone. Moreover

```math
h(Y)=\mathbb E\sum_{a\in D} H(P_a),\qquad
\mathbb E[Z\mid Y]=\mathbb E[Z\mid\Pi(Y)]. \tag{2}
```

The last identity is for first intensities, including extra marks. The proof uses the [locality theorem for attached variables](../prime-locality/marks.md#1-hypotheses).

We also give an observation version for Corollary 2. In each real unit block independently apply the same observation channel to the exact configuration of $`X`$ in that block. Any channel distinguishing input probability laws suffices for the recovery. Even one noisy answer to a randomly selected yes-or-no test per block can achieve this if the test index is known.

The results do not show zero ordinary time entropy for the residual process or constant residual intensity given the zero entropy observations.

**Theorem 4.** For the entire ordinary process $`X`$, its entropy rate relative to the list of exact real times paired with their $`p`$-adic coordinates is at most $`h_p(X_p)`$. If $`h_p(X_p)=0`$, the same relative entropy vanishes even in the following version with times removed from both observations. Take the stationary sequence of labels and extra marks in chronological order under the Palm law, and give only the ordered $`p`$-adic coordinates as background. Here entropy is per point for the index shift.

## 3. Proof guide

* [Candidate marks](carriers.md) uses equality of entropy rates in the split into residue classes. For a general family of marks at sites known to a background, the conditional one-site laws given all the other marks have zero relative entropy. Given those laws and the background the marks are independent.
* [The recurring process](rates.md) identifies the site laws with the Pinsker predictions, proves (1)–(2) and passes back to the original process.
* [One prime given](staggered.md) uses staggered blocks to prove Theorem 4 even when the observation intervals at different residues do not align.
* [A remote history](remote.md) proves Corollary 2 and the channel version, with a corresponding result for predictions of individual marks.
* [Other observations at a root](roots.md) gives a variant of the independence argument with a residual point distinguished. It also describes the part of a rooted covariance that can be represented by a closed operator.

## 4. Checks

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

There are 363 product entropy checks, 1,089 residue words and 1,089 permutations. On 108 finite configurations with 24,497 sites the staggered blocks recover 21,550 letters from 197 choices of starting point. The remaining tests cover 484 one-variable and 58,564 joint thinning inversions, 456 priority orders with 1,698 increments and 2,394 orthogonality identities, and 44,100 residue pairs in each of two experiments. In the last comparison 27,648 independent pairs avoid a shared prime divisor, against 10,080 pairs formed with an integral ratio. These finite tests illustrate individual identities. The entropy limits and almost sure statements require the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
