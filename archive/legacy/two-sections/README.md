# A shared label in two linear congruences

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider $`a x+b y+c z=0`$ with a list of predictions for $`c`$ at each pair $`y,z`$. We exclude significant weight on the predictions in a new range below quadratic height. The only weight bound concerns divisibility of $`a`$ at fixed $`y,z`$. The main calculation uses two integer determinants on the same set of rows.

## 1. Section bound

All label lists have at most $`N`$ distinct positive integers, bounded by a fixed power of $`N`$. We write $`\lesssim,\gtrsim,\asymp_*`$ for estimates up to uniform $`N^{o(1)}`$ factors, with $`N\to\infty`$. Parentheses on integers in divisibility estimates denote greatest common divisors. Fix

```math
\tfrac12<\alpha\le1,\qquad H=N^\alpha,\qquad
\mu>\max\left\{\frac{15-14\alpha}4,
  \frac{288\alpha+265}{232}\right\}. \tag{1}
```

**Theorem 1.** Let $`X,Y`$ be two such lists, and prescribe one integer $`r_y`$ for each $`y\in Y`$. On a set of pairs $`x,y`$ require

```math
\max(x,y)\ge N^\mu,\qquad (x,y)\lesssim1,\qquad
x a=r_y+y b,\qquad 0<|a|\lesssim H,\quad |b|\lesssim H,\quad
(a,y)\lesssim1. \tag{2}
```

Here $`a,b`$ may depend on the pair. Then the number of these pairs cannot be $`\gtrsim N H`$ even along a subsequence. In particular one has a power saving over $`N H`$.

At $`\alpha=11/20`$ the threshold is $`\mu>73/40`$. Both entries on the right in (1) are less than two throughout $`1/2<\alpha<199/288`$. Near $`\alpha=1`$ one has stronger results from [Inverse Sections](../inverse-sections/README.md#1-the-section-bound).

## 2. Weighted prediction

**Theorem 2.** Consider three such lists, with nonnegative weights $`w`$ on records specifying one label $`x,y,z`$ in each list, integers $`a,b,c`$ and a positive common divisor $`G`$ of the labels. Assume

```math
\begin{gathered}
a x+b y+c z=0,\qquad |a|\asymp_* H,\quad |b|\lesssim H,\\
(x,y)\lesssim G,\qquad \max(x,y)/G\ge N^\mu,\\
\sum_{y,z\ {\mathrm{fixed}},\ d\mid a}w\lesssim1/d\qquad(d\ge1).
\end{gathered} \tag{3}
```

At each $`y,z`$ prescribe a list of possible signed values of $`c`$, with $`\lesssim N^2`$ entries in total. Under (1) the total weight of the records with $`c`$ on its list cannot be $`\gtrsim N^2`$ even along a subsequence.

*Proof.* Suppose this weight is $`\gtrsim N^2`$.

First fix $`G`$, retaining weight $`\gtrsim N^2`$. Indeed the sum over $`g`$ of the counts $`n_g`$ of multiples of $`g`$ on the $`y,z`$ lists is $`\lesssim N`$ by the divisor bound. Weight with $`G=g`$ is $`\lesssim n_g^2`$ by (3) at $`d=1`$. Thus those $`g`$ with $`n_g<N^{1-\epsilon}`$ have total weight $`\lesssim N^{2-\epsilon}`$ for any fixed $`\epsilon>0`$, and the rest have at most $`\lesssim N^\epsilon`$ possibilities. Let $`\epsilon\to0`$ sufficiently slowly. Divide the labels by the fixed $`G`$ and use $`x,y,z`$ for the resulting labels.

Require $`(a,y)\lesssim1`$ by summing (3) at each $`y,z`$ over divisors $`d\mid y`$ above $`N^\epsilon`$ and again decreasing $`\epsilon`$ slowly. Pairs $`y,z`$ offered more than $`N^\epsilon`$ entries similarly cost at most $`\lesssim N^{2-\epsilon}`$. We may therefore use subpower lists at all surviving pairs.

There are now $`\gtrsim N`$ labels $`y`$ with $`\gtrsim N`$ weight each, since the upper bound per $`y`$ is $`\lesssim N`$. Discard $`y`$ below half this count of labels, so $`y\gtrsim N`$. At each remaining $`y`$ take one $`z`$ and one predicted value of $`c`$ with weight $`\gtrsim1`$. By (3) applied at $`d=|a|`$ there are $`\gtrsim H`$ distinct values of $`a`$ in these records. At each fixed $`x`$ such values are congruent modulo $`y/(x,y)\gtrsim N`$, so there are only subpower many. This gives $`\gtrsim H`$ distinct $`x`$ for that $`y`$. With $`r_y=-cz`$ and the sign of $`b`$ changed, these pairs violate Theorem 1. $`\square`$

The theorem applies in particular to the [weighted setting of Reciprocal Pivot](../reciprocal-pivot/README.md#1-statement), including its applications in the strict height range. At height exponent greater than two see also [Coefficient Recovery](../coefficient-recovery/README.md#1-the-weighted-setting), which can accept partial information on another coefficient under additional assumptions. The result here concerns one prediction and leaves the unrestricted single-grid question and the Lonely Runner conjecture open.

## 3. Proof of Theorem 1

1. [Two sections](rows.md) chooses two moduli supporting many common labels, with an extra divisibility restriction on the moduli.
2. [The determinants](determinants.md) first finds a bounded-degree curve, then a relation of degree at most two in each coordinate using six nearby rows on an arc.
3. [Rational functions](functions.md) excludes this relation. One case uses integrality of a polynomial on many arguments and the divisibility restriction from step 1.
4. [Finite checks](checks.md) test the estimates and arithmetic.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
