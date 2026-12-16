# 1. Signed sizes, periods and levels

[Back to the theorem](README.md)

A **forbidden relation** on three subsets of a common cyclic group $`H`$
means that a specified signed sum of one point from each set cannot
equal a specified element of $`H`$. We allow a set to occur more than
once, with independent choices of its points. We may choose any two
as the input sets and move signs and translations between the terms.
This convention takes care of all carries when lifting labels from
a quotient to cosets of $`H`$.

Throughout this section $`|H|`$ divides the integer $`n`$ of the theorem.
Use its parameter $`\lambda`$, even when passing to a subgroup. Thus
if $`\lambda=0`$ every prime dividing $`|H|`$ is one modulo three.
Otherwise every divisor $`d\mid |H|`$ with $`d\equiv2\bmod3`$
satisfies $`d\lambda\ge1`$. Put

```math
\gamma=\frac{2-\lambda}{1+\lambda},\qquad
x(A)=3|A|/|H|-1-\lambda,\qquad u=x_+,\quad v=(-x)_+,\quad w=\gamma v.
```

A set, or its label, is **high** if $`u>0`$. All the inequalities
below are homogeneous in $`x,u,v,w`$ and can equally be used after
multiplying them by the common capacity $`|H|`$.

## 1.1. The elementary estimates

For a forbidden relation on nonempty $`A,B,C`$ take $`d`$ to be
the index in $`H`$ of the stabilizer of the sum of the signed
inputs. The projected sets in the quotient still have a forbidden
relation. By Kneser's theorem the three projected sizes sum to
at most $`d+1`$. Write $`b_A=3|\pi_d A|-d`$ and similarly for the
other sets. Then

```math
b_A\ge d(x(A)+\lambda),\qquad b_A+b_B+b_C\le3,\qquad d>1. \tag{1}
```

A projected set is called aperiodic if its stabilizer is trivial.
Each projected input is aperiodic since its signed sum with the
other input is aperiodic. When $`d\equiv1\bmod3`$, each $`b`$ is $`-1`$
modulo three, and is at least two if the set is high. When
$`d\equiv2\bmod3`$, a high set has $`b>d\lambda\ge1`$, hence $`b\ge4`$.

**Two high sets.** If $`A,A'`$ are high in a forbidden relation
with $`B`$, then

```math
w(B)\ge\max(u(A),u(A')). \tag{2}
```

An empty $`B`$ has $`w(B)=2-\lambda`$, which suffices. Otherwise

```math
d v(B)\ge b_A-1+d\lambda\ge1+d\lambda,\qquad
d u(A)\le b_A-d\lambda.
```

The ratio $`(b_A-d\lambda)/(b_A-1+d\lambda)`$ is at most $`\gamma`$.
Indeed it is at most one for $`2d\lambda\ge1`$, and otherwise at
most its value for $`b_A=2`$, which is at most $`\gamma`$.

**One high set.** If $`A`$ is high in a forbidden relation with
$`B,C`$, then

```math
v(B)+v(C)\ge 2u(A)/5,\qquad
v(B)+v(C)\ge u(A)/2\quad\text{when }\lambda\ge1/11. \tag{3}
```

This holds if either set is empty. If the weaker bound fails,
the sum of the three $`x`$ values is positive, so (1) forces
$`d\lambda<1`$ and $`d\equiv1\bmod3`$. Then
$`b_A\le3+d(v(B)+v(C))<3+2b_A/5`$, so $`b_A=2`$.
Now $`d(v(B)+v(C))<1`$ forces both other integers at least two,
impossible. For the stronger bound the same argument gives
$`b_A<6`$, leaving $`b_A=5`$ to consider. In that case
$`d(v(B)+v(C))\ge2+2d\lambda>5/2`$ since $`d\ge7`$, a contradiction.

For instance, if $`(Y-Y)\cap C=\varnothing`$ and $`x(C)>0`$, taking
$`Y`$ twice gives $`x(Y)\le-x(C)/5`$. This implication will also be
used for singleton groups.

## 1.2. Comparing two periods

For a set $`A`$ in $`H`$, let $`A[d]`$ be the full inverse image of
its projection to the quotient of order $`d`$. If the projection
is aperiodic and $`d\nmid e`$, then

```math
|A[d]\triangle A[e]|\ge |H|/d. \tag{4}
```

Indeed some class modulo $`(d,e)`$ has partial membership in the
projection at $`d`$. On this class the choices modulo $`d,e`$ are
independent after fixing the common residue, by the Chinese
remainder theorem. For each choice modulo $`e`$ the fraction of
disagreement is at least $`(d,e)/d`$.

**Comparison lemma.** Suppose $`A,A',B`$ and $`A,C,D`$ have forbidden
relations, where $`A,A'`$ are high. Write $`u=u(A)`$. Then

```math
w(B)+\max(w(C),w(D))\ge 2u. \tag{5}
```

Put $`\theta=2/\gamma`$, so $`(\theta-1)u\le3\lambda`$. If (5)
fails, (2) gives

```math
v(C),v(D)<\theta u-v(B)\le u/\gamma\le1+\lambda.
```

In particular $`C,D`$ are nonempty. If $`B`$ is empty, then
$`u-v(C)>1+\lambda-(\theta-1)u\ge1-2\lambda`$ gives
$`|A|+|C|>|H|`$, impossible.

Apply (1) at index $`d`$ for the first relation with $`A,A'`$ as
inputs. As in (2),

```math
v(B)\ge(b_A-1)/d+\lambda,\qquad
\theta u-v(B)\le1/d-2\lambda+(\theta-1)u\le1/d+\lambda.
```

For the second relation use (1) at index $`e`$, with $`A,C`$ as
inputs, writing primes on the projected integers. Necessarily
$`e>d`$. Otherwise both $`b'_C,b'_D`$ exceed $`-1`$. For $`e\equiv1`$
all three would then be at least two, while for $`e\equiv2`$
we would have $`b'_A\ge4`$ and both others at least one.

Since $`A`$ is contained in both projection inverse images,

```math
\begin{aligned}
  \frac{|A[d]\triangle A[e]|}{|H|}
  &\le\frac{b_A/d+b'_A/e-2u-2\lambda}{3}\\
  &<\frac1e+\frac{b_A/d-2v(B)-4\lambda+2(\theta-1)u}{3}
    \le\frac1e.
\end{aligned}
```

Here $`b'_A/e\le3/e+v(C)+v(D)-2\lambda`$, and the last numerator
is at most $`(2-b_A)/d\le0`$. By (4) we have $`d\mid e`$ and then
$`A[d]=A[e]`$ since any discrepancy has size at least $`|H|/e`$.
Enlarging $`A`$ to this set preserves the second forbidden relation.
The enlarged sum with the signed $`C`$ has stabilizer of index
at most $`d`$, already shown impossible.

## 1.3. The level rule

Consider a collection of labeled sets with specified forbidden
relations. Assume every high label occurs in at least one relation
with a second high label. Write $`I`$ for the set of high labels.
With every ordering $`(i,j,k)`$ of every relation allowed, put

```math
T_i=\min_{(i,j,k):\,j\in I}w_k,\qquad
B_i=\min_{(i,j,k)}\max(w_j,w_k)\qquad(i\in I).
```

By (5), $`B_i+T_i\ge2u_i`$, and $`B_i\le T_i`$. At level $`z>0`$
let

```math
K=\{i\in I:T_i\ge z\},\quad L=\{i\in I:B_i\ge z\},\quad
V=\{i:w_i\ge z\}.
```

Thus $`L\subseteq K\subseteq I`$ and $`I\cap V=\varnothing`$.
In any forbidden relation a label of $`K`$ paired with any high
label forces the third label into $`V`$. A label of $`L`$ paired
with any label outside $`V`$ does the same.

For any part $`F`$ of the label space,

```math
\gamma\sum_{i\in F}x_i\le\int_0^\infty
  \left[\frac{\gamma}{2}(|K\cap F|+|L\cap F|)-|V\cap F|\right]dz.
\tag{6}
```

This follows by integrating the indicators. When convenient we
may decrease $`B_i,T_i`$ by a common factor depending on $`i`$ so that
$`B_i+T_i=2u_i`$. The two forcing rules are preserved and (6)
then holds with equality.

In Sections 3, 4 and 6 we use $`w=2v`$. This is permitted in
(2) and (5), as $`2\ge\gamma`$, and in the level rule with
$`\gamma`$ replaced by two throughout. The size parameter
$`\lambda`$ and the definition of $`x`$ remain unchanged.
