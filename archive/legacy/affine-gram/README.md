# Conditional covariances for rationally shifted sparse winners

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Use the sparse list and observations of [conditional pair moments](../marked-pairs/README.md) with the [five-prime threshold](../three-omissions/applications.md#1-at-the-endpoint). In particular $`|W|\le N`$, its labels are polynomially bounded positive integers, $`E_+(W)=o(N^3)`$, and the height hypothesis holds off $`o(N^2)`$ pairs. The observations $`Z`$ may include all indicated coefficient observations and levels.

Keep the internal winners $`R_v(n)`$ in $`W`$ at each rational center $`n/v`$, or use any one containing election. Consider a fixed number of copies indexed by $`i`$. In copy $`i`$ use a sublist $`W_i`$, retaining the masks $`R_v`$, and count its winning hits at

```math
t_i=j_i t+\sigma_i.
```

Here $`j_i`$ is a fixed positive integer and $`\sigma_i`$ is rational of fixed bounded denominator. The uniform time $`t`$ is taken modulo $`N!`$. Permit restrictions to arbitrary numerator residue sets modulo a fixed $`b\ge1`$, and count each hit with $`N(vt_i-n)\in I_{iv}\subset[-K,K]`$ for a fixed $`K`$. Sublists, residues and intervals may vary with $`N`$ and the label. Write $`X_i`$ for this count. Each hit has a pulled-back center

```math
c=(n/v-\sigma_i)/j_i
```

in the source time. Use the actual real lift near $`t`$ for all these centers.

Let $`S_{ij}`$ be the number of pairs of hits from copies $`i,j`$ with identical pulled-back centers. This includes diagonal hits when $`i=j`$. Pass to joint limits with convergent means $`\mu_i=\lim \mathbb E X_i`$ and $`s_{ij}=\lim\mathbb E S_{ij}`$.

**Theorem.** In the limit

```math
\mathbb E[X_i\mid Z]=\mu_i,\qquad
\mathbb E[S_{ij}\mid Z]=s_{ij},\qquad
\mathbb E[X_i X_j\mid Z]=\mu_i\mu_j+s_{ij}.
\tag{1}
```

The shared-center assertion also holds for any fixed number of copies required to meet at a common center, with any extra weight in $`[0,1]`$ depending on the participating labels and their numerator residues modulo $`b`$. No bound on the size of a group of labels with shared centers is assumed.

There is a further extension. The shifts $`\sigma_i`$ may depend on $`N`$, with denominators supported on a fixed finite set of primes, provided there is a fixed $`h`$ for which $`h v\sigma_i`$ is integral for all $`v\in W_i`$. Denominators need not be polynomially bounded. This extension is treated in §4.

For example for zero shifts and all numerator residues allowed, use labels $`a=j_i v,d=j_j w`$ and $`g=\gcd(a,d)`$. Then $`s_{ij}`$ is the limit of

```math
\frac1N\sum_{v\in W_i,w\in W_j}
|a^{-1}I_{iv}\cap d^{-1}I_{jw}|
\sum_{n\bmod g}R_v(an/g)R_w(dn/g).
\tag{2}
```

This follows by summing the lengths at $`n/g`$ in each period. Formula (1) thus computes the Gram matrix of centered counts in [the bounded groups argument](../dilation-groups/groups.md#2-the-cross-moment-at-two-dilations) for arbitrary lists. It leaves open the separation of real dilations, which in that argument uses more than this Gram matrix.

## 1. The common integer scale

For now assume $`h\sigma_i\in\mathbb Z`$ for all $`i`$, taking the same positive $`h`$ for all copies. In the notation

```math
a=h j_i v,\qquad d=h v\sigma_i,\qquad l=hn-d,
```

we have $`c=l/a`$ and $`N(at-l)\in h I_{iv}`$. The label $`a`$ admits exactly those numerators $`l`$ satisfying $`l\equiv-d\bmod h`$, with $`R_v((l+d)/h)=1`$ and the specified residues modulo $`b`$ on $`(l+d)/h`$. At most one winning label in a copy occurs at any particular real center. The scaled labels in the union of any fixed number of copies satisfy the original sparse and height hypotheses, up to a fixed size factor. Use the Fourier $`L^4`$ triangle inequality for energy, and note that multiplying each side of a reduced ratio by fixed positive integers changes height by at most a fixed factor.

Use a principal level $`m`$ divisible by $`hb`$, enlarging it to contain any level of interest. Work with comparison primes $`p\equiv1\bmod m`$. Under $`t\mapsto pt`$ modulo $`m`$, consider the source and target integer numerators

```math
l'=p l-s m a,\qquad
n'=p n+(1-p)d/h-s m j_i v.
\tag{3}
```

Thus the target and source restrictions on $`n\bmod b`$ agree, and $`n'\equiv p n\bmod v`$. The target winner implies the source winner. A translation by $`s m/p^r`$ when $`p^r\mid a`$ changes $`n`$ by $`s m j_i v/p^r`$, fixing the residue mod $`b`$ and every prime part of the gcd away from $`p`$. Also $`p\mid v`$ implies $`p\mid d`$, so $`p\mid n`$ is then equivalent to $`p\mid l`$.

Exclude the finitely many prime divisors of the $`j_i`$ as well.

## 2. Distinct pulled-back centers

Write $`Y_q`$ for the number of ordered pairs from two designated copies with different centers, dividing both prescribed intervals by $`q`$. Then

```math
\mathbb E Y_q=q^{-2}\mathbb E X_i\,\mathbb E X_j+o(1)
\tag{4}
```

for each fixed $`q>0`$, uniformly on arbitrary sublists.

Indeed the proof of [the pair calculation](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists) works on a period of length $`m`$. Expand each original winner mask by divisor inversion on $`v`$ and use that $`e\mid n`$ is a condition modulo $`he`$ on $`l`$. Together with $`n\bmod b`$ each term gives at most $`b`$ residue classes modulo $`h\,\mathrm{lcm}(e,b)`$, a divisor of $`ma`$. The total absolute coefficient sum per label is $`N^{o(1)}`$. Changing time to $`u=t/m`$ gives the integral speeds $`ma`$ at unit period and unchanged scaled intervals. The translated trapezoid bound there has error $`O_{K,h,q}(1/(N H(a,a')))`$ at any pair of scaled labels $`a,a'`$, including the cost of removing equal centers. This is summable on the high pairs after all divisor losses. On the other $`o(N^2)`$ pairs drop all masks before using the $`O_{K,h,q}(N^{-2})`$ distinct-center bound at $`a,a'`$. The product means on these exceptional pairs are also negligible. This proves (4).

To see the needed domination, elect a single winner at the least label in the union of the two scaled lists, ignoring all masks and using each distinct scaled label just once. Denote its centered count by $`A_r`$ at phase radius $`1/(Nr)`$. Then

```math
Y_q\le (A_{q/(hK)})_2.
\tag{5}
```

Every contributing center forces a hit of the union winner there, since this label is no larger than the contributing one. At each ordered pair of distinct centers there is at most one contribution in the designated order of the two copies. This argument also bounds each single count by $`A_{1/(hK)}`$. One can take $`K\ge1`$.

For clarity about size, one can split each of the two designated copies into a bounded number of sublists of size at most $`N/2`$ and prove the assertion separately for each pair of sublists with unchanged masks. The scaled union used in (5) for each such argument then has size at most $`N`$. In particular the factorial bounds, uniform integrability and extra-window bound of [the third-moment estimate](../joint-moments/triples.md) apply to these dominators.

We now use [the proof of conditional pair moments](../joint-moments/prime.md) and [its coefficient extension](../marked-pairs/pairs.md). Here are the modifications in addition to (4) and (5).

* The classes of greater common prime divisibility are taken on the scaled labels. The shifts on those classes preserve all residue conditions and preserve the winner exclusions away from $`p`$ by (3) and the translation calculation following it. On relaxing the other exclusions, an extra hit at a scaled label $`a`$ must have $`p\mid l`$ and hence gives a hit at $`a/p`$ at phase radius $`hK/(pqN)`$. Since the two centers must still be distinct, the same error estimates apply. Label restrictions in the induction are Boolean combinations of rectangles in the two copies. Identity (4) gives the required equalities for the finite deletions by inclusion-exclusion.
* In the simultaneous lift use $`l,l'`$ as the integral numerators at the scaled labels in (3). The simultaneous congruences and positive displacement are exactly those for these labels. Winning at the target implies winning at every valid preimage. In the case of a positive common valuation up to the observed minimum, relax $`p`$-exclusions at source and target as in that proof. The remaining masks and residues agree on the lifts and are unchanged by the target translations. Thus the lift and CRT estimate there gives the lower bound, and (4) gives complementation.
* For the centered remainders in each dyadic block, each pair of scaled labeled hits contributes for an interval of primes because the two possible numerators are fixed at a fixed time and the intervals are divided by $`p`$. Bound the number of such terms using (5) at the start of the block. Both the $`6/5`$ moment estimate after truncation and the removal of the truncation use only this centered dominator.
* For the prime means the same (5) suffices. In particular after clipping the union count to at most two, the clipped pair count is bounded by the union single count. Its conditional first moment is $`O_{h,K}(1/p)`$. The discarded pair mass and the additional-window term are both $`O_{h,K,R}(p^{-3})`$ in upper limit. All observation estimates are unchanged.

Consequently $`\mathbb E[Y_1\mid Z]=\mu_i\mu_j`$ in the limit. The proof includes uniform integrability of the pair count by (5).

## 3. Shared centers

Use any fixed number of designated copies and any allowed extra weight. Let $`S_q`$ count weighted tuples at a shared center with intervals divided by $`q`$. This includes one-copy counts. The unconditioned scaling $`\mathbb E S_q=q^{-1}\mathbb E S_1`$ is exact for $`q\ge1`$ and large $`N`$. Each common-center overlap is one interval, its length scaling by $`1/q`$. The masks depend on the real center, and the conditions repeat with period $`m`$.

We verify [the prime averaging identity](../progressions/external.md#1-reducing-to-a-conditional-prime-step) for $`S`$. Let $`\mathcal P`$ be any finite set of the allowed primes and $`H=\sum_{p\in\mathcal P}1/p`$. For bounded measurable $`|F|\le1`$ of time modulo $`m`$,

```math
\left|\frac1H\sum_{p\in\mathcal P}\mathbb E S_p(t)F(pt)
  -\mathbb E S_1(t)F(t)\right|\ll_{h,K,k} H^{-1/2},
\tag{6}
```

where $`k`$ is the number of copies.

First consider one copy with full interval $`[-K,K]`$, ignoring the optional residue restrictions. A target hit at $`l/a`$ has

```math
c_{a,p}(l)=
\begin{cases}
  1 & p\nmid a,\\
  p\,1_{p\mid l} & p\mid a
\end{cases}
```

preimages in the same label with the narrower interval. All are allowed by (3). After pushing the source measure by $`t\mapsto pt`$, these give the density $`c_{a,p}(l)/p`$ on the target interval. Averaged with denominator $`H`$, the integrated absolute discrepancy of these densities from one, summed over target hits, is $`O_{h,K}(H^{-1/2})`$. Indeed drop all restrictions on $`l`$ after taking absolute values, and use

```math
\mathbb E_{l\bmod ma}
  \left|\sum_{\substack{p\in\mathcal P\\p\mid a}}
(1_{p\mid l}-1/p)\right|\le\sqrt H
```

by CRT. The cost per label is at most $`2hK/(N\sqrt H)`$. The remaining source mass, where the corresponding label loses at the image, is nonnegative and has total averaged integral at most the same discrepancy by exact scaling of the single count.

A shared tuple at the source maps to a shared tuple at the target unless one of its labels loses there. Each hit in any one copy has at most one tuple completion at its center. The failed images therefore have averaged mass $`O_{h,K,k}(H^{-1/2})`$ by the single-copy estimate. For the other images the weights agree by (3). At any fixed target tuple the number of contributing preimages is bounded by $`c_{a,p}(l)`$ for its first member. Thus the integrated **positive** discrepancy of the successful push from the target weighted count is bounded by the single-copy estimate again, since each first member at the target belongs to at most one tuple. Add the failed mass. The total mass is exactly right by scaling of $`S_q`$, so the negative discrepancy has the same integral as the positive discrepancy. This proves (6).

The rest of the conditional first-moment proof applies to $`S`$. Here are the details of the required bounds.

* At fixed $`t`$ on a prime block $`Q\le p<2Q`$, each possible tuple contributes for an interval of primes. Its weight is constant there. The number of possible tuples is bounded by the full centered union count on just the first copy at parameter $`Q/(hK)`$, by the same argument as in (5). With the first-copy size at most $`N`$, the mean and second moment of this count are $`O_{h,K}(1/Q)`$ for $`Q\ge hK`$. Thus the $`4/3`$ norm is $`O_{h,K}(Q^{-3/4})`$. The centered partial-sum maximum has fourth norm $`O(\sqrt Q)`$ in the Haar limit, giving the summable dyadic bound $`O_{h,K}(Q^{-1/4})`$.
* For the absolute prime means use precisely the same first-copy domination at $`p/(hK)`$. The [ordinary argument](../progressions/external.md), [affine plane extension](../polynomial-marks/plane.md) and [coefficient calculation](../nil-marks/prime.md#3-a-central-fourier-mode) apply to this centered count. In the ordinary compactness and mixed-window bounds an enlargement of the sparse radius by $`hK`$ changes only the constants, as follows by using the same windows with their tolerance constants increased. More explicitly the only sparse inputs there are the first and second moments $`O_{h,K}(1/p)`$ and [the mixed small-window estimate](../progressions/coincidence.md). For the compactness test with $`R=\epsilon p^{1/(d+1)}`$, apply this last estimate with parameter $`p/(hK)`$ and the original horizontal restriction, enlarging only the allowed vertical error to $`RhK/(pN)`$. This gives $`O_{h,K}(\epsilon^{d+1}/p)`$. The same substitution with fixed $`R`$ gives $`O_{h,K,R}(p^{-2})`$ for the bounded-layer terms. The needed estimate is $`o(1/p)`$ for the centered transformed mean integrated against the narrow count.

Thus (6) gives $`\mathbb E[S_1\mid Z]=\lim\mathbb E S_1`$. Bounded second moments suffice to pass to the joint limit. In particular this proves the first two assertions in (1). Combining with §2 proves the third.

## 4. Moving shifts at finitely many primes

Suppose only $`d=h v\sigma_i\in\mathbb Z`$ on the selected labels. Let $`E`$ be the fixed finite set of prime divisors permitted in the shifts. Fix $`L\ge1`$ and temporarily exclude numerators $`n`$ divisible by $`\ell^L`$ for any $`\ell\in E`$. Enlarge $`b`$ to a multiple of all these powers, $`m`$ to a multiple of $`hb`$, and omit the primes of $`E`$ from the comparison.

In (3) the identities and the agreement of $`n,n'\bmod b`$ still hold, since $`p\equiv1\bmod hb`$. At every prime $`\ell\notin E`$ the difference $`n'-pn`$ is divisible by the full $`\ell`$-part of $`v`$. At primes in $`E`$ the original and new numerators have the same valuation by the truncation, which itself is preserved in both directions. The conclusion about winner preimages therefore still holds. At the comparison prime $`p`$, $`p\mid v`$ still implies $`p\mid d`$. The translation step still fixes all residues and the prime parts of the two winner tests away from $`p`$. The expansion in §2 uses only the congruences on $`l`$ with $`d`$ integral. Consequently §§2 and 3 work unchanged with the truncation included as part of the masks, including in the full single count used to prove (6).

The expected number of removed hits in each bounded window is at most $`2K\sum_{\ell\in E}\ell^{-L}`$ for large $`N`$ at fixed $`L`$, by sampling the numerator on a full period with all these levels. For a shared tuple this bounds the loss by summation over the copies. For distinct-center pairs the loss is supported on the event of some removal and is bounded by the uniformly integrable dominator in (5) on each pair of sublists. This dominator is independent of $`L`$. Let $`L\to\infty`$ after $`N\to\infty`$ to conclude.

## 5. Checks

Run [the finite diagnostics](check_affine.py) under Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_affine.py
```

These check 112,128 single images and 130,624 tuples, with 34,816 instances of a label losing at its image. They include repeated scaled labels, rational shifts, preimage counts and moving-denominator truncation.
