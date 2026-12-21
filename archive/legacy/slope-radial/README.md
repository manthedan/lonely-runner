# Conditional sparse pairs from a lattice size bound

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We remove the remaining arithmetic hypothesis of [the conditional sparse pair theorem](../slope-large/README.md). In particular the speed and its winning numerator may have arbitrarily large common factors on a positive proportion of the hits. The main new ingredients are local counting at an active lattice length, averaging the two winner restrictions over simultaneous lifts, and an exact rational correction when only one dual coordinate is long.

## 1. Statement

Use the hypotheses of [the sparse tail criterion](../cusp-pairs/README.md#1-statement) without its tail condition (T). Thus $`W_N`$ consists of at most $`N`$ distinct positive integer speeds meeting every generalized arithmetic progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ elements uniformly for fixed bounds. At each center $`m/v`$ elect the least speed with that center. This election may use a given containing list.

For uniform $`t`$ modulo $`N!`$ and interval families $`I_v,J_v`$ in a fixed bounded range, count the ordered pairs $`Y_{I,J}`$ of winning hits in $`W_N`$ at distinct centers, with the corresponding errors $`N(vt-m)`$ in the given intervals. The intervals may vary with $`v,N`$. Take a joint limit with limiting means $`m_I,m_J`$ of the individual counts.

Observe the ordinary lattice factors, offsets and fixed principal levels from finitely or countably many pairwise noncomparable presentations as in the cited criterion, with bounded horizontal dimensions $`d\ge2`$. The underlying linear lattice at one factor is

```math
\{(B j,N((aB j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\}.
```

Here $`B`$ shrinks with determinant $`1/N`$, $`aB`$ is integral and the no-bounded-relation hypothesis includes the offsets. Write $`Z`$ for the limiting observations.

**Theorem 1.** Suppose $`W_N\subset[M/C_0,C_0 M]`$ with fixed $`C_0`$, where $`R_0=M/N\to\infty`$. For each factor assume

```math
\|a\|\ll M,\qquad R_0^{4+\epsilon}\|B\|\ll1 \tag{1}
```

for some fixed $`\epsilon>0`$, possibly depending on the factor. Then in every such joint limit

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{2}
```

In particular for a common interval the conditional variance of the winning count equals its mean.

**Theorem 2.** The same conclusion holds for arbitrary sparse lists under the following local condition. At each factor separately and on every subsequence, whenever $`M\ge\|a\|`$ and

```math
|W_N\cap[M/C_0,C_0 M]|\gg N
```

for fixed $`C_0`$, require (1) at that factor, with constants allowed to depend on the subsequence and range.

For example, if the finitely many factors in use have $`\|B\|\ll N^{-\lambda}`$ for some $`\lambda>0`$, (2) holds for every progression-sparse list with maximum speed $`O(N^{1+\theta})`$ and $`\theta<\lambda/4`$. A positive-proportion range must then have $`M\ll N^{1+\theta}`$. The theorems leave open the general case with larger speeds relative to the lattice sizes.

## 2. Proof of the comparable case

By [the linear witness reduction](../slope-palm/README.md#2-proof-of-the-theorems), it suffices to work at a single underlying linear factor and exclude the following event. Use the prime averages of [the witness argument](../cusp-pairs/witness.md#1-choice-of-blocks), taking $`N`$ to infinity first at each fixed block. At prime $`q`$ take ordered pairs at distinct centers with both winning errors after multiplication by $`q`$ in $`[-1,1]`$, with weight $`q^2`$. We must show vanishing weighted mass with a nonzero linear lattice point in any fixed compact box after multiplying its last coordinate by $`q`$. An upper bound for this event suffices under any of the further restrictions in that argument. The subsequent passage from the vanishing linear witness to offsets, levels, products and the varying intervals uses neither gcd assumption in the earlier reduction.

Make [the sparse deletion](../cusp-pairs/lift.md#1-setting), retaining all original winner masks. This preserves the joint limiting law. Apply [the local cuts](local.md) to each factor being tested separately. Orient the pairs as there, charging a factor two as both original orders are possible. In particular the first label $`v`$ has larger or equal active length $`L`$. Enlarge to [local (7)](local.md#3-pairs), retaining the election at both positions. All normalized bounds below include $`q^2`$. Fix a large translation parameter $`T`$.

Pass to the lattice $`\mathcal L(m)`$ at $`m/v`$ in [the signed count](lifts.md#1-the-signed-count). The change in the last coordinate is the bounded shear of [the centered-lattice identity](../slope-palm/anchor.md#1-the-centered-lattice). Choose $`\phi,\psi`$ at least one on a box containing the desired window after this shear, as in that argument. Their choice is independent of $`T`$.

We claim that, apart from omissions of arbitrarily small weighted mass, the upper limit of the weighted sum of the signed counts $`S(m)`$ is arbitrarily small. Use

```math
\mu=1/1000,\qquad \sigma=\mu/100,\qquad
\eta=1/(2048d),\qquad \tau=\min(\sigma\eta/1000,\epsilon/100).
```

Write $`\beta=(C_v,C_w)`$ with $`C_v=v/\gcd(v,aB)`$.

* When $`\beta\ge L^\tau`$, [averaging over the lifts](lifts.md) proves the claim by removing whole orbits of large mean partner count, then estimating the Fourier coefficients of the two winner restrictions. This is the only part requiring this additional omission.
* For $`\beta<L^\tau`$ use the [auxiliary mask and character expansion](phases.md). The mask comparison increases the weight after averaging over the digits it replaces, with small total excess. It thus suffices to prove an upper bound for the resulting signed sum since $`S(m)`$ is bounded below uniformly. Split the physical terms by the reduced ratios of the expansion. For each fixed nonzero vertical index $`u`$ the full horizontal sum is used.
* [Large ratios](high.md) proves vanishing at height $`H\ge L^\sigma`$ using a signed estimate. Its [affine fourth moment](affine.md) allows the divisor constraints from an arbitrary second winner mask. The same chapter proves a positive upper bound tending to zero when $`H<L^\sigma`$ but $`\delta\ge L^\mu`$, where $`\delta`$ is defined in [local (6)](local.md#3-pairs).
* [Small ratios](low.md) estimates the rest except when both the transverse side product and $`\delta`$ are small compared with $`H`$. The sum over numerator divisors has mean one in each prime coordinate, giving a bounded cost for most primes even under the four-term relation. The [transverse estimate](transverse.md) finishes the remaining case by grouping exact rational corrections and summing the signed translates in one arithmetic progression.

Here is the order of limits. Fix a desired error, and first choose the finite $`H,\delta`$ cutoffs in [small ratios §3](low.md#3-summing-the-ratios), using only the central bump $`\phi`$. Then take the prime cutoff $`P`$ of the auxiliary mask large relative to those ranges, followed by its valuation cutoff. The excess in [small ratios §4](low.md#4-bounded-parameters) and the initial signed comparison are thus small. Choose the orbit cap of [the large divisor argument](lifts.md#4-averaging) large for the same desired error. Its cost is small in the prime block limit by the narrowed count tail. With these parameters the arithmetic estimates hold at each fixed $`q,T`$ as $`N\to\infty`$. All errors surviving that limit are uniform in $`q,T`$ apart from the orbit cap, which uses the subsequent prime averages and is independent of $`T`$.

The actual signed count is nonnegative and dominates the witness indicator unless a negative translate is present. Its negative part is bounded regardless of the lattice. The full weighted winning mass on which a negative translate can occur tends to zero as $`T\to\infty`$ after the bracket limits, by [the single-line and translation argument](../slope-palm/anchor.md#3-concentration-on-a-single-line). In detail, use that argument on the actual winners in the enlarged fixed error range, with the same deletion and masks. Its inputs are precisely the [linear witness construction](../cusp-pairs/witness.md#2-construction-and-absolute-continuity), the narrowed count tail, and the conditional first moment of a winning sublist with its original masks. All these apply directly here. No estimate for the number of raw labels at one center is needed. The exceptional set uses the entire annulus at radius $`T`$, so the direction may depend on the first label.

Sending $`T`$ to infinity and the desired error to zero excludes every bounded linear witness. As in [the proof of the earlier result](../slope-palm/README.md#2-proof-of-the-theorems), the [conditional laws and homogeneity](../cusp-pairs/finish.md) give (2). This proves Theorem 1.

If Theorem 2 failed, [the reduction to a comparable range](../cusp-extra/README.md#1-statement) would give one linear factor and a positive-mean sublist on such a range with nonconstant conditional factorial second moment. The range contains $`\gg N`$ labels, so $`M/N\to\infty`$ by sparsity. Theorem 1 applied with this one factor and the original election rules out this conclusion.

## 3. A family with large numerator gcds

Fix $`\theta>0`$ and take $`M=N^{1+\theta}`$. For each $`N`$ choose an integer $`P_N=N^{o(1)}`$ divisible by every prime up to a slowly increasing cutoff. Draw $`N`$ speeds independently and uniformly among the multiples of $`P_N`$ in $`[M,2M]`$. Each possible value has probability at most $`N^{-1-\theta+o(1)}`$. As in [the varying-divisor example](../slope-large/README.md#3-varying-large-common-divisors), reduction modulo $`\lceil3M\rceil`$ leaves only polynomially many progression tests at fixed bounds, so with probability tending to one no such progression captures a fixed positive proportion.

For uniform numerator at one sampled speed $`v`$, the probability of sharing the center with another sampled speed $`w`$ is $`(v,w)/v`$, counting repeats too. Averaging the gcd of $`v/P_N,w/P_N`$ by summing $`d`$ times the probability of common divisibility by $`d`$ gives $`O(\log M)`$, since those probabilities are $`O(d^{-2})`$. The expected proportion of numerators lost to any other label is thus $`O(N P_N\log M/M)=o(1)`$. Choose realizations diagonally, deleting repeats and using the internal election. This gives sparse lists with $`N-o(N)`$ labels, winning almost all the numerator mass.

At every label $`v`$, a uniform numerator is divisible by at least one prime divisor of $`P_N`$ above any fixed bound with probability tending to one, by the Chinese remainder theorem and divergence of the sum of prime reciprocals. Thus the numerator gcds tend to infinity in probability even on the winning mass. The shape requirement is compatible with this example, for instance on balanced bases with $`\theta<1/(4d)`$.

## 4. Checks

Run [the finite checks](check_radial.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_radial.py
```

The script checks 76,660 character tuples, 14,840 lift systems and 248,865 phases, then 254,016 transverse congruences including 8,790 occupied systems. These illustrate the exact identities. The asymptotic estimates require the written proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
