# Common matching for many linear forms

**Preprint for independent review, 16 December 2026.** AI-assisted companion to [the main paper](README.md). A finite field identity
gives a power bound for every number of forms. It has no
restriction to arithmetic progressions of slopes. In particular
at primes at least eleven the available powers at three and four
forms exceed $`11`$ and $`9`$ respectively.

## 1. Statement

Take the group with tested primes as in [the main theorem](README.md).
Let $`t_1,\ldots,t_k`$ be integers, let $`F_i`$ be nonnegative bounded
measurable functions and let $`E`$ be a measurable set of translations.
Assume for almost all primitive $`(h,q)`$ with $`q\in E`$ that

```math
\sum_i F_i(h+t_iq)\ge1 .
```

Write $`P`$ for the smallest tested prime and $`z=1-|E|`$. Then

```math
\sum_i\int F_i\ge1-z^\kappa \tag{1}
```

with the following valid exponents.

* Whenever $`P>k`$, take $`\kappa=\log P/\log(P/(P-k))`$.
* A stronger exponent follows by downward recursion. Start at
  any prime $`Q>k`$ with this first bound. At $`p<Q`$ let $`a`$ be
  the inverse exponent already proved for primes above $`p`$, and
  put $`d=\#\{t_i\bmod p\}`$ or use any upper bound on this number
  at most $`p`$. Then the new inverse exponent can be taken to be

```math
b=\max\left(a,\,
          a+\frac{\log\left(p/(p-1+(p-d)(p^a-1)/d)\right)}{\log p}
                        \right). \tag{2}
```

  The step requires $`a\le1`$. One can include any omitted prime with arguments independent of the added coordinate. This only weakens the primitive-pair hypothesis.

To use an upper bound for an inverse exponent simply weaken the tail estimate to that exponent before taking the step.

Starting at $`47`$ and taking $`d=\min(p,k)`$ gives in particular the
following exponents, rounded down.

```math
\begin{array}{c|rrrrr}
 &k=3&k=4&k=5&k=6&k=7\\\hline
 P=11&11.4&9.5&8.4&7.5&6.9\\
 P=7&6.8&5.9&5.2&4.8&4.4\\
 P=5&3.8&3.3&3.0& &
\end{array}
```

## 2. Proof

First work on finitely many tested primes. Remove the smallest
prime $`p`$ by averaging its whole coordinate conditional on
residues, projecting the translation set by positive-measure
fibers. For fixed typical tail labels and a lift of the translation
in such a fiber, averaging the input in residue $`x`$ gives the
correct conditional averages at $`x+t_i j`$ for translation residue
$`j`$. Thus the smaller theorem with inverse exponent $`a`$ gives

```math
D(x,j):=1-\sum_i f_i(x+t_i j)\le u_j^{1/a}
                     \qquad ((x,j)\ne(0,0)), \tag{3}
```

where $`f_i`$ are the conditional means, $`u_j`$ the conditional
complement probabilities of $`E`$. The empty tail admits any
positive exponent by direct integration. Let

```math
\delta=1-\sum_i\int F_i>0,\quad
      M_j=\max_x(D(x,j)-\delta),\quad v=u_0^{1/a}.
```

Each $`D(\cdot,j)`$ has mean $`\delta`$, so $`M_j\ge0`$, and
$`u_j\ge\delta^a`$ for nonzero $`j`$. If $`v\ge\delta`$ we are done.
Otherwise

```math
M_0\ge(p-1)(\delta-v),\qquad
              p\delta\le1+(p-1)v . \tag{4}
```

The key identity concerns the mean-zero function $`L=D-\delta`$,
a sum of mean-zero functions of the $`d`$ distinct directions.
For each point $`(x,j)`$,

```math
pL(x,j)=\sum_{t\text{ distinct mod }p}
                        \sum_{r\bmod p} L(x+t(j-r),r). \tag{5}
```

Indeed each component contributes itself $`p`$ times from its own
direction and zero from every other direction. Thus

```math
M_j\le(d/p)\sum_r M_r\quad\text{for every }j .
```

Suppose $`d<p`$. Scale all $`M_j`$ down by the same factor to make
their sum $`pM_0/d`$, using the original $`M_0`$ in this expression.
The resulting numbers are at most the original $`M_0`$ by (5).
The nonzero indices now have total at least $`(p-d)M_0/d`$.
By the chord inequality for the increasing concave function
$`(\delta+x)^a`$ on $`[0,M_0]`$ and (3),

```math
pz\ge u_0+(p-1)\delta^a+
              \frac{p-d}{d}\big((\delta+M_0)^a-\delta^a\big).
```

This also holds for $`d=p`$ by dropping the last term.

Put $`w=v/\delta`$. By (4),

```math
\frac{pz}{\delta^a}\ge
             w^a+p-1+\frac{p-d}d\big((p-(p-1)w)^a-1\big).
```

To obtain (1) with inverse exponent $`b\ge a`$, compare this
concave lower bound to the convex $`p(p-(p-1)w)^{a-b}`$, which
dominates $`p\delta^{b-a}`$ by (4). At one the two agree, and at
zero the required inequality is precisely (2). In particular one
may preserve the exponent whenever $`p>d`$ and
$`p^a\ge p/(p-d)`$. For $`P>k`$ start with $`a=\log(P/(P-k))/\log P`$. Then $`0<a\le1`$, and for all $`p\ge P`$ we have $`p^a\ge P^a=P/(P-k)\ge p/(p-d)`$. This proves the first uniform claim as well.

For infinitely many tested primes keep the first $`n`$, averaging
the functions over the tail. Retain translation fibers with
relative measure above $`1/2`$. Their measures converge to $`|E|`$
by the martingale theorem. For almost any primitive pair of
retained labels with such a translation, choose a uniform
translation lift in the fiber and a uniform independent input
lift. Each form has uniform tail marginal, and the probability
of failing tail primitivity is at most twice the sum of $`q^{-2}`$
over the tail primes. Thus the averaged hypothesis holds with
right side $`1-o(1)`$ uniformly. Rescale, apply the finite theorem
and take limits. Any additional untested group can be averaged
out initially since translation preserves the Haar law.

The [rational check](check_matching_many.py) verifies the table
using logarithm bounds as in [the two-form proof](README.md).
