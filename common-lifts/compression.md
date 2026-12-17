# Simultaneous returns near the least pair displacement

[Main results and proof index](README.md)

We use the [raw surplus proposition](../triple-heights/central.md). The construction uses all the retained score types there, including hits away from the zero level of a shortest relation. Dividing out most of a pair displacement concentrates a positive amount of this score on many dilates of a common source. No additive translate of these dilates is needed.

Let $`N\to\infty`$ and let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed. Use uniform time on $`\mathbb R/\mathbb Z`$. Suppose that at radius $`1/N`$ they cover all but $`o(1)`$ of the circle and have additive energy at most $`N^{3-\kappa}`$ for fixed $`0<\kappa<1`$. These are the hypotheses on the polynomial normalization of [the triple-height theorem](../triple-heights/README.md). A raw hit by $`v`$ at time $`t`$ and radius $`\rho<1/2`$ means $`|vt-m_v|\le\rho`$ for an integer $`m_v`$. At a center $`m_v/v`$ modulo one the winner is the least speed of the normalized list with this center. Its interval contains all the others there.

For $`g=(x,y)`$ put $`H=\max(x,y)/g`$, $`R=H/N`$. The least possible positive displacement of a joint hit with source numerators $`n_x,n_y`$ is one, with displacement measured by

```math
d_s=\frac{|x n_y-y n_x|}{g}.
```

For a triple put $`G=(x,y,z)`$, $`D=\max(x,y,z)/G`$ and let $`h,h_2`$ be its first and second independent relation minima in sup norm. All subpower estimates below are uniform, bounded by a single $`N^{\epsilon_N}`$ for a suitable $`\epsilon_N\to0`$, enlarged as needed. We use $`N^{o(1)}`$ in two-sided comparisons to permit a factor of this size in either direction.

**Theorem.** There are constants $`c,C_1>0`$ and at least $`cN^2`$ ordered speed pairs $`x,y`$ with $`H\ge N^{1+\kappa-o(1)}`$ satisfying the following.

For each such pair there is a set of source times of measure at least $`c/H^2`$. At every one of these times $`s`$, $`x,y`$ hit at distinct centers and $`y`$ wins there, with

```math
|x s-n_x|,\ |y s-n_y|\le N^{o(1)}/H,\qquad 1\le d_s\le N^{o(1)}.
\tag{1}
```

There are at least $`R N^{-o(1)}`$ different positive integers $`w`$ in

```math
R N^{-o(1)}\le w\le 2R
\tag{2}
```

such that at $`ws`$ there is an actual original scored triple $`x,y,z`$ with its three distinct centers, having $`y,z`$ winners and $`x`$ a raw hit. The first two numerators there are $`w n_x,w n_y`$. The $`w`$ can be taken squarefree and prime to $`xy`$.

At each such source there is a size parameter $`A`$ satisfying

```math
N^{\kappa/2-o(1)}\le A\le C_1N,\qquad A^2\le H N^{o(1)}
\tag{3}
```

and at least $`A N^{-o(1)}`$ **distinct** integers $`q`$ with **distinct** associated speeds $`z_q`$, all from the above witnesses. There are positive integers $`r_q`$ and a single positive integer $`e_*\le N^{o(1)}`$ such that

```math
\begin{gathered}
w_q=q r_q,\qquad (q,r_q)=1,\qquad
q=A N^{o(1)},\qquad r_q=(R/A)N^{o(1)},\\
|z_q q s-m_q|\le 1/(r_q N),\qquad (m_q,q)=1,\qquad
  \left|z_q s-\frac{m_q}{q}\right|\le N^{o(1)}/H.
\end{gathered}
\tag{4}
```

At time $`qs`$ and radius $`1/(r_qN)`$, $`x,y,z_q`$ hit at three distinct centers and $`y,z_q`$ win. In particular all these third winners are new compared with the two source labels. Each has a **primitive** relation

```math
a_q x+b_q y=q e_* z_q,\qquad
a_q n_x+b_q n_y=e_* m_q.
\tag{5}
```

Its height is within a subpower factor of the shortest,

```math
A\le h<2A,\qquad
h\le \max(|a_q|,|b_q|,q e_*)\le h N^{o(1)},\qquad
D=H N^{o(1)}.
\tag{6}
```

The determinant gcd of the hit at $`qs`$, defined below, may be taken common and at most $`N^{o(1)}`$. Its three reduced pair displacements still need not all be small. Whenever $`R/A`$ is larger than a fixed power of $`N`$, (5) uses the unique shortest direction up to sign and $`h_2\ge (H/A)N^{-o(1)}`$. The radius in (4) is then polynomially smaller than $`1/N`$.

The time scale in (1) is the natural scale of the first possible overlap of a pair with different centers. The conclusion costs subpower factors, and $`A`$ may depend on the pair and source time. There is no assertion of almost coverage at the smaller radius.

## 1. The score and its primitive direction

Take the hit scores from [The raw surplus, Section 3](../triple-heights/central.md#3-subtracting-the-baseline-once) after moving any discarded label to the first coordinate, before converting the integrals to speed-triple weights by a factor proportional to $`N^2`$. Use the surviving scores after the height deletions. Divide the scores by 14 so that the pointwise sum at fixed $`x,y`$ over $`z`$ is at most one. Their total integral exceeds some fixed $`c_0>0`$. All scored hits are at three distinct centers, with $`y,z`$ winners. At almost every time $`t`$ with a nonzero score write $`\mathbf m=(m_x,m_y,m_z)`$ for the unique hit numerators in a common real lift. Set

```math
\mathbf v=(x,y,z),\quad
\mathbf B=(\mathbf v/G)\times\mathbf m,\quad k=\gcd(\mathbf B)>0,\quad
(a,b,-e)=\pm\mathbf B/k,\quad e>0.
```

This defines a primitive direction with all coefficients nonzero, annihilating both $`\mathbf v`$ and $`\mathbf m`$. Let $`h'`$ be its sup norm. The restrictions in the raw surplus proposition give, uniformly,

```math
H\ge N^{1+\kappa-o(1)},\quad D/H=N^{o(1)},\quad
N^{\kappa/2-o(1)}\le h\le C_1 N,\qquad
h\le h'\le h N^{o(1)}.
\tag{7}
```

Indeed on the central class $`h'=h`$. All other triples have $`h>N/4`$, $`D\le N^2\log N`$, and $`h'\le 2D/N\le2N\log N`$, by crossing the speed vector with the errors. Also $`h^2\le2D`$ and $`h_2\ge D/(2h)`$ by the [successive minima inequalities](../triple-heights/README.md#2-proof).

Put $`u=g/G\le D/H=N^{o(1)}`$. The original pair displacement satisfies

```math
d=\frac{|x m_y-y m_x|}{g}=k E,\qquad E=e/u\in\mathbb Z_{>0},
  \qquad d\le2R.
\tag{8}
```

In fact $`u\mid e`$ by the speed relation divided by $`G`$ since $`(u,z/G)=1`$. The displacement identity follows by taking the third component of $`\mathbf B`$.

## 2. Choosing almost the entire displacement

For each $`d`$ take

```math
w=\prod_{\substack{p\parallel d\\p\nmid xy}}p.
```

Both $`d`$ and $`w`$ are fixed by the hit of the first two speeds alone. At any fixed pair every positive integer displacement costs at most $`4/(R N^2)`$ in time probability, by the two signs, $`g`$ lifts and intersection length at most $`2/(N\max(x,y))`$. Thus we may require

```math
d\ge R N^{-o(1)},\qquad d/w\le N^{o(1)}
\tag{9}
```

at a loss of $`o(1)`$ total integral.

Here are details of the deletion. For fixed $`\theta>0`$, the loss for $`d<R N^{-\theta}`$ is $`O(N^{-\theta})`$. The number of $`d\le 2R`$ with $`(d,xy)\ge N^\theta`$ is at most $`2R\tau(xy)N^{-\theta}`$ by summing on divisors of the product. Also the product of all prime powers $`p^a\parallel d`$ with $`a\ge2`$ is at most the cube of $`\prod_{p^a\parallel d} p^{\lfloor a/2\rfloor}`$. The latter integer has square dividing $`d`$, so the first product exceeds $`N^{3\theta}`$ for at most $`2R\sum_{n>N^\theta}1/n^2=O(RN^{-\theta})`$ choices of $`d`$. The omitted part $`d/w`$ is bounded by $`(d,xy)`$ times the product of the prime powers with exponent at least two. Apply the pair cap, sum over at most $`N^2`$ pairs, and let $`\theta\to0`$ sufficiently slowly. The remaining displacements satisfy $`d/w\le N^{4\theta}`$ and $`w\ge RN^{-5\theta}`$.

The retained integral exceeds a fixed positive constant. Since every pair costs at most $`4/N^2`$ by the distinct-center pair bound of [the moment estimate](../short-relations/moments.md), at least $`c_2N^2`$ pairs each have integral at least $`c_2/N^2`$ for some $`c_2>0`$. Fix any one of those pairs.

## 3. Many returns at a single source

At an original hit with its chosen $`w`$, use $`(w,xy)=1`$ and $`w\mid d`$ to solve the congruences

```math
m_x+jx=m_y+jy=0\bmod w.
```

There is a unique $`j\bmod w`$. Pass to the source $`s=(t+j)/w`$ modulo one. Use compatible real lifts so the original time is $`ws`$, with its numerators adjusted by $`j\mathbf v`$. The first two numerators at $`ws`$ are now $`w n_x,w n_y`$ and the source errors are the original errors divided by $`w`$. At the divided center the second speed still wins, since any slower competitor there would have competed at the original center. In fact each numerator has unchanged gcd with its speed since $`w`$ is prime to $`xy`$. The new pair displacement is

```math
d_s=d/w.
```

By (9) we may take $`B=N^{5\theta}=N^{o(1)}`$ so that all these lifts satisfy $`d_s\le B`$ and both source errors are at most $`1/(wN)\le B/H`$.

Let $`U_w(s)`$ be the total of the retained scores over $`z`$ at $`ws`$ assigned to $`w`$ and to this particular lift $`s`$. The sum is at most one by the pointwise pair cap. The unique lift gives

```math
\sum_{1\le w\le2R} w\int U_w(s)\,ds\ge c_2/N^2.
```

Indeed under $`s\mapsto ws`$ each original hit has exactly one of its $`w`$ preimages selected. Therefore $`U=\sum_w U_w`$ has integral at least $`c_2R/(2H^2)`$. It is supported on a pair of different centers at radius $`B/H`$, of probability at most $`4B^2/H^2`$. Removing the points where $`U<c_2R/(16B^2)`$ costs at most $`c_2R/(4H^2)`$ in this integral. Since $`U\le 2R`$, the remaining set has probability at least $`c_2/(8H^2)`$. At each of these sources $`U_w>0`$ for at least $`c_2R/(16B^2)`$ distinct $`w`$. This proves (1)–(2).

## 4. Dividing the common part and keeping the third numerator primitive

Fix such a source $`s`$ and select one scored third label $`z`$ for each of these $`w`$. Use the compatible numerators at $`ws`$ from §3. Write

```math
r=(w,k),\qquad q=w/r.
```

Since $`w`$ is squarefree and divides $`d=kE`$, we have $`(r,q)=1`$, $`(q,k)=1`$ and $`q\mid E`$. Also

```math
d_s=\frac{k}{r}\frac{E}{q},\qquad
  \frac{k}{r}\le B,\qquad
e_*=e/q=u(E/q)\le u B=N^{o(1)}.
\tag{10}
```

The third numerator at $`ws`$ is divisible by $`r`$. Indeed $`r`$ divides $`\mathbf B`$, hence divides $`x m_z-z m_x`$, while $`r\mid m_x`$ and $`(r,x)=1`$. Write $`m_z=r m_q`$. If any prime divisor of $`q`$ divided $`m_q`$, it would divide all three adjusted numerators at $`ws`$ and thus all entries of $`\mathbf B`$, contradicting $`(q,k)=1`$.

At $`qs`$ divide the numerators by $`r`$. The three errors are divided by $`r`$ and the three distinct centers stay distinct. To see this with real lifts, each pair of centers has nonzero difference of absolute value less than one and division scales this difference by $`1/r`$. Winners $`y,z`$ remain winners since a slower competitor after division would give a slower competitor originally. The determinant gcd becomes $`k/r`$. The primitive direction is unchanged. Dividing the original numerator relation by $`w`$ and writing $`e=q e_*`$ gives (5), first with $`e_*`$ depending on $`w`$.

At the original hit $`k h'\le2D/N`$ by the cross product with the errors. Since $`d=k e/u`$, (7) and (9) imply

```math
h N^{-o(1)}\le \frac{d}{k} = E\le h'\le h N^{o(1)}.
```

Indeed $`d/k\ge dNh/(2D)`$ and $`D/H=N^{o(1)}`$. Consequently $`q=h N^{o(1)}`$ by (10) and $`r=(R/h)N^{o(1)}`$ by (2). Also

```math
\left|z s-\frac{m_q}{q}\right|\le\frac{1}{wN}\le\frac BH.
```

The third speed cannot itself be among raw hits at $`s`$ at radius $`B/H`$ for large $`N`$. Its nearby fraction has exact denominator $`q\ge N^{\kappa/2-o(1)}`$ and $`1/q\gg B/H`$ with the ratio tending to infinity, by $`q\le N^{1+o(1)}`$ and $`H\ge N^{1+\kappa-o(1)}`$.

## 5. Extracting distinct third speeds with one common cofactor

Select a dyadic range $`A\le h<2A`$, one value of $`e_*`$ and one value of $`k/r`$, common on at least $`R N^{-o(1)}`$ of the chosen $`w`$. There are only $`N^{o(1)}`$ choices by (7) and (10). This gives (3) since $`h^2\le2D`$. For each $`q`$ at most $`(R/A)N^{o(1)}`$ distinct $`w=qr`$ can occur. Thus at least $`A N^{-o(1)}`$ distinct $`q`$ remain. Keep one $`w`$ for each.

For a fixed third label $`z`$ the fractions $`m_q/q`$ for these different $`q`$ are reduced and lie in a common real interval of length $`2B/H`$ about $`zs`$. They are separated by at least $`A^{-2}N^{-o(1)}`$. Therefore the number of such $`q`$ is at most

```math
1+\frac{A^2}{H}N^{o(1)}=N^{o(1)}.
```

Taking one $`q`$ for each different third label proves (4)–(6). Finally $`h_2\ge D/(2h)\ge H/(4A)`$. When $`R/A`$ exceeds a fixed power of $`N`$, the original $`k\ge r`$ does as well. The noncentral class of the raw surplus proposition has $`k\le2D/(Nh')\le8\log N`$, so each such primitive direction is shortest. It is unique up to sign as $`h_2\gg H/A`$ is now polynomially larger than $`N`$ while $`h=O(N)`$. This proves the theorem.

## 6. A displacement-one consequence

There is a purely arithmetic strengthening of the location of the approximations in (4), if the winner requirement there is dropped. Keep the above pairs and for each fix **one** successful source and its resulting relations (5). Write $`X=x/g`$, $`Y=y/g`$. At each pair take **any** integers $`n'_x,n'_y`$ with

```math
X n'_y-Y n'_x=\pm1.
```

There are real times $`s'`$ satisfying $`|x s'-n'_x|,|y s'-n'_y|\le1/H`$, for example the center of the larger speed. At every such time there are at least $`A N^{-o(1)}`$ distinct labels $`z`$ and distinct positive denominators $`q'`$ such that

```math
q'=A N^{o(1)},\qquad (m',q')=1,\qquad
  \left|z s'-\frac{m'}{q'}\right|\le \frac{N^{o(1)}}H.
\tag{11}
```

In fact use the same speed relations, writing $`a x+b y=e z`$. Set $`L'=a n'_x+b n'_y`$. Then $`a X+b Y=E(z/G)`$ where $`E=e/u`$ as above. Any common prime divisor of $`E`$ and $`L'`$ would divide $`a,b`$ by the unimodular matrix of the two rows, and would divide $`e`$, contradicting primitivity. Thus $`(E,L')=1`$. The reduced denominator $`q'`$ of $`L'/e`$ lies between $`E`$ and $`e`$ and is divisible by $`E`$. Both endpoints are $`A N^{o(1)}`$ by §§4–5. The error is at most $`(|a|+|b|)/(eH)\le N^{o(1)}/H`$. Finally $`e/q'\le u=N^{o(1)}`$, so a fixed $`q'`$ can occur for only $`N^{o(1)}`$ of the original $`q`$, since $`e=q e_*`$ with fixed $`e_*`$. Keep one for each $`q'`$ to conclude.

## 7. Preserving the third winners at displacement one

For each selected pair and either fixed sign in §6 there are $`g N^{-o(1)}`$ choices of adjacent numerators, counted modulo a common integer shift of time, with the following stronger properties. One of $`x,y`$ wins at its adjacent center. For **every** time $`s'`$ at which both prescribed source errors are at most $`1/H`$, there are $`A N^{-o(1)}`$ distinct third speeds $`z`$ and distinct $`q'`$ as in (11) for which $`z`$ wins at $`q's'`$. At time $`q's'`$ all three labels hit at different centers at radius

```math
\frac{A}{H}N^{o(1)}\le N^{-1+o(1)}.
\tag{12}
```

The same primitive speed relations apply, with numerators $`q' n'_x,q' n'_y,m'`$ annihilated by these relations. The cofactor $`e/q'`$ may again be taken common and at most $`N^{o(1)}`$. The total measure of these source intervals is at least $`H^{-2}N^{-o(1)}`$. At $`q's'`$ we assert winner status for the third label only. When $`R/A\ge N^\delta`$ for fixed $`\delta>0`$, the radius (12) is at most $`N^{-1-\delta+o(1)}`$.

Here is the additional argument. Before the final thinning in §6, vary the adjacent lift by replacing $`n'_x,n'_y`$ with $`n'_x+jX,n'_y+jY`$, for $`j\bmod g`$. For a particular third label write

```math
Z=z/G,\qquad T=(a,b),\qquad
L_j=L'+j E Z.
```

Unimodularity gives $`(L_j,E Z)=T`$ for every $`j`$. Since $`(T,e)=1`$ by primitivity, we have $`T\mid Z`$ and $`T\mid m_z`$, where $`m_z`$ is the original winning numerator at $`ws`$ in §4. The latter follows from $`e m_z=a m_x+b m_y`$. Therefore

```math
(L_j/T,E Z/T)=1,\qquad z/T=G(Z/T).
```

For each prime $`p\mid G`$, impose $`p\nmid L_j/T`$. This excludes at most one class modulo $`p`$, since the slope $`E Z/T`$ is either a unit or the constant term is already a unit at $`p`$. These conditions ensure $`(L_j,z)=T`$. The reduced numerator $`m'`$ of $`L_j/e`$ then has $`(m',z)\mid T\mid m_z`$. This preserves the winner status of $`z`$, since a slower multiple of $`z/(m',z)`$ would also be a multiple of $`z/(m_z,z)`$ and thus would have competed at the original center.

We can require a source winner as well. If $`2\mid g`$, choose one permitted parity of $`j`$ for the preceding test. At least one of the two adjacent numerators is odd at this parity, by their determinant of absolute value one. Choose that label $`v`$ from $`x,y`$. If $`2\nmid g`$, choose either label. Each adjacent numerator is already coprime to its corresponding divided speed $`v/g`$ by the same determinant. At odd primes $`p\mid g`$, also require the chosen numerator to be prime to $`p`$. This excludes at most one further class per prime. The Chinese remainder theorem now supplies at least

```math
\frac g2\prod_{\substack{p\mid g\\p>2}}(1-2/p)
  \ge \frac g2\,3^{-\omega(g)}=g N^{-o(1)}
```

permitted $`j`$, since $`g`$ is polynomially bounded and $`\omega(g)`$ is its number of distinct prime divisors. At each such $`j`$ the chosen source numerator is coprime to $`v`$ and hence wins.

Sum over the original $`A N^{-o(1)}`$ distinct labels. Double counting gives $`g N^{-o(1)}`$ choices of $`j`$ each with $`A N^{-o(1)}`$ such labels. For each choice retain one common $`e/q'\le u=N^{o(1)}`$ by pigeonholing. Their $`q'`$ are then distinct since the original $`e=q e_*`$ were distinct. The error bounds in (11) and $`q'=A N^{o(1)}`$ give (12). In fact $`A\le h\le2D/N`$ by the original hit, so $`A/H\le2D/(NH)\le N^{-1+o(1)}`$. The relation at the new numerators follows by multiplying $`L_j/e=m'/q'`$ by $`q'e`$. The center of $`z`$ differs from both other centers by the two relations, since $`a,b`$ are nonzero and the source centers differ. These real differences have magnitude below one since the three errors tend to zero.

Finally the source centers are separated by $`1/(H\min(x,y))`$. At radius $`1/H`$ the shorter interval therefore has at least half its length in the intersection. The length of each source intersection is at least $`1/(H\max(x,y))`$. Its translates for the different $`j`$ are disjoint for large $`N`$, being spaced by $`1/g`$ and each contained in an interval of length $`2/(H\max(x,y))`$. This gives the claimed measure.
