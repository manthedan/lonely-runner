# Two assignments at arbitrary fast speeds

[Main results and proof index](README.md)

## 1. Completing a count on a compact speed range

First keep $`h/B`$ in a fixed compact interval of $`(0,\infty)`$. Suppose also $`Y\subset[A,LA]`$ with fixed $`L`$ and $`A/B\to\infty`$. Write $`X=X(I)`$ for the count of **all** centers of $`Y`$ in a bounded interval $`I`$ of the coordinate $`s=NA(t-z)`$, as in [Lemma 3](cuts.md#1-distinct-centers-on-one-speed-scale). We claim

```math
\mathbb E[F_H X(X-1)]
  =p_N(H)\mathbb E[X(X-1)]+o(1). \tag{16}
```

Partition $`I`$ into $`k`$ equal subintervals. For ordered pairs of subintervals with positive separation this follows from Lemma 3. For the remaining at most $`3k`$ pairs, the unconditional expected count of distinct center pairs is $`O(1/k^2)+o_k(1)`$ for each, by the second line of (3) with any one representative at every center, such as the least label. The same upper estimate suffices with the extra indicator. Let $`k`$ increase after $`N\to\infty`$.

The integrals in (16) are unchanged on any fixed integer period $`D`$. For the two prescribed assignments of Theorem 1, **complete** each to use exactly one representative per center, selecting the least label where no assignment was made. A representative's original assignment bit and the completion can be calculated from the permitted marks. In fact the denominator $`a`$ and the reduced numerator modulo $`D`$ at one label determine all competing labels $`w`$ by $`a\mid w`$, with gcd $`w/a`$ and the same reduced numerator residue.

Take $`I=[-R,R]`$, enclosing all the desired fast windows in coordinate $`s`$. In (16) use the completed representatives for roles one and two. Then $`P`$ of Theorem 1 is a subcount, allowing fractional coefficients. The complement $`X(X-1)-P`$ satisfies the same upper comparison

```math
\mathbb E[F_H (X(X-1)-P)]
  \le p_N(H)\mathbb E[X(X-1)-P]+o(1).
```

Indeed partition each role by its original assignment bit. If either bit is zero the full box is kept. Otherwise use the complement of $`\Phi_{vw}`$ inside the box of scaled errors $`(v/A)I\times(w/A)I`$. For a rectangle times a coefficient the complement is a bounded sum of such tests. For a uniformly equicontinuous family approximate on a fixed mesh of rectangles with a uniform error tending to zero, using the bounded second moments. Subtracting this inequality from (16) and using the original upper comparison proves (3) on a compact fast range.

## 2. A separated pair of ranges

Continue with the slow list in a compact range. Use two subsets $`Y_a,Y_b`$ with

```math
\max Y_a=o(\min Y_b).
```

Use the first assignment on $`Y_a`$ and the second on $`Y_b`$, retaining the whole error box $`[-R,R]`$ in both roles. Write $`U,V`$ for their counts on period $`D`$. Then

```math
\mathbb E[F_H U V]
  =p_N(H)(\mathbb E U)(\mathbb E V)+o(1). \tag{17}
```

Indeed for a fixed $`K`$ the test $`F_H\min(U,K)`$ is a bounded step function with at most

```math
O_D\big(NB+N\max Y_a\big)=o(N\min Y_b)
```

jumps, with implicit constants depending also on the list size and slow bounds. Thus the [fixed-period averaging estimate](../speed-dispersion/slow.md#2-averaging-the-first-moment) applies to $`V`$. That proof uses only the large reduced ratio hypothesis of (2) and the assignment cap. Its first-moment conclusion holds for such a step function after normalizing its bound. It also applies to $`U`$ against $`F_H`$ since $`\min Y_a/B\to\infty`$. As $`K`$ increases, the truncation costs tend to zero uniformly by uniform integrability of $`U^2,V^2`$. This proves (17).

The common-center terms in $`UV`$ have total integral $`o(1)`$. At each such center the ratio of the faster to the slower interval length is at most $`\max Y_a/\min Y_b`$, and the sum of the slower lengths divided by the period is bounded. The assertion with $`F_H`$ replaced by one follows in the same way. Interchange the roles for the other order of the two ranges.

## 3. All speeds

It suffices to prove the equality for the full $`[-R,R]^2`$ test with the two original assignments. Indeed complementing $`\Phi_{vw}`$ within this fixed box and using the two upper bounds gives the result by the calculation of §1. The second line of (3) is already supplied by the input.

Use the [finite partition with gaps](cuts.md#2-a-finite-partition-with-gaps) with coordinate $`\lfloor\log_2 v\rfloor`$ on $`Y`$, for fixed $`\delta>0`$. Preserve the original assignments under all deletions and restrictions. Deleting at most $`\delta N`$ labels costs $`O_R(\delta)+o(1)`$ in expected pair count by the second line of (3) applied with one restricted role. Distinct intervals of the partition give separated speed ranges as in §2. Within a bounded-length interval apply §1. For each remaining interval with list $`Y_i`$ the count of ordered pairs at different centers has expectation

```math
O_R(|Y_i|^2/N^2)+o(1).
```

The sum is $`O_{R,C}(\delta)+o(1)`$. This proves the equality on letting $`\delta\downarrow0`$ after the finite partition calculation. The subsequence extractions in the partition proof are allowed since they can be made on any sequence allegedly violating the conclusion.

Finally remove the slow compact restriction. Omitting at most $`\epsilon N`$ slow labels changes the slow event on a set of probability at most $`2\epsilon`$. The fast tests are uniformly integrable by the distinct-center theorem for the two assignments and the bound of a product by half the sum of squares. Let $`\epsilon`$ tend to zero. This completes [Theorem 1](README.md#1-the-lists).
