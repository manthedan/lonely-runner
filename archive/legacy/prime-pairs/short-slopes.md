# A small modular slope graph without divisor caps

[Main results and proof index](README.md)

This lemma needs no relation on the full triple, primality, or divisor caps. We work with uniform limiting exponents and polynomially bounded integer parameters.

Fix $`\mu>5/2`$, $`0\le h<1/2`$. Take a set of at most $`N`$ positive integer speeds. Consider records $`x,G,y,z`$ with $`x,y,z`$ in the set, $`G`$ dividing them, and

```math
X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad
(X,Y),(X,Z)=N^{o(1)}.
```

Use a common speed bound $`M`$ with $`[M/G]=\mu`$ and $`x,y,z\le M N^{o(1)}`$. If $`[x/M]<0`$, assume $`y,z=M N^{o(1)}`$. We may always separate dyadic bands of $`M`$. Suppose each record has nonzero integers $`B,C`$ with

```math
|B|,|C|=N^{h+o(1)},\qquad (B,C),(BC,X)=N^{o(1)},\qquad
BY\equiv CZ\pmod{X/d},\qquad |BY-CZ|\le N^{h+o(1)}X
```

for a divisor $`d\mid X`$ of subpower size. The divisor may vary between records.

**Lemma.** There are at most $`N^{2+h+o(1)}`$ distinct records.

## 1. Frequent factors

Choose one pair of coefficients per record and fix signs on a subfamily retaining a constant fraction. Suppose the record count has limiting exponent $`2+a`$ with $`a>h`$. Work with simple bipartite graphs, one for each $`x,G`$, of left labels $`y`$ and right labels $`z`$. There are $`N^{2+o(1)}`$ vertices since $`G\mid x`$.

After passing to a large subgraph, splitting vertices into subpower many copies and keeping each edge on just one pair of copies, we obtain minimum degree $`N^{a-o(1)}`$ and factorizations

```math
B=F_l F_r b,\qquad C=E_l E_r c.
```

Here $`F_l,E_l`$ depend only on the left copy, $`F_r,E_r`$ only on the right. Put $`f_l=[F_l E_l]`$, $`f_r=[F_r E_r]`$ and $`f=(f_l+f_r)/2\le h`$. For any fixed length $`k`$, starting from any surviving vertex copy one can choose at least $`N^{ka-o(1)}`$ walks of length $`k`$ in which residuals $`b,c`$ on different steps have subpower gcds.

We give the details handling also unequal degrees. Regularize the degrees into dyadic bands on the original two sides and select a common pair of bands containing $`N^{2+a-o(1)}`$ edges. Write $`N^{a_l+o(1)}, N^{a_r+o(1)}`$ for the degree bands. Then $`a_l,a_r\ge a`$ by the vertex bound. The number of vertices used on side $`i`$ is at most $`N^{2+a-a_i+o(1)}`$, by counting their original degrees. The bands continue to be upper bounds after restriction. We use $`N^{a_i}`$ as the degree scale at side $`i`$.

Take a small $`\epsilon>0`$ and thresholds $`\sigma_1,\ldots,\sigma_{m+1}`$ ending at $`\epsilon^2`$, with $`\sigma_{j+1}=100\sigma_j`$ and $`m=\lceil10/\epsilon\rceil`$. Send $`\epsilon`$ to zero so slowly that the original errors, divisor counts and logarithmic losses are $`N^{o(\sigma_1)}`$. Discard vertices on side $`i`$ with remaining degree below $`N^{a_i-\sigma_1}`$, measured before discarding. For each incident edge on the other vertices and each threshold $`\sigma_j`$, choose a pair of positive divisors of that edge's $`B,C`$ whose product is largest among pairs occurring together on at least $`N^{a_i-\sigma_j}`$ edges at that vertex. All frequencies are measured before this discard. The lists have size at most $`N^{\sigma_j+o(\sigma_1)}`$, by counting divisor pairs. For each edge there is a common step with growth of these maximal products at both ends at most $`N^\epsilon`$, since either product is nondecreasing and at most $`N^{2h+o(1)}`$. Keep a common step on at least $`1/m`$ of the edges. Write $`\sigma=\sigma_j`$.

Use the earlier divisor pair on the left. On the right divide each chosen divisor by its gcd with the corresponding left divisor, so the two factors on each coefficient have product dividing it. Make a vertex copy recording the earlier pair and the shortened pair, with at most $`N^{\sigma+o(\sigma_1)}`$ copies per original vertex. Each residual is a divisor of the original coefficient after removal of the earlier chosen factor at either end. Therefore, at a copy on side $`i`$, any particular divisor above $`N^\epsilon`$ of a residual occurs on fewer than $`N^{a_i-100\sigma}`$ edges. Otherwise multiplying the earlier factor by that divisor contradicts the growth bound at the later threshold. Retain common dyadic bands for the four factors and prune iteratively when the degree at a copy on side $`i`$ falls below $`N^{a_i-3\sigma}`$. The cost is at most $`N^{2+a-2\sigma+o(\sigma_1)}`$, leaving many edges.

Greedily exclude any residual sharing with the product of earlier residuals a divisor exceeding $`N^\epsilon`$. This removes at most $`N^{a_i-100\sigma+o(\sigma_1)}`$ choices at a step from side $`i`$, so at least $`N^{a-o(1)}`$ remain. This proves the asserted walk count and ensures that the products of departing and arriving residuals have subpower gcd.

## 2. Slopes and walks

Use coordinates $`(F_l/E_l)Y`$ and $`(E_r/F_r)Z`$. Multiplying the congruences along a walk and canceling the interior coordinates gives a congruence between the starting and ending coordinates multiplied by the products $`P,Q`$ of the departing and arriving residuals. Every canceled numerator and denominator has subpower gcd with $`X`$. Thus the congruence holds after clearing the terminal denominators modulo $`X`$ divided by a subpower factor. The same holds for cross determinants of two pairs $`P,Q`$ at the same endpoints. Different modulus losses may be combined by their product.

The sum of the two product exponents is $`2k(h-f)`$. Their individually fixed exponents follow by alternating the two sides. The ratio $`P/Q`$ lies in a range of length at most

```math
N^{[P]-[Q]+o(1)}x/M
```

at fixed endpoint copies. For a fast $`x`$ use size alone. For a slow $`x`$ the real estimate gives at every step relative error at most $`N^{o(1)}x/M`$ in the ratio of the edge products, since both non-anchor labels are fast. Multiplication gives the same relative error for the whole walk around the endpoint coordinate ratio. Distinct slopes have spacing at least $`X N^{-2[Q]-o(1)}`$. The product gcd bound and factorization now give at most

```math
N^{(2k(h-f)-\mu)_++o(1)}
```

choices for the ordered residuals.

Given the current vertex copy and residuals on its outgoing edge, guess both factors at the next copy on side $`i`$ at a cost of at most $`N^{f_i+o(1)}`$. This specifies $`B,C`$. The congruence determines the next label up to subpower many classes modulo $`X`$ by $`(BC,X)=N^{o(1)}`$ and the subpower loss in the modulus. The real estimate confines the next normalized label to an interval of length at most $`N^{o(1)}X`$. Thus it has only subpower many possible values, each with subpower many copies. The final copy is prescribed, and the underlying graph was simple.

If $`k`$ is even start on the side with larger $`f_i`$, so the sum of the interior $`f_i`$ is at most $`(k-1)f`$. For odd $`k`$ this holds with equality in either direction. The terminal copies within a component number at most $`N^{1+o(1)}`$. Comparing with the lower bound gives

```math
k(a-f)+f\le 1+(2k(h-f)-\mu)_+.\tag{W}
```

Take the first positive $`k`$ with the left side above one, which exists since $`a>h\ge f`$. Then

```math
\mu\le1+k(2h-a-f)-f
  \le 1+k(h-f)-f
  \le 2+h-3f<5/2.
```

The last non-strict bound uses $`(k-1)(h-f)\le(k-1)(a-f)\le1-f`$. This contradiction proves the lemma.

## 3. A more general count

The same argument when $`0\le h\le1`$ gives the upper bound

```math
N^{2+\max(h,(1+4h-\mu)/2)+o(1)}
```

on the number of records. In particular $`N^{2+h+o(1)}`$ holds throughout $`h\le(\mu-1)/2`$.

For the sharper statement, suppose the count has limiting exponent $`2+a`$ with $`a\ge h`$. The selection in §1 and every walk inequality still hold without a change, taking the allowed number of thresholds there since $`2h\le2`$. If $`a>f`$ take the first crossing. For $`k\ge3`$ we get

```math
\mu\le1+k(2h-a-f)-f
  \le 1+k(a-f)-f
  \le 2-2f+(1-f)/(k-1)\le5/2.
```

Length one is impossible since $`a\le1`$. Therefore $`k=2`$. Keeping the sharper single interior cost $`\min(f_l,f_r)`$ then gives

```math
2a+2\max(f_l,f_r)+\min(f_l,f_r)\le 1+4h-\mu.\tag{*}
```

If instead $`a=f`$ then $`a=h=f`$ and both residual exponents vanish. Each side of a fixed component has degree at least $`N^{a-o(1)}`$ at each surviving vertex copy. Guessing the factors of the neighboring copy and the subpower residuals as in §2 bounds this degree by $`N^{f_i+o(1)}`$ when the neighbors are on side $`i`$. Therefore $`f_l=f_r=h`$. This is the only alternative to $`(*)`$. The displayed record bound follows also when $`a<h`$.

## 4. A lower displacement threshold for the slope count

Keep the hypotheses of the lemma above except for the numerical restrictions on $`h,\mu`$. For $`0<h<1`$ put

```math
m=\lfloor 1/h\rfloor,\qquad
H(h)=\max\left(1+(m+1)h,\ \left(2+\frac3m\right)(1-h)\right).
```

Then the same record bound $`N^{2+h+o(1)}`$ holds whenever $`\mu\ge H(h)`$. In particular $`\mu\ge2+h`$ suffices. For $`0<h\le1/3`$, $`\mu\ge7/3`$ suffices uniformly. For $`h=0`$ the bound follows without any displacement lower bound by guessing $`B,C`$ and recovering the next label. For $`h\ge1`$ it follows from the original record count.

Indeed suppose $`a>h`$ and use the first crossing $`k\ge2`$ in (W). We have

```math
\mu\le 1-f+k(2h-a-f)<1+kh-(k+1)f,\qquad
(k-1)(h-f)<1-f.\tag{C}
```

The two inequalities immediately imply $`\mu<2+h-3f`$. For $`k\le m+1`$ the first gives $`\mu<1+(m+1)h`$. For $`k\ge m+2`$ the second gives

```math
f>\frac{(k-1)h-1}{k-2}.
```

Substitution into the first yields

```math
\mu<\frac{2k-1}{k-2}(1-h)\le\left(2+\frac3m\right)(1-h).
```

This proves the threshold, including equality. Both terms in $`H(h)`$ are at most $`2+h`$ using $`1/(m+1)<h\le1/m`$. The uniform claim through $`h=1/3`$ follows. For example on $`1/3<h<1/2`$ the exact expression is $`\max(1+3h,7(1-h)/2)`$.

These numerical implications of (W) are sharp for that system of inequalities alone. To approach its first branch take $`a=h+\eta`$, $`f=0`$ if $`mh<1`$, and $`f=\sqrt\eta`$ if $`mh=1`$, with $`\eta\downarrow0`$. The first crossing is $`m+1`$. For the second branch take $`a=h+\eta`$ and

```math
f=((m+1)h-1)/m+\sqrt\eta.
```

The first crossing is $`m+2`$. In either construction $`0\le f<h`$ and $`2h-a-f>0`$ for small $`\eta`$. At every later length the upper ceiling for $`\mu`$ in (C) only increases, so (W) allows $`\mu`$ arbitrarily close to the respective branch from below. One can set $`f_l=f_r=f`$, so the exact even interior cost gives no further saving in this numerical example. In particular no uniform reduction below $`5/2`$ across all $`h<1/2`$ follows solely from (W), since the first branch tends to $`5/2`$ as $`h\uparrow1/2`$. This is a limitation of the inequalities, with no claim of graph realizability.
