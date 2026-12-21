# Common integer dilates forced by weighted triples

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At low positive powers of the relation height we isolate a necessary multiplicative pattern inside each pair of difference sets. The proof uses two results on finite-dimensional progressions, although the three original lists are assumed only to have small difference sets.

## 1. Statement

Fix $`0<\alpha<1/2`$ and a finite $`\mu>1+\alpha`$. Put $`H=N^\alpha`$ and use $`\lesssim,\gtrsim,\asymp_*`$ to allow factors $`N^{o(1)}`$ uniformly in the indicated bounds. On each of three lists $`X,Y,Z`$ of at most $`N`$ positive integers suppose that

```math
|U-U|\lesssim N
  \qquad(U=X,Y,Z).
```

Consider records

```math
ax+by+cz=0,\qquad abc\ne0,
  \quad (x,y,z)\in X\times Y\times Z,
```

with primitive integral coefficient triple. On the records suppose the two largest labels are both $`N^{\mu+o(1)}`$, all pair gcds of labels are subpower and

```math
|a|,|b|,|c|\asymp_* H.
```

Give the records nonnegative weights. Require total weight $`\gtrsim N^2`$ and, at every fixed $`x,y`$ and positive integer $`n`$,

```math
\sum_{n\mid c}w\lesssim 1/n, \tag{1}
```

and similarly in the other two positions. Thus each record has weight $`\lesssim 1/H`$ and the total weight is $`\asymp_* N^2`$.

**Theorem 1.** For some fixed $`\delta>0`$ and all sufficiently large $`N`$, every pair of lists, say $`Y,Z`$, admits at least $`N H^\delta`$ triples of positive integers $`(u,v,d)`$ with

```math
u,v\asymp_* H,\qquad (u,v)=1,\qquad
v d\in Y-Y,\quad u d\in Z-Z. \tag{2}
```

More precisely we may use the uniform coefficient size interval in the hypotheses enlarged by subpower factors. For each pair of lists and on a further subsequence of every sequence, there are $`1\le\lambda\le2`$ and $`\tau>0`$ such that $`\asymp_* H^\lambda`$ different pairs $`u,v`$ as above satisfy

```math
|u\cdot Y+v\cdot Z|\le N H^{\lambda-\tau}. \tag{3}
```

Here $`u\cdot Y`$ denotes dilation by $`u`$. Each such pair gives $`\gtrsim N H^{-\lambda+\tau}`$ different $`d`$ in (2).

For comparison, the total number of pairs $`(v,d)`$ with $`v d\in Y-Y`$ is $`\lesssim N`$, by the divisor bound on each nonzero difference of labels participating in the records, after discarding unused labels. Thus the two lists have a power gain in the number of simultaneous choices compared with this elementary one-list count. The proof in fact uses only labels participating in the records for (2).

The lower threshold $`1+\alpha`$ enters twice. It rules out progressions of higher rank in an equality case and gives a strict volume saving in a final count of coefficients. The argument for the second step preserves small gcds even on sums of three copies of a list.

## 2. Proof

1. [Coefficient groups](groups.md) compares sizes of sums of two dilates with the number of populated coefficient pairs. It proves (3) or gives a case of equality in that comparison.
2. [The equality case](steps.md) uses the [large set of multiples argument](../high-steps/dilates.md#1-many-rich-steps) and the [modular determinant](../slope-sieve/README.md#1-statements) to exclude the equality case.

These estimates concern only the stated triple hypotheses. They leave the general single-grid question open.

## 3. Finite checks

Run `python3 -IB check.py`. [The script](check.py) tests the residue estimate, modular reduction, solution and difference counts, common steps from energy, refinements and witnesses for the strip, and the two ranks in the final lattice count. It uses exact integer arithmetic.
