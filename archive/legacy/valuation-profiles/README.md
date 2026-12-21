# Affine clock cells and prime divisibility in marked sparse pairs

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At each rational center, let the least speed giving that center win. We prove two results for a sparse list of integer speeds. A conditional first moment holds for joint patterns of winners at a common center under rational changes of time. A failure of the corresponding conditional pair law would persist on two positive-density sublists whose prime valuations obey common restrictions.

## 1. The setting

Let $`W=W_N`$ have at most $`N`$ distinct positive integer speeds bounded by $`N^C`$ for fixed $`C`$. Suppose

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3)
```

and, for some fixed $`\mu>b_*=2.702762943\ldots`$ and $`\eta_N\to0`$,

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)<N^{\mu-\eta_N}\}=o(N^2).
```

Use the [four-omission threshold](../four-omissions/README.md#1-weighted-triples) and [its moment applications](../four-branches/README.md#2-applications). Time $`t`$ is uniform modulo $`N!`$.

Take ordinary observations $`Z`$ of finitely many [lattice presentations](../pair-incidence/README.md#1-presentations-and-observations), pairwise noncomparable, at all principal levels. These may include the polynomial coefficient groups there. Require polynomial bounds on all speeds on fixed bounded windows as in [the conditional pair theorem](../marked-pairs/README.md#1-the-result). Take joint weak limits with convergent single means.

In one primary presentation of horizontal dimension $`d`$ choose a primitive extended column $`c`$ at a fixed layer $`k`$, measurably from the ordinary observations. Its original horizontal index $`j`$ has speed $`s_N j+h_N^T k`$, with integral rows and offsets. Reveal any compact-valued mark $`r_N(j)`$ depending on the original horizontal index alone, using a fixed compact metrizable space. Use $`r`$ for its limit. Statements given $`Z,c,r`$ refer to the event on which the column is chosen.

## 2. A first moment with a mark

A clock has time $`qt+\sigma`$, $`q>0`$ fixed rational, with rational shift $`\sigma=\sigma_N`$ whose denominator is supported on a fixed finite set of primes. A test of a winning label $`v`$ may use a bounded interval for the scaled error $`N(v(qt+\sigma)-n)`$ and any prescribed residues of $`n`$ modulo a fixed integer, with the tests depending on $`v,N`$. For some fixed $`h`$ require $`hv\sigma`$ integral on the tested labels. Election uses the entire original $`W`$.

A cell is a finite Boolean combination of such tests, using one common real center $`(n/v-\sigma)/q`$ across all the clocks and false if all tests are false. Write $`X_A`$ for the number of centers satisfying cell $`A`$ and $`m_A`$ for the limiting mean.

**Theorem 1.** With no further restriction on the speed coefficients, and allowing $`d=1`$ also on the zero layer,

```math
\mathbb E[X_A\mid Z,c,r]=m_A,\qquad
\mathbb E[X_A X_B-X_{A\cap B}\mid Z]=m_A m_B.
```

The second identity concerns ordinary observations alone. The [proof](affine.md) gives both the precise cell definition and the resulting covariance kernel bound. It extends [the affine Gram formula](../affine-gram/README.md) and [the clock-cell theorem](../clock-cells/README.md).

## 3. A necessary divisibility pattern

Take just the clock $`t`$, two arbitrary interval families $`I,J`$ and no residue restrictions. Write $`X_I,X_J`$ for the counts, $`m_I,m_J`$ for their limiting means and $`Y_{I,J}=X_I X_J-X_{I\cap J}`$ for the pairs at distinct centers. Restrict to $`d\ge2`$ or $`k\ne0`$. Consider the identity

```math
\mathbb E[Y_{I,J}\mid Z,c,r]=m_I m_J. \tag{1}
```

It is known under a restriction on the common prime factors of the primary speed row and the layer constant by [the frame theorem](../tilt-frame/README.md#1-the-conditional-pair-formula).

**Theorem 2.** If (1) fails in the setting above, there is an example of failure on a finite observation system with the following properties along a subsequence. There are two sublists $`U,V\subset W`$, each of size at least $`\delta N`$ for a fixed $`\delta>0`$, such that (1) fails with $`I,J`$ supported on $`U,V`$ respectively, keeping the original winner masks. For each sufficiently large fixed prime $`p`$, let $`a_{p,N}`$ be the minimum $`p`$-valuation of the entries of $`s_N`$ and of $`h_N^Tk`$, and let $`e_{p,N}`$ be the minimum valuation among **all** observed speed coefficients including all offsets. Use $`\nu_p(0)=+\infty`$. There are integers $`0\le c_{p,N}\le e_{p,N}`$ such that, with at most $`O(N/p)`$ exceptions among $`U\cup V`$,

```math
\begin{cases}
  \nu_p(v)=c_{p,N}, & c_{p,N}<a_{p,N},\\
  \nu_p(v)\ge c_{p,N},& c_{p,N}=a_{p,N}.
\end{cases} \tag{2}
```

The implied constant works for all such primes, with $`N`$ sufficiently large for each fixed prime. The powers in this statement can grow with $`N`$.

For any finite set of those primes one may divide every observed speed coefficient by the common product of the $`p^{c_{p,N}}`$, with the corresponding change of time. After division the first case of (2) consists of units at $`p`$. The exceptional bound in the theorem is per prime.

### Proof

[Shift averaging](shifts.md) separates sparse labels according to a threshold in the $`p`$-valuation, using arbitrary powers dividing every observed coefficient. [The next digit](next.md) permits one more threshold when the primary coefficients are more divisible. [The operator argument](profiles.md) then chooses a minimal system witnessing failure and represents the discrepancy by a nonzero compact self-adjoint operator $`L`$ on the disjoint union of two copies of a limiting label space. It proves (2) in squared eigenvector mass for each unit eigenvector supported on one component of a nonzero eigenspace.

To obtain sublists, choose such a vector $`f`$ with eigenvalue $`J_0\ne0`$. Restrict both copies to the set where the absolute value of the respective coordinate function of $`f`$ is at least $`\delta_0>0`$. For small fixed $`\delta_0`$ the restricted vector $`f'`$ still satisfies $`\langle Lf',f'\rangle\ne0`$ by norm convergence. The exceptional set of (2) on these two supports has raw limiting measure $`O(1/p)`$ by the lower bound on $`|f|`$. Approximate $`f'`$ there by simple functions, retaining nonvanishing. Expanding, one pair of measurable subsets in specified copies must have a nonzero matrix entry. Each has positive raw measure. Both inherit the same exceptional bound.

Approximate these subsets in measure by cylinder sets, and use the resulting tests on the finite labels with mesh tending to zero sufficiently slowly. More explicitly, at approximation step $`i`$ take $`N`$ large enough that the cylinder masses, their intersections with the first $`i`$ exceptional bits of (2), and the covariance entry have error at most $`1/i`$ relative to their respective cylinder limits. These finite sublists therefore have the claimed properties for each fixed prime and the discrepancy survives. Extract the additional count limits. The interval families on the sublists are those of the indicated copies, which may be the same. The discrepancy against the incidence test gives failure at some primitive column by the content decomposition of [the operator proof](profiles.md#1-a-compact-witness). Passing from a layer to a primitive divisor of it can change the valuation of its constant only at primes dividing that fixed content. This proves Theorem 2.

## 4. Finite checks

Run the exact arithmetic diagnostics with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_affine_cells.py
python3 -IB check_profiles.py
```

[Affine cell checks](check_affine_cells.py) test 37,080 eligibility lists, 10,218 retained winner decisions including 144 where an untested smaller label wins, 10,368 moving-shift lifts, 84,000 column lift fractions and 100 exact discrepancy variances. [Profile checks](check_profiles.py) test 6,288 pulled centers, 1,600 ordered threshold partitions and all 256 cuts of a finite projection with two components. These checks illustrate the proofs, which do not rely on computation.
