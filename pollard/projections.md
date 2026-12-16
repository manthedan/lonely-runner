# Covering a grid by linear projections in finite abelian p-groups

We bound the size of a Cartesian product covered by several families of parallel lines. The bound keeps all subgroup scales, even when the number of lines is comparable to the order of the group. For two directions it gives a bound for restricted difference sets. The same argument applies to measurable sets of $`p`$-adic integers.

## 1. A bound at all scales

Let $`p`$ be prime, let $`n=p^e`$ with $`e\ge 1`$, and let $`G`$ be any abelian group of order $`n`$. Take nonempty $`A,B\subseteq G`$. Suppose $`L_i(a,b)=u_i a+v_i b`$ are finitely many forms with integer coefficients prime to $`p`$, and $`H_i\subseteq G`$ satisfy

```math
A\times B\subseteq\bigcup_i L_i^{-1}(H_i).
\tag{1}
```

Collect the counts of lines by slope modulo $`p`$. For $`\gamma\in\mathbb F_p^\times`$ set

```math
h_\gamma=\sum_{i:\,-u_i/v_i\equiv\gamma\bmod p}|H_i|.
```

For any $`Q>0`$ and $`h\ge 0`$ put

```math
C_Q(h)=
\begin{cases}
  0 & h<Q,\\
  Q(\lfloor h/Q\rfloor+1) & h\ge Q.
\end{cases}
```

**Theorem 1.** Write $`a=|A|`$, $`b=|B|`$. For every cover (1) there is a single scale $`Q`$ in $`1,p,p^2,\ldots`$ with

```math
Q\left(\lceil a/Q\rceil+\lceil b/Q\rceil\right)
  \le \sum_\gamma C_Q(h_\gamma). \tag{2}
```

At the same scale one has, in $`\mathbf F_p[x,y]`$,

```math
\prod_\gamma(y-\gamma x)^{\lfloor h_\gamma/Q\rfloor}
\in (x^{\lceil a/Q\rceil},y^{\lceil b/Q\rceil}). \tag{2a}
```

Only $`Q\le\max_\gamma h_\gamma`$ need be tested. In particular $`a+b`$ is at most the maximum of the right side of (2).

**Corollary 2 (staircase bound).** Suppose the slopes are distinct modulo $`p`$. Let $`M`$ be a power of $`p`$, including $`1`$, and take $`1\le f_i\le p`$ integral. Then

```math
|H_i|< f_i M\quad\text{for every }i
  \quad\Longrightarrow\quad
|A|+|B|\le M\sum_i f_i.
\tag{3}
```

Indeed, $`Q>M`$ gives no contribution, and $`Q\le M`$ divides every $`f_i M`$, so rounding each $`|H_i|`$ up to the next strictly larger multiple of $`Q`$ costs at most $`f_i M`$.

### Background

For the polynomial method in restricted set addition see [Alon, Nathanson and Ruzsa](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1996-86.pdf). For the cyclic case the proof uses the cyclotomic idea in [Károlyi, Theorem 3 and Lemma 5](https://karolyigy.web.elte.hu/preprints/eh.pdf) and a form of the coefficient-gap lemma of [Pan and Sun, Lemma 1](https://arxiv.org/pdf/math/0610892). We give the details, including a short proof of the gap estimate for the products needed here.

In the two-direction case, negating one of the input sets gives the usual generalized restricted sumset. [Pan and Sun, Corollary 2](https://arxiv.org/pdf/math/0610892) treat the field case with fewer than $`p`$ restrictions. See also their [Remark 1.3 on cyclic groups](https://arxiv.org/pdf/math/0503620) and the bounds for general finite abelian groups in [Du and Pan, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1609.02833). The scale $`M=1`$ below gives the field bound for abelian groups of order $`p^e`$. Larger $`M`$ allow bounds above $`p`$.

## 2. Proof of Theorem 1

**Grid reduction.** Let $`a=|A|`$, $`b=|B|`$. We claim that

```math
P(x,y)=\prod_\gamma (y-\gamma x)^{h_\gamma}
\in (x^a,y^b)\qquad\text{in }\mathbb F_p[x,y].
\tag{4}
```

By the [rank lemma](rank.md) the number of pairs missed is at least the rank of multiplication by $`P`$ on $`\mathbf F_p[x,y]/(x^a,y^b)`$, since removing nonzero scalar factors does not change rank. Under (1) that rank is zero. Apply the operator to $`1`$ to obtain (4).

**Coefficient gaps.** We prove that (4) implies (2) and (2a), by induction on $`d=\sum_\gamma h_\gamma`$. The case $`d=0`$ is impossible because $`a,b>0`$. Let $`S`$ be the set of slopes with positive exponent and $`r=|S|`$. If $`a+b\le d+r`$ then $`Q=1`$ works in (2) and (2a) by (4).

Suppose $`a+b>d+r`$. Write $`P(T,1)=R(T)+T^a W(T)`$, where $`R`$ contains the terms of degree less than $`a`$. Every nonzero term of $`R`$ has degree at most $`d-b`$ by (4), and $`R(0)=1`$. Define

```math
V(T)=\prod_{\gamma\in S}(1-\gamma T),\qquad
K(T)=-\sum_{\gamma\in S} h_\gamma\gamma
  \frac{V(T)}{1-\gamma T}.
```

The operator $`\mathcal L(Z)=VZ'-KZ`$ annihilates $`P(T,1)`$. The degree of $`\mathcal L(R)`$ is at most $`d-b+r-1<a-1`$, while $`\mathcal L(T^aW)`$ is divisible by $`T^{a-1}`$. Thus $`\mathcal L(R)=0`$.

If some $`h_\gamma`$ is prime to $`p`$, evaluate at $`T=\gamma^{-1}`$. Here $`V`$ vanishes and $`K`$ is nonzero. Hence $`1-\gamma T`$ divides $`R`$ and consequently also $`W`$. Dividing $`P(T,1)`$ by $`1-\gamma T`$ leaves a low part of degree at most $`d-b-1`$ and a high part divisible by $`T^a`$. Rehomogenizing gives $`P/(y-\gamma x)\in(x^a,y^b)`$. Apply induction and use monotonicity of $`C_Q`$ in its argument. Restoring the factor can only increase its rounded-down exponent in (2a), preserving ideal membership.

Otherwise every $`h_\gamma`$ is divisible by $`p`$. Write $`P=P_0^p`$ with exponents $`h_\gamma/p`$. By Frobenius, (4) implies

```math
P_0\in(x^{\lceil a/p\rceil},y^{\lceil b/p\rceil}).
```

Apply induction and multiply by $`p`$, using $`p C_Q(h/p)=C_{pQ}(h)`$. This proves (2) and (2a), since $`\lceil \lceil a/p\rceil/Q\rceil=\lceil a/(pQ)\rceil`$ and likewise for $`b`$.

## 3. Restricted difference sets

Suppose $`p`$ is odd and $`H\subseteq G`$. Define the projections

```math
\begin{aligned}
  D&=\{b-a:a\in A,\ b\in B,\ a+b\notin H\},\\
  U&=\{2a:a\in A,\ \text{some }b\in B\text{ satisfies }a+b\notin H\}.
\end{aligned}
```

The slopes for $`a+b`$ and $`b-a`$ are distinct. Every pair is covered by its sum in $`H`$ or its difference in $`D`$, so

```math
|A|+|B|\le\max_Q\big(C_Q(|H|)+C_Q(|D|)\big).
\tag{5}
```

Fix $`M`$ a power of $`p`$ with $`pM\le n`$ and suppose $`|H|<fM`$, where $`1\le f\le p`$ is integral. For every integer $`1\le d\le p`$, Corollary 2 gives

```math
|A|+|B|>(d+f)M\quad\Longrightarrow\quad |D|\ge dM.
\tag{6}
```

In particular $`M=1`$ and $`f=|H|+1`$ give $`|D|\ge\min(p,|A|+|B|-|H|-2)`$ whenever $`|H|<p`$. As an example at a larger scale, suppose $`n=125`$, $`|H|=49`$ and $`|A|+|B|=75`$. The threshold for $`d=1,f=2,M=25`$ in (6) is just missed. But (5) still gives $`|D|\ge20`$. Indeed, $`|D|\le19`$ would give at most $`70`$ at both $`Q=1`$ and $`Q=5`$, at most $`50`$ at $`Q=25`$, and zero at larger scales.

For the second projection put $`J=\{a\in A:2a\notin U\}`$. If $`J`$ is nonempty, $`J+B\subseteq H`$, so (3) gives $`|J|+|B|\le fM`$. As doubling is injective, this yields

```math
|U|\ge \min\{|A|,(|A|+|B|-fM)_+\},
  \qquad t_+=\max(t,0).
\tag{7}
```

In particular $`U=2A`$ if $`|B|\ge fM`$.

## 4. Measurable sets

Theorem 1 also holds on the $`p`$-adic integers $`\mathbb Z_p`$ with normalized Haar measure $`\mu`$, measurable sets, both inputs of positive measure, unit coefficients and condition (1) almost everywhere. Replace cardinalities with measures, take $`Q\in\{p^j:j\in\mathbb Z\}\cup\{0\}`$ and put $`C_0(h)=h`$. At $`Q=0`$ take the left side of (2) to be $`a+b`$ and omit (2a). In (3), (6) and (7) take $`M=p^{-k}`$ for a positive integer $`k`$. In (6) and (7) use the essential projections

```math
\begin{aligned}
  D&=\{z:\mu\{a\in A:a+z\in B,\ 2a+z\notin H\}>0\},\\
  U&=\{2a:a\in A,\ \mu\{b\in B:a+b\notin H\}>0\}.
\end{aligned}
```

Equalities of sets here are understood up to null sets.

To see this, suppose there are $`m`$ projections. Approximate $`A,B`$ and all $`G\setminus H_i`$ by the unions of classes modulo $`p^l`$ having relative density greater than $`1-1/(m+2)`$ in the respective sets. Their measures converge by the martingale convergence theorem applied to the finite digit partitions. In the quotient, use the approximations to $`A,B`$ and the complements of the approximations to $`G\setminus H_i`$. These give a cover. Indeed, if a pair of residue classes escaped the cover, then sampling independently inside the two classes gives a uniform point in the prescribed output class of every $`L_i`$ separately. By a union bound the pair would violate (1) with positive probability.

Divide the finite estimate by $`p^l`$. Its scales become $`Q=p^{j-l}`$ with $`j\ge0`$. Along a subsequence the witnessing scales are constant or tend to zero, since all counts after normalization are bounded. At a constant scale use upper semicontinuity of $`C_Q`$ and lower semicontinuity of the ceilings on the left. In (2a), the limiting product is eventually a multiple of each approximating product, while the limiting ideal contains the approximating ideals. At scales tending to zero use $`|C_Q(h)-h|\le Q`$. This proves (2) in the measurable setting. The proof of (3) still applies at positive scales, and its conclusion is immediate at scale zero. For (5) and (7), the corresponding covers hold almost everywhere by Fubini's theorem.
