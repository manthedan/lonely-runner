# Proper three-cubes in an interval

**AI-assisted preprint for independent review, 17 December 2026.** A set of integers in $`[1,N]`$ with no three-cube has size at most $`2N/3+O(1)`$. This proves the conjectured asymptotic bound of Eberhard and Pohoata. The argument works even if we only forbid cubes with seven different entries. More generally a sufficiently large excess $`K`$ above $`2N/3`$ forces at least $`10^{-6}K^3`$ proper cubes, counted with ordering.

## The result

For $`A\subseteq\{1,\ldots,N\}`$ let $`P(A)`$ count ordered triples of positive integers $`x,y,z`$ for which the seven sums

```math
x,\ y,\ z,\ x+y,\ x+z,\ y+z,\ x+y+z
```

are all distinct and all lie in $`A`$. These are the proper cubes. We use ordinary integer addition and assume no reflection symmetry.

**Theorem.** Put $`A(t)=|A\cap[1,t]|`$ and

```math
K=\max_{0\le t\le N}(A(t)-2t/3)
```

over integer $`t`$. Then

```math
K\ge10^{12}\quad\Longrightarrow\quad P(A)>10^{-6}K^3. \tag{1}
```

In particular

```math
|A|\le 2N/3+10^{12}+100P(A)^{1/3}.
```

The constants are chosen for a direct finite proof. If $`P(A)=o(N^3)`$ then $`|A|\le(2/3+o(1))N`$. The bound for cube-free sets implies the conjecture in [Meng, Conjecture 1](https://arxiv.org/pdf/2311.12318#page=2), also discussed by [Eberhard and Mellon, Remark 5.8](https://arxiv.org/pdf/2410.06999#page=15). For related results under cyclic addition see [Meng](https://arxiv.org/abs/2311.12318) and [Ranđelović](https://arxiv.org/abs/2611.23559).

**Sharpness of the exponent.** The interval $`[\lfloor N/3\rfloor+1,N]`$ contains no cube. For $`N=3n`$ and $`1\le k\le n`$ take $`A=[n-k+1,3n]`$, of excess $`k`$. Subtract $`n-k`$ from all three generators. The new positive integers must have sum at most $`3k`$, and this condition is sufficient if equal subset sums are allowed. There are $`\binom{3k}{3}`$ such triples. Each equality of distinct subset sums fixes one generator given the other two, so degeneracies account for $`O(k^2)`$ triples. This gives the cubic order in (1). At $`k=1`$ the only triple repeats a generator. The optimal additive constant in the proper-cube problem remains undetermined.

**Proof idea.** For each occupied total $`m`$, pair the elements of $`A`$ summing to $`m`$. Most of the resulting sets near a record value of $`K`$ become sum-free modulo $`m`$ after few deletions. Each then lies in the middle third of a cyclic quotient. Small quotient orders are excluded by comparing two totals. Large orders give many rational frequencies at which the missing integers have a large Fourier coefficient. We find three of those frequencies very close together. On a short arc, the two outer frequencies force a pair of elements into $`A`$ whose sum is the middle total, at a place forbidden by its quotient.

## 1. The record and a uniform deletion bound

Suppose $`K\ge10^{12}`$ and $`P(A)\le 10^{-6}K^3`$. Write $`A(t)=|A\cap[1,t]|`$, take a maximizing $`T`$, and set $`H=\lfloor K/10\rfloor`$. We have $`K\le T/3`$, $`H\le T/30`$, and $`K\le10.01H`$. Maximality gives $`A(T)-A(T-H)\ge2H/3`$. For each occupied total $`m\in A\cap(T-H,T]`$, let $`P_m`$ count the proper triples of total $`m`$. Remove the totals with $`P_m>10^{-3}K^2`$. At most $`10^{-3}K`$ are removed, since each triple has exactly one total. The retained collection $`\mathcal M`$ has more than $`0.65H`$ members and at least $`0.15H`$ odd members, using the sharper bound $`2H/3-10^{-3}K`$ before subtracting $`\lceil H/2\rceil`$.

For $`m\in\mathcal M`$ define the link $`Y_m=\{v\in[1,m-1]:v,m-v\in A\}`$. We have

```math
A(m)\ge 2m/3+K-H/3,\qquad
|Y_m|\ge 2(A(m)-1)-(m-1)\ge m/3+29K/15-1.
```

In the cyclic group $`\mathbb Z/m\mathbb Z`$, delete $`m/2`$ if present and call the resulting symmetric set $`V`$. Define $`r(v)=|V\cap(V+v)|`$ for every residue. For $`v\in V`$, this counts $`w\in V`$ with $`v+w\in V`$.

For such a pair the ordered residues $`(v,w,-v-w)`$ belong to $`V`$. Their least positive representatives sum to $`m`$ or $`2m`$. In the latter case negate all three residues to obtain sum $`m`$. Each resulting generator and its complement lie in $`A`$, and $`m\in A`$. The complement of a generator is the sum of the other two. Conversely an ordered triple of total $`m`$ has at most two input pairs, given by its first two coordinates and their simultaneous negatives. No permutation factor enters.

After cancelling the common terms of any two equal nonempty subset sums, positivity leaves either equal generators or one generator equal to the sum of the other two. The second event requires $`m/2`$, excluded for both signs. The first event is invariant under simultaneous negation and requires

```math
w=v,\qquad w=-2v,\qquad\text{or}\qquad 2w=-v\pmod m.
```

There are at most $`1+1+\gcd(2,m)\le4`$ choices of $`w`$ for fixed $`v`$. Thus

```math
\sum_{v\in V}(r(v)-4)_+\le 2P_m.
```

Set $`Y'_m=\{v\in V:r(v)<K\}`$. The total loss is bounded by

```math
R_m=|Y_m\setminus Y'_m|\le1+\frac{2P_m}{K-4}<0.003K,
  \qquad |Y'_m|>m/3+K.
\tag{2}
```

This avoids any error proportional to $`m`$ from counting degenerate triples globally.

If $`x,y,x+y\in Y'_m`$, the three translates $`V,V+x,V+x+y`$ have pairwise intersection sizes $`r(x),r(y),r(x+y)`$, all below $`K`$. Their union has size at least $`3|V|-3K>m`$. This proves sum-freeness even for repeated summands. In particular the intersection counts refer throughout to $`V`$ before removing the large values of $`r`$.

## 2. Consequences of the covering lemma

We use the following consequence of the structure theorem for large sum-free sets. In a finite cyclic group, any sum-free set of size strictly above one third is contained in the inverse image of the open middle third under a quotient map of order $`d=3c-1`$. A proof is given in [the covering interval lemma](../weighted-sum-free/dense.md#1-the-covering-interval).

One can also extend the set to an inclusion-maximal sum-free set and use [Hamidoune and Plagne, Proposition 6.1, including (22)–(23)](https://ems.press/content/serial-article-files/43001#page=21). Above one third this gives the odd coset at order two, or a full lift of a progression of length $`c`$ with generating step in a quotient of order $`3c-1`$. After the step becomes one, a progression beginning at $`u`$ has sumset of length $`2c-1`$ beginning at $`2u`$. This is its complement, so $`2u=u+c\bmod d`$, giving the middle third.

Here $`Y'_m\cap(Y'_m+Y'_m)=\varnothing`$, and (2) gives the strict one-third hypothesis. The lemma gives a surjective homomorphism to a cyclic group of order $`d_m=3c_m-1`$ carrying $`Y'_m`$ into $`[c_m,2c_m-1]`$. Such a map from $`\mathbb Z/m\mathbb Z`$ is multiplication by a unit $`u_m\bmod d_m`$, with $`d_m\mid m`$. Write $`\alpha_m=u_m/d_m\in[0,1)`$ in lowest terms and $`q_m=m/d_m`$. The target interval is exactly the open middle third in fractional parts. Hence

```math
\begin{split}
F_m&=\{1\le v<m:\{\alpha_m v\}\in(1/3,2/3)\}\supseteq Y'_m,\\
|F_m|&=c_m q_m=(m+q_m)/3,\qquad q_m>3K,\\
|F_m\setminus Y'_m|&<q_m/3,\qquad d_m<T/(3K).
\end{split}
\tag{3}
```

Zero is outside the target interval. Every indicated residue has exactly $`q_m`$ representatives in $`[1,m-1]`$. Write $`S_m`$ for the $`c_m`$ allowed residues modulo $`d_m`$. Subtracting the interval from itself gives $`[-(c_m-1),c_m-1]`$ in the unit coordinate, exactly the complement of the interval. Thus $`S_m-S_m=(\mathbb Z/d_m\mathbb Z)\setminus S_m`$. Neither uniqueness of the order nor an identification of the unit up to sign is needed.

## 3. Excluding small odd orders by two totals

Choose $`m`$ attaining the least odd order $`d=d_m`$ among **all** retained totals. There is such an order since every odd total has odd order. Suppose $`d\le K/100`$ and put $`S=S_m`$. If $`m'\in\mathcal M`$ has $`d'=d_{m'}=d`$, then $`m'\equiv0\bmod d`$. Otherwise $`d'\nmid d`$, since any proper divisor would be odd and smaller. Put $`b=\gcd(d,d')`$, $`\ell=d'/b\ge2`$.

Fix a residue $`i\bmod d`$. Its lifts modulo $`d\ell`$ run through one class modulo $`b`$ in $`\mathbb Z/d'\mathbb Z`$, also after applying the unit of the second quotient. At most $`\lceil(\ell+1/b)/3\rceil\le\ell/2`$ meet the second interval. Indeed $`3\nmid\ell`$, and for $`\ell=3a+1`$ or $`3a+2`$ the ceiling is at most $`a+1\le\ell/2`$, including $`\ell=2`$. Counting representatives and adding the discarded part gives

```math
|Y_{m'}\cap(i+d\mathbb Z)|\le m'/(2d)+d'/2+R_{m'}.
\tag{4}
```

Suppose $`m'\bmod d\notin S\cup\{0\}`$. Write this residue as $`i-j`$ for distinct $`i,j\in S`$. Put $`h=m'-m`$, with either sign allowed. There are at least $`(m-H)/d-2`$ integers $`v\equiv i\bmod d`$ with $`v,v-h\in[1,m-1]`$, since the overlap has $`m-1-|h|`$ integers. The two tests for membership in $`Y'_m`$ involve different rows $`i,j`$. Their combined losses are less than $`m/(3d)`$ by (3), since each test is injective and the rows are disjoint. Every survivor lies in $`Y_{m'}`$ because $`v\in A`$ and $`m'-v=m-(v-h)\in A`$. Thus the left side of (4) is at least

```math
(2m/3-H)/d-2.
```

We have $`2m/3-H-m'/2\ge T/6-5H/3\ge T/12`$. Under $`d\le K/100`$, (3) gives $`d'/2<T/(600d)`$, while (2) gives $`R_{m'}<0.001T/d`$ since $`3K<q_m\le T/d`$. These bounds and $`K\ge10^{12}`$ imply $`2+d'/2+R_{m'}<T/(12d)`$, contradicting (4).

Consequently all retained totals lie in $`S\cup\{0\}\bmod d`$. Counting complete and partial periods in the window bounds their number by

```math
\frac{d+4}{3d}H+\frac{d+4}{3}
  \le\frac35H+\frac{K/100+4}{3}<0.65H,
```

since $`d\ge5`$. This contradicts the record. For every odd retained total we have proved

```math
d_m>K/100,\qquad q_m<100T/K,\qquad K^2<100T/3.
\tag{5}
```

The comparison used the full collection before restricting to odd totals. Restricting earlier would lose the density needed for the contradiction.

## 4. A common short frequency interval

Let $`B=[1,T]\setminus A`$. For an odd retained total the number $`E_m`$ of $`v\in B`$ with $`\{\alpha_m v\}\in(1/3,2/3)`$ is at most $`|F_m\setminus Y'_m|+H+1`$. By (3) and (5),

```math
|B|=T/3-K\ge(1/3-34/K)T,\qquad E_m<38T/K.
```

Write $`c_j(x)=\cos(2\pi jx)`$, $`g=3c_1-3c_2+c_3`$, and $`G(t)=\sum_{v\in B}g(tv)`$. The identity

```math
1-g(x)=4(-c_1(x)-1/2)(1-c_1(x))^2
```

has right side at most zero outside the open middle third and at most eight everywhere. Hence $`G(\alpha_m)\ge |B|-8E_m>0.33T`$.

Here is a direct bound on the number of relevant intervals, with all three harmonics kept together. The coefficient of $`\cos(2\pi nt)`$ is $`a_n=3{\mathbf 1}_B(n)-3{\mathbf 1}_{2B}(n)+{\mathbf 1}_{3B}(n)`$, where $`jB=\{jv:v\in B\}`$ denotes dilation. Expanding the square and discarding the negative cross terms,

```math
\sum_n a_n^2\le19|B|+6|B\cap3B|\le25|B|.
```

Orthogonality on $`[0,1]`$ gives $`\|G\|_2^2\le25|B|/2`$ and $`\|G'\|_2\le6\pi T\|G\|_2`$. Split $`[0,1)`$ into $`3T`$ half-open intervals $`I`$ of length $`1/(3T)`$. In each interval the supremum of $`G^2`$ is bounded by its average plus $`\int_I |(G^2)'|`$. Therefore

```math
\sum_I\sup_I G^2\le 3T\|G\|_2^2+2\|G\|_2\|G'\|_2
  \le (3+12\pi)(25/6)T^2<1800(0.33T)^2.
```

Fewer than 1800 intervals can contain any of the indicated frequencies. Since there are at least $`0.15H`$ odd retained totals, some real interval $`[\beta,\beta+1/(3T)]`$ contains the frequencies of at least $`H/12000`$ of them. Different totals may contribute the same frequency at this stage. No choice of a common sign convention is required, since replacing a unit by its negative preserves the arc and all cosines.

## 5. Obtaining three different frequencies with comparable gaps

Put $`L=10^5`$. Two of the $`L+1`$ fractional parts $`\{j\beta\}`$, $`0\le j\le L`$, fall into the same one of $`L`$ equal intervals. Thus there are integers $`a,b`$ with $`1\le b\le L`$ and $`|b\beta-a|\le1/L`$. In each residue class of the window modulo $`b`$, cut the progression into blocks of $`L`$ terms, keeping the last partial block. There are at most $`H/L+b\le2H/L`$ blocks since $`H\ge L^2`$. Some block $`m=m_0+bj`$, $`0\le j<L`$, contains at least $`L/24000>4`$ chosen totals.

For each of them $`t_m=m\alpha_m`$ is an integer, and

```math
t_m-aj=\beta m_0+(b\beta-a)j+(\alpha_m-\beta)m.
```

The range on the right has length at most $`1+1/3<2`$, so among the five or more totals at least three share the same integer value $`t_0`$. Their points have the form $`(m_0+bj,t_0+aj)`$. Equal frequencies would have a common reduced denominator dividing a nonzero difference of totals of magnitude at most $`L^2`$. This is impossible by (5) and $`K/100\ge L^2`$.

Relabel these three points in increasing frequency order $`\alpha_1<\alpha_2<\alpha_3`$, carrying along $`m_i,t_i,j_i,d_i,q_i`$, and put $`\Delta=\alpha_3-\alpha_1`$. Subtraction gives

```math
|\alpha_i-\alpha_k|
  =\frac{|j_i-j_k|\;|a m_0-bt_0|}{m_i m_k}.
```

The common determinant is nonzero by distinctness. Each adjacent gap is at least $`\Delta/(2L)`$ because $`1\le |j_i-j_k|\le L`$ and $`29T/30\le m_i\le T`$. Distinctness of the reduced fractions gives for every $`i\ne k`$

```math
\Delta T\le1/3,\qquad
\Delta T^2\ge T^2/(d_i d_k)\ge q_i q_k.
```

In particular, with $`Q=\max_i q_i`$,

```math
\Delta T^2>3KQ.
\tag{6}
```

The common determinant controls both adjacent gaps relative to the outer gap. This is useful when the two outer losses differ greatly in size.

## 6. The crossing in the middle link

Set $`\eta=\Delta T/(16L)`$. Count integers $`v\in[T/3,T/2]`$ with $`\{\alpha_2v\}=1/3-s`$ for $`0<s<\eta`$. We have

```math
\eta d_2=\frac{\Delta T^2}{16Lq_2}\frac{m_2}{T}
  >\frac{3K}{16L}\frac{29}{30}>2,\qquad T/d_2\ge q_2>3K.
```

The interval has at least $`T/6-1`$ consecutive integers and contains at least $`T/(12d_2)`$ disjoint blocks of $`d_2`$ consecutive integers. Each block hits every residue exactly once in the unit coordinate. Even with open endpoints it supplies at least $`\eta d_2-1\ge\eta d_2/2`$ candidates. Thus the number is at least

```math
\frac{\eta T}{24}=\frac{\Delta T^2}{384L}>Q
\tag{7}
```

by (6). This estimate remains valid when $`\Delta T`$ is arbitrarily small.

Write $`w=m_2-v`$. Both $`v,w`$ are between $`T/3`$ and $`2T/3`$, hence in the representative ranges of all three links. Since $`m_2\alpha_2`$ is integral, $`\{\alpha_2w\}=2/3+s`$. The positive quantities $`p=(\alpha_3-\alpha_2)v`$ and $`r=(\alpha_2-\alpha_1)w`$ satisfy

```math
\eta<\Delta T/(6L)\le p,r\le2/9.
```

The fractional parts in the outer arcs are therefore $`1/3-s+p`$ at $`\alpha_3v`$ and $`2/3+s-r`$ at $`\alpha_1w`$. Both lie strictly in the middle third, with no wrap. This gives $`v\in F_{m_3}`$, $`w\in F_{m_1}`$, yet $`v\notin F_{m_2}`$.

At most $`(q_1+q_3)/3`$ candidates fail either of the tests $`v\in Y'_{m_3}`$, $`w\in Y'_{m_1}`$, since $`v\mapsto w`$ is injective. Every survivor has $`v,w\in A`$, so $`v\in Y_{m_2}\setminus F_{m_2}\subseteq Y_{m_2}\setminus Y'_{m_2}`$. This accounts for at most $`R_{m_2}`$ further candidates. The combined bound is below $`2Q/3+0.003K<Q`$, contradicting (7) and proving (1). $`\square`$

## Checks

Run `python3 -IB check.py` in this directory. The [finite checks](check.py) verify the numerical margins by exact arithmetic, enumerate the sign and degeneracy counts in small links and test the quotient comparison. They supplement the proof above.
