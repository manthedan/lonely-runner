# Linked near-shortest relations from the original mixed moment

[Main results and proof index](README.md)

This chapter applies the prime and product constructions directly to [the mixed scores](../triple-heights/central.md). The only assumptions are polynomial normalization, low energy and almost coverage as in [Prime windows](../prime-windows/prime-windows.md). No independent lower bound for a moment counting only winners is needed.

Take the positive score family in [The raw surplus §3](../triple-heights/central.md#3-subtracting-the-baseline-once). Retain the hits surviving the deletions in that proof. Use the reordered hit scores before multiplying their integrals by $`N^2/C_0`$ there, with or without the final coloring. The first speed $`x`$ may be a discarded hit and the other two speeds $`y,z`$ are winners. Divide by 14 to obtain the bounds

```math
\sum_z w_{xyz}\le1,\qquad \sum_y w_{xyz}\le1,\qquad
\sum_x w_{xyz}\le K=N^{o(1)},\qquad
\sum_{x,y,z}\int w_{xyz}\ge c_0>0.
\tag{1}
```

Each of the three sums has its other two speeds fixed. All three hit centers are distinct. At radius $`1/(LN)`$ write $`R_L(s)`$ for the number of raw hits and $`X_L(s)`$ for the number of winners. Then

```math
B_L(s)=R_L(s)(X_L(s)-1)
```

counts the ordered pairs with the first hit raw and the second winning at a different center. This identity uses exactly one winner meeting each raw hit center. In particular $`\mathbb E B_L\le4/L^2`$.

For an integer $`q\ge2`$ and real $`Q\ge1`$, let $`Y_{q,Q}(s)`$ count the winners at $`qs`$ with

```math
|zqs-m_z|\le1/(QN),\qquad (m_z,q)=1.
```

Use a real lift of $`s`$ and its multiple $`qs`$ to determine $`m_z`$. The gcd condition is independent of the lift. Their mean is at most $`2/Q`$. In a finite set $`\mathcal D\subset[P,2P)`$ with $`4P<QN`$, they are disjoint across $`q\in\mathcal D`$ by the separation of reduced fractions. Put $`L=PQ`$. No raw speed counted in $`R_L(s)`$ contributes to any $`Y_{q,Q}`$, since its numerator after multiplication would be a multiple of $`q`$.

Call a source $`s`$ successful for a prescribed family of hits, box $`\mathcal D`$, scale $`Q`$ and constant $`c>0`$ if the following hold.

* $`X_L(s)\ge2`$ and $`\sum_{q\in\mathcal D}Y_{q,Q}(s)\ge c|\mathcal D|(X_L(s)-1)`$.
* At least $`cB_L(s)`$ ordered source pairs $`x,y`$ counted above have the following property. For at least $`c|\mathcal D|`$ choices of $`q`$, the two speeds hit at $`qs`$ at radius $`1/(QN)`$ with numerators divisible by $`q`$, $`y`$ winning as before, and a third speed $`z`$ counted in $`Y_{q,Q}`$ forms a prescribed triple with them. The three centers at $`qs`$ are distinct and $`(q,xy)=1`$.

Write $`h,h_2`$ for the least sup norm bounds giving one nonzero and two independent integer relations on $`x,y,z`$, respectively. Write $`G=\gcd(x,y,z)`$, $`D=\max(x,y,z)/G`$ and $`H=\max(x,y)/\gcd(x,y)`$. For a hit with numerator vector $`\mathbf m`$ put

```math
\mathbf A=((x,y,z)/G)\times\mathbf m,\qquad k=\gcd(\mathbf A)>0.
```

Use the primitive relation along $`\mathbf A`$, oriented so that

```math
a x+b y=e z,\qquad a m_x+b m_y=e m_z,\qquad e>0.
\tag{2}
```

Its height $`h'=\|\mathbf A\|_\infty/k`$ is always at least $`h`$.

**Dichotomy.** Either the following first assertion holds on a subsequence, or the second holds along the whole sequence. Each conclusion concerns a positive constant amount of score in (1). The original restrictions on speed triples of the raw surplus proposition are retained.

**Large determinant gcd.** There exist constants $`\eta,\lambda,c>0`$ and $`\gg\log N`$ dyadic intervals $`[P,2P)\subset[N^\eta,N^{1-\eta}]`$, with $`\mathcal D`$ their sets of primes of size $`\gg P/\log N`$. For each of these same intervals and **every** $`1\le Q\le N^\lambda`$ we have

```math
(PQ)^2\mathbb E[B_{PQ}\mathbf1_{\mathrm{successful}}]\ge c.
\tag{3}
```

The prescribed hits at $`qs`$ are on the unique shortest direction, with $`h'=h\le N^{1-\eta}`$, $`h_2\ge N^{1+\eta}`$, $`q\mid e`$ and $`q\nmid k`$ at $`qs`$. Thus the average of the new third counts has a fixed positive lower bound on a set of positive normalized pair mass even when the ordinary mean tends polynomially to zero.

**Small determinant gcd.** Fix any positive integer $`m`$ and disjoint closed exponent intervals $`[\alpha_i,\beta_i]\subset(0,\kappa)`$ for $`1\le i\le m`$ with $`\sum_i\beta_i<\kappa`$ and $`\log(\beta_i/\alpha_i)\ge C_0m`$ for a sufficiently large constant depending on $`c_0`$. In the product boxes of [Isolated pairs](products.md), now with $`m`$ coordinates, take $`\mathcal D`$ the set of full products, and $`P`$ the product of the lower endpoints of the prime intervals. There are $`\gg(\log N)^m`$ boxes with $`|\mathcal D|\gg P/(\log N)^m`$ for which (3) holds at $`Q=1`$. All prescribed hits at $`qs`$ satisfy

```math
\begin{gathered}
N^{1+\kappa-o(1)}\le D\le N^{2+o(1)},\qquad
h_2=N^{1+o(1)},\qquad k=N^{o(1)},\\
h'=hN^{o(1)}=(D/N)N^{o(1)}\ge N^{\kappa-o(1)},\qquad
q\mid e,\qquad (k,q)=1.
\end{gathered}
\tag{4}
```

In fact the original retained family has at least $`N^{2+\kappa-o(1)}`$ distinct speed triples. At every successful pair the many third winners include $`P N^{-o(1)}`$ distinct $`z_q`$ for different $`q`$ with **a common positive integer** $`e_*`$ in

```math
a_q x+b_q y=q e_* z_q,\qquad
a_q n_x+b_q n_y=e_* m_{z_q}.
\tag{5}
```

Here $`n_x,n_y`$ are the fixed source numerators. The first two numerators in the corresponding real lift $`qs`$ are $`q n_x,q n_y`$. One may require $`G`$ and $`k`$ common throughout this subfamily. The triples in (5) are central for the primitive directions (2), of height within a subpower factor of the shortest relation. They need not be central for a shortest relation itself.

The second assertion does not require isolation of the source and the intermediate pairs. [Isolated pairs](products.md) gives that further information and a surplus over the ordinary mean in the separate winner-only experiment, under its own hypothesis. The mass statement in (3) gives no lower bound of order $`(PQ)^{-2}`$ on the probability of success without some control of multiplicities.

## 1. The common averaging step

Suppose for each $`q\in\mathcal D`$ we use scores on prescribed hits at $`t`$ at radius $`1/(QN)`$, with the two absolute caps in (1) replaced by a fixed $`C_1`$. Require $`(q,xy)=1`$, $`q\mid d_{xy}`$, where $`d_{xy}=|x m_y-y m_x|/(x,y)`$, and $`(q,k)=1`$. For each triple the first two labels give a unique lift $`s=(t+j)/q`$ with adjusted numerators divisible by $`q`$. At that lift $`x`$ remains a raw hit and $`y`$ a winner at radius $`1/(qQN)`$. If a prime dividing $`q`$ divided $`m_z+jz`$, it would divide all of $`\mathbf A`$ by taking the cross product after the common lift. This contradicts $`(q,k)=1`$. Therefore $`z`$ is counted in $`Y_{q,Q}(s)`$.

Let $`J`$ be $`Q^2`$ times the total integral of scores, summed over $`q`$ in this box. As in [Many distinct third winners §3](branches.md#3-averaging-the-linked-hits), let $`U_{q,xy}(s)`$ be $`1/C_1`$ times the sum over $`z`$ of these target scores at $`qs`$ using the specified lift, and write $`U=\sum_{q,x,y} U_{q,xy}`$. The unique lift and the two caps give

```math
J\le 2 C_1 P Q^2\,\mathbb E U,\qquad
U\le |\mathcal D| B_L,\qquad U\le R_L\sum_{q\in\mathcal D}Y_{q,Q},
  \qquad 0\le U_{q,xy}\le1.
\tag{6}
```

In the third bound sum over $`y`$ at fixed $`x,z`$. Hence $`J\gg|\mathcal D|/P`$ implies (3), with all success properties, by restricting to $`B_L>0`$ and $`U\ge c_1|\mathcal D|B_L`$ for sufficiently small $`c_1>0`$. The excluded contribution to $`L^2\mathbb E U`$ is at most $`4c_1|\mathcal D|`$. On the retained set a positive fraction of the pairs have a positive score for a positive fraction of the $`q`$.

## 2. A large common divisor

Suppose for some fixed $`\delta>0`$ a positive constant amount of score in (1) has $`k\ge N^\delta`$ on a subsequence. Use that restriction. For a shortest relation $`\mathbf a`$, the level $`\mathbf a\cdot\mathbf m`$ is divisible by $`k`$ as shown in [the bridge §2](../prime-windows/bridge.md#2-selecting-the-central-triples), and has magnitude at most $`3L_0`$ since $`h\le L_0N`$. It vanishes for large $`N`$. This gives uniqueness of the shortest direction, $`h'=h`$, and $`h_2\ge kN/4`$ by the cross product estimate there.

Now use §§1–2 of [Many distinct third winners](branches.md) with the first speed $`x`$ raw. The proof of the saving in $`h`$ uses the absolute cap at $`x,y`$ and the short exponent interval lemma for divisors of the displacement. In particular the classification in the raw surplus proposition automatically treats these hits as central for large $`N`$. Indeed the other class has $`h>N/4`$ and $`D\le N^2\log N`$, hence $`k\le 2D/(Nh')\le8\log N`$. The deletion of small or smooth $`e/(\gcd(x,y)/G)`$ and of large prime squares likewise uses only the $`x,y`$ cap. Transport needs the $`x,y`$ and $`x,z`$ bounds, preserves all winner statuses and can exclude the selected prime from its new prime choices. Thus one can assign a prime $`q`$ to each remaining triple, independent of $`Q`$, with $`q\mid e`$, $`q\mid d_{xy}`$, $`(q,xy)=1`$ and $`q\nmid k`$ on the transported hits.

As in [the averaging over primes](branches.md#3-averaging-the-linked-hits), the $`J`$ for each dyadic interval is the original surviving integral assigned to its primes, independent of $`Q`$. The sum is bounded below. Each $`J\ll|\mathcal D|/P\ll 1/\log N`$ by (6) and the pair bound. Thus $`\gg\log N`$ intervals have $`J\gg 1/\log N`$, and (6) proves the first assertion after shrinking $`\eta`$.

## 3. A small common divisor

Otherwise for every fixed $`\delta>0`$ the weight with $`k\ge N^\delta`$ is $`o(1)`$. Let $`\delta`$ tend to zero sufficiently slowly and delete those hits. All remaining $`k=N^{o(1)}`$. On central hits $`h'=h`$. On the other hits

```math
h>N/4,\qquad D\le N^2\log N,\qquad h'\le2D/N\le2N\log N.
```

Thus $`h'=hN^{o(1)}`$ uniformly. Delete hits where $`d_{xy}< (H/N)N^{-\theta}`$ with $`\theta\to0`$ sufficiently slowly, at negligible cost by the first cap. We have $`D/H=N^{o(1)}`$ and $`H\ge N^{1+\kappa-o(1)}`$ by the restrictions in the raw surplus proposition. As $`k e=d_{xy}(x,y)/G`$, we obtain

```math
(D/N)N^{-o(1)}\le e\le h'\le2D/N.
```

This proves the claimed first height bounds and $`D\le N^{2+o(1)}`$. The [successive minima inequalities](../triple-heights/README.md#2-proof) $`D/(2h)\le h_2\le2D/h`$ give the claim on $`h_2`$. Finally the original integral per speed triple is $`O(1/(N^2h))`$ by the [individual triple bound](../short-relations/README.md#2-the-contribution-of-a-triple) and $`h\le L_0N`$. Hence the number of different triples is at least $`N^{2+\kappa-o(1)}`$.

For each product $`q`$ use the surviving original scores restricted to $`q\mid d_{xy}`$ and $`(q,xy)=1`$. This gives $`(q,k)=1`$ because all primes of $`q`$ exceed fixed positive powers of $`N`$, and $`k=N^{o(1)}`$. Formula (2) gives $`q\mid e`$. In the notation of [Isolated pairs §1](products.md#1-the-surplus-on-product-boxes) the summed integral over the full prime ranges is $`\sum\int w_{xyz}\Omega(d_{xy})`$ with $`w`$ now denoting the survivors. Write $`L_0'=\prod_i L_i`$. By the same second moment calculation and the first cap in (1), the difference between this integral divided by $`L_0'`$ and $`\sum\int w_{xyz}`$ is at most

```math
2\sqrt{8\left(\prod_i(1+1/L_i)-1\right)+o(1)}.
```

Take $`C_0`$ large enough to make this less than $`c_0/4`$ in the limit. Each individual $`q`$ costs at most $`8/q`$ by the displacement bound for multiples of $`q`$ summed over pairs. Removing the final incomplete interval in each coordinate therefore costs $`o(1)`$. The remaining boxes have positive total integral and each has $`J\ll|\mathcal D|/P\ll (\log N)^{-m}`$. Thus $`\gg(\log N)^m`$ boxes have $`J\gg(\log N)^{-m}`$, giving (3) at $`Q=1`$ by (6).

Fix a successful pair $`x,y`$ at $`s`$ and one prescribed triple for each available $`q`$. Put $`g=\gcd(x,y)`$ and $`d_s=|x n_y-y n_x|/g`$. The target numerators for $`x,y`$ at the real lift $`qs`$ are $`q n_x,q n_y`$, by divisibility by $`q`$ and uniqueness at $`s`$. The target displacement is therefore $`q d_s`$. Equation (2) gives

```math
e/q=d_s\,\frac{g}{G k}.
```

This is a positive integer. There are only $`N^{o(1)}`$ choices of $`G\mid g`$ by the divisor bound and $`N^{o(1)}`$ choices of $`k`$. Choose common values on at least $`P N^{-o(1)}`$ products. The third labels are distinct and the displayed integer $`e_*`$ is now common. Substituting the target numerators $`q n_x,q n_y`$ in (2) yields (5).
