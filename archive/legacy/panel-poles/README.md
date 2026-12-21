# Finite exceptional primes on divisibility triangles

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We refine [the quadratic triangle law](../panel-lines/scaling.md) under an additional hypothesis on election masks. The argument works with unbounded speeds.

## 1. Statement

Use all hypotheses and notation of [Common factors on divisibility triangles](../panel-lines/README.md), in particular the large-pair assumption. For each ordered triangle of elected hits with distinct centers put

```math
c=D_{12}/k,\qquad k=\gcd(D_{12},D_{13},D_{23}).
```

In a subsequential limiting count law, retain the valuations of $`c`$ at every fixed prime, allowing infinity. These marks take values in the countable product of the one-point compactification of the nonnegative integers. Write $`\mathbb E_R f`$ for the unnormalized expectation of the sum of $`f`$ over all ordered limiting triangles at radius $`R`$. In particular $`\mathbb E_R1=\tau R^2`$.

**Theorem.** Suppose the list meets the [bounded groups hypothesis](../dilation-groups/groups.md#1-statement), with the finite multiplier sets bounded above by $`B`$. Then

```math
\mathbb E_R\prod_{p>B}p^{\nu_p(c)}
  \le 4(1/a-1)R^2. \tag{1}
```

Almost surely every valuation is finite and there are just finitely many primes at which the three pair determinants have different valuations. This qualitative conclusion holds also for bounded groups in approximation, allowing removal of $`\epsilon N`$ labels for each fixed $`\epsilon>0`$, with new group bounds depending on $`\epsilon`$ and a further subsequence if needed.

In particular with exact bounded groups,

```math
\sum_{p>B}p\ \mathbb E_R\mathbf1_{\{p\mid D_{12},\ p\nmid k\}}
  \le 4(1/a-1)R^2.
```

The last inequality follows because the sum of distinct prime divisors of an integer is at most its value. For every fixed $`\epsilon>0`$, primes with $`\mathbb E_R\mathbf1_{\{p\mid D_{12},\ p\nmid k\}}\ge\epsilon/p^2`$ therefore have finite reciprocal sum.

These are statements about **fixed-prime records** in limiting laws. They do not exclude prime factors moving to infinity with $`N`$ in the finite integers $`c`$.

## 2. Arbitrary radii and a single prime

Use joint limiting laws for all radii $`R/r`$ with $`r`$ a positive integer, recording divisibilities of $`c`$ and $`k`$ at fixed primes. Such further extractions preserve the law of the initial observations. Every fixed-prime valuation of each $`D_{ij}`$ is finite almost surely by the [arithmetic pair bound](../panel-lines/scaling.md#1-common-primes-in-matched-families), since divisibility by $`p^b`$ at radius $`s`$ costs at most $`4s^2/p^b`$ in limiting pair expectation.

For any bounded nonnegative test $`f`$ of finitely many divisibilities of $`c`$,

```math
\mathbb E_s f=(s/R)^2\mathbb E_R f \tag{2}
```

for these radii. Indeed the [proof of the quadratic law](../panel-lines/scaling.md#2-trading-one-prime-for-another) applies with this weight on every triangle, since changing the determinants by a common factor leaves $`c`$ unchanged. The prime concentration comparison (7) there remains true after multiplying the summands by a fixed bounded weight, by the same first-pair estimate. The scale comparison in both directions gives (2).

Assume exact bounded groups. Let $`p>B`$ be a fixed prime. For every positive integer $`r`$ we have

```math
\mathbb E_s\big[f\mathbf1_{\{pr\mid k\}}\big]
  \ge p\,\mathbb E_{s/p}\big[f\mathbf1_{\{r\mid k\}}\big].
\tag{3}
```

We verify (3) at limiting counts, using finite lifts. First take only source times with at most $`A`$ elected hits at radius $`s/p`$. On each ordered source triangle with $`r\mid k`$ let $`e`$ be the minimum $`p`$-valuation of its three speeds. Send time and numerators by

```math
t'=pt+j/p^e,\qquad n'_i=p n_i+jv_i/p^e,\qquad
j\bmod p^e \text{ uniform}.
```

Use simultaneous integer translations to reduce the time modulo one. All three determinants and $`k`$ multiply by $`p`$. Each label remains an internal winner of its group. Indeed each within-group election test is divisibility of the numerator by a divisor of a fixed multiplier. All its prime factors are at most $`B`$ and division by $`p^e`$ on the speed preserves the full powers of these primes. Hence $`n'_i`$ equals $`p n_i`$ modulo that divisor and $`p`$ is a unit there. In particular the three internal winners become elected hits at the target except at times when there is a cross-group coincidence.

The density reaching any fixed ordered target triangle is at most $`1/p`$. Each inverse branch has density $`p^{-e-1}`$, indexed by $`h\bmod p^{e+1}`$ in

```math
t=(t'+h/p^e)/p\bmod1,\qquad j=-h\bmod p^e.
```

The numerator at a label attaining the minimum requires $`p\mid n'_i+h v_i/p^e`$, allowing just $`p^e`$ branches.

The mass of images where some label in the triple loses election to another group tends to zero. For a fixed integer $`L\ge4`$ require $`p^{\lfloor L/2\rfloor-1}\nmid n_i`$ at each hit with $`p^L\mid v_i`$. At each of these labels the raw numerator has uniform residues modulo $`p^L`$. The discarded source mass is $`O_{s,A,p}(\|f\|_\infty p^{-\lfloor L/2\rfloor})`$ by raw first moments and the cutoff. If $`p^L\mid v_i`$, put $`\ell=\nu_p(v_i)-e`$. Cancellation to order $`L`$ now requires $`\ell\le\lfloor L/2\rfloor-1`$ and a prescribed residue for $`j`$ modulo $`p^{L-\ell}`$, which divides $`p^e`$. This costs at most $`p^{-L/2}`$.

Outside this event and the discarded source set, the new gcd divides $`\gcd(p^L n_i,v_i)`$ because the prime parts away from $`p`$ have not changed. A cross-group loss would then require a smaller outside-group speed at the center $`p^L n_i/v_i`$. The proportion of numerators for this is at most $`p^L`$ times the original exceptional proportion. At fixed $`L`$ total cost tends to zero by bounded groups and the source cutoff. Send $`L`$ to infinity.

For all remaining images charge the high-count tail instead to a pair containing a label attaining the minimum. The elected target pair determines $`e`$ and each inverse branch permits $`O(A)`$ ordered source triangles containing this pair. By the same density calculation the mass reaching target count above $`C`$ costs

```math
O(A\|f\|_\infty/p)
\ \mathbb E[X_s^2\mathbf1_{\{X_s>C\}}].
```

This is negligible in upper limit as $`C\to\infty`$ by [uniform integrability of squares](../cluster-pairs/README.md#1-the-theorems). Pass to the limit for the bounded count cutoffs, then send $`C`$ and finally $`A`$ to infinity, obtaining (3). The single-prime steps are separate so that the pair used in the density bound always witnesses the required minimum.

## 3. Summing all divisibility patterns

Take any integer $`Q\ge1`$ with all prime divisors above $`B`$. Iterating (3) and using (2) gives, for each divisor $`b`$ of $`Q`$,

```math
\mathbb E_R\big[\mathbf1_{\{(Q,c)=b\}}\mathbf1_{\{Q/b\mid k\}}\big]
  \ge \frac{Q}{b}\mathbb E_{Rb/Q}\mathbf1_{\{(Q,c)=b\}}
  =\frac bQ \mathbb E_R\mathbf1_{\{(Q,c)=b\}}.
```

The two conditions in the first expectation express $`(Q,c)=b`$ and $`Q\mid D_{12}`$. Thus

```math
\mathbb E_R \gcd(Q,c)
  \le Q\mathbb E_R\mathbf1_{\{Q\mid D_{12}\}}
  \le 4 R^2 (1/a-1).
```

Indeed the first-pair determinant satisfies this divisibility with limiting ordered pair mass at most $`4R^2/Q`$, and each limiting pair permits at most $`1/a-1`$ completions by [the flat bound](../divisibility-panels/rank.md#2-the-rank-and-its-moments). Increase $`Q`$ in divisibility order to exhaust all prime powers above $`B`$ and use monotone convergence. This proves (1), and permuting the labels gives the assertion on all three determinants.

## 4. Approximation by bounded groups

After removing at most $`\epsilon N`$ labels, re-elect in the smaller list. Its large-pair condition and panel conditions persist with the original $`N`$. Every retained original winner remains elected. At radius $`R`$ the chance of any removed label hitting is at most $`2R\epsilon`$. Outside this event the count configurations and all their marks are identical. On a joint extraction the two limiting configurations therefore agree with probability at least $`1-2R\epsilon`$, since equality is closed in the marked count space, using the discrete topology on the cardinalities. Apply the qualitative conclusion on this smaller list. As the original limiting law was already fixed, sending $`\epsilon`$ to zero proves the assertion for that law.

## 5. Finite checks

Run [check_poles.py](check_poles.py) with assertions enabled in Python 3.10 or later. The script tests the probability of cancellation at large powers and the decomposition by divisors in §3. These checks supplement the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
