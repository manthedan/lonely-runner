# [THM_DOUBLE_APERTURE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [sharp localized deletion theorem]. Fix an integer $`k\ge1`$, real $`C>k`$ and a set $`S`$ of at most $`k`$ positive real numbers with $`x=\min S<1`$. Use the full list

```math
V_{N,\epsilon}=\{1\le v\le CN:v\in\mathbb Z,\ {\mathrm{dist}}(v/N,S)>\epsilon\}.
```

No cardinality cap is assumed. If $`S\ne x[1,k]`$, or if

```math
(k+1-C)/k < x < C/(k+1), \tag{1}
```

there exist $`\epsilon,\delta>0`$ such that for every integer $`N\ge1`$ and every time $`t`$ some $`v\in V_{N,\epsilon}`$ satisfies $`N\|vt\|<1-\delta`$. In the remaining case $`S=x[1,k]`$ with (1) false, including endpoint ties, there is $`c>0`$ such that for all sufficiently small fixed $`\epsilon>0`$

```math
\liminf_{N\to\infty} p_N(V_{N,\epsilon})\ge c\epsilon^3. \tag{2}
```

At strict exterior points and at $`x=C/(k+1)`$ the order is $`\epsilon`$. At the remaining lower endpoint the order is $`\epsilon^3`$, with the precise arithmetic law in THM_CONTACT_WINDOW. In particular for $`k=2,C=5/2`$, the two-term conclusion that at least one of $`h,2h`$ is selected is locally forced outside $`[1/4,5/6]`$ in actual almost-covers without a size cap. At every interior point the two corresponding open windows can both be empty in an exact cover. The usual unshifted denominator test below $`N`$ concerns all multiples in range.

Step 2 [ordered labels]. Suppose the first assertion fails. Along $`\epsilon,\delta\downarrow0`$ choose $`N,t`$ witnessing failure. Among the $`\lfloor CN\rfloor+1`$ labeled points $`it\bmod1`$ some open arc of length $`(1-\delta)/N`$ contains at least $`k+1`$ labels, by averaging. Lift $`k+1`$ of them to that arc and order by label $`p_0<\cdots<p_k`$. Every difference of two labels divided by $`N`$ is within $`\epsilon`$ of $`S`$. On a subsequence the consecutive normalized gaps converge, each to a positive element of $`S`$. Their $`k`$ partial sums are strictly increasing in $`S`$, so they exhaust $`S`$. Every positive difference in $`S`$ also lies in $`S`$. Repeated subtraction of $`x`$ now gives $`S=x[1,k]`$ and all consecutive gaps tend to $`x`$. Hence we only need to consider (1).

Step 3 [lattice]. Put $`(X_i,Y_i)=(d_i/N,N(d_i t-a_i))`$, where $`d_i=p_i-p_{i-1}`$ denotes a consecutive label gap and the second coordinate uses the difference of the chosen lifts. These vectors belong to the unimodular lattice

```math
\{(d/N,N(dt-a)):d,a\in\mathbb Z\}.
```

Any positive first coordinate has the required form, so a lattice vector with limiting coordinates in $`(0,C)\setminus S`$ and $`(-1,1)`$ contradicts failure. The $`k`$ vectors have $`X_i\to x`$ and $`|Y_i|<1`$. They are primitive eventually. Otherwise dividing by a common integer $`\ge2`$ gives a strictly admissible vector, with positive first coordinate at most $`x/2+o(1)`$ even when its limit is zero.

Step 4 [two different gaps]. If two vectors $`u,v`$ are different on a subsequence, their determinant is a nonzero integer since both are primitive with positive first coordinate. It has magnitude at most $`2x+o(1)<2`$, hence equals one in magnitude. Pass to limits of the second coordinates. The difference $`w=v-u`$ tends to a vertical vector of magnitude $`1/x`$, so $`x\ge1/2`$. When $`x>1/2`$, add a fixed integral multiple of $`w`$ to $`(k+1)u`$ so that the limiting second coordinate has magnitude at most $`1/(2x)<1`$. The limiting first coordinate $`(k+1)x`$ is outside $`S`$ and below $`C`$. At $`x=1/2`$ the limiting second coordinates of $`u,v`$ are opposite units. Use $`(u+v)\lceil(k+1)/2\rceil`$, of limiting second coordinate zero and first coordinate strictly above $`kx`$ but at most $`(k+2)/2\le k<C`$ since $`k\ge2`$. Both cases contradict failure.

Step 5 [one repeated gap]. Otherwise all vectors are eventually identical, say $`(X,Y)`$. Lifted endpoint subtraction gives $`k|Y|<1`$. As $`(k+1)x<C`$, the multiple $`k+1`$ forces $`\liminf |Y|\ge1/(k+1)`$. Pass to $`|Y|\to e\in[1/(k+1),1/k]`$. The intersection

```math
(kx,C)\ \cap\ ((1-x)/e,(1+x)/e)
```

has length strictly greater than $`x`$. Indeed $`C>(k+1)x`$ and $`C>x+(1-x)/e`$ by (1). Also $`(1+x)/e>(k+1)x`$ by $`e\le1/k,\ x<1`$, and $`2x/e>x`$. Choose a companion vector of determinant $`-\operatorname{sgn}Y`$ with the repeated vector first. This is possible by primitivity. Its first coordinate $`X'`$ is freely translatable by multiples of $`X`$, so it can stay inside this intersection with uniform endpoint margin. Its second coordinate has magnitude $`||Y|X'-1|/X<1`$ with uniform margin. This contradiction proves the first assertion.

Step 6 [forced regions]. Suppose $`S=x[1,k]`$. For $`x>C/(k+1)`$ take $`q/N`$ in a short interval about $`x`$ of length comparable to $`\epsilon`$, still below 1 and within $`\epsilon/k`$. All positive multiples of $`q`$ up to $`CN`$ are removed. At every reduced fraction of denominator $`q`$ the clearance is at least $`1/q`$, with uniform margin above $`1/N`$. If $`x=C/(k+1)`$ use $`(x+\epsilon/(4k),x+\epsilon/(2k))`$ instead.

For $`x<(k+1-C)/k`$ take $`h/N`$ in a short interval about $`x`$ of length comparable to $`\epsilon`$ within $`\epsilon/k`$, and $`q/N`$ inside a fixed compact subinterval of $`(C+kx,k+1)`$. Use $`(h,q)=1`$ and invert $`h`$ modulo $`q`$ to get numerator $`a`$. Every $`v\in V_{N,\epsilon}`$ has $`av\bmod q`$ at distance at least $`k+1`$ from zero. Indeed the signed smaller residues require $`v=mq+jh`$ with $`|j|\le k`$, impossible by $`q-kh>CN`$ and the deletions. At $`x=(k+1-C)/k`$ use

```math
x-\epsilon/(2k)<h/N<x-\epsilon/(4k),\qquad
k+1-\epsilon/8<q/N<k+1-\epsilon/16.
```

The clearance margin in units $`1/N`$ is then $`\gg\epsilon`$.

Step 7 [counts, uses 6]. For fixed $`\epsilon`$ the coprime pairs in each rectangle have asymptotic proportion $`1/\zeta(2)`$ by inclusion-exclusion. Use $`h`$ in a fixed subinterval in scaled units inside $`(0,q/N)`$ as a dummy numerator in the first test. Pairs give distinct fractions. Intervals about them of radius a sufficiently small constant times the normalized clearance margin divided by $`N^2`$ are missed and disjoint by Lipschitz continuity at height $`CN`$ and reduced-fraction spacing. This gives (2) with the stated improvement. All these miss measures are $`O(\epsilon)+o_N(1)`$ by the union bound on the deleted rows and the full-list pigeonhole argument of Step 2.

Step 8 [lower endpoint, uses 2–5]. Let $`x=(k+1-C)/k<C/(k+1)`$. Here we record the exact formula for all sufficiently small $`\epsilon>0`$ and large $`N`$. Use

```math
X=d/N,\qquad Q=d'/N,\qquad
x-\epsilon/k\le X<x,\qquad C<Q<C+k(x-X),\qquad (d,d')=1. \tag{3}
```

Then

```math
p_N(V_{N,\epsilon})=2\sum_{(3)}\frac1{Nd}
  \left(\frac{1-X}{Q-X}-\frac1{k+1}\right). \tag{4}
```

Step 9 [necessity]. At a missed time repeat Steps 2–4 with $`\delta=0`$. All limiting strict contradictions apply since $`(k+1)x<C`$. Thus uniformly for small $`\epsilon`$ all primitive gaps must coincide, with $`|X-x|\le\epsilon`$. Indeed after fixing the spacing of the $`k`$ deleted windows, the $`k`$ partial sums must use one each, starting with the first. Replace $`t`$ by $`-t`$ if needed so $`Y=e>0`$. We have $`1/(k+1)<e<1/k`$. Each multiple through $`k`$ must be deleted, so $`|X-x|\le\epsilon/k`$. The interval

```math
(kx+\epsilon,C)\cap((1-X)/e,(1+X)/e)
```

must have length at most $`X`$ by the companion argument. Three cross differences still exceed $`X`$ uniformly as in Step 5. Hence

```math
C-(1-X)/e\le X,\qquad e\le (1-X)/(C-X),
```

forcing $`X<x`$ and $`e\to1/(k+1)`$ as $`\epsilon\to0`$. The active endpoints of the intersection are now $`(1-X)/e`$ and $`C`$. Both are forbidden even at equality, since either would give an undeleted hit. Take the least companion abscissa $`Q>(1-X)/e`$ of determinant $`-1`$. Then $`C<Q\le X+(1-X)/e`$. Equality in the last comparison would give a hit at $`Q-X`$ since its abscissa is near $`C-x>kx`$. Thus (3) holds, and

```math
\frac1{k+1}<e<\frac{1-X}{Q-X}. \tag{5}
```

Coprimality follows from the determinant.

Step 10 [sufficiency]. Conversely take (3) and (5). The vectors $`u=(X,e)`$ and $`v=(Q,(eQ-1)/X)`$ are a basis of the time lattice at

```math
t=(a+e/N)/d\bmod1,\qquad a d'\equiv-1\bmod d.
```

Indeed the second vector uses integer lift $`(1+a d')/d`$. Every vector $`nv+mu`$ with $`n\ge1`$ and $`|nQ+mX|\le C`$ has $`m\le-1`$, hence vertical coordinate strictly below $`-1`$ by (5) and $`e<1`$. Negate to handle $`n<0`$. The only positive horizontal hits in the full list are the multiples of $`u`$ through $`k`$, all deleted. This also proves uniqueness. The least positive hit abscissa gives $`X`$, its signed error determines the reflection and $`e`$, and $`Q`$ is the unique companion between $`(1-X)/e`$ and $`X+(1-X)/e`$. Each sign gives one interval of length the length of (5) divided by $`Nd`$. This proves (4), hence the $`O(\epsilon^3)`$ upper bound after $`N\to\infty`$.

Step 11 [checks]. The aperture_test oracle verifies 6,475 finite difference sets including 32 chains, 22,122 interval tests, 154,854 companion brackets and 55 boundary comparisons. The strict_holes and chain_endpoint replays use exact_p_N on 13 strict examples (eight displaced), ten positive outer tests and seven positive identities (4).
