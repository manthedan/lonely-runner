# Removing the early insertions

[Statement](README.md) · [Incidence](incidence.md) · [Form to be estimated](pairings.md#2-the-early-product)

We prove that the total contribution of the nonempty $`D`$ to (30)
tends to zero. We use the argument of
[the signed annulus insertion estimate](../marked-annuli/insertions.md)
with the weights and sublists here. In particular this uses a
property of two marked columns together.

## 1. Physical tests

Before estimating (30), in the coordinates of (7) truncate each
$`b(s)`$ smoothly to $`|s|\le B^4+1`$, keeping it unchanged on
$`|s|\le B^4`$. The two $`L^2`$ errors are $`O(\exp(-c'B^2))`$ by
the specified decay with a suitable $`c'>0`$. Estimate (28) is
valid without frequency restrictions so the total effect tends
to zero. Take $`K_1=\exp(C(1+B^4))`$ for a sufficiently large
fixed $`C`$. In physical coordinates the two resulting functions
of the real sparse error and the vertical error $`z`$ are supported
in $`[-K_1/2,K_1/2]^2`$. They and their first two derivatives in
$`z`$ are bounded by a fixed power of $`K_1`$. This follows by
writing the test as $`|z|^{-1}b(\log|z|)\phi(X/z)`$ for sparse
error $`X`$ on its chosen sign, and using smooth cutoffs with
bounded derivatives.

We may use separate factors in $`X,z`$ bounded by one and supported
on $`[-K_1,K_1]`$, at total cost $`K_1^{O(1)}`$. Indeed expand each
function in a Fourier series in $`z`$ on this interval, keeping the
interval indicator. By two integrations by parts the sum of the
supremum norms of the coefficients as functions of $`X`$ costs
at most this amount. Approximation by step functions in the
sparse variable is allowed by the elected Gram bound.

For a fixed nonempty $`D`$ put $`a=a_D`$. The coefficient in (25)
includes $`a^{-1/2}`$, giving on the left exactly the replacement
of [Incidence §3](incidence.md#3-lowering-operations-in-the-original-space),
with remaining scalars of modulus at most one. By the normalized
real dilation $`D_{1/a}`$ on both sides, the sparse interval on the
reduced labels on the left is now at its initial scale, while
the right sparse interval and the structural window expand by $`a`$.
The amplitudes give $`a^{-2}`$.


Write $`P,Q`$ for the two sparse counts, $`S`$ for their shared-center
count and $`m_P,m_Q`$ for the means. Define $`\mu_D`$ as the limiting
number of labels of the left sublist with $`\nu_p(w)=1`$ at all
$`p\in D`$, divided by $`N`$ before taking the limit. Write $`P_*`$
for the enclosing count on these reduced labels with a fresh
election among them, testing the error in $`[-K_1,K_1]`$.
It dominates both $`|P|`$ and $`|S|`$ because every retained
winner is still a winner on this smaller list, and the right
test can have only one owner at any given center.

## 2. Two marked columns

Let $`T_a`$ count all structural columns in the layer and horizontal
window at integral numerators and $`|z|\le K_1 a`$, and $`R_a`$ the
sum over them of the centered bit, weighted by the product of the
vertical tests with appropriate conjugation, the given numerator
divisibility and (29). Exclude the zero column throughout.
Let $`\mathcal O`$ be the ordinary data. The enclosing count $`T_a`$
is ordinary and $`|R_a|\le T_a`$. We have

```math
\begin{split}
&|m_P|\le 2K_1\mu_D,\qquad
\mathbb E[|Q-m_Q|^2\mid\mathcal O]\le 2K_1a,\\
&\mathbb E[P_*\mid\mathcal O]\le 2K_1\mu_D,\qquad
\mathbb E[(P_*)_2\mid\mathcal O]\le 4K_1^2\mu_D^2,\\
&\mathbb E T_a\ll K_1 a,\qquad
\mathbb E |R_a|^2\ll K_1 a,\qquad
\mathbb E[P_*|R_a|^2]\ll K_1^2\mu_D a.
\end{split} \tag{31}
```

Here $`(n)_2=n(n-1)`$. These are (26)–(27) of
[the insertion proof](../marked-annuli/insertions.md#3-cancellation-from-the-column-marks).
In detail, the conditional sparse bounds are the first moments
and covariance before observing the colors. For the column
variance, distinct linearly independent columns give zero by
the two-index law, and the expected count of ordered proportional
pairs, including the diagonal, is $`O(K_1 a)`$ as there. The
extra horizontal restriction (29) is read from ordinary data on
each column and has modulus at most one. To insert $`P_*`$ expand
the square given the ordinary data. The product of any two marks
uses at most two lines. By [the conditional single mean](../free-colors/README.md#1-substitution-lemma)
one can replace $`P_*`$ in this expansion by its mean. The argument
may first cap $`T_a`$ by restricting to $`T_a\le H`$, and then remove
this event by monotone convergence on the nonnegative quantities.


## 3. The bound and summation

The absolute value for this $`D`$ is bounded by

```math
a^{-2}
  \left|\mathbb E R_a
  \left[(P-m_P)\overline{(Q-m_Q)}-S\right]\right|
```

up to the harmless choice of conjugates. The $`S`$ term costs
$`O(K_1^2\mu_D/a)`$ by ordinary conditioning with $`T_a`$. The term
involving $`m_P`$ has this bound by Cauchy and (31). For the rest,
on $`P_*\le1`$ use $`|P|^2\le P_*`$ and Cauchy for $`R_aP`$ and
$`Q-m_Q`$. The cost is

```math
\ll a^{-2}(K_1^2\mu_Da)^{1/2}
(K_1a)^{1/2}=K_1^{3/2}\sqrt{\mu_D}/a.
```

On $`P_*\ge2`$ use $`P_*^2\le2(P_*)_2`$ and $`|R_a|\le T_a`$.
Conditional Cauchy given $`\mathcal O`$, followed by integration,
gives

```math
\ll a^{-2}(K_1a)(K_1\mu_D)(K_1a)^{1/2}
  =K_1^{5/2}\mu_D/\sqrt a.
```

By (4), each label is counted for at most $`2^{2KB}`$ subsets $`D`$.
Thus $`\sum_D\mu_D\le 2^{2KB}`$, and

```math
\sum_{D\ne\varnothing} a_D^{-2}
  \le\prod_{p>R}(1+p^{-2})-1=O(1/R).
```

Use Cauchy on the sum involving $`\sqrt{\mu_D}`$ and $`a_D>R`$
for the terms proportional to $`\mu_D`$. The total cost including
the separation of variables is
$`O(K_1^{O(1)}2^{2KB}/\sqrt R)`$, tending to zero. This proves the
claim used after (30).
