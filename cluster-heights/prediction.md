# One extra digit in a projective direction

[Main results and proof index](README.md)

## 1. Parameters and conclusion

Fix $`0<\beta<2/3`$, $`P=N^\omega`$ with $`0<\omega<1/100`$, and $`1\le J\lesssim N^{3/8}`$. Use primitive integer vectors in a centered parallelogram of area $`W\lesssim N^{1+\beta}`$. A prediction $`i=(p,a,b)`$ gives a prime $`p\in[P,2P]`$, $`a\in\{1,2\}`$ and a residue $`b\bmod p^a`$. Write

```math
i\sim x\quad\Longleftrightarrow\quad
p\nmid x_1,\qquad x_2+b x_1\equiv0\bmod p^a.
```

Suppose for $`J\le l<2J`$ we have primitive functions $`f_{l,i}`$ on $`\mathcal P_l`$ as in [the planar estimate](sieve.md), satisfying

```math
\sum_i |f_{l,i}(z)|\lesssim1\quad(z\in\mathcal P_l),\qquad
f_{l,i}=0\quad\text{if }\nu_p(l)\ge a. \tag{8}
```

Write

```math
w_i(x)=J^{-1}\sum_l f_{l,i}(x).
```

**Prediction lemma.** If

```math
\left|\sum_{i\sim x}w_i(x)\right|\gtrsim1
  \quad\text{on }\gtrsim N\text{ vectors}, \tag{9}
```

then $`J\lesssim1`$.

Suppose instead that $`j=[J]>0`$. Group the sum in (9) by the values of $`a`$ and $`\nu_p(l)`$, retaining one group still satisfying (9) at $`\gtrsim N`$ vectors. Use the same notation for the retained tests, putting all others equal to zero. Thus

```math
r=a-\nu_p(l)\in\{1,2\}
```

is fixed on nonzero terms.

For each $`t\in\{j,j+r\omega\}`$ choose a fixed positive integer $`k`$ with

```math
\beta< k t <1. \tag{10}
```

Indeed $`0<t<.4`$ and for $`t\ge1/3`$ one can use $`k=2`$. Otherwise the first $`k>\beta/t`$ works. Choose $`\eta>0`$ sufficiently small in [the product estimate (7)](sieve.md#2-separating-the-prime-factors). At $`[D]=t`$ that estimate is $`O(N^{1-c})`$ for some $`c>0`$, since the upper exponent is at most

```math
\eta k t+\max(k t,1+\beta-k t).
```

## 2. Individual predictions

We may assume that throughout the retained set in (9),

```math
\max_i |w_i(x)|\le N^{-\delta_0} \tag{11}
```

for some fixed $`\delta_0>0`$, after discarding negligible exceptions. Otherwise, by passing to a subsequence, there are $`\gtrsim N`$ vectors with $`\max_i |w_i(x)|\gtrsim1`$.

Raise $`w_i(x)`$ to the $`k`$-th power with (10) at $`t=j`$. Use settings $`(l,i)`$, tests $`g_{l,i}=f_{l,i}/J`$ of modulus $`l`$, and retain only tuples with all $`i`$ equal, using this $`i`$ as the output index. Here (6) holds since

```math
\sum_{l,i}\|g_{l,i}\|_2^2
  \lesssim J^{-2}\sum_{l}|\mathcal P_l|\lesssim1
```

by (8). The tuple restrictions of [the short factor count](sieve.md#3-short-factors) are permissible, with uniform errors even for a different maximizing $`i`$ per vector. At a fixed product of the moduli and fixed output there are at most subpower many tuples by the divisor bound. Thus (7) contradicts the lower bound $`\gtrsim N`$ for the sum of squares. This proves (11).

## 3. Adding the predicted congruence

Each prediction $`i=(p,a,b)`$ defines the direction $`z_i=(1,-b)`$ modulo $`p^a`$. Write $`\chi_i`$ for its indicator on $`\mathcal P_{p^a}`$ minus the average of that indicator on the reduction fiber over $`\mathcal P_{p^{a-1}}`$. The subtracted term has magnitude at most $`1/p`$. Define

```math
g_{l,p}=J^{-1}\sum_{i:\,p(i)=p} f_{l,i}\chi_i
  \quad\text{on }\mathcal P_{l p^r},
```

where $`p(i)`$ denotes the prime of $`i`$. Skip settings with no surviving tests. The functions in the product are pulled back by reduction.

These tests are primitive. At primes other than $`p`$ this follows from the original functions. At $`p`$ they sum to zero on last lifts since the original functions use only precision $`\nu_p(l)<a`$. Further,

```math
\sum_p |g_{l,p}(x)|\lesssim1/J,\qquad
\sum_{l,p}\|g_{l,p}\|_2^2\lesssim1. \tag{12}
```

The first bound is immediate. For the second fix $`l`$ and a direction $`z`$ modulo $`l`$. On its lifts to $`\mathcal P_{l p^r}`$ each $`\chi_i`$ with prime $`p`$ has squared counting norm at most one. Indeed each relevant direction modulo $`p^a`$ occurs at most once there, and subtracting the conditional mean is an orthogonal projection onto the perpendicular space. Thus the norm of $`g_{l,p}`$ on these lifts is at most $`J^{-1}\sum_{i:\,p(i)=p}|f_{l,i}(z)|`$. Sum its square over $`p,z,l`$ and use (8).

For a retained vector put $`G_p(x)=\sum_l g_{l,p}(x)`$. We have

```math
\left|\sum_p G_p(x)\right|\gtrsim1,\qquad
\sum_p |G_p(x)|\lesssim1,\qquad
\max_p |G_p(x)|\lesssim N^{-\delta_0}+1/P. \tag{13}
```

Indeed the total error in subtracting means is $`\lesssim1/P`$ by (8), and before subtracting means at most one prediction per prime is compatible, since $`a`$ is fixed. Use (9), (11) and (12).

Use (10) at $`t=j+r\omega`$. Expand $`(\sum_p G_p(x))^k`$. The total contribution of terms repeating a prime is negligible by (13), bounding the sum over an equal pair by $`\max_p|G_p|\sum_p|G_p|`$. Now expand the remaining factors at $`(l,p)`$ and drop terms with a chosen $`p`$ dividing another chosen $`l`$. For a fixed prime in one position the sum of absolute values at a different position with $`p\mid l`$ is $`\lesssim 1/P`$ by (12) and counting multiples. The other factors have bounded total absolute sum up to subpowers, so this costs a power saving too.

Apply [the short factor count](sieve.md#3-short-factors), permitted by (12), with modulus $`l p^r`$. At fixed product of these moduli there are only subpower many tuples, again by divisors. With a single output index, the sum of squares in (7) is now $`\gtrsim N`$ by (13), contradicting the power saving at (10). This proves the lemma.
