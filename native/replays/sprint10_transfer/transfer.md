<!-- Sprint 10 (29 December 2026) source file, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# When the absence of overlaps transfers from a grid

Chair draft, 29 December 2026. This edition corrects §12 after independent review (sprint file `round4/probe/REPORT.md`, not shipped). The original (sprint file `chair/pairs/transfer.md`, not shipped) remains frozen. All project inputs below are at c87e930c7bb86c22f7d27bd0bf7ac010cb61493d. They are project research proofs, not formal certificates. This proof imports their indicated conclusions.

## Statement and reduction

1. Use the packing notation (`sprint10_packing/packing.md`) and let $`U=\{\|jgt\|>1/N,\ 1\le j\le m\}`$, $`m/N\to\theta\in(0,1)`$, $`g`$ any positive integer. Assume for each fixed $`C`$

```math
\#\{v\in R:v/g=a/b\text{ reduced},\ a\le CN,\ b\le C\}=o(N).
\tag{S}
```

Then

```math
\Pr(U,\ X_R\ge2)=o(1)\quad\Longleftrightarrow\quad\Pr(X_R\ge2)=o(1).
\tag{T}
```

In either case $`\limsup \mathbb E[X_R\mid U]\le6/\pi^2`$. Approaching that bound implies (4) of Packing. The global conclusions of Packing hold without (2) there and without any prescribed $`g`$ or (S). Use an auxiliary $`g`$ larger than $`N^2\max R`$, so (S) is automatic, or use just the global half of the reduction.

2. The easy implication follows by inclusion. For the other, assume the left side of (T). The grid has $`|U|\to p_\theta>0`$ by the elementary Farey count in Grid §2 (sprint file `round1/grid/REPORT.md`, not shipped). Use $`M(R)=\mathbb E X_R`$. By THM_RETAINED_GRIDS §§1–2 (`native/blueprints/THM_RETAINED_GRIDS.md` at c87e930c), (S) gives

```math
\mathbb E[1_U X_R]=|U| M(R)+o(1).
\tag{1}
```

Indeed each winner mask on $`a/v`$ rejects divisibility by some $`v/(v,w)`$ for smaller $`w\in R`$. Its accepted set is downward in $`(a,v)`$. The required weighted exclusion in Retained Pairs (3) (`native/blueprints/THM_RETAINED_PAIRS.md` at c87e930c) follows from the label count. Pass to any subsequence with $`M(R)`$ tending to a limit. A zero limit settles that subsequence by Markov, so assume the limit is positive.

3. First suppose some $`d[1,CN]`$ contains $`A\subset R`$ with $`|A|\ge\epsilon N`$ along a further subsequence. The reduced height of $`d/g`$ tends to infinity by (S). Also $`|B(A)|\gg1`$, by the primitive contribution $`(2/N)\sum_{dq\in A}\varphi(q)/q\gg1`$ to $`M(A)`$ and the square bound in Packing §1. By independence of separated centered observations with arbitrary horizontal marks, $`\Pr(U,B(A))=|U||B(A)|+o(1)`$. Here and in §6 we use Colored Factors, §§1–2, Theorem 1 (`archive/legacy/colored-factors/README.md` at c87e930c), the independence part of INPUT_AFFINE_COLORS. All tests are one-periodic, so time modulo $`N!`$ gives the same answer. The two-step application here has no offsets.

4. Form $`R_j`$ at $`d`$ as in Packing §1. Extract limits of $`|R_j|/N`$ for every fixed $`j`$. Take $`j_N\to\infty`$ sufficiently slowly to achieve the increasing limit, and set $`W=R\setminus R_{j_N}`$. It satisfies (S) at both $`g`$ and $`d`$, at the latter eventually by emptiness in every fixed window. Apply the same first-moment theorem to $`W`$ with internal election against $`1_{U\cap B(A)}`$. At a simultaneous hit of $`A,W`$, either two centers of $`R`$ are active or the hits at a center coincide. The coincidence contribution with the full $`d[1,CN]`$, elected internally, is $`o(1)`$ by Retained Grids §3 (`native/blueprints/THM_RETAINED_GRIDS.md` at c87e930c) at $`d`$. The event of any such coincidence thus has probability $`o(1)`$. Cauchy and the square bound give

```math
M(W)\Pr(U,B(A))=\mathbb E[X_W1_{U\cap B(A)}]+o(1)=o(1).
```

So $`M(W)\to0`$. The middle strip $`R_{j_N}\setminus R_j`$ has arbitrarily small normalized cardinality as $`j\to\infty`$ after $`N`$, proving (2) of Packing.

5. For fixed $`j`$, $`R_j`$ is a selection on the integer grid of step $`d/(d,j!)`$ of length at most $`j!jN`$, still separated from $`g`$. Thus $`\Pr(U,B(R))=|U||B(R)|+o(1)`$ by first applying the two-factor independence of §3 to $`R_j`$, then using (2) of Packing. Subtract this identity from (1). The left side of the difference is $`o(1)`$ by the hypothesis and the square bound. Hence $`M(R)-|B(R)|\to0`$, proving (T) and giving all conclusions by Packing. In particular we used independence only for the raw union of the centered part.

## If there is no centered piece

6. Suppose now every centered grid of length $`O(N)`$ contains $`o(N)`$ labels uniformly. If a translated progression of length $`O(N)`$ contains a linear sublist, restrict to a subinterval of sufficiently short fixed length $`\delta N`$ still containing a linear sublist. Start it at the first selected positive speed $`v_0`$, and call the step $`d`$. Write $`v_0/d=A/B`$ reduced. Then $`A/N+B\to\infty`$, since otherwise $`d/B`$ supplies a forbidden centered grid. If $`d/g`$ escapes in reduced height, apply the lemma below at the auxiliary grid of step $`d`$ and length $`m`$. This gives probability bounded below of a positive and a negative error on that translated sublist with absolute values $`<1/N`$. This event on the translated factor is asymptotically independent of $`U`$ by Colored Factors. Indeed $`A/N+B\to\infty`$ is exactly its one-offset condition, the other factor has no offset, and separation is by the steps. These are bounded-window tests on the marked indices, with vertical endpoints null by the first moment of intervals of vanishing scaled length. A hit at index zero can simply be dropped at cost $`2/N`$. Opposite signs mean distinct centers. This contradicts the hypothesis.

If $`d/g=a/b`$ is fixed on a subsequence, choose one dense class modulo $`b`$ in the indices, so its step is $`ag`$, and view this as a selection of a translate with step $`g`$, still of length $`O(N)`$. Restrict again to a short fixed interval and apply the same lemma directly with $`g`$. Passing to subsequences handles all step ratios.

7. Thus every translated progression of length $`O(N)`$ contains $`o(N)`$ labels uniformly. By THM_COMPLETE_FIBERS §1 (`native/blueprints/THM_COMPLETE_FIBERS.md` at c87e930c), with constant score 1, open errors in $`(-1,1)`$, internal election, and the one ordinary lattice at step $`g`$, the limiting conditional second factorial moment of the distinct centers equals $`(\lim M(R))^2>0`$. The event $`U`$ is an ordinary observation here with no marks, testing a full interval of indices. Its limiting window boundary is null, also by first moments in thin horizontal and vertical strips. This contradicts the zero probability of multiple centers on $`U`$ in the limit. Equivalently one may use uniform integrability from INPUT_DISTINCT_UI, Theorem 1 (`archive/legacy/cluster-pairs/README.md` at c87e930c) to transfer the factorial moment. This is the only sparse second-moment input. The proof also shows that under uniform centered sparsity and $`\liminf M(R)>0`$ the probability on the left of (T) stays bounded below.

## A short translated interval

8. This elementary argument extends the translated calculation in Pairs §§3–7 (sprint file `round1/break/PAIRS.md`, not shipped) to the positivity test needed at arbitrary $`\theta<1`$. Choose

```math
1<z_0<z_1<\min(2,1/\theta), \qquad
0<\delta<\min(\theta,1-\theta z_1).
```

Let $`I\subset[0,\delta N]\cap\mathbb Z`$, $`|I|\ge\eta N`$, and $`v_i=(g/B)(A+iB)`$, with $`A,B`$ coprime positive integers, $`B\mid g,\ S=A/N+B\to\infty`$. We prove a positive lower bound for the probability on $`U`$ of hits at two of these speeds of opposite error signs. Use pairs $`i,i+l\in I`$ with $`l\ge\rho N`$, taking $`\rho>0`$ small enough that $`\gg_\eta N^2`$ pairs remain. Put $`T=A+iB,\ u=(g/B)t`$. Use

```math
lB u=a+z/N,\quad z_0<z<z_1,\quad a\bmod lB,\quad (a,l)=1.
```

This ensures $`U`$. For $`q\le m`$ divisible by $`l`$, the norm of $`qgt`$ is $`q z/(lN)`$ for large $`N`$. Otherwise it is at least $`(1-qz/N)/l>1/N`$.

9. Both speeds hit with opposite signs provided that, for some integer $`b`$,

```math
(T+lB)z/N-lB/N < b < Tz/N+lB/N,
  \qquad b\equiv -Ta\bmod lB.
```

Indeed $`Tu`$ has error $`(Tz/N-b)/(lB)`$, and the other adds $`z/N`$. With $`f=(T,l)`$, the congruence has at least one allowed $`a`$ whenever $`(b,l)=f`$. Divide by $`f`$, invert $`T/f`$ modulo $`lB/f`$, and lift to avoid primes of $`l`$ absent from the reduced modulus. The interval has length $`<lB`$, so different $`b`$'s for fixed $`z`$ have disjoint choices. Only $`O_\delta(N^2/H)`$ pairs have $`f>H`$. Indeed any divisor $`e\mid f`$ is coprime to $`B`$, imposes one class on $`i\bmod e`$, and divides $`l`$, giving the bound by summing over $`H<e\le\delta N`$. Fix $`H`$ large.

10. The midpoint of the displayed interval is $`Cz`$, $`C=(T+lB/2)/N\asymp S`$, and its half-width is $`\gg B`$. Use $`b`$ in the image of the middle third of the $`z`$-range under $`Cz`$. Each has $`z`$-measure $`\gg B/S`$ in the interval. There are $`\gg S`$ eligible $`b`$'s for all but a small fixed fraction of the original pairs, as follows. For $`b=fk`$ the interval for $`k`$ has length $`\gg S/f`$ and upper endpoint $`O(S/f)`$. Excluding prime divisors of $`l/f`$ up to a fixed cutoff $`P`$ costs at most the loss from excluding all primes through $`P`$, leaving a proportion at least $`c/\sqrt P`$ for large $`N`$. The crude bound follows by keeping the factor for 2 and comparing the odd factors with the product over all odd integers from 3 to $`P`$, using the logarithm series. For larger primes the discarded count is $`\ll (S/f)\sum_{p>P,p\mid l}1/p`$. The last sum averages $`O(1/P)`$ over $`l\le\delta N`$, so choose $`P`$ sufficiently large to retain $`\gg N^2`$ good pairs. This ordering avoids a uniform divisor-function error when $`S`$ grows arbitrarily slowly.

11. Each good pair contributes $`\gg B/(NlB)\gg N^{-2}`$ after the change of variable. On $`U`$ the selected phases are mutually separated by $`>1/N`$, so there cannot be three in an arc of length $`2/N`$. Thus the pair events do not overcount. This proves the lemma.

## Limits

12. Under (S), if either double probability in (T) tends to zero, both do. Uniform integrability of $`X_R^2`$ then gives $`\mathbb E[(X_R)_2]=o(1)`$, where $`(x)_2=x(x-1)`$. The conditional moment is at most this quantity divided by $`\Pr(U)`$, which stays bounded below. Thus the two moments agree up to an additive $`o(1)`$ in this regime. There is no relative estimate here. The sublinear tests (sprint file `chair/pairs/probes.md`, not shipped) exhibit genuinely different limits after normalization by the square of the small mean. The review §§19–22 (sprint file `round4/probe/REPORT.md`, not shipped) proposes a version using the entire remainder. It is separate from (T). An imposed shift of a grid, deletion of a positive proportion of its indices, and a condition on several survivor grids at once are all different hypotheses. No step supplies an initial safe point or assumes one.

## 13. Why the separation hypothesis is necessary

Take $`g=1,\ m=\lfloor N/2\rfloor`$ and **all odd** $`r`$ with $`4N/3<r<3N/2`$. There are $`(1/12+o(1))N`$ such speeds. At different active centers $`j/r,l/w`$ the integer $`h=wj-rl`$ has $`0<|h|<3`$. Thus $`|h|=1`$ or 2, $`q=(w-r)/h`$ is a nonzero integer of absolute value $`<N/6`$, and $`qj\equiv1\bmod r`$ since $`r`$ is odd. Then $`N\|qt\|\le(N+|q|)/r<7/8`$. Consequently $`X_R\le1`$ on $`U`$.

Globally the double probability stays positive. There are $`\gg N^2`$ coprime pairs by sieving odd integers at a fixed finite set of primes, then bounding the common large primes by the convergent squared reciprocal sum. Determinant one thus gives the lower bound as in Packing §4. Nor is the conditional single mass vanishing. For each $`r`$, take the unit numerators $`j`$ whose inverse modulo $`r`$ lies strictly between $`m`$ and $`r-m`$. There are $`\gg\varphi(r)`$ by inclusion-exclusion with error $`O(\tau(r))`$. Each $`q\le m`$ has $`\|qj/r\|\ge2/r`$, enough throughout the middle half of this hit interval. These primitive portions are disjoint on $`U`$, and summing gives a fixed positive mass. The example can be padded to exactly $`N-1`$ speeds by larger speeds congruent to 1 modulo $`N-1`$. The full list clears strictly at $`1/(N-1)`$ for large $`N`$. This is a linear-size obstruction at bounded height. It contrasts with the escaping, sublinear example in Probes §4.
