# Counting the compressed frequencies

[Discrete estimate](README.md#2-a-discrete-estimate) · [Cover arguments](covers.md)

## 1. Selecting a degree

Suppose the left side of [Lemma 2](README.md#2-a-discrete-estimate) is $`\gtrsim K`$. Use only positive $`m`$, handling the negative contribution separately by conjugation. Partition the circle at width $`\asymp1/T`$ for $`T=Y/D`$. Denote by $`w`$ the center of the cell containing $`m z`$ modulo one, and choose the integer $`I`$ with $`m z-w-I=O(1/T)`$. Write $`A_w`$ for the number of pairs $`(z,m)`$ at this cell, ignoring all weights and coprimality. Then (5) at $`X/D`$ gives

```math
\sum_w A_w^2\lesssim K P^2/D^2,\qquad
\sum_w A_w\lesssim KP/D^2. \tag{8}
```

Indeed $`K P/(X D)`$ saves a power.

Pick a dyadic family of $`W`$ cells with $`A_w\asymp A`$ retaining contribution $`\gtrsim K`$ in absolute value. Define

```math
\ell=\frac{W A D^2}{K},\qquad R=h\ell^2.
```

Then $`1\lesssim\ell\lesssim P`$, using $`|F|\le1`$, at most $`O(D^2)`$ choices of $`p,j`$ per pair, and (8). Also $`W\gtrsim R/D^2`$ by (8).

For the contributing digit $`j`$, put

```math
k\equiv m j+I\bmod p,\qquad s=(w+k)/p,\qquad 0\le k<p.
```

Thus

```math
mx\equiv s+\Delta/Y\bmod1,\qquad
\Delta=(m z-I-w)Y/p=O(1). \tag{9}
```

As $`p\nmid m`$, the map $`j\mapsto k`$ is bijective.

For any translate $`F_0`$ of $`F`$, consider a level $`|F_0(s)|\gtrsim1/L`$ over **all** $`(w,p,k)`$ using this family. Alternatively take the same lower bound for the supremum over a fixed $`O(1/Y)`$ neighborhood of $`s`$. We may take $`L\gtrsim1`$. Group $`s`$ into cells of width $`\asymp1/Y`$ with centers $`y`$. By (6) there are $`\lesssim J=hL^2`$ possible centers. For fixed $`y,p`$ there are $`O(1)`$ possibilities for $`(w,k)`$, since $`w`$ is within $`O(1/T)`$ of $`p y`$ and the lifts at one $`w,p`$ are spaced at $`1/p`$. Thus the level count is

```math
\lesssim D\sqrt{J W}\qquad(1\lesssim L\lesssim P) \tag{10}
```

by (5), using $`J D/Y\lesssim P^2D/N`$. The trivial count is $`\lesssim W D^2`$.

In the original signed contribution use the local supremum in (9) with $`F_0=F`$. Omit terms with this supremum below $`1/(P B_0)`$ for $`B_0\lesssim1`$ sufficiently large. Their total absolute contribution is $`\ll W A D^2/(P B_0)`$ so they can cost at most a tenth of our lower bound. For the remaining terms, the sum of absolute contributions on **any** subfamily of $`W_1`$ cells is

```math
\lesssim A D\sqrt{h W_1}. \tag{11}
```

Indeed use dyadic levels and (10) with $`W_1`$ in place of $`W`$, counting at most $`O(A)`$ terms per $`(w,p,k)`$.

For the whole family we obtain $`K\lesssim A D\sqrt{h W}`$ and thus

```math
W\asymp_* R/D^2,\qquad A\asymp_*P^2/\ell. \tag{12}
```

We may also restrict to a subfamily of $`\asymp_*W`$ cells such that each has absolute signed sum of size $`\gtrsim K/W`$, and sum of these magnitudes $`\gtrsim K`$. Here use the original sum before omission. Indeed drop cells whose original signed sum is too small, with threshold retaining at least half our lower bound. This requires $`\gtrsim W`$ cells by (11), (12) and the omission estimate. Multiply the coefficients $`b_{z,p,m}`$ by a phase depending on $`w`$ to align these sums. Continue to write $`W`$ for the retained count, keeping the same $`\ell,R,A`$ and using (12) up to subpowers.

## 2. Assignment bounds on the outputs

The retained $`w`$ satisfy the assignment condition (3) with size and resolution $`(W,T)`$ for some fixed power saving.

Indeed otherwise on a subsequence there are $`\gtrsim W`$ retained $`w`$ with a cover at cost $`\lesssim W`$. By construction their total absolute contribution is $`\gtrsim K`$. Thus at least $`\gtrsim K L`$ actual triples of the form

```math
((z,p,j),m,w)
```

have $`a_{z,p,j}\ne0,\ p\nmid m,\ |F(mx)|\gtrsim1/L`$ and land in these cells, for a common $`1\lesssim L\lesssim\ell`$. To see this, drop terms of size smaller than a sufficiently small subpower multiple of $`1/\ell`$, at cost controlled by $`W A D^2\lesssim K\ell`$, and take dyadic levels of $`|F(mx)|`$. Use the input bins $`y`$ of (10) by (9), so $`\|mx-y\|\ll1/Y`$.

The $`y`$ lie in a set of size $`\lesssim J=h L^2`$. We obtain $`\gtrsim K L/A`$ different pairs $`(y,p)`$ going to the covered $`w`$, since each $`(y,p)`$ gives boundedly many $`(w,k)`$ and there are $`\lesssim A`$ choices of $`(z,m)`$ and then only one possible $`j`$. Write $`B=\ell/L`$, so

```math
K L/A\asymp_* J B,\qquad W\asymp_*J B^2/D^2.
```

In particular $`B\lesssim D`$. Drop $`y`$ with fewer than $`\gtrsim K L/J`$ actual triples using a common threshold retaining at least half the count. Thus each remaining $`y`$ has $`\gtrsim B`$ primes. There are $`\gtrsim J`$ such $`y`$ by (5) at $`X,P`$, since the $`\gtrsim K L`$ incidences $`(x,m)`$ into them are distinct with the input row multiplicities counted. The latter multiplicities obey the required spacing by the hypotheses of Lemma 2.

These remaining $`y`$ satisfy the assignment bound at $`(J,Y)`$. Otherwise there are $`\gtrsim J`$ of them with cost $`\lesssim J`$, hence $`\gtrsim K L`$ incidences covered. This contradicts [the backwards argument](covers.md#1-backwards-through-general-multipliers).

The version of [Dense Completion in Covers §2](covers.md#2-forwards-through-primes) at $`Y,J,D`$ now forces $`B\lesssim1`$. In that application we use only the implication from assignment-free inputs, so no assumption on the outputs is needed. But then the cover at $`w`$ gives a cover of the used $`y`$ at cost $`\lesssim W D^2\lesssim J`$. Indeed a pair $`(q,U)`$ covering $`w`$ lifts through $`p`$ to $`(p q,C U)`$ at scale $`Y`$ using $`\|p y-w\|\ll1/T`$, and we sum over the primes. This contradiction proves the assignment bound on the retained $`w`$.

## 3. Using all branches

Take **any** translate $`F_0`$ of $`F`$. On all $`(w,p,k)`$ at the retained cells, independent of the weights and of the original selection of $`j`$, for every fixed $`\beta>0`$ we have

```math
\sum_{\substack{w,p,k\\ |F_0((w+k)/p)|> N^\beta/\ell}}
|F_0((w+k)/p)|
  \le N^{-\eta} W D^2/\ell \tag{13}
```

for some fixed $`\eta>0`$.
Indeed otherwise a dyadic level $`1/L`$, $`B=\ell/L\gtrsim N^\beta`$, would supply $`\gtrsim W D^2/B\asymp_* J B`$ triples, $`J=hL^2`$. As in (10), this gives $`\gtrsim J B`$ pairs $`(y,p)`$ with $`y`$ drawn from a set of size $`\lesssim J`$. Then $`B\lesssim D`$, and the [forward argument](covers.md#2-forwards-through-primes) contradicts §2. This proves (13), also uniformly over translates by considering a worst choice.

We next use (13) to retain [mean-zero digit functions](correlation.md).
