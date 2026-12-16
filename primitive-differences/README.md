# Primitive differences at the scale of a largest proper subgroup

**Preprint for independent review, 16 December 2026.** AI-assisted mathematics, without proof-assistant verification. A [group-theoretic application](alternating.md) removes the fixed-prime restriction from our earlier formula for alternating groups in degrees divisible by three exactly once, with the two-prime case treated separately.

## 1. Statements

Let $`G=\mathbb Z/m\mathbb Z`$ with $`m`$ composite and least prime factor $`q\to\infty`$. Write $`k=m/q`$, the order of a largest proper subgroup. In particular $`k\ge\sqrt m`$. A pair $`x,y`$ is primitive if $`\gcd(x,y,m)=1`$.

Let $`Y,T\subseteq G`$ with $`T=-T`$. Put $`s=|Y|`$ and $`t=|T|`$. Allow exceptions

```math
  \mathcal E=\{(x,y)\in Y^2:\gcd(x,y,m)=1,\ x-y\notin T\}.
```

We impose the following local bound. For each $`u\in G`$ the number of pairs in $`\mathcal E`$ with $`x=u`$, $`y=u`$ or $`x-y=u`$ is at most

```math
                       C\gcd(u,m)+m^{o(1)}. \tag{1}
```

Here $`C`$ is fixed, the error is uniform and $`\gcd(0,m)=m`$. In particular one may take $`T`$ to be the set of all primitive differences, with no exceptions.

**Theorem 1.** For any fixed $`\eta>0`$, if $`s/k\to\infty`$ and $`s\le(1/2-\eta)m`$, then

```math
                         t\ge 2s-k-o(k).
```

The loss $`k`$ is sharp. Take a union of $`l`$ consecutive classes modulo $`q`$, with $`l\to\infty`$ and $`l=o(q)`$. Even the unrestricted difference set has size $`(2l-1)k`$.

**Theorem 2.** Under the same upper bound on $`s`$, assume $`t\le 2s-2k+o(k)`$ and $`|\mathcal E|=o(s^2)`$. Then there is a prime $`p\mid m`$ with

```math
       p/q\to 1,\qquad |Y\mathbin{\triangle}pG|=o(k),\qquad t=o(k).
```

This time the example is $`Y=qG`$, which has no primitive pairs. The statement concerns closeness to the subgroup itself, including its position in $`G`$.

The main issue is precision. A structural theorem giving a progression up to $`o(s)`$ elements can lose far more than $`k`$. Sections 4 and 5 use the arithmetic of the exceptions twice, first to remove the remote points and then to count differences from the two ends.

## 2. Two preliminary bounds

Write $`p`$ for primes dividing $`m`$ in prime sums and put

```math
          W(u)=\sum_{p\mid u}\frac1p.
```

Then

```math
 \sum_{u\in G}W(u)=m\sum_{p\mid m}p^{-2}=o(k).                    \tag{2}
```

Indeed $`q\sum_{p\ge q}p^{-2}=o(1)`$ even over all primes. Majorize the primes by integers prime to any fixed product of initial primes. Partial summation bounds the limsup by their density, which tends to zero by divergence of the harmonic series and the Euler product. Consequently we can discard a set of $`o(k)`$ labels outside which $`W(u)=o(1)`$ uniformly.

If $`s/k\to\infty`$, the global exception hypothesis of Theorem 2 is automatic. Sum (1) over the nonzero inputs, which have gcd at most $`k`$, and allow $`s`$ partners at zero. For bounded $`s/k`$ the extra hypothesis matters. For example, if $`m=qr`$ with distinct primes $`q<r<2q`$, take $`Y=qG\cup rG`$ and $`T=\varnothing`$. Only cross pairs of nonzero points are primitive. Each difference has at most two representations of this kind by the Chinese remainder theorem, and (1) holds, yet the conclusion fails.

For the nonprimitive pairs put $`z_p=|Y\cap pG|`$. We claim

```math
       \sum_p z_p^2=O(ks)\qquad(1\le s\le m).                       \tag{3}
```

Use the uniform probability on $`G`$. The indicators $`I_p`$ of $`pG`$ are independent. Orthogonally projecting the indicator of $`Y`$ onto the centered variables $`I_p-1/p`$ gives

```math
       \sum_p \frac{p}{1-1/p}\,(z_p-s/p)^2\le ms.
```

Now use $`p\ge q`$ and $`s^2\sum p^{-2}=o(ks)`$ by (2). Thus the number of nonprimitive pairs in $`Y^2`$ is $`o(s^2)`$ whenever $`s/k\to\infty`$.

We will use [Shao, Theorem 1.1](https://arxiv.org/pdf/1811.10707#page=2) in this form. If all but $`o(s^2)`$ pairs in $`Y^2`$ have difference in $`U`$ with $`|U|=O(s)`$, then there is $`A\subseteq Y`$ with

```math
                    |A|=s-o(s),\qquad |A-A|\le |U|+o(s).           \tag{4}
```

Apply the theorem to $`Y,-Y`$ and take the intersection of the two resulting subsets after changing the second sign back.

## 3. Locating an interval

Assume throughout Sections 3–5 that $`s/k\to\infty`$, $`s\le(1/2-\eta)m`$ and $`t\le2s`$. Pass to subsequences so the density has a limit. By (3), (1) and (4) with $`U=T`$, there is a subset $`A`$ of size $`s-o(s)`$ with $`|A-A|\le2s+o(s)`$.

We claim there is a quotient $`\pi:G\to\mathbb Z/d\mathbb Z`$, with $`d>1`$, and an interval $`I`$ of consecutive residues such that

```math
                       |Y\mathbin{\triangle}\pi^{-1}(I)|=o(s).      \tag{5}
```

Write $`h=m/d\le k`$ for the size of a fiber. A unit change of coordinates in the quotient is included in the choice of $`\pi`$.

**Positive limiting density.** Apply [Griesmer, Theorem 1.15](https://arxiv.org/pdf/1807.01694#page=5) to $`A,-A`$ for each sufficiently small fixed tolerance. The subgroup of bounded index must be the full group since $`q\to\infty`$. As in the deduction of Corollary 1.18, only alternative (III.2) is possible. The difference set is bounded away from full measure and a finite group cannot map onto the circle. This puts $`A`$ in the inverse image of an arithmetic progression with generating step and excess density at most the tolerance. Let the tolerance go to zero sufficiently slowly. This proves (5).

**Zero limiting density.** By [Plünnecke's inequality](https://arxiv.org/pdf/1101.3507#page=1) applied to $`A,-A`$, we have $`|A+A|=O(s)`$. By the [proper Green–Ruzsa theorem in Tao, Theorem A.10](https://arxiv.org/pdf/0906.3535#page=31), $`A`$ is contained in a 2-proper coset progression of size $`O(s)`$. That is, in coordinates on an integer box we have labels

```math
       v(i)+H,\qquad v(i)=\sum_{j=1}^r i_j v_j,\qquad |i_j|\le N_j,
```

where $`H`$ is a subgroup of order $`h`$, and all the cosets remain distinct when the box is doubled. Here $`H`$ is proper since $`s=o(m)`$, so $`h\le k=o(s)`$. Write $`v_i`$ for the density of $`A`$ on the coset labeled by $`i`$. There are $`O(s/h)`$ labels in the box.

For a difference of labels $`i-j`$, [Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) in $`H`$ gives density at least $`\min(1,v_i+v_j-1/q)`$ for the corresponding fiber of $`A-A`$ if both inputs are nonempty. Indeed every proper subgroup has order at most $`h/q`$. The assertion also holds if $`H`$ is trivial. Put $`g(u)=\max(0,\min(1,2u-1/q))`$ and $`B_t=\{i:g(v_i)\ge t\}`$ for $`0<t\le1`$. Distinct differences of labels give distinct cosets by 2-properness. Integration gives

```math
   \frac{|A-A|}{h}\ \ge\ \int_0^1|B_t-B_t|\,dt
        \ \ge\ 2\sum_i g(v_i)-1,
```

using the elementary ordered-group difference bound. Since $`g(u)\ge u+\min(u,1-u)-1/q`$, we get $`\sum_i\min(v_i,1-v_i)=o(s/h)`$. Thus for $`B=\{i:v_i>1/2\}`$,

```math
              |B|=(1+o(1))s/h,\qquad |B-B|\le(2+o(1))|B|.
```

Indeed every difference of two such fibers fills a coset. The union of the fibers labeled by $`B`$ differs from $`A`$ by $`o(s)`$ points.

We include the short argument that $`B`$ lies in a progression of length $`(1+o(1))|B|`$. Map the box to the integers by a linear form injective on its doubled box, for instance by using a sufficiently large base. Translate and divide by the gcd of differences, obtaining a set $`B'`$ with minimum zero, maximum $`D`$ and gcd one. Write bars for reduction modulo $`D`$. Inside $`B'-B'`$ the two translates $`B',B'-D`$ already account for $`2|B'|-1`$ elements and project to $`\bar B'`$. Thus

```math
            |\bar B'-\bar B'|\le|\bar B'|+o(|B'|).
```

Kneser's theorem gives a stabilizer of size at least $`|\bar B'|-o(|B'|)`$. Hence the difference set is a single subgroup. It generates the whole group, so $`D=(1+o(1))|B'|`$.

The inverse map from $`B'`$ preserves equal differences by injectivity on the doubled box. For each $`1\le j\le D/2`$ there exist $`a,a+1,a+j\in B'`$ since only $`o(D)`$ points are missing. Induction shows that the vector difference for a gap $`j`$ is $`j`$ times the vector difference for a gap one. All consecutive gaps of $`B'`$ are at most $`D/2`$, proving the progression assertion by telescoping.

Thus in $`G/H`$ all the labels of $`B`$ lie in a progression. Its step must generate $`G/H`$, since otherwise its preimage would lie in one coset of a proper subgroup of $`G`$ and have at most $`k=o(s)`$ points. This proves (5).

## 4. Keeping the full set in a short interval

A block of $`b`$ consecutive labels under $`\pi`$ has $`bh`$ points. For any fixed $`u`$, the number of points $`x`$ in this block with $`\gcd(x,u,m)>1`$ is at most

```math
                    bh W(u)+h\omega(d),                            \tag{6}
```

where $`\omega`$ counts distinct prime factors. At primes not dividing $`d`$ the proportion in every row is exactly $`1/p`$. At primes dividing $`d`$ one residue of row indices modulo $`p`$ is forbidden. If $`d`$ is composite then $`h\omega(d)=o(k)`$, since $`q\omega(d)/d\le 2/q`$ for large $`q`$ and $`d\ge q^{\omega(d)}`$ with an extra factor of at least $`q`$ if $`\omega(d)=1`$. If $`d`$ is prime this term is at most $`k`$, and can be omitted unless both the label of $`u`$ and one of the block labels are zero.

Remove zero and the $`o(k)`$ exceptional labels of (2) from $`Y`$ to give $`Y_*`$ of size $`s_*=s-o(k)`$. In the following a good difference means a nonzero element of $`G`$ outside the same discarded list. All but $`o(k)`$ differences are good.

Write $`J=\pi^{-1}(I)`$ and $`L_0=|J|=s+o(s)`$. The row difference interval $`I-I`$ has $`2|I|-1`$ labels. We have

```math
                      |T\mathbin{\triangle}\pi^{-1}(I-I)|=o(s).     \tag{7}
```

Indeed, at any good difference $`u`$ of row offset $`a`$ with $`|a|<|I|`$, the two translates of $`J`$ intersect in $`L_0-h|a|`$ points. All but $`o(s)`$ of these give a pair in $`Y_*`$, uniformly in $`u`$. By (6) only $`o(s)`$ can be nonprimitive as $`W(u)=o(1)`$ and $`k=o(s)`$. By (1) at most $`O(k)`$ primitive pairs are exceptional for this $`u`$. Hence $`u\in T`$ except possibly when $`L_0-h|a|=o(s)`$. This proves (7) as $`t\le2s`$.

For any $`y\in Y_*`$, all but $`o(s)`$ of $`J-y`$ lies in $`T`$, by the same argument now with the input fixed. By (7), the translate $`I-\pi(y)`$ is therefore contained in $`I-I`$ up to $`o(|I|)`$ labels. Since $`2|I|\le(1-\eta)d`$ eventually, this implies that $`\pi(y)`$ lies in $`I`$ expanded at both ends by $`o(|I|)`$ labels. To see this, translate $`I`$ to $`[0,l-1]`$. For a point outside it at cyclic distance $`b`$, the number of labels in its translated interval outside $`I-I`$ is at least $`\min(b,l,d-2l+1)`$. The conclusion is uniform over $`y`$.

Choose the shortest subinterval of this expansion containing all labels of $`Y_*`$. In order along it, number the rows $`0,\ldots,l-1`$ for the next count. This local numbering does not change difference labels or the original meaning of divisibility. Set

```math
                         L=lh,\qquad D=L-s_*=o(s).
```

Both end rows are occupied. We will show $`D=O(k)`$ and then recover all but $`o(k)`$ of the desired lower bound.

## 5. The end rows

Take $`r=\lceil (10+4C)(D+k)/h\rceil`$, enlarging $`C`$ to at least one. Then $`r=o(l)`$. All good differences of row offset $`|a|\le l-r`$ belong to $`T`$. Indeed the overlap has size $`R=L-h|a|\ge rh`$. At most $`2D`$ points are lost to vacancies, $`o(R)+k`$ to (6), and $`Ck+m^{o(1)}`$ to (1). Thus the contribution from this central interval is at least

```math
                          (2l-2r+1)h-o(k).                           \tag{8}
```

Now use an occupied point $`x`$ in the first row and subtract it from the occupied points in the last $`r-1`$ rows. These differences are distinct and outside (8), and their negatives contribute separately since $`2l<d`$. Write $`D_R`$ for the vacancies in those last rows and $`D_L`$ for the analogous vacancies in the first $`r-1`$ rows. There are at most $`o(D+k)`$ nonprimitive pairs in this count, by (6). Indeed if $`d`$ is prime and the first row is originally labeled zero, the other block does not contain that label. By (1) the number of exceptions is at most $`C\gcd(x,m)+m^{o(1)}`$. Adding to (8) gives

```math
           t\ge 2L-h-2D_R-2C\gcd(x,m)-o(D+k).                      \tag{9}
```

There is an analogous inequality using a point in the last row with $`D_L`$ in place of $`D_R`$. Using the smaller of $`D_L,D_R`$, which is at most $`D/2`$, and $`\gcd(x,m)\le k`$, we obtain $`t\ge 2s+D-O(k)-o(D)`$. Hence $`D=O(k)`$.

We need an anchor with $`\gcd(x,m)=o(k)`$ at just one end. We may delete another $`o(k)`$ points from $`Y_*`$ and shorten the bounding interval accordingly. Here are details justifying this choice.

For any fixed $`\epsilon>0`$, a nonzero $`x`$ with $`\gcd(x,m)\ge\epsilon k`$ has $`m/\gcd(x,m)\le q/\epsilon`$, necessarily a prime for large $`q`$. Each possibility contributes $`O_\epsilon(q)`$ points. If $`m`$ has at least three prime factors counted with multiplicities, this gives $`O_\epsilon(q\tau(m))=o(k)`$ in all since $`q\le m^{1/3}`$ and $`\tau(m)=m^{o(1)}`$. The same conclusion follows for $`m=q p`$ with $`p/q\to\infty`$ since there are just two primes and $`k=p`$.

In the remaining case $`m=qp`$ with primes $`q\le p=O(q)`$, possibly equal, only the two subgroups $`qG,pG`$ need be avoided. Look at the two end blocks of $`\lceil(D+k)/h\rceil`$ rows. Each contains at least $`k`$ occupied points and has size $`O(k)`$. If $`d=m`$, each contains $`O(1)`$ points in the two subgroups by (6)'s row count, since a generating change of coordinates preserves each subgroup. If $`d`$ is prime, choose the end block avoiding the original zero row. The subgroup of multiples of $`d`$ is then absent, and the other prime, if distinct, accounts for only $`O(k/q)=O(1)`$ points there.

Thus at one end we can discard $`o(k)`$ points to make the outermost occupied row admit the desired anchor. In the first cases take $`\epsilon`$ to zero sufficiently slowly. Recompute $`L,D,r`$ after this deletion. We still have $`D=O(k)`$, so (8) and (9) apply with error $`o(k)`$. Now even the full bound $`D_R\le D`$ or $`D_L\le D`$ suffices, giving

```math
                           t\ge 2s-h-o(k).
```

Since $`h\le k`$, this proves Theorem 1. All subsequence choices may be made along a hypothetical sequence violating the bound by a fixed positive multiple of $`k`$.

## 6. Concentration when the loss is twice as large

Assume the hypotheses of Theorem 2. Then $`s\ge k-o(k)`$, and Theorem 1 gives $`s=O(k)`$. We show that some $`pG`$ contains $`\gg k`$ points of $`Y`$.

Suppose otherwise along a subsequence. Write $`a_p=z_p/k=o(1)`$ uniformly. By (3), $`\sum a_p^2=O(1)`$. For $`F=\sum a_p I_p`$ the expectation tends to zero by Cauchy–Schwarz and (2). By independence,

```math
       \mathbb E (F-\mathbb EF)^4
           \le \sum_p a_p^4/p+3\left(\sum_p a_p^2/p\right)^2
           =o(1/q).
```

Hölder's inequality on $`Y`$, whose probability is of order $`1/q`$, shows that the average of $`F`$ there is $`o(1)`$. Hence $`\sum z_p^2=k\sum_{x\in Y}F(x)=o(k^2)`$. All but $`o(s^2)`$ differences lie in $`T`$, so (4) and Kneser's theorem give $`t\ge 2s-k-o(k)`$, a contradiction. The stabilizer used here has size at most $`k`$, as $`s=O(k)=o(m)`$.

Fix such a prime $`p`$ and put $`H=pG`$, $`Y_0=Y\cap H`$. All but $`o(k^2)`$ differences $`x-y`$ with $`x\in Y`$ and $`y\in Y_0`$ lie in $`T\cup H`$. Indeed the nonprimitive pairs caused by primes $`r\ne p`$ number at most

```math
                  \sum_{r\ne p} z_r\frac{|H|}{r}=o(k^2)
```

by (2), (3) and Cauchy–Schwarz. Since $`|Y_0|\gg k`$, all but $`o(k)`$ points of $`Y`$ therefore have $`\gg k`$ distinct differences in $`T\cup H`$ with points of $`Y_0`$. Each such point is in a coset of $`H`$ containing $`\gg k`$ points of $`T\cup H`$. There are only boundedly many such cosets. This implies $`z_r=o(k)`$ uniformly for $`r\ne p`$, by counting in each of these cosets. The fourth moment argument above applied to those primes now gives $`\sum_{r\ne p} z_r^2=o(k^2)`$.

Consequently all but $`o(k^2)`$ pairs in $`Y^2`$ give differences in $`T\cup H`$. Applying (4) and Kneser again,

```math
             2s-k-o(k)\le t+|H|-|T\cap H|
                    \le 2s-2k+|H|-|T\cap H|+o(k).
```

Thus $`|H|=k-o(k)`$ and $`|T\cap H|=o(k)`$. No coset other than $`H`$ can contain $`\gg k`$ points of $`Y`$. Otherwise almost all its internal pairs would be primitive and nonexceptional, supplying $`\gg k`$ differences in $`T\cap H`$, since a difference has at most $`s`$ representations. Only boundedly many cosets were needed up to $`o(k)`$ points. Hence $`|Y\setminus H|=o(k)`$, which proves all the conclusions of Theorem 2.

## Credit

OpenAI Codex and collaborating AI agents developed these results under human direction. The question arose from [Eberhard and Mellon's normal-covering reduction](https://arxiv.org/pdf/2410.06999#page=7). The external inverse theorems used here are linked at their applications. We welcome independent review.
