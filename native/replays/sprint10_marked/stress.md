# Independent attempts at failure

<!-- Sprint 10 (29 December 2026) source file round3/markcheck/stress.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

Use uniform circle time, integer $`N\to\infty`$ including the observer, strict clearance at $`1/N`$, and real lifts of all hits. References to (P), (R), (A) and (B) use the hypotheses in the [audit](review.md). The finite checks use integer and rational arithmetic. The examples here concern sampling and conditioning, not failure of closed loneliness.

## 1. A partial contribution from almost every numerator in (R)

1. Take integers $`T\to\infty`$, $`B=T`$, $`A`$ a product of odd primes $`>T^2`$ with $`\sum_{p\mid A}1/p\to\infty`$, and

```math
r=4A,\quad g=4B,\quad N=8\lceil A/T\rceil,\qquad M=[N/4,N/2]\cap\mathbb Z.
```

This is a fixed-complexity interval selection. Here $`A/B`$ is reduced and $`S=A/N+B\to\infty`$. The extra speed is of order $`gN`$, with $`r/(gN)\to1/8`$. At a hit of $`r`$, let $`n\bmod r`$ be the numerator, $`z=N(rt-n)`$, $`d=(n,A)`$, $`h=(n,4)`$, $`e=(n,r)=dh`$. The classes $`h=1,2,4`$ have probabilities $`1/2,1/4,1/4`$ independently of $`d`$. With probability $`1-o(1)`$, $`d>1`$, hence $`d>T^2`$.

2. For these $`d`$, a core hit requires $`|qBn-Aa|\le A/N+qB/N\le5T/8<d`$. The difference must vanish. Thus $`q`$ must be a multiple of $`A/d`$. With $`k=\lceil Nd/(4A)\rceil`$ the speed index $`kA/d`$ already belongs to $`M`$ since $`Nd/(4A)>1`$. The blocked offsets are exactly $`|z|\le\tau=d/(Tk)`$. As

```math
2d/T\le k < 2d/T+2d/A+1,
  \qquad 0\le 1/2-\tau \le T/(2A)+T/(4d),
```

the survivor probability given the extra hit tends to **$`1/2`$**. Neither discarding the large-$`d`$ term nor replacing it by unconditional survival works. Indeed pair the distinct indices $`2a,3a`$ for $`\lceil N/8\rceil\le a\le\lfloor N/6\rfloor`$. The pairs are disjoint as sets of labels and each common hit has total length at least $`2/(3N)`$ from the $`a`$ common centers. Subtracting just these overlaps in the union bound gives $`p_M\ge 1/2+1/36-o(1)`$.

3. Assign $`I_e=[1/3,3/4],[-1,-2/3],[-1/2,1/2]`$ for $`h=1,2,4`$, respectively. The joint conditional probability in (R) tends to

```math
(1/2)(1/8)+(1/4)(1/6)+(1/4)0=5/48.
```

Thus which original classes survive the restriction matters even at the same reduced denominator. The computation here uses only the zero difference. For finite controls the script clips each offset directly in the original numerator, then recomputes each class via reduced centers. For $`M\subset[1,N/2]`$ distinct rational centers have disjoint interiors by the determinant bound. It also compares full-interval totals with the project's ordinary length oracle. All 944 original numerators, including 104 nonunits relative to $`A`$, passed in the four finite tests. Their nonunit proportions need not resemble the asymptotic one.

## 2. Uniform windows and the size of H

4. The phrase “bounded intervals” in the vector extension to (P) should specify a single bounded rectangle independent of $`N`$. If horizontal windows escape, set $`D=N^2,\ \beta=1/4`$, horizontal interval $`[N,N+1/(2N)]`$, vertical interval $`[-1,1]`$. It tests just $`q=D`$. The sampled event is certain since $`N(Ds-j)=\beta u`$, while the ordinary probability is $`2/N`$. For Shear §1, if vertical windows grow, the test $`q=1,\ N(qt+a)\in[0,N/2]`$ at $`G=1`$ gives the fixed half-circle up to endpoints. Its indicator satisfies the small-translation hypothesis and has variance $`1/4`$.

5. The divergence of $`H=D/N+\beta`$ is essential even on the ordinary half-grid. Set $`D=N>2,\ \beta=1/4`$. For any unit $`j`$ exactly one $`q\le N/2`$ satisfies $`qj=\pm1\bmod N`$, with just one sign. All other residues have distance at least 2 from zero in integer residue units. The perturbation is at most $`1/8`$ in those units, hence precisely one half of the offsets survive. Uniform circle survival tends to $`1-1/\zeta(2)`$ by the primitive-center sum in Pairs §§1–3, strictly less than $`1/2`$.

6. For $`N=24k,\ a=N/6,\ b=N/3`$, the moving mark

```math
\left\{q^2/8+(q-a)(b-q)/N^{10}\right\}\in[0,N^{-8}]
```

on the half-grid picks precisely the multiples of four in $`[a,b]`$. The two endpoints satisfy exact equalities. The fixed rational part alone would keep every multiple of four. Tests include $`D=Nk+1,\ \beta=N^{-3}`$ where no centers cross a threshold, $`D=1,\ \beta=k`$ on a proper offset subinterval, and $`\beta=15N,\ D=15`$ on a full period. The first and third permit independent oracle comparisons. The second is an exact finite evaluation only.

## 3. Why whole gcd classes matter in Adjacent

7. Take even $`N\ge6,\ m=N/2,\ G=N^2\operatorname{lcm}(1,\ldots,m)`$, core $`[1,m]`$, and $`F`$ its strict survivor. Use the $`m-1`$ extra labels $`Gq,\ 2\le q\le m`$, and parents $`(n,q)=1`$ at label $`Gq`$. These are decreasing gcd masks. Multiplication of a center by $`G`$ determines the reduced denominator $`q`$, ensuring uniqueness. The total parent fraction is $`\sum_{2\le q\le m}\varphi(q)/q\asymp N`$, and separation holds. This is a genuine $`N-1`$ speed list.

8. Now allow an artificial selection of **individual** numerators. Every open cell $`(j/G,(j+1)/G)`$ is wholly in $`F`$ or wholly outside since all core endpoints lie on the mesh. For $`n=jq+a,\ 1\le a<q,\ (a,q)=1`$, the entire parent hit lies inside its cell. Select it only in outside cells. The selected fraction at every label equals $`(1-\Pr(F))f_v`$, a fixed positive proportion asymptotically. Yet the selected count vanishes on $`F`$ and (A), (B) would fail. For $`q=2`$ the numerators $`1`$ and $`2G/N+1`$ both have gcd one with $`2G`$, and only the first is selected. Indeed $`2G/N`$ has every prime factor of $`2G`$, and $`(1/N,1/N+1/G)`$ clears the core. This is outside the hypotheses of Adjacent. The script checks containment of every selected closed interval in a single core hit at $`N=6,8,10`$.

9. For comparison, with ordinary winners on the two grids of Pairs the retained count in the second grid is 0 or 1. For the common multiple scale the law factors exactly by cells, also with the grids reversed. At scale $`N^4`$ the discrepancy is bounded by the number of first-grid components divided by $`N^4`$. Both controls are checked at finite sizes.

10. For the consecutive ladder $`[1,N-1]`$, take the same half-grid core. On $`F`$ every remaining hit is reduced since a proper divisor is in the core. Pigeonholing gives at least one hit, and two distinct centers on the same side of time are impossible by the integer determinant bound $`<1`$. A pair $`m<q<v<N`$ hits at distinct centers exactly through determinants $`\pm1`$, requiring $`(q,v)=1`$. Such a pair excludes any core hit. Each sign gives one pair of lifts modulo simultaneous unit translation, of overlap $`(q+v-N)/(Nqv)`$. Thus on $`F`$ the count is 1 or 2 with joint mass at 2 equal to the sum of twice these lengths. The conditional mean is at least one, but the circle mean among elected remainder centers is $`<1`$. This failure of (B) is consistent with the failure of separation. The oracle checks the pair sum against the sum of the individual overlaps on $`F`$.
