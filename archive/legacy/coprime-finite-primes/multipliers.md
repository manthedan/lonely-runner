# Exact one-third sampling on a cyclic group

This is the cyclic instance of the sampling law in the
[weighted sum-free theorem](../weighted-sum-free/). We include
the short independent calculation and derive the exact
optimization for primitive triples used in the [unit gap](units/).
For the earlier random multiplier method see
[Alon and Kleitman, pp. 23–24](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Sum-free%20subsets.pdf#page=12).

## 1. A symmetric matrix

For $`n>1`$, let $`D=\mathbf Z/n`$. Set

```math
F(t)=\mathbf{1}_{[1/3,2/3)}(t\bmod1),\qquad
P_{x,y}=F(xy/n)\quad(x,y\in D).
```

Each column is an ordinary sum-free set, since the half-open
interval is sum-free on the circle. Let $`\chi`$ be the nonprincipal
Dirichlet character modulo three, including the value zero on
multiples of three. Draw $`y\in D`$ with probability proportional to

```math
w(y)=\prod_{p\mid\gcd(y,n)}(1-\chi(p)).
```

The prime divisors in each product are distinct. Then

```math
\Pr(P_{x,y}=1)=1/3\quad(x\ne0). \tag{1}
```

Indeed for any $`m`$ the count among all residues in the middle
third is $`(m-\chi(m))/3`$, including the empty interval at $`m=1`$.
Among residues of exact order $`m`$ the probability under uniform
sampling in that orbit is $`(1-g(m))/3`$, with

```math
g(m)=\frac{(\mu*\chi)(m)}{\varphi(m)},
```

by Möbius inversion. Here $`\mu`$ is the Möbius function. In
particular $`g(1)=1`$ and

```math
g(p^a)=\frac{(\chi(p)-1)\chi(p)^{a-1}}{\varphi(p^a)}
  \quad(a\ge1)
```

using $`0^0=1`$.

The law of $`y`$ is invariant under units, and its prime-power
coordinates are independent. For fixed $`x`$ of order $`m`$, the order
of $`xy`$ is $`m/\gcd(y,m)`$. In each coordinate $`p^b\Vert m`$ the
reduction of $`y`$ modulo $`p^b`$ has the same law as if sampling there
directly. Its weights are one on units and $`1-\chi(p)`$ on all
multiples of $`p`$. The expectation of $`g`$ of the resulting order in
this coordinate is zero. The unnormalized sum is

```math
\varphi(p^b) g(p^b)+(1-\chi(p))
\sum_{a=0}^{b-1}\varphi(p^a)g(p^a)
  =(\chi(p)-1)\chi(p)^{b-1}+(1-\chi(p))\chi(p)^{b-1}=0.
```

Independence and multiplicativity prove (1).

Write $`\kappa=\Pr(y=0)`$, explicitly

```math
\kappa=\frac1n\prod_{p\mid n}
  \frac{1-\chi(p)}{1-\chi(p)/p}.
```

Then for every nonnegative weighting of the nonzero residues,
some ordinary sum-free set has weight at least the fraction

```math
\frac1{3(1-\kappa)} \tag{2}
```

of the total, by conditioning on $`y\ne0`$. The same holds for
sequences with multiplicity. The fraction is optimal among the
columns of $`P`$. Take the very same law conditioned on nonzero as
the weighting of $`x`$. By symmetry every nonzero column collects
exactly (2). This statement of optimality concerns only the
middle-third method. If a prime one modulo three divides $`n`$, the
bound $`1/3`$ is optimal even allowing arbitrary ordinary sum-free
sets, by putting equal weights on all nonzero members of that
prime-order subgroup and applying Cauchy–Davenport.

## 2. An optimization for primitive triples

Call $`x,y,x+y`$ a primitive triple in $`D`$ when $`(x,y,n)=1`$.
Let $`M(D)`$ be the maximum size of a set without primitive triples.
Call $`h:D\to[0,1]`$ feasible when for every primitive triple on
which all values are positive the three values sum to at most one,
counting multiplicity. The maximum $`\Phi(D)`$ of $`\sum h`$ over
feasible functions satisfies

```math
\max(n/3,M(D))\le\Phi(D)
  =\frac13\max_{X\subseteq W}(|W|+2|X|)\le M(D)+1/3, \tag{3}
```

where the maximum over nested sets in $`D`$ forbids a primitive triple
in $`W`$ meeting $`X`$.

Indeed feasibility is a closed condition. Among all maximizers
take one maximizing the sum of squares. In its positive support
$`W`$ every vertex isolated from primitive triples within $`W`$
has value one. Let these vertices be $`X`$. Every other vertex
of $`W`$ has value strictly between zero and one. Scale all these
values about $`1/3`$ by a common factor $`1\pm\epsilon`$. For small
$`\epsilon`$ both choices preserve feasibility since every relevant
triple has all three positions scaled and their limiting center
sum is one. Maximality and strict convexity imply every scaled
value was already $`1/3`$. Conversely these assignments on any
admissible $`X,W`$ are feasible. This gives the equality in (3).

Now $`X`$ together with any ordinary sum-free subset of $`W\setminus X`$
has no primitive triple. Apply (1) to $`W\setminus X`$ with zero
removed. This proves the final inequality. In particular, if every
prime dividing $`n`$ is one modulo three and the ordinary maximum
$`(n-1)/3`$ is correct for $`M(D)`$, then $`\Phi(D)=n/3`$.

If $`\Phi(D)>M(D)`$, an optimizing pair must have
$`0\in W\setminus X`$ and $`X`$ contains no units by $`0+x=x`$.
Also all choices by (1) with positive probability give maximizers
on adjoining $`X`$. When $`\kappa>0`$, the zero multiplier gives
$`X`$ itself as a maximizer and hence $`W=X\cup\{0\}`$.

## 3. Exact value of the optimization

Suppose $`n>1`$ is coprime to six. Then in fact

```math
\Phi(D)=\max(n/3,M(D)). \tag{4}
```

If $`M(D)<n/3`$ the unique optimizing function is the constant $`1/3`$.
If $`n`$ has a prime divisor two modulo three, and the ordinary
maximum and classification are correct for $`M(D)`$, the only
optimizing functions are indicators of the ordinary maximizers.

For the proof abbreviate $`M=M(D)`$ and $`R=W\setminus X`$. We use
two observations.

* If $`\Phi(D)>M`$, we saw that $`0\in R`$, $`X`$ contains no unit,
  and every choice by the multiplier law gives a maximum
  independent set on adjoining $`X`$. In particular $`R`$ must contain
  some unit, since otherwise one can adjoin zero as well. Indeed
  a triple containing zero either has a repeated point or two
  opposite points, and is imprimitive when they are nonunits.
* If $`u,2u\in R`$ with $`u`$ a unit, the translates $`X+u,X-u`$ are
  disjoint subsets of $`D\setminus W`$. This follows from the
  forbidden triples through $`X`$ using $`u`$ for containment and
  $`2u`$ for disjointness. In particular $`|W|+2|X|\le n`$.

We claim that in the first observation a unit $`u\in R`$ necessarily
gives some such doubling pair. Write $`n=3k+\epsilon`$,
$`\epsilon\in\{1,2\}`$. Since $`k`$ is a unit, choose a unit multiplier
sending $`u`$ to $`k`$. Every such multiplier occurs with positive
probability. The chosen points of $`R`$ then lie in
$`I_n=[k+1,n-k-1]`$ in the scaled coordinates. For $`\epsilon=1`$ the
only obstruction to also adjoining $`k`$ is $`2k`$ in the chosen set,
since $`k+I_n`$ misses $`I_n`$ and $`I_n+I_n`$ misses $`k`$. Thus $`2u`$
must belong to $`R`$. For $`\epsilon=2`$ one also has to exclude
$`2k+1`$, the residue with double $`k`$. In fact $`k+I_n`$ meets $`I_n`$
only at $`2k+1`$, and only the two inputs $`2k+1,2k+1`$ in $`I_n`$
can sum to $`k`$. So $`2u`$ or $`u/2`$ must be in $`R`$ in this case.
All putative new primitive triples here are within $`R`$, since
$`X`$ is isolated in $`W`$.

Consequently $`\Phi(D)>M`$ implies $`\Phi(D)\le n/3`$, proving (4).
If $`M<n/3`$ then $`n\equiv1\bmod3`$ and equality holds in the
disjoint translates bound. Every unit $`u`$ in $`R`$ gives both
$`2u,4u\in R`$, and we have

```math
(X+u)\sqcup(X-u)=(X+2u)\sqcup(X-2u).
```

At any nontrivial character with angle $`\theta`$ on $`u`$ the
coefficient of $`1_X`$ must vanish since $`\cos\theta\ne\cos2\theta`$
on nontrivial roots of order prime to three. Thus $`X`$ is empty
and $`W=D`$. In particular the maximizer chosen by the sum-of-squares
criterion is constant $`1/3`$, which also proves uniqueness since
every other vector of the same sum has strictly larger sum of squares.

### When all maximizers are ordinary lifts

Assume $`M=(1+1/l)n/3`$ where $`l`$ is the least prime divisor two
modulo three, and all maximizers are inverse images of ordinary
maximizers modulo $`l`$. In an optimizing pair we have
$`|W|+2|X|=3M>n`$. Thus no pair $`u,2u`$ of units lies in $`R`$.

First suppose $`0\notin R`$. The mean cardinality of
$`B_y=X\cup(R\cap S_y)`$, with $`S_y`$ the column indexed by $`y`$,
is $`M`$. Thus all choices in the law give maximizers. As before
$`R`$ has no units by the endpoint argument. Consequently all $`B_y`$
have the same unit part, and as the assumed lifts are determined
by their unit parts, they are identical. Each point of $`R`$ would
have inclusion probability $`1/3`$, so $`R`$ is empty.

If $`0\in R`$, the expectation is $`M-1/3`$. Therefore $`B_y`$ is a
maximizer with probability at least $`2/3`$. All these maximizers
must be identical. Indeed $`X`$ contains no unit. If distinct
ordinary maximizers modulo $`l`$ occurred, $`R`$ would contain all
unit lifts of both sets of residues. One ordinary maximum set
$`F\subset\mathbf F_l`$ satisfies $`F+F=\mathbf F_l\setminus F`$
by Cauchy–Davenport. Thus the union of two distinct such sets
contains a triple, which lifts by the Chinese remainder theorem
to a triple of three units $`a,b,a+b`$ in $`R`$. This contradicts
$`|W|+2|X|>n`$, since $`X+a,X-b`$ would again be disjoint subsets
of the complement of $`W`$. The asserted unique maximizing pattern
has a unit, necessarily in $`R`$, so it is attained with probability
at most $`1/3`$, the final contradiction.

Finally let $`h`$ be any optimizer, $`W`$ its positive support
and $`X`$ the isolated vertices in that support. On $`X`$ the
function must be one. The remaining positive values are
strictly below one, so the two-sided small scaling of §2 is
still feasible and maximality implies their sum is
$`|W\setminus X|/3`$. Replacing them all by $`1/3`$ gives an
optimizing pair with the same support and isolated vertices.
The preceding classification gives $`W=X`$, so $`h`$ is binary.
