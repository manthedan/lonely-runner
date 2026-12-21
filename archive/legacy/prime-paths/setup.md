# The graph at minimal scale

[Graph lemma](README.md#2-graph-form) · [Projection](bins.md)

## 1. Degree and prime factors

Suppose Lemma 3 fails. As in [Dense Completion Entropy §1](../dense-completion/entropy.md#1-two-minimal-exponents), hold $`[h]`$, a positive lower bound on $`[\ell]`$, the assignment exponent $`c`$ and an upper bound $`[P]\le\alpha_*<\alpha_k`$ fixed. First minimize $`[P]`$, then minimize $`[\lambda]`$ there with

```math
\lambda=P/\ell,\qquad R=K/\lambda^2.
```

This is possible by diagonal selection as there, since all losses are allowed to be subpower and the fixed exponents and bounds are preserved under limits. Keep $`\asymp_*\ell`$ labels per row by discarding extra ones. By [Dense Completion Lemma 1](../dense-completion/README.md#1-a-graph-lemma), $`[P]>1/3`$.

Use exponents to base $`P`$ for the remainder of the graph proof. Subpower losses are unchanged in this notation. Put

```math
\nu=1/[P],\quad \beta=3-\nu,\qquad
a=[h]/[P],\quad T=[\lambda]/[P].
```

Then

```math
0<\beta<1/(2k+2),\qquad 0<a<2k-7/2,\qquad
K\asymp_*P^{2+a},\qquad\ell\asymp_*P^{1-T}. \tag{2}
```

We have $`T\le\beta`$. To check this, the [compression at a row divisor](../dense-completion/entropy.md#2-products-at-most-rows) first excludes a divisor of a fixed positive exponent common to the labels at each row on any restriction retaining $`\gtrsim K\ell`$ edges. Indeed for a common dyadic divisor scale $`D`$ the compression with $`P'=P/D`$ preserves $`[h],[\ell]`$ and the assignment exponent by [the assignment comparison](../dense-completion/assignments.md#2-compression). For the projection there $`K/Y=P^2/N`$ saves a power by $`[P]<1/2`$. This contradicts minimality. In particular apart from a vanishing fraction of ordered pairs at rows we have $`(p,q)\lesssim1`$, by the same fixed first label and divisor count there.

If $`T>\beta`$, then $`K P/(\lambda Y)`$ saves a fixed power. Thus the [completion lemma](../dense-completion/completion.md#2-two-labels-at-a-row) applies with the present parameters. Its conclusion on any dyadic band of the stated size and minimality of $`[\lambda]`$ imply (7) there in [Entropy §2](../dense-completion/entropy.md#2-products-at-most-rows). Indeed the new graph keeps $`P,h`$ and a subset of $`\gtrsim K`$ original rows, with the same (1). The [conditional entropy argument](../dense-completion/entropy.md#3-conditional-entropy) then gives $`T=0`$, a contradiction.

We may also assume every label has a prime $`p^\sharp`$ with

```math
p/p^\sharp\lesssim1. \tag{3}
```

Use [Four Elevenths Scales §2](../four-elevenths/scales.md#2-putting-a-small-divisor-first), which puts a divisor $`d`$ first at any common scale $`D`$ of fixed positive exponent at most $`.6`$ to base $`P`$. For clarity, with $`L`$ a dyadic number of continuations $`p/d`$ at a cell of width comparable to $`D/X`$, retain $`\gtrsim K\ell`$ paths as there. Its two projection bounds apply since $`KP/X=P^2/N`$ saves a power. They give at most $`\lesssim K(\ell/L)^2/D^2`$ intermediate cells.

If $`\ell/L`$ grows by a fixed power, this yields the graph for Dense Completion with $`N'=D X/K,\ P'=D,\ h'=K/D^2`$. These scales grow by fixed powers and $`(P')^3/N'=D^2 K/X`$ saves a power since $`D^2\lesssim P^{1.2}`$ and $`X/K=N/P`$. Its assignment condition follows directly from (1) by passing to a subset of rows and changing base. Thus $`\ell/L\lesssim1`$. The total number of first edges $`(x,d)`$ is then $`\lesssim K`$ by projection, so keeping one most frequent divisor per row retains $`\gtrsim K\ell`$ original edges, impossible by compression. This proves the divisor exclusion. As in the cited proof, every failure of (3) with a fixed exponent loss would give such a divisor by a first crossing or taking a complementary factor. This proves (3) after negligible deletions.

Retain $`\asymp_*K`$ rows with degrees $`\asymp_*\ell`$, writing $`\mathcal L_x`$ for the labels retained. Use also the projection square bound at the original scale to cap the multiplicity of edges at a fixed label and bin by $`\lesssim\lambda`$, as in the same proof. Each bin then receives $`\lesssim P\lambda`$ edges.

## 2. The pairs to be used

At a bin $`y`$, with row and bin center in $`[0,1)`$, an edge $`(x,p,y)`$ has branch $`I`$ given by $`p x-y=I+O(P^{o(1)}/Y)`$. For $`f=A/E`$ reduced of height at most $`P^{100k}`$ define a class $`C(y,f)`$ of edges into the bin by

```math
p^\sharp\mid A+E I. \tag{4}
```

Each class contains $`\lesssim1`$ edges at fixed $`p`$. Indeed (4) fixes $`I`$ modulo $`p^\sharp`$, giving subpower choices for $`I`$ by (3) and then for $`x`$ by spacing. Two different classes at one bin intersect in $`\lesssim1`$ edges, since their common edges have $`p^\sharp`$ dividing a nonzero cross determinant of polynomial size.

Select a family $`\Omega`$ of $`\gtrsim K\ell^2=R P^2`$ pairs

```math
((x,p,y),q),\qquad p,q\in\mathcal L_x,
  \qquad p^\sharp\ne q^\sharp.
```

The prime restriction removes a negligible fraction by (3). If $`T=0`$ take all these pairs. If $`T>0`$, take them so that for every $`y,q,f`$ the number of pairs there with first edge in $`C(y,f)`$ is less than $`P^{1-\xi}`$, for a fixed $`\xi>0`$.

Indeed this is exactly the selection of [Four Elevenths Bad Pairs §§1–2](../four-elevenths/bad.md#1-congruence-classes), with exponents here to base $`P`$. We check the choice of tolerance at these heights. Take a fixed integer $`n`$ with $`nT>3+a`$, then $`\xi>0`$ small enough that

```math
2\xi<1-T,\qquad
2+a+n^2\xi<nT.
```

Classes of size at least $`P^{1-\xi}`$ have total memberships $`\lesssim P\lambda`$ at a bin by Cauchy–Schwarz, since $`\lambda P^{2\xi-1}`$ saves a power. Edges in more than one such class number $`\lesssim K P^{2\xi}`$ globally, a power saving. The entropy calculation with $`n`$ independent labels at a uniform row would give $`nT\le2+a+n^2\xi`$ if the bad pairs were negligible by a fixed power. Thus the indicated family exists after subsequence selection.

Keep only one possible $`p`$ per $`p^\sharp`$ throughout $`\Omega`$ by choosing a most frequent one. This costs only a subpower by (3). We are ready to [split vertices by possible branches](bins.md).
