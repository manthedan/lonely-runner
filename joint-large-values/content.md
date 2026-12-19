# Removing a large common divisor at a peak

[Theorem and notation](README.md#1-theorem) · [Path estimates](paths.md#2-repeated-multiplier-choices)

## 1. Counting a label only once

Use the second-type samples $`u`$ and the incidences of [Paths §4](paths.md#4-from-the-first-to-the-second-type). Write the incidences at each $`u`$ as

```math
(m,j\bmod m,v,n),\qquad |n-u v|\le R
```

with $`1\le R\lesssim1`$, taking the prime, branch and other data in (14) to be fixed by $`u,m,j\bmod m`$. In particular the integer $`j`$ used in (14) is fixed by these data. We have $`\gtrsim N L`$ incidences per sample.

The content of $`(v,n)`$ means $`c=\gcd(v,n)`$. A fixed $`(v,n)`$ occurs in $`\lesssim L`$ incidences. Indeed the congruence $`n+j v\equiv0\bmod m`$ has at most $`(m,c)`$ solutions $`j\bmod m`$, so this follows from

```math
\sum_{m\lesssim L}(m,c)
  \le\sum_{a\mid c}a\!\!\sum_{\substack{m\lesssim L\\a\mid m}}1
  \lesssim L.
```

Thus any $`\gtrsim N L`$ incidences at one sample involve $`\gtrsim N`$ distinct vectors and labels.

**Lemma 5.** At $`\gtrsim h`$ samples each we can retain $`\gtrsim N L`$ incidences with $`c\lesssim1`$.

Suppose otherwise, so along a subsequence there is a scale $`C_1`$ growing by a positive power with $`\gtrsim N`$ distinct such vectors of content $`c\in[C_1,2C_1]`$ at each of $`\gtrsim h`$ samples. Indeed we may first group all incidences by dyadic content and retain a band with total $`\gtrsim h N L`$. There are $`\lesssim N L`$ incidences per sample by the preceding calculation. A band of subpower content on a subsequence gives the lemma there.

## 2. A bound on the content scale

Use the symmetric parallelogram

```math
\mathcal B_u=\{(x,y):|x|\le Y,\ |y-u x|\le R\}.
```

Call a line shortest if it passes through zero and a shortest nonzero integer vector for the norm having this parallelogram as unit ball. Choose one such line per sample.

If $`\gtrsim h`$ samples each have $`\gtrsim N`$ vectors on this line, let $`(q,b)`$ be a primitive generator with $`q>0`$. We have

```math
q\lesssim h,\qquad |u-b/q|\le 2R/Y.
```

Indeed $`\gtrsim N`$ labels are multiples of $`q`$ in $`[Y/2,Y]`$, and each gives the indicated approximation. Only subpower many $`q`$ are possible by summing divisor counts of labels. Since there are $`\lesssim q`$ choices for $`b`$ and each fraction can accommodate only subpower many samples by spacing, some $`q\gtrsim h`$ must occur. Its multiples form a forbidden progression of length $`\lesssim N`$ in the label interval.

We may therefore retain $`\gtrsim h`$ samples with $`\gtrsim N`$ vectors off that line. For given $`c`$, division by $`c`$ maps such vectors into $`\mathcal B_u/c`$. If any occur, this smaller body also contains a shortest vector on the chosen line. Hence the number is $`O(Y R/c^2)`$, by triangulating the hull using the integer points in the body and using area at least $`1/2`$ per triangle. Summing over the band gives

```math
N\lesssim Y/C_1,\qquad C_1\lesssim h.
```

## 3. Applying the path estimate once more

For $`c`$ in the band put $`V_c=\{v\in V:c\mid v\}`$. We have $`\sum_c |V_c|\lesssim N`$ by divisors. We claim some $`c`$ with $`|V_c|\gtrsim N/C_1`$ satisfies, at $`\gtrsim h`$ of the retained samples,

```math
\#\{v\in V_c:\|u v/c\|\le R/c\}\gtrsim |V_c|. \tag{15}
```

In fact the sum of the left sides over $`u,c`$ is $`\gtrsim h N`$ by the vector counts. For each $`c`$ the sum over $`u`$ is at most $`\lesssim h |V_c|`$. We may thus choose $`c`$ with $`|V_c|\gtrsim N/C_1`$ and the sum over $`u`$ at least $`\gtrsim h |V_c|`$, proving (15).

Write

```math
G(t)=|V_c|^{-1}\sum_{v\in V_c} e(t v/c).
```

At each sample of (15), apply the nonnegative Fejér kernel of length $`\lfloor c/(8R)\rfloor`$ to $`u v/c`$ and average over $`v\in V_c`$. Its lower bound $`\gtrsim c`$ on the tested interval gives

```math
\sum_{1\le d\le c}|G(d u)|\gtrsim c.
```

Since $`|G|\le1`$, there are $`\gtrsim c`$ choices of $`d\asymp_* c`$ with $`|G(d u)|\gtrsim1`$. By Parseval and the derivative estimate on cells of length comparable to $`c/Y`$ as in [Paths §1](paths.md#1-separated-samples-and-occupancy), all such multiples from all these samples are in

```math
\lesssim (Y/c)/|V_c|\lesssim h
```

cells. This contradicts [Lemma 4](paths.md#2-repeated-multiplier-choices) at the second type with $`\ell=P'=c`$. This proves Lemma 5.

## 4. The resulting congruences

For each retained $`u`$ fix $`c`$ and $`g=\gcd(m,c)`$ by a further restriction, still with $`\gtrsim N L`$ incidences. These choices may depend on $`u`$. Use the primitive vectors

```math
x=(x_1,x_2)=(v/c,n/c),\qquad q=m/g.
```

By (14), $`x_2+j x_1\equiv0\bmod q`$, so $`x_1`$ is a unit modulo $`q`$. We will also need the additional congruence at $`p`$. Since $`p\nmid v`$, we have $`p\nmid c g`$.

Thus for each $`q\asymp_* L`$ and each residue $`j\bmod q`$ we have a list of at most $`g\lesssim1`$ predictions

```math
i=(p,a,b),\qquad a=1+\nu_p(q),\qquad b\bmod p^a,
```

one for each choice of $`j\bmod m`$ above that residue which participated in the construction. Use $`b=j+m k\bmod p^a`$ from (14). We allow repeated entries. Call $`i`$ compatible with $`x`$ when

```math
p\nmid x_1,\qquad x_2+b x_1\equiv0\bmod p^a. \tag{16}
```

Here and below $`p\in[P,2P]`$ is prime, with $`P=H^\beta`$ as in [Transfer §1](transfer.md#1-target-times), and $`1\le a\le 1+2/\beta`$.

For the set $`\mathcal X_u`$ of primitive vectors occurring in the retained incidences, we have

```math
\#\mathcal X_u\lesssim N,\qquad \mathcal X_u\subset\mathcal B_u,\qquad
c x_1\in V.
```

When $`x_1`$ is a unit modulo $`q`$, read the list at the residue $`j=-x_2/x_1\bmod q`$. Otherwise use the empty list. The total number of compatible entries so read, summed over $`x\in\mathcal X_u`$ and $`q`$, is $`\gtrsim N L`$ by construction.
