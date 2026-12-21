# Three sets above the sum-free threshold

**AI-assisted preprint for independent review, 16 December 2026.**

We give a lower bound on the number of solutions to $`x+y+z=0`$ with $`x,y,z`$ in three prescribed sets of equal size. When the group has a prime divisor equal to two modulo three, the bound is sharp in an interval above the sum-free threshold. We determine all equality cases in that interval. For a single set this gives the formula and extremizers of [Samotij and Sudakov, Theorem 1.4](https://arxiv.org/pdf/1507.03764#page=3) through an excess of $`|G|/(10p)`$. Their [proof](https://arxiv.org/pdf/1507.03764#page=7) uses $`|G|/(82p)`$.

The main input is [Grynkiewicz and Wang, Theorem 1.8 and Proposition 2.1](https://arxiv.org/pdf/2601.17922#page=4). We use the [normalized statement](README.md#2-popular-sums-and-the-proof-of-theorem-2) from the companion paper. No calculation by computer is required.

## 1. Bounds

Let $`G`$ be a finite abelian group of order $`n>1`$. Use the uniform probability measure $`\mu`$. If there is a prime divisor of $`n`$ congruent to two modulo three, take the least such prime $`p`$ and set $`\lambda=1/p`$. Otherwise set $`\lambda=0`$. Write

```math
B=\frac{1+\lambda}{3},\qquad \alpha=B+\varepsilon,
  \qquad s=3\alpha-1=\lambda+3\varepsilon.
```

Take $`X_1,X_2,X_3\subseteq G`$ each of density $`\alpha`$, with $`\varepsilon\ge0`$. Count ordered triples including repetitions, normalized by $`n^2`$.

```math
T=\Pr_{x,y\in G}\,[x\in X_1,\ y\in X_2,\ -x-y\in X_3].
```

**Theorem.** If $`s\ge2\lambda`$ then

```math
T\ge 3s^2/16.
```

If $`s<2\lambda`$ then

```math
T\ge\min\left(\frac{3s^2}{16},\quad
  3\lambda\varepsilon+\mathbf 1_{p\ne2}\varepsilon^2\right).
\tag{1}
```

In particular $`T\ge 27\varepsilon^2/16`$ in all cases. For this last implication, in the second range use $`\varepsilon<\lambda/3`$.

**Sharp range.** For $`\lambda>0`$ and $`0\le \varepsilon\le\lambda/10`$, the exact minimum is

```math
3\lambda\varepsilon+\mathbf 1_{p\ne2}\varepsilon^2.
\tag{2}
```

Indeed this term is strictly below $`3s^2/16`$, since $`3-30r+11r^2>0`$ for $`0\le r=\varepsilon/\lambda\le1/10`$. The argument works whenever the second term of (1) is strictly smaller and $`s<2\lambda`$.

Write $`p=3k+2`$ and $`I_p=[k+1,2k+1]\subset\mathbf Z/p`$. All minimizers in the sharp range are as follows. Choose a surjective homomorphism $`j:G\to\mathbf Z/p`$ and translations $`b_1+b_2+b_3=0`$ in the quotient. Each $`X_i`$ contains the full core $`j^{-1}(b_i+I_p)`$ and $`\varepsilon n`$ further elements, called its extras.

* For $`p>2`$ extras in set $`i`$ may use just the two labels $`b_i+k,b_i-k`$. For positive $`\varepsilon`$ at least one set must put all its extras on the first side and at least one on the second. The third may split its extras arbitrarily.
* For $`p=2`$ the extras are in the other cosets, and no triple of extras, one from each set, may sum to zero.

**Single set.** For $`X_1=X_2=A,\ X_3=-A`$, we count the Schur triples of $`A`$. For $`|A|=Bn+h`$ with $`0\le h\le n/(10p)`$ the minimum number is

```math
\frac{3nh}{p}+\mathbf 1_{p\ne2}h^2.
```

Every minimizer consists of $`j^{-1}(I_p)`$ together with a sum-free $`h`$-element subset of $`j^{-1}(k)`$, allowing $`j`$ to change sign. For $`p>2`$ every subset of this last fiber is sum-free.

## 2. A prime quotient from a small count

The assertion at $`s=0`$ is immediate. Suppose

```math
s>0,\qquad T<3s^2/16.
\tag{3}
```

Choose a threshold $`t`$ slightly below $`3s/8`$ such that

```math
T<t(s-4t/3),\qquad T<ts/2.
\tag{4}
```

Such choices exist by continuity. We can require $`tn`$ to be an integer at least two. Indeed we may first pass to a product with $`\mathbf Z/7^a`$ for large $`a`$, taking preimages. All densities, $`T`$ and $`\lambda`$ stay fixed. The prime quotient found below has order two modulo three, so it factors through the original group. Its coset densities are preserved by this passage. Also $`t<\alpha`$ since $`s\le2`$.

Let $`R(z)`$ be the normalized number of representations of $`z`$ in $`X_1+X_2`$ and $`Q=\{z:R(z)\ge t\}`$. By (4),

```math
\int\min(t,R)\le t(1-\alpha)+T
  < t(2\alpha-4t/3).
```

The [popular sumset lemma](README.md#2-popular-sums-and-the-proof-of-theorem-2) gives the stabilizer $`H`$ of $`Q`$ and unions of $`H`$-cosets $`P_1,P_2`$ with $`P_1+P_2=Q`$. Write

```math
m=[G:H],\quad g=1/m,\quad
e_i=\mu(X_i\setminus P_i),\qquad d_i=\mu(P_i\setminus X_i).
```

For $`\ell=e_1+e_2`$ and $`\rho=d_1+d_2`$ we have

```math
\ell<t,\qquad g-\rho>t,\qquad
\int\min(t,R)\ge t(2\alpha-g+\rho)+\ell(g-\rho-t).
```

Consequently $`g-\rho\ge s-T/t>s/2`$. On every coset in $`Q`$ we have $`R\ge g-\rho`$, by taking just one pair of core cosets. Therefore for

```math
P_3=G\setminus(-Q)
```

the same definitions give $`e_3\le T/(g-\rho)<3s/8`$.

Let $`c_i`$ count the cosets in $`P_i`$. We have

```math
c_i g\ge\alpha-e_i>1/3-s/24>1/3-g/12,
  \qquad c_1+c_2+c_3\le m+1.
\tag{5}
```

The latter inequality is [Kneser’s theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) in the quotient, where the sumset has trivial stabilizer. The former gives $`c_i\ge\lceil m/3\rceil`$. Thus $`m`$ is not one modulo three. If $`3\mid m`$, the first two counts cannot both be $`m/3`$, since that would give $`\ell\ge2s/3`$. At least one is larger, so

```math
\rho\ge g-s/3,\qquad g-\rho\le s/3,
```

a contradiction.

We have $`m\equiv2\bmod3`$ and all three counts equal $`(m+1)/3`$. In particular $`\lambda>0`$. The order $`m`$ has a prime divisor congruent to two modulo three, and $`m=1/g<2/s\le2/\lambda=2p`$. Thus $`m`$ itself is prime and $`s/2<g\le\lambda`$. This proves the theorem when $`s\ge2\lambda`$.

Write $`m=3q+2`$. The three coset sets are translates of the same dilate of $`I_m`$, with the translations summing to zero. Indeed, for $`m>2`$ the first two have cardinality $`q+1\ge2`$ and their sum has size $`2q+1\le m-2`$. Equality in Cauchy–Davenport gives progressions with common step by [Vosper’s theorem](https://isa-afp.org/entries/Cauchy_Davenport_Vosper.html). Absorb this step into the quotient map $`j`$ and use $`I_m+I_m=(\mathbf Z/m)\setminus I_m`$ and $`-I_m=I_m`$ to identify the third progression. For $`m=2`$ the claim follows directly from the singletons.

## 3. Counting the extras

Put

```math
a=\frac{s-g}{3}\ge0,\qquad e_i=a+d_i.
```

First restore all the holes in the three cores while keeping every extra. The number of triples thus added, divided by $`n^2`$, is at most

```math
\sum_{i\ne j}d_i e_j.
\tag{6}
```

Indeed every new triple uses a restored point and at least one extra, since the three cores give no triples. Fixing those two positions determines the third.

For $`m>2`$, shift the quotient coordinates by the three translations so that each core is $`I_m`$. Write $`L_i,R_i`$ for the ambient densities of extras at $`q,-q`$ respectively and $`f_i=e_i-L_i-R_i`$. These two labels are the ends of the complement $`[-q,q]`$.

In the completed sets, triples using just one extra contribute at least

```math
g\sum_i(e_i+f_i).
```

Indeed the sum of two copies of the core interval has one representation at either end of the complement and at least two everywhere else in it. Each label representation gives $`|H|`$ choices of the two points once the extra is fixed.

Triples using exactly two extras contribute at least

```math
\sum_{i<j}(L_i L_j+R_i R_j)\ge a^2-2a\sum_i f_i.
\tag{7}
```

Indeed two extras on the same side force the third point into the core, since $`\pm 2q\in I_m`$. To bound the same-side pairs from below, select mass $`a`$ of extras in each set, splitting weights if needed, and assign every selected far extra to an arbitrary side. The total mass of same-side pairs across the three sets is at least $`a^2`$, since three independent samples on two sides always contain such a pair. Discarding the assigned far extras loses at most $`2a\sum_i f_i`$.

For $`m=2`$ the single-extra contribution is exactly $`g\sum_i e_i`$ and there is no two-extra contribution. Use $`f_i=0`$ in that case.

Combining these counts with (6) gives

```math
\begin{aligned}
  T\ \ge\ &3ga+\mathbf 1_{m\ne2}a^2
    +(g-2a)\sum_i f_i \\
  &+(g-2a)\sum_i d_i - 2\sum_{i<j}d_i d_j.
\end{aligned}
```

The last line is strictly positive if there are any holes. In fact $`d_1+d_2=\rho<3s/8-2a`$, so

```math
g-2a-2\rho>g+2a-3s/4=(4g-s)/12>0.
```

Now use $`2d_1d_2\le\rho^2/2`$. Thus

```math
T\ge g(s-g)+\mathbf 1_{m\ne2}(s-g)^2/9.
\tag{8}
```

On $`g>s/2`$ the function $`g(s-g)+(s-g)^2/9`$ is strictly decreasing, with derivative $`(7s-16g)/9`$. If $`m=2`$ then $`p=2`$. If $`p=2`$ but $`m>2`$, the positive quadratic correction can be dropped at $`g=\lambda`$. Hence the right side of (8) is at least the second term of (1), strictly so when $`g<\lambda`$.

## 4. Equality

In the sharp range equality requires $`m=p`$, no holes and no far extras. For $`p>2`$ no three boundary labels sum to zero, and two on opposite sides cannot meet a core point. When $`a>0`$, equality in (7) means that three independent side choices are never all the same. This means one of the three sets must put all its extras on the left, and another must put all its extras on the right. For $`p=2`$ the only remaining term counts triples of extras. These observations give both necessity and sufficiency in the three-set statement.

For the single set, the first two cores coincide, and so does the negative of the third. Indeed $`A`$ contains all these cores, which are unions of cosets for the same quotient. Two distinct ones would require at least $`g`$ additional mass, whereas $`\varepsilon<g`$. Thus the translations are $`b,b,-b`$, forcing $`b=0`$. For $`p>2`$ all extras must lie on just one side, so a reflection gives the stated form. For $`p=2`$ the extras in the kernel must themselves be sum-free.

The examples exist for each permitted integer size. Only the kernel case needs comment. For positive $`h`$ the kernel has at least ten elements. Mapping it onto a cyclic group of prime order and pulling back the middle third gives a sum-free set of density at least $`1/4`$, from which one may choose $`h`$ elements. This also supplies examples for the three-set question by using $`A,A,-A`$.

## 5. Independent finite checks

The [test program](small.cpp) takes all finite abelian groups of orders two through sixteen and all set sizes with $`\alpha\ge B`$, together with both groups of order twenty at size eleven. It enumerates the first two sets up to independent translations and interchange. For each pair the best third set is given by the smallest entries of the convolution. The compensating translation on the third set is unrestricted.

It also tests the equality characterization for every choice of one extra in each set over the fixed cores of order 55 coming from reduction modulo five. No part of the proof depends on the test.

```sh
c++ -std=c++17 -O3 small.cpp -o check-small
./check-small
```

The expected output is

```text
155 group-size cases, 74895814 unordered translation pairs, 21 sharp cases
35937 extra triples, 7986 minimizers
```
