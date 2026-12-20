# The degree of the completed graph

[Main results and proof index](README.md)

[Statements](README.md) · [Completion](completion.md)

## 1. Two minimal exponents

Consider the [data of Lemma 1](README.md#1-a-graph-lemma)
with $`[P]\le1/3`$, where brackets denote limiting exponents
to base $`N`$. Recall

```math
h=N^{b+o(1)},\qquad
Y=Nh,\qquad X=YP,\qquad K=hP^2,\qquad b>0.
```

Suppose a counterexample exists with $`\ell`$ growing by a fixed
power. Fix $`b`$, a positive lower bound for $`[\ell]`$ and an
assignment exponent $`c>0`$. We keep the bound

```math
\mathcal A(\mathcal T;X,K)\lesssim N^{-c} \tag{6}
```

with the [assignment ratio](assignments.md#1-an-assignment-ratio)
at the current scales.

Along all such counterexamples choose one minimizing $`[P]`$,
then minimizing $`[\lambda]`$ at this value, where $`\lambda=P/\ell`$.
This is possible by diagonal selection, taking successively larger
instances approaching each infimum with exponent errors and
exponents of the uniform subpower losses tending to zero.
Use a common degree $`\asymp_*\ell`$ throughout by discarding
extra labels at each row.

By [the dense case](assignments.md#3-the-dense-case), $`[\lambda]>0`$. In
particular (4) holds since $`KP/Y=P^3/N\lesssim1`$.

## 2. Products at most rows

At a row $`t`$ choose two labels $`p,q`$. For each fixed $`\rho>0`$
the number of choices $`(t,p,q)`$ with $`(p,q)\ge N^\rho`$ is smaller
than $`K\ell^2`$ by a fixed power. Otherwise retain
$`\gtrsim K\ell^2`$ such choices. There are $`\gtrsim K`$ rows each
admitting $`\gtrsim\ell^2`$ such pairs. At each of these rows
one fixed first label has $`\gtrsim\ell`$ second labels, hence
there is a divisor $`r_t\ge N^\rho`$ common to $`\gtrsim\ell`$
labels by the divisor bound. Restrict these divisors to a common
dyadic range $`r_t\asymp R`$ on $`\gtrsim K`$ rows. Thus
$`R\lesssim P/\ell`$.

Compress by this row divisor as in
[the compression proof](../odd-paths/setup.md#2-compressing-a-row-divisor).
Here we have its data directly with no bin divisor. The points
$`r_t t\bmod1`$ have $`\gtrsim\ell`$ distinct labels of size
$`\asymp_*P/R`$ taking them to the same bins of width $`\asymp_*1/Y`$.
Group them into cells of width comparable to $`R/X`$. Spacing bounds
the multiplicities by $`\lesssim R^2`$. The number of cells is
$`\lesssim K/R^2`$ by the argument in the cited proof, using
[the projection estimate (2)](completion.md#1-a-centered-estimate)
at scale $`X/R`$ with label scale $`P/R`$. Indeed $`K/Y\lesssim1`$.
Thus we can retain $`\gtrsim K/R^2`$ separated representatives of
cells with multiplicities $`\gtrsim R^2`$.

By [the assignment comparison (8)](assignments.md#2-compression),
condition (6) holds with the same $`c`$ at the representatives,
replacing $`(X,K)`$ by $`(X/R,K/R^2)`$.
The counterexample at $`P/R`$ contradicts minimality.

We may therefore assume $`(p,q)\lesssim1`$ for all but an $`o(1)`$
proportion of the ordered choices by taking $`\rho`$ to zero
sufficiently slowly. For such choices let $`z`$ be the cell of
$`p q t`$ from the completion lemma, and $`A_z`$ its count.
We must have

```math
A_z\asymp_* P\lambda \tag{7}
```

except on an $`o(1)`$ proportion of all choices. Indeed a fixed
positive proportion outside these exponents by a fixed amount
would give a dyadic band $`A_z\asymp PR`$ carrying
$`\gtrsim K\ell^2`$ choices. Apply the
[completion lemma](completion.md#2-two-labels-at-a-row) to get
$`R\lesssim\lambda`$ and a new graph at $`P`$ on a subset of
$`\gtrsim K`$ original rows with parameter $`T\lesssim R`$ in place of
$`\lambda`$, still satisfying (6).

Hence $`[R]=[\lambda]`$ by minimality after subsequence extraction,
a contradiction. This proves (7).

## 3. Conditional entropy

Use Shannon entropy to base $`N`$, writing $`a=[P]`$, $`v=[\lambda]`$,
$`k=[K]`$. Take a uniform random row $`t`$. Conditionally on it
take independent uniform labels $`p,q_1,\ldots,q_m`$ at this row,
for any fixed positive integer $`m`$. Write $`y`$ for the bin of
$`p t`$.

Let $`\mathcal Z`$ consist of the cells satisfying (7) within the
chosen subpower factors. By (5),

```math
\sum_{z\in\mathcal Z} A_z\lesssim JP/\lambda.
```

Thus apart from events of probability $`o(1)`$, the joint variable
$`(y,q_i)`$ has at most $`\lesssim JP/\lambda`$ values, since
$`(q_i,y)`$ contributes to the count at the cell of $`p q_i t`$.
All ranges are polynomial, so adjoining an exceptional-event bit
costs at most $`o(1)`$ in entropy. Consequently

```math
\mathcal H(y,q_i)\le [J]+a-v+o(1).
```

We also have

```math
\mathcal H(y)\le [J]+o(1),\qquad
\mathcal H(t\mid p,y)\le v+o(1).
```

Indeed the squared edge multiplicities by $`(p,y)`$ sum to
$`\lesssim KP`$ as in the completion lemma. Thus the mean
multiplicity at the random edge is $`\lesssim KP/(K\ell)=\lambda`$
by the uniform degrees up to subpowers, and the conditional
entropy bound follows by concavity of the logarithm.
Since the joint entropy of $`(t,p)`$ is $`k+a-v+o(1)`$ and
$`[J]=k-2v`$, the chain rule through $`(y,p,t)`$ forces
$`\mathcal H(y)=[J]+o(1)`$. Hence
$`\mathcal H(q_i\mid y)\le a-v+o(1)`$.

Now the [exchangeable label argument](../fixed-margin/closure.md#1-full-label-degree)
applies with $`y`$ alone in the conditioning. For
$`\mathbf q=(q_i)_{i=1}^m`$, use the chain rule through
$`(y,\mathbf q,p,t)`$ to obtain

```math
\begin{aligned}
  k+(m+1)(a-v)+o(1)
  &=\mathcal H(t,p,\mathbf q)\\
  &\le [J]+m(a-v)+\mathcal H(p\mid\mathbf q)+v+o(1).
\end{aligned}
```

Thus $`\mathcal H(p\mid\mathbf q)\ge a-o(1)`$. By exchangeability
and reduction of entropy under conditioning, the joint entropy of
all $`m+1`$ labels alone is at least $`(m+1)a-o(1)`$. This forces
$`(m+1)v\le k`$ for all $`m`$, contradicting $`v>0`$.
