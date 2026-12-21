# Which recurring sites must other observations locate?

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a minimizing all-prime cover of mean at most two, every recurring block must have positions that can be located from its complement in a countable list. We give a spectral criterion for this visibility. We also prove that two queries about recurring points leave the residual intensity unchanged if either queried site is invisible to the residual process. The latter result uses a dilation theorem with a displacement on the output space.

## 1. The visibility requirement

Use the [all-prime process](../prime-decoding/README.md#1-setting) with product factorial pairs and the [full extension](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) on $`G=\mathbb R\times\mathbb A_f`$. This extension allows poles in the finite coordinates. In real ergodic components the points with recurring real gaps form positive-rate classes. These split into cosets of finite-dimensional rational spaces, and the classes are grouped into [linked blocks](../prime-decoding/setting.md#1-the-component-data). Use the [ordered marking](phases.md#2-ordering-on-the-full-extension) of the cosets and include the real component in the observation.

**Theorem 1.** Take a law of minimum mean for the [covering problem on a fixed nonempty compact speed set](../prime-removal/README.md#1-result). Suppose its mean is at most two. Almost surely for **every** block present, some coset in the block has its position list visible to the entire remaining process outside that block. More precisely the real eigenfrequency group of the remaining observation meets the frequency space of the coset's lattice phase in full rational rank. The list includes the finite coordinates. The eigenfrequency group here uses all square integrable observations, including nonlinear ones.

The [phase dichotomy](phases.md) applies even without coverage, to any affine-invariant observation including the real component. For each coset the frequency intersection either has full rank or is zero. In the former case finitely many characters already give a countable list of times. In the latter the first intensity of the coset, with all marks, remains unchanged after observation. A [deletion argument](deletion.md) proves Theorem 1 by treating the case in which every coset of the block is invisible. This works even for a block of mean weight one.


## 2. Two candidate queries

Here the observation of interest is the full nonrecurring process $`Z`$, with or without the component. Take the candidates for recurring points given by the atoms of the conditional intensity on the real Kronecker factor. At each candidate site the query learns whether it is occupied and, if so, its extra mark. A site is invisible if it is outside the countable lists of atoms predicted for the candidate carriers by the stated observation, as defined in [Visible sites](visible.md#1-candidate-positions-visible-from-the-residual).

**Theorem 2.** Take the [enlarged factor](../prime-pairwise/README.md#1-application-to-covering) which gives conditional pairwise independence of the queries and preserves the conditional first intensity of $`Z`$. Given this factor and the answers at any two distinct sites, this intensity stays unchanged whenever at least one of the sites is invisible. There is a [necessary inequality after both candidates fail](visible.md#4-a-covering-test-after-two-failures). Its correction uses only possible dependent triples with the prescribed prime agreements.

The proof takes the law seen from an invisible candidate. Its projection on the residual process is obtained by a bounded invariant weighting, so the linear residual count map is bounded in mean square. In fact [closability alone](twomarks.md#1-rooted-counts), with finite local second moments, suffices for the query result from such a root. Under this latter criterion [the excess in the pair measure](mixed.md) of residual points seen from a carrier root is nonnegative and concentrated on triples with shared prime agreements. Almost surely each residual pair can participate with at most one carrier site in these triples.

These assertions do not show that the visible case is impossible or that the rooted criterion holds at every visible site. The general all-prime covering problem remains open.


## 3. The operator result

On all of $`L^2(G)`$ the [frequency lemma](frequencies.md) recovers both the real Mellin frequency and the finite unit character from the joint spectral coordinates of the prime dilations. This extends [the radial spectral result](../dilation-groups/spectral.md). The detection rule is unchanged under modifications at finitely many primes and transforms exactly under the two types of twists.

**Theorem 3.** Suppose an output space $`W`$ with a measure preserving action of positive rational dilations has a displacement $`d:W\to G`$ with $`d(qw)=q d(w)`$ and image measure bounded by a constant times Haar. A closed operator intertwining rational dilations from $`L^2(G)`$ to $`L^2(W)`$ obeys the [norm identity (4)](coordinate.md#1-the-statement) under real rescaling alone. In particular a closable intertwiner with bounded integral kernel, on the test domain there, vanishes.

The output may contain arbitrarily distributed additional data. The proof derives Weyl commutation relations between a spectral operator on that output and multipliers of the displacement coordinate. It uses no translation hypothesis.


## 4. Finite checks

Run [the diagnostics](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

They verify 50 unit character periods, 160,200 twists and 4,450 local powers, 36,099 Weyl relations and 2,469 norm tests, 40 agreement laws and 57,789 difference tests, 490,313 finite covering laws with 359 passing the finite assumptions, 321,904 phase differences and 45,072 segment tests with 204 endpoint costs. The checks illustrate finite computations. The spectral and probabilistic arguments require independent proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
