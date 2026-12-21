# A coefficient list and small additive doubling at every strict height

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

This extends [Reciprocal differences, Theorem 1](../reciprocal-pivot/README.md#1-statement) by treating the transition in the divisor count and all larger polynomial heights.

## 1. Statement

Use the same assumptions (1)–(2) there. Fix $`0<\alpha\le1`$, $`\mu>1+\alpha`$ and put $`H=N^\alpha`$, $`D=N^\mu`$. Take three lists, each of at most $`N`$ distinct positive integers of polynomial size. Use $`\lesssim,\gtrsim,\asymp_*`$ for bounds allowing uniform $`N^{o(1)}`$ factors. Take records of labels in their positions and primitive signed coefficient vectors with

```math
\begin{gathered}
ax+by+cz=0,\qquad a>0,\qquad |a|,|b|,|c|\asymp_*H,\\
G=(x,y,z),\qquad \max(x,y,z)/G\asymp_*D,\qquad
(x,y),(y,z),(z,x)\lesssim G.
\end{gathered}
```

At fixed $`x,y`$ for all $`d\ge1`$ require the sum of the nonnegative record weights with $`d\mid c`$ to be $`\lesssim1/d`$. Impose the two other such conditions by permutation.

**Theorem 1.** At each $`y,z`$ offer signed values of $`c`$, using $`\lesssim N^2`$ entries in total. On the records with $`c`$ offered, there is no subfamily of weight $`\gtrsim N^2`$ even on a subsequence in which the first list used has at most $`\lesssim N`$ differences. The same holds for the third list.

As in [the energy consequence](../reciprocal-pivot/README.md#1-statement), after discarding negligible weight in any large family of predicted records, we can impose a power saving on additive energy in both these positions. The result still assumes a short prediction list. It leaves the single-grid problem and the Lonely Runner conjecture open.

## 2. Proof

For $`\alpha\le1/3`$ the stronger conclusion of a power saving in total weight holds by [Dense Completion, Theorem 2](../dense-completion/README.md#2-abstract-weighted-triples). For $`\alpha>1/2`$ or for $`\alpha<1/2`$ with $`\mu<1+2\alpha`$ use [Reciprocal differences](../reciprocal-pivot/README.md#1-statement). It remains to prove the cases

```math
\alpha=1/2,\ D>NH,\qquad\text{or}\qquad
1/3<\alpha<1/2,\ D\ge NH^2.
```

Here strict inequalities between distinct fixed powers of $`N`$ give fixed power margins.

Argue by contradiction. Use [Rows](../reciprocal-pivot/rows.md) unchanged, including the transfer from the first to the third position. Retain its notation $`R,\mathcal X,W,n,L`$ and (5) for $`\gtrsim N`$ labels $`y`$. Use [Differences](../reciprocal-pivot/differences.md) unchanged, including the concentration estimate (7).

* For $`\alpha=1/2`$, [one class at each shared label](transition.md#1-the-square-root-coefficient-size) reduces the proof to Lemma 2 on six reciprocal terms.
* For $`\alpha<1/2`$, $`D>NH^2`$, [three denominators](ratios.md) produce enough slopes to finish by the earlier [steps argument](../reciprocal-pivot/steps.md).
* For $`\alpha<1/2`$, $`D=NH^2`$, [the transition](transition.md#2-the-transition-in-the-divisor-count) reduces to a problem about six reciprocal terms. A [determinant](chart.md) yields a rational description on many pairs, which is impossible by [an incidence bound](incidence.md). This gives the requisite deletion of exceptional labels $`y`$. The proof then uses [A random ratio](../reciprocal-pivot/ratio.md) and [Steps](../reciprocal-pivot/steps.md).

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [exact script](check.py) tests 18,592 slope congruences, including 16,340 with a nonunit denominator before reduction. It tests 498,794 determinants of pairs of slopes and checks the block bounds on 14,698 edges. It expands 90 nonsingular sample minors, 23 with a factor common to all the moduli. The degree inequality (4) is checked by exact binomial counts at $`k=20000`$ and $`k=50000`$. A planar test uses 32 triangles with 26,129 selected edges, allowing 11,241 additional incidences inside the triangles. The replay tests finite formulas. The asymptotic conclusions use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
