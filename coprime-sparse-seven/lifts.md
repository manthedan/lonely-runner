# Real lift bounds on the large set of increments

Use the hypotheses, notation and character of [the singleton proof](singletons.md). The integer [checker](lifts.py) runs in a fraction of a second.

## 1. Statement

For every $`x\in S`$ and every nonzero $`j\in B_x`$, the lifts in (1) there satisfy

```math
1.83\le s_j(x)\le5.17.
```

In particular $`\theta(j,x)=(j-\chi(x))/7\bmod1`$ lies in the middle half. If also $`0\in B_x`$, then

```math
s_1(x)\ge2.65,\qquad s_2(x)\ge2.78
```

whenever the indicated labels occur. The same bounds hold eventually under the sequential hypotheses of that note.

## 2. The rows

Take the 29 shapes from Section 2 of that note. At each $`t\ne0`$ whose row is not one of these shapes, retain a singleton nonzero entry, respecting symmetry under negation. At zero use the empty set. Write $`U_t`$ for the rows after this change. This never removes the last nonzero label except possibly at position zero. The estimates proved there give

```math
\mu(U_t\subseteq\{0\})<.1342,\qquad
\mathbb E|U_t|>2.332,\qquad
\mathbb E R(U_t)<.6668,
```

where $`R`$ is twice the indicator of size three minus the indicator of a corner row $`012`$ or $`056`$. Indeed the arithmetic check in [single.py](single.py) gives the sharper bound $`F_1^+(.145)<.00056`$ for distance-three pairs. Other losses are below $`.0001`$ by the cycle analysis and changing the row at zero costs at most $`3/h`$. The estimates on $`R`$ follow by sign deletion, since the changes cannot increase it when its definition before trimming is taken as twice the indicator of size at least three minus the indicator of any $`\{0,a,2a\}`$, $`a\ne0`$.

In the case $`C>1/5`$, we also have $`C\le28/57<.492`$ and $`C+2X_i\le21/19`$ for each nonzero column of original density $`X_i`$. Indeed the proof of [the rank refinement](singletons.md#3-a-bound-on-missing-labels) needs only that the number of positive entries in the sorted zero column is at least three. This is automatic since $`(2+11/19)/13<1/5`$. The small-depth packings may use index zero in this column. The requirement of positive indices at index sum twelve applies only to the two identical rows. The short positive part case there also requires only three. Thus the bounds hold for the original columns, hence for their subsets after trimming.

For a shape $`U`$ with at least one nonzero label, let $`i(U)`$ be the first nonzero label on the shortest forward arc containing all the nonzero labels, and $`w(U)`$ its width. This is unambiguous and $`0\le w(U)\le2`$. We claim for $`t\in S`$ that the real lifts on these labels occur in this order, with differences equal to the forward distances on the arc.

Indeed, by (1) of the singleton proof any difference of two lifts has absolute value at most five, by comparison on a regular triangle. We may choose the triangle to have a second row with at least two nonzero labels. To see this, the density of such rows in the trimmed set is greater than $`.41`$, since the average number of nonzero labels is greater than $`2.332-.492`$ and no row has more than three. The exclusions on this second position from missing labels at it or the third position, or from failure of primitivity, cost less than $`2\cdot.034+.1342+.087<.41`$. Here the first $`.034`$ suffices because a position with a nonzero label can fail membership in $`S`$ only through the arithmetic exclusions and zero itself. Varying the second label too makes a difference of absolute value five impossible. Thus the desired signs and distances follow from congruence modulo seven.

Put

```math
L(t)=s_{i(U_t)}(t)-1\qquad (t\in S).
```

By negation,

```math
L(t)+L(-t)=5-w(U_t). \tag{2}
```

## 3. A minimum over markers

Use all 27 shapes $`Y`$ containing a nonzero label. For each use the designated label $`j=i(Y)`$. In order of increasing binary mask $`\sum_{u\in Y}2^u`$, the targets $`100A(Y)`$ are

```math
\begin{gathered}
83,165,90,178,89,167,97,85,91,90,85,95,97,95,\\
92,93,98,94,98,94,95,99,99,86,95,95,99.
\end{gathered}
```

Let $`e`$ be the minimum of $`s_j(x)-1-A(Y)`$ over all $`x\in S`$ and markers $`Y\subseteq B_x`$, using the original rows. Choose a minimizer $`x,Y,j`$. Thus $`L(t)\ge A(U_t)+e`$ on $`S`$.

Take $`y`$ uniformly in $`H`$, put $`z=-x-y`$, $`U=U_y,\ V=U_z`$. Call this sample bad if $`\gcd(x,y,h)>1`$. Its probability is at most $`r(x)<.087`$. Otherwise each endpoint is called active if its position lies in $`S`$. On a good sample, mark an endpoint as masked if its row contains a nonzero label but it is inactive. The expected masked fraction of the two endpoints, counting bad samples as unmasked, is less than $`.034`$ by the sharpened bound $`.0335`$ for (5) of the singleton proof in [single.py](single.py).

Let $`P`$ denote the probability that both endpoints are active on a good sample, $`Q`$ that exactly one is. We have

```math
P-Q\ge 1-.087-4\cdot.170>0.
```

Define a score $`W`$ by the following three rules.

* With two active endpoints, put $`d=\langle j+i(U)+i(V)\rangle`$ in the range one to six, and set

```math
W=\frac{w(U)+w(V)}2+d-1-A(Y).
```

* With one active endpoint of shape $`U'`$, put

```math
W=\frac{w(U')-5}2+A(U').
```

* On bad samples and samples with no active endpoints, put $`W=0`$.

Then

```math
e(P-Q)\ge\mathbb E W. \tag{3}
```

Indeed with two active endpoints, (1) of the singleton proof and the congruence modulo seven give the exact equation

```math
A(Y)+e+L(y)+L(z)=4+d.
```

The expected contribution of $`L`$ from all active endpoints on good samples, counting both endpoints, equals the corresponding contribution of $`(5-w)/2`$ by (2). This uses that each endpoint has a negation-invariant marginal on these positions. On samples with just one active endpoint, the contribution of $`L`$ is at least $`A(U')+e`$. Subtracting these samples in the equation just displayed gives (3).

## 4. The finite inequalities

The checker proves $`\mathbb E W>0`$ for all 27 markers, both when $`C>1/5`$ and when $`C\le1/5`$. Here are the details. Give an endpoint with row $`U`$ the following vector of features

```math
\begin{aligned}
  G={}&(1_{\mathrm{bad}},1_{\mathrm{masked}},-|U|,1_{\{U\subseteq\{0\}\}},R(U),1_{\{0\in U\}},\\
  &\hspace{3em}1_{\{0\in U\}}+2\cdot1_{\{i\in U\}}\ (i=1,2,3)).
\end{aligned}
```

Let $`G_*`$ be the average of the two endpoint vectors. Its mean is bounded coordinatewise by

```math
b=(.087,.034,-2.332,.1342,.6668,.492,21/19,21/19,21/19).
```

When $`C\le1/5`$, omit the last three coordinates and use $`.2001`$ in place of $`.492`$. Take the indicated nonnegative multiplier vector $`\lambda`$ from `weights`, dividing all its entries by $`10000`$. The check proves

```math
\mathbb E(W+\lambda\cdot G_*)>\lambda\cdot b.
```

For bad samples this bound holds conditionally by averaging each endpoint with its negative. On good samples form a directed graph on rows with their possible mask flags. Use edges $`U\to -V`$ when a triple from $`Y,U,V`$ can sum to zero only as $`0+0+0`$. The endpoint distribution of the sample gives a circulation, since the good positions are invariant under $`y\mapsto -x-y`$ and also under negation, and the flags are negation-invariant. The checker uses every possible edge and both flag choices when permitted. It constructs potentials with

```math
P(-V)-P(U)\le W+\lambda\cdot G_*-\lambda\cdot b-\epsilon
```

for some $`\epsilon>0`$, suppressing the flag arguments here. It scales by $`20000`$ and uses $`\lfloor 20000\lambda\cdot b\rfloor+1`$ as strict threshold. All edges are verified directly with integers. Summing against the circulation proves the stated bound.

Consequently $`e>0`$ by (3). Applying the minima and then negating gives the result. We retain the full table for the next argument. In particular, on $`S`$ the trimmed shape $`U_t`$ satisfies

```math
1+A(U_t)\le s_{i(U_t)}(t)\le 6-w(U_t)-A(-U_t).\tag{4}
```

In the sequential setting some feature bounds, for instance $`21/19`$, may acquire an $`o(1)`$ error. The strict inequality for the finitely many certificates absorbs this error.
