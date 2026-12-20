# Applications to weighted triples and excess scores

[Main result](README.md) · [Proof](collisions.md)

## 1. Conditional concentration

Use (1) and (2) of [the statement](README.md). Let $`0<\theta\le\kappa`$ and choose the residues and frequencies in [Lemma 2](collisions.md#1-a-finite-second-moment) with $`T`$ polynomial, $`T\le X N^{-\theta}`$ and $`|S|\ge H`$. Give each record at most $`N^\beta`$ circular arcs of length at most $`N^{-\theta}`$ for $`0\le\beta\le\theta`$. Let $`p`$ be the proportion of $`r\in S`$ with $`j_r z/x`$ in their union. Then

```math
\sum w p^2\lesssim N^{\beta-\theta}. \tag{8}
```

Indeed give each successful index one of its arcs, taking singleton classes on the unsuccessful indices. Cauchy gives $`P\ge p^2 N^{-\beta}`$. Apply (7). The arcs can even be chosen after observing all phases of that record.

For instance use the [weighted families](../critical-triples/README.md#1-statement) forced in a failure of single-grid concentration. On any part with $`h\ge N^\kappa`$, apply (3) at each pair in each dyadic range $`H/2<h\le H`$, since $`|c|/u\asymp_* H`$ and (2) holds there. This works in all orientations. Thus for fixed rank and any fixed $`\delta>0`$, the triples with the remaining label captured by one of subpower many prescribed progressions of volume parameter

```math
V\le X/(hN^\delta) \tag{9}
```

have total weight at most $`N^{2-\epsilon}`$ for some fixed $`\epsilon>0`$ and large $`N`$. Here we use that the reduced pair heights in those families are polynomial and $`h`$ is polynomial. For the dyadic substitution one can use $`\delta/2`$ in (3). The progressions may be chosen separately at each fixed pair and each dyadic range. This conclusion does not require the three lists to be sparse in additive energy.

## 2. A restriction on excess scores

Use the family $`\mathcal T`$ in [Theorem 2 of A Triple Score Bound Outside the Intermediate Band](../band-scores/README.md#2-an-inverse-statement), with its original $`\mu,\pi,\lambda,D_0`$. Recall that $`\mu`$ is expected score on label triples at distinct rational centers with a fixed cap over completions at every pair and time. The hit radii in phase are at most $`R/N`$ for fixed $`R>0`$. On $`\mathcal T`$, we have $`N^\nu\le\lambda\le C N`$ for fixed $`\nu,C>0`$, the pair heights are comparable to $`D_0`$ up to subpowers, and $`D_0`$ is polynomial. Each pair gcd divided by the triple gcd is subpower.

**Theorem 3.** For each fixed pair $`x,y`$ of labels in two specified positions, write $`x\ge y`$ and $`X=x/(x,y)`$. Give the pair a list of $`N^{o(1)}`$ translated progressions of any fixed bounded rank as in Theorem 1. Fix $`\delta>0`$. The total excess $`\mu-\pi`$ on triples of $`\mathcal T`$ for which the third label belongs to a listed progression with

```math
V\le X/(\lambda N^\delta) \tag{10}
```

is $`o(1)`$. All three choices of pair may be tested at once.

In particular, if the entire third list lies in subpower many progressions of bounded rank and volume parameter at most $`N^{1+o(1)}`$, we may discard from $`\mathcal T`$ all triples with $`D_0\ge N^{1+\epsilon}\lambda`$ at a cost $`o(1)`$ in excess for any fixed $`\epsilon>0`$. This follows by (10) with $`\delta=\epsilon/2`$. We need the progression hypothesis in just one position.

### Proof

Choose a primitive shortest relation on each triple. On $`D_0>N^{2+\delta/3}`$, the noncentral part of the expected score is at most
$`\pi+O_{R,C}(1/(N D_0))`$ by [the individual slice charge (8)](../band-scores/reduction.md#2-two-individual-charges). It suffices to handle the central part there, with the chosen relation also vanishing on the hit numerators. Indeed the errors over at most $`N^3`$ triples sum to $`o(1)`$. On $`D_0\le N^{2+\delta/3}`$ use the entire score.

At each remaining occurrence divide the cross product of the speed vector $`(x,y,z)/G`$ with the hit numerators by its content, fixing sign to obtain a primitive normal $`(a,b,c)`$ with first coordinate positive. Every coordinate is nonzero by distinct centers. Its height $`h`$ satisfies
$`\lambda\le h\le 2R D_0/N`$ by the hit errors. On the central part we have $`h=\lambda`$, since the two vectors are independent. We also have $`h=\lambda`$ whenever $`3R\lambda<N`$, since the chosen relation on the numerators is an integer of magnitude less than one. Otherwise, in the smaller $`D_0`$ range we have

```math
h/\lambda\le 6R^2D_0/N^2\le 6R^2 N^{\delta/3}.
```

Consequently (10) always implies $`V\le X/(hN^{\delta/2})`$ for large $`N`$.

Take $`N^2`$ times the integrated remaining score split by the actual primitive normal as weight. We check the hypotheses as in [the displacement argument](../critical-triples/finish.md#2-consequences-of-actual-hits). Write the numerators as $`n_x,n_y,n_z`$. If the cross product is $`k(a,b,c)`$, its last coordinate gives

```math
k c=u d_{xy},\qquad d_{xy}=X n_y-Y n_x,\qquad
0<|d_{xy}|\le 2R X/N.
```

For fixed $`x,y`$ any single displacement has probability at most $`2R/(NX)`$. Indeed the numerator pairs differ by multiples of $`(X,Y)`$, giving $`g`$ classes modulo $`(x,y)`$ as a vector, each of time length at most $`2R/(Nx)`$. If $`l\mid c/u`$, then $`l\mid d_{xy}`$, so the number of possible values is at most $`4R X/(Nl)`$. Using the fixed completion cap gives (2).

Delete occurrences with $`|d_{xy}|<X/(N\log N)`$. By the same displacement probability and completion cap, the cost in integrated score is $`O(1/\log N)`$ over all pairs. On the remainder,

```math
|k c|/u\ge X/(N\log N),\qquad |k|h\le 2R D_0/N.
```

Thus $`|c|/u\asymp_* h`$ by the comparability of $`X`$ and $`D_0`$. Sum (3) on dyadic ranges $`H/2<h\le H`$ as in §1. Since $`h\ge N^\nu`$, we have (1), and we can take $`\delta/3`$ as the fixed exponent margin. The surviving weight is power smaller than $`N^2`$, proving the claim after undoing the normalization.
