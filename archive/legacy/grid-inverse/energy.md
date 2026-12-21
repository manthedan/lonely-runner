# An inverse theorem for additive energy of interval products

[Main results and proof index](README.md)

## 1. Weighted statement

Let $`N\to\infty`$. Let $`H`$ be any finite set of nonzero integers carrying weights $`0\le w_h\le N^{o(1)}`$ with $`\sum_h w_h\le N^{1+o(1)}`$. Let $`T=N^{\lambda+o(1)}`$ be a positive integer, with $`\lambda>0`$ fixed. Put

```math
r(x)=\sum_{h\in H}\sum_{1\le |a|\le T} w_h\mathbf 1_{x=ah},
  \qquad M=2TN,\qquad
E(r)=\sum_{x_1+x_2=x_3+x_4}\prod_{i=1}^4r(x_i).
```

**Inverse theorem.** Fix $`0<\theta\le\min(\lambda,1/2)`$ and $`\epsilon=\theta^3/256`$. If

```math
E(r)\ge M^3 N^{-\epsilon-o(1)},\tag{1}
```

then for all sufficiently large $`N`$ there is a positive integer $`g`$ with

```math
\sum_{\substack{g\mid h\\ |h|\le gN^{1+0.8\theta}}} w_h
\ \ge\ N^{1-0.3\theta^2}.\tag{2}
```

In addition, if the elements of positive weight satisfy $`|h|=N^{2+o(1)}`$ uniformly, there is a positive integer $`D\ge N^{2/3}`$ such that

```math
\sum_{D\mid h}w_h\ge N^{1-\epsilon-o(1)}.\tag{3}
```

Everywhere else in the proof the integers $`h`$ may be arbitrarily large. One may use either signs or only positive $`a`$ in hypothesis (1), since the signed energy dominates the positive one by nonnegativity.

We can scale all weights down by a common subpower factor to make $`\sum_h w_h\le N`$, preserving (1) and only strengthening the conclusion on returning to the original weights.

## 2. The product measure

We first prove

```math
\sum_x r(x)^2\le M N^{o(1)},\qquad E(r)\le M^3 N^{o(1)}.\tag{4}
```

For the first inequality one may replace each $`h`$ by $`|h|`$, combining its weights, and take only positive $`a`$ at a constant cost. Give the finitely many relevant primes independent uniform complex phases and extend completely multiplicatively to the positive integers, writing $`\chi`$ for the result. Set

```math
A=\sum_{a=1}^T\chi(a),\qquad B=\sum_h w_h\chi(|h|).
```

The second moment of the positive products is $`\mathbb E|AB|^2`$ by unique factorization. For fixed integer $`j\ge2`$ we have $`\mathbb E|A|^{2j}\le T^j N^{o(1)}`$. Choose the first $`j`$ factors and apply the divisor bound to their product, which is at most $`T^j`$. Also $`\mathbb E|B|^2\le N^{1+o(1)}`$ and $`|B|\le N`$, so $`\|B\|_{2j/(j-1)}^2\le N^{1+1/j+o(1)}`$. Hölder gives the first inequality in (4) by taking $`j`$ arbitrarily large. This is the [multiplicative expansion argument](../polynomial-height/README.md#multiplicative-expansion) with the factorization estimate on the interval. For the second inequality use $`\|r*r\|_2\le\|r\|_1\|r\|_2`$.

Write $`p(x)=r(x)/M`$ and use $`d=2`$ in general or $`d=1`$ under the extra size assumption for (3). For any fixed $`j\ge1`$ and set $`Z`$ of ordered $`j`$-tuples we have

```math
|Z|\ge M^j N^{-o(1)}
  \left(\sum_{(x_1,\ldots,x_j)\in Z}\prod_i p(x_i)\right)^d.\tag{5}
```

For $`d=2`$ this follows from (4) by Cauchy. For $`d=1`$ each atom is at most $`M^{-1}N^{o(1)}`$, since all nonzero products of positive weight have polynomial magnitude and each factor $`h`$ divides the product. We may regard $`p`$ as a probability measure by adding any deficit to a separate isolated point. This point takes no part in products, convolutions or the sets in (5).

## 3. A small difference set

By (1) and (4),

```math
\sum_z(p*p)(z)^2\ge M^{-1}N^{-\epsilon-o(1)},
  \qquad \sup(p*p)\le M^{-1}N^{o(1)}.
```

Let $`S`$ consist of sums $`z`$ for which $`(p*p)(z)`$ is at least half the sum of squares. Hence $`|S|\le MN^{\epsilon+o(1)}`$. The terms outside $`S`$ account for at most half the sum of squares, so

```math
\rho=\sum_{z\in S}(p*p)(z)\ge N^{-\epsilon-o(1)}.
```

On two copies of the support of $`p`$, join $`u,v`$ when $`u+v\in S`$, keeping any added point isolated. Call a pair on the left bad if its common neighbors on the right have $`p`$-mass below $`\rho^2/128`$. In the neighborhood of a random right vertex sampled with law $`p`$, let $`a`$ be its left mass and $`b'`$ the product mass of its bad ordered pairs. Then $`\mathbb E a^2\ge\rho^2`$ and $`\mathbb E b'\le\rho^2/128`$. Choose a neighborhood with $`a^2-64b'\ge\rho^2/2`$. Delete vertices with bad partner mass exceeding $`a/4`$ in it. This costs at most $`4b'/a\le a/16`$ in mass, leaving a set $`Y`$ with $`p(Y)\ge a/2`$.

For any $`y,y'\in Y`$, left vertices forming good pairs with both have mass at least $`a/2`$ in the original neighborhood. Thus the alternating walks of length four between these endpoints have internal product mass $`\gg\rho^5`$. Their four edge sums determine the three internal vertices given the endpoints. By (5), each difference $`y-y'`$ therefore has at least $`M^3N^{-5d\epsilon-o(1)}`$ representations as an alternating sum of four members of $`S`$, choosing one pair of endpoints per difference. Counting the quadruples in $`S^4`$ and using (5) for $`Y`$ gives

```math
p(Y)\ge N^{-\epsilon-o(1)},\qquad
|Y|\ge MN^{-d\epsilon-o(1)},\qquad
|Y-Y|\le MN^{(4+5d)\epsilon+o(1)}.\tag{6}
```

## 4. Progressions from directions of positive weight

For fixed $`j\ge1`$ the $`j`$-fold sumset satisfies

```math
|jY|\le MN^{((4+6d)j+4+5d)\epsilon+o(1)}.
```

Here is the minimal growth argument. Choose nonempty $`A\subseteq -Y`$ minimizing $`\kappa=|A+Y|/|A|\le N^{(4+6d)\epsilon+o(1)}`$ by (6). For a list of translates $`c_i`$, let $`A_i`$ be the elements of $`A`$ whose translates by $`c_i`$ are new in $`A+\{c_1,\ldots,c_i\}`$. Each old point brings all its translates by $`Y`$ with it. Hence $`A+Y+c_i`$ contributes at most

```math
|A+Y|-|(A\setminus A_i)+Y|\le\kappa |A_i|
```

new elements. Summing and iterating with translates from $`Y`$ and its sumsets gives $`|jY|\le |A+jY|\le \kappa^j|A|`$. Use $`|A|\le|Y|\le|Y-Y|`$.

Define $`H'`$ to consist of positive-weight $`h`$ for which

```math
\#\{a:1\le|a|\le T,\ ah\in Y\}\ge T p(Y).
```

The sum of these counts over all $`h`$ with weights $`w_h`$ equals $`2TN p(Y)`$, with at most half coming from outside $`H'`$. Each count is at most $`2T`$, so $`H'`$ has weight at least $`N^{1-\epsilon-o(1)}`$.

For any fixed $`j`$ and $`h_1,\ldots,h_j\in H'`$ write

```math
P_j=\left\{\sum_{i=1}^j a_i h_i:\ a_i\in\mathbb Z,\ |a_i|\le T\right\}.
```

At least $`T^jN^{-j\epsilon-o(1)}`$ coefficient vectors give values in $`jY`$. Any fiber of the sum map on the box has size at most $`(4T+1)^j/|P_j|`$. Indeed, translating that fiber by one coefficient representative of each member of $`P_j`$ gives disjoint translates inside the doubled box. By the estimate for $`jY`$,

```math
|P_j|\le MN^{((5+6d)j+4+5d)\epsilon+o(1)}.\tag{7}
```

Choose the constants

```math
s_0=\lceil4/\theta^2\rceil,\qquad
E_0=((5+6d)s_0+9+11d)\epsilon,\qquad
b=(1+E_0)/s_0,\qquad c=b+\epsilon.
```

Starting with any $`h_1\in H'`$, choose each further member of $`H'`$ to maximize the growth $`|P_{j+1}|/|P_j|`$, allowing repetitions. We have $`|P_1|=2T+1`$ and $`|P_{s_0+1}|\le N^{1+\lambda+E_0+o(1)}`$. Thus at some step $`1\le s\le s_0`$,

```math
|P_s+[-T,T]h|\le N^{b+o(1)}|P_s|
  \qquad(h\in H'),\tag{8}
```

where intervals of coefficients contain only integers.

We record margins for any $`R_0`$ with $`R_0\lambda\le1+\lambda+E_0`$. Using $`s_0\le4/\theta^2+1`$, $`\theta\le1/2`$ and $`\theta\le\lambda`$, for $`d=2`$ we have

```math
E_0\le(68+48\theta^2)\theta/256\le0.3125\theta,\quad
b<0.29\theta^2,\quad c<0.292\theta^2,\quad R_0\le1.657/\theta.
```

Hence

```math
E_0+R_0c<0.8\theta,\qquad E_0+R_0 c+b+\epsilon<0.95\theta.
\tag{9}
```

For $`d=1`$ the same bounds hold and more precisely

```math
E_0\le (44+31\theta^2)\theta/256<0.203\theta,\quad
c<0.278\theta^2,\quad R_0\le1.602/\theta,\quad
E_0+R_0 c+\epsilon<0.651\theta<1/3.\tag{10}
```

## 5. Two quotient lattices

Fix these $`s`$ directions and put $`H_0=(h_1,\ldots,h_s)`$. Let $`U_0`$ be the real span of the integer vectors $`a`$ with

```math
a\cdot H_0=0,\qquad \|a\|_\infty\le T.
```

Define $`U`$ in the same way with bound $`N^cT`$. Write $`\pi_0,\pi`$ for orthogonal projections onto $`U_0^\perp,U^\perp`$, respectively. The projected integer lattices $`\Lambda_0=\pi_0\mathbb Z^s`$, $`\Lambda=\pi\mathbb Z^s`$ are discrete by rationality of the projections. Their ranks $`R_0,R`$ satisfy $`1\le R\le R_0`$ since $`H_0`$ is nonzero and perpendicular to both spans.

Select $`R_0`$ coordinate vectors whose projections under $`\pi_0`$ are independent. Coefficients in $`[0,T]`$ on these vectors give distinct values against $`H_0`$, since any collision would give a difference in $`U_0`$. Then $`(T+1)^{R_0}\le |P_s|`$, giving $`R_0\lambda\le1+\lambda+E_0`$ by (7), passing to subsequences fixing the bounded ranks as necessary.

For Euclidean balls $`B(t)`$ about zero we claim

```math
|\Lambda\cap B(T)|\ll_{s_0} |P_s|N^{(R_0-R)c}.\tag{11}
```

First every point of $`\Lambda_0\cap B(2T)`$ has an integer lift of norm $`O_{s_0}(T)`$. Starting from any lift, subtract integer combinations of an independent spanning set of the defining short relations in $`U_0`$ by rounding the coefficients of the component in $`U_0`$. Partition the resulting box of lifts into boundedly many boxes of side $`T`$. Within each box, different projections give different values against $`H_0`$ by the definition of $`U_0`$. Translating the box into the original coefficient range shows there are at most $`|P_s|`$ values. Thus $`|\Lambda_0\cap B(2T)|\ll_{s_0}|P_s|`$.

Likewise rounding in $`U`$ gives every member of $`\Lambda\cap B(T)`$ an integer lift of norm $`O_{s_0}(N^cT)`$. The lifts have distinct $`\pi_0`$ images, which have norm at most $`T`$ along $`U^\perp`$ and $`O_{s_0}(N^cT)`$ along the remaining $`R_0-R`$ directions in $`U_0^\perp`$. This region is covered by $`O_{s_0}(N^{(R_0-R)c})`$ balls of radius $`T`$. Inside each ball, differences from one of its points of $`\Lambda_0`$ belong to $`\Lambda_0\cap B(2T)`$. This proves (11).

For $`Q=N^{b+o(1)}`$ we also have

```math
|\Lambda\cap B(Q)|\ll_{s_0}(Q/T)^R|\Lambda\cap B(T)|.\tag{12}
```

The projected coordinate vectors have lengths at most one and span $`U^\perp`$. Rounding coefficients in an independent subset brings every point of this space within $`O_{s_0}(1)`$ of $`\Lambda`$. Since $`Q\to\infty`$ and $`Q/T\to0`$, a regular mesh of spacing $`5Q`$ in a cube inside $`B(T/2)`$ gives $`\gg_{s_0}(T/Q)^R`$ lattice centers in $`B(3T/4)`$ separated by more than $`2Q`$. Translate $`\Lambda\cap B(Q)`$ to those centers.

## 6. Short rational representations of all the directions

Fix $`h\in H'`$. By (8) some point of $`P_s+[-T,T]h`$ has at least $`TN^{-b-o(1)}`$ representations as $`p'+ah`$ with $`p'\in P_s,\ |a|\le T`$. These use distinct $`a`$. Subtract one such representation from all of them. This gives a set $`A_h\subseteq[-2T,2T]`$ containing zero, with $`|A_h|\ge TN^{-b-o(1)}`$, and integer vectors $`u_a`$ satisfying

```math
ah=u_a\cdot H_0,\qquad \|u_a\|_\infty\le2T,\qquad u_0=0.
```

We claim $`Z_h=\{(a,\pi u_a):a\in A_h\}`$ is collinear. Put $`m=\lfloor N^{b+\epsilon/2}\rfloor`$. On $`mZ_h`$, the first coordinate determines the second. Indeed an equality in the first gives a difference of sums of the $`u_a`$ perpendicular to $`H_0`$ and of sup norm at most $`4mT\le N^cT`$, hence in $`U`$. Thus $`|mZ_h|\le4mT+1`$.

Any finite noncollinear set $`Z`$ of points satisfies $`|mZ|\gg m^2|Z|`$ for $`m\ge4`$. Project generically onto a plane preserving distinctness and noncollinearity. Triangulate the convex hull with all projected points as vertices. There are at least $`|Z|-2`$ triangles, by first triangulating the hull polygon and then inserting any remaining edge or interior points. Each triangle supplies $`\binom{m-1}2`$ distinct points of the projected sumset in its dilated interior by taking positive integer coefficients summing to $`m`$ on its three vertices. These interiors are disjoint. If $`Z_h`$ were noncollinear, this lower bound would exceed $`4mT+1`$ since $`mN^{-b-o(1)}\to\infty`$.

Let $`q_h`$ be the positive gcd of $`A_h`$, which has more than one element for large $`N`$. By Bézout and collinearity through the origin there is $`v_h\in\Lambda`$ with

```math
q_hh=v_h\cdot H_0,\qquad
\pi u_a=(a/q_h)v_h\quad(a\in A_h).
```

Indeed, take the same integer combination of $`\pi u_a`$ as gives $`q_h`$ from $`a`$, using $`\pi H_0=H_0`$. The largest $`|a|`$ is at least $`q_h(|A_h|-1)/2`$, while $`|a|\le2T`$ and $`\|\pi u_a\|\ll_{s_0}T`$. Hence uniformly

```math
1\le q_h\le N^{b+o(1)},\qquad \|v_h\|\le N^{b+o(1)}.\tag{13}
```

## 7. Counting and choosing the grid

Each pair $`(q_h,v_h)`$ determines $`h`$. In the case $`d=2`$, count possible denominators by their size in (13), which is independent of the size of $`h`$. When $`d=1`$, for each $`v_h`$ the nonzero integer $`v_h\cdot H_0`$ is polynomially bounded and has only $`N^{o(1)}`$ divisors. Thus in either case each lattice point accounts for at most $`N^{(d-1)b+o(1)}`$ directions.

If $`R\ge2`$, combining (7) and (11)–(13) with the weight bound per direction gives

```math
\begin{aligned}
  N^{1-\epsilon-o(1)}&\le |H'|\\
  &\le N^{(d-1)b+1+\lambda+E_0+(R_0-R)c-R(\lambda-b)+o(1)}\\
  &\le N^{1-\lambda+E_0+R_0c+(d-1)b+o(1)}.
\end{aligned}
```

This contradicts (9). Thus $`R=1`$. Write $`G=\gcd(h_1,\ldots,h_s)>0`$. The lattice $`\Lambda`$ lies on the line through $`H_0`$ and has spacing $`G/\|H_0\|`$. By (7) and (11),

```math
T\|H_0\|/G\ll|\Lambda\cap B(T)|
  \le N^{1+\lambda+E_0+(R_0-1)c+o(1)}.
```

Since inner products of lattice points with $`H_0`$ are multiples of $`G`$, (13) gives

```math
\frac{q_hh}{G}\in\mathbb Z,\qquad
  \frac{q_h|h|}{G}\le N^{1+E_0+(R_0-1)c+b+o(1)}.
```

Choose one common $`q=q_h`$ on weight at least $`N^{1-\epsilon-b-o(1)}`$. Set $`g=G/\gcd(G,q)`$. Then $`g\mid h`$ on this set, with $`|h|/g\le q|h|/G`$. By (9) and $`c=b+\epsilon<0.3\theta^2`$ this proves (2).

For (3) use $`d=1`$. Here $`\|H_0\|=N^{2+o(1)}`$, hence

```math
D_h=\frac{G}{\gcd(G,q_h)}
\ \ge\ N^{1-E_0-R_0 c-o(1)}\ \ge\ N^{2/3}
```

by (10). Each such $`D_h`$ divides $`h`$. There are only $`N^{o(1)}`$ possibilities for $`D_h`$ since each divides the polynomially bounded integer $`G`$. One therefore accounts for weight at least $`N^{1-\epsilon-o(1)}`$.
