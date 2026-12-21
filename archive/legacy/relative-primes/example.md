# Why arbitrary heights cost a power saving

[Main results and proof index](README.md)

For every fixed $`0<\alpha<1/2`$, $`\beta>\alpha`$, we give at most $`O(N)`$ labels for which the probability of a triple as in (1) with

```math
\begin{gathered}
D_0\asymp N^{1+\beta},\qquad d\asymp N^{\beta-\alpha},\qquad
u_i\asymp N^\alpha\quad(1\le i\le3),\\
m\cdot v=0,\qquad |m_i|\asymp N^\alpha,\qquad
m\text{ primitive}
\end{gathered}
```

is $`\gg(\log N)^{-5}`$. Thus neither theorem admits a general power saving. For Theorem 2 take exponents in the interior of the indicated range.

## 1. A list of fractions

Let $`\mathcal P`$ be the primes in $`[H,2H]`$, where $`H=N^\alpha`$, and let $`L`$ be their product. Put

```math
J=N^{1+\beta-2\alpha},\qquad U=N\log H/H=o(J).
```

Use all speeds $`L u/p`$ with $`p\in\mathcal P`$ and $`(u,L)=1`$ in the integer intervals $`[J,J+U]`$ and $`[2J,2J+2U]`$. The representations are unique by reduction of fractions. There are $`O(N)`$ speeds by the prime number theorem.

Take $`u,v`$ in the first interval and $`w=u+v`$. For $`\gg U^2`$ ordered pairs we have

```math
(u,v)=1,\qquad (uvw,L)=1,\qquad
\varphi(uv)/(uv)\gg1. \tag{14}
```

Indeed any common prime of different $`u,v`$ is at most $`U`$, and a union bound using $`\sum_{n\ge2} n^{-2}<1`$ leaves a positive proportion of coprime pairs. Primes in $`\mathcal P`$ exclude proportion $`O(\sum_{p\in\mathcal P}(1/p+1/U))=o(1)`$ from the first two conditions. The average of $`\sum_{p\mid uv}1/p`$ over the interval pairs is bounded by $`O(\sum_{p\le 2J}(p^{-2}+1/(U p)))=O(1)`$. Retain pairs with this sum bounded by a sufficiently large constant, giving the final condition.

For each such pair take distinct $`p,q\in\mathcal P`$. Put

```math
x=L u/p,\qquad y=L v/q,\qquad g=(x,y)=L/(pq),\qquad
X=x/g=q u,\qquad Y=y/g=p v.
```

There are $`\gg N^2`$ ordered speed pairs.

## 2. Many branches giving a third hit

Write $`t=(\theta+k)/g`$ with $`\theta`$ uniform in $`[0,1)`$ and $`k`$ uniform modulo $`g`$ independently. At the reduced pair $`X,Y`$ require hits of radius $`T/(8N)`$ with numerators $`n'_x,n'_y`$ and

```math
D=X n'_y-Y n'_x\in[cH J/N,2cH J/N],\qquad (D,XY)=1, \tag{15}
```

where $`c>0`$ is a sufficiently small constant depending only on $`T`$. This gives probability $`\gg1/N^2`$ in $`\theta`$. Indeed the interval has length growing by a power, and (14) and inclusion-exclusion with error $`O(\tau(XY))=N^{o(1)}`$ leave $`\gg H J/N`$ possible integers. At each integer the coprime pair $`X,Y`$ gives exactly one numerator class modulo $`\mathbb Z(X,Y)`$. Its two centers have separation $`D/(XY)`$, leaving an overlap of length $`\gg 1/(N H J)`$ by small $`c`$. Events for distinct $`D`$ are disjoint.

Now $`n_x=n'_x+kX`$ and $`n_y=n'_y+kY`$. At each prime $`r\mid g`$, both are affine functions modulo $`r`$ with unit slopes, as is

```math
p n_x+q n_y=p n'_x+q n'_y+k p q w.
```

For $`r\nmid D`$, the single root of this last function has $`n_x,n_y`$ both units modulo $`r`$, by (15). Impose that root for one such $`r`$, while avoiding the roots of all three functions at every other prime of $`g`$. These events are disjoint as $`r`$ varies. Their total probability, conditional on $`\theta`$, is at least

```math
\prod_{s\mid g,\ s\ {\mathrm{prime}}}(1-3/s)
\sum_{\substack{r\mid g,\ r\nmid D\\r\ {\mathrm{prime}}}}
1/r\gg 1/\log H
```

by the Chinese remainder theorem, since $`D`$ has only boundedly many prime factors above $`H`$.

Take $`z=L w/r`$ and $`n_z=(p n_x+q n_y)/r`$. The third error is at most $`(p+q)T/(8rN)\le T/N`$. The vector $`(p,q,-r)`$ gives a primitive normal and all centers differ since the third is strictly between the first two. We have $`G=L/(pqr)`$, the three relative gcds are $`p,q,r`$, and the three displacements have absolute value $`D`$ by substitution. These verify the stated exponents.

## 3. From pairs to probability

By (15), $`(X,n_x)=(Y,n_y)=1`$. The restrictions at the primes of $`g`$ ensure $`(x,n_x)=(y,n_y)=1`$. Thus each successful pair is identified by its ordered pair of centers, using the two reduced denominators. Give this pair score one at the indicated completion. The expected sum of the scores is $`\gg1/\log H`$ and they satisfy a cap of one per ordered pair of distinct centers.

Let $`E`$ be the event of some success and $`M`$ the number of distinct hit centers. The sum is at most $`1_E M^2`$. By [Distinct tails, Theorem 1](../distinct-tails/README.md#1-the-bound), $`\mathbb E M^{5/2}\ll1`$. Hölder therefore gives

```math
1/\log H\ll \Pr(E)^{1/5}.
```

This proves the asserted lower bound.
