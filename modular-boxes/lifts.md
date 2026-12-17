# Rational lifts of modular ratios

[Main results and proof index](README.md)

Let $`M\ge2`$ and work in the group of units modulo $`M`$. The lists have at most $`N`$ labels, with at most $`N^{\rho+o(1)}`$ labels at any one residue, where $`0\le\rho\le1`$. For units $`x,y`$ call a reduced fraction $`p/q`$ a lift of $`x/y`$ if

```math
q>0,\qquad (pq,M)=1,\qquad q x\equiv p y\pmod M.
```

Its height is $`\max(|p|,q)`$. The least such height is $`H_M(x,y)`$. Fix one minimizing lift for each ordered pair of residues, breaking ties arbitrarily. We use $`N^{o(1)}`$ uniformly on positive integers bounded by fixed powers of $`N`$, including the [divisor bound](../ratio-boxes/pairs.md#1-two-counting-estimates). We need no size bound on $`M`$.

## 1. Counting lifts

There are $`O(1+T^2/M)`$ lifts of height at most $`T`$. On $`|p|\le q`$ count the fractions in $`[-1,1]`$. Two different ones have nonzero determinant divisible by $`M`$, giving spacing at least $`M/T^2`$. On $`|p|>q`$ use their reciprocals.

Every lift other than the chosen one has height at least $`\sqrt{M/2}`$, by taking its determinant against the chosen one. Hence

```math
\sum_{\substack{\text{other lifts}\\\text{height}\le T}}
  \frac1{\max(|p|,q)}\ll T/M. \tag{1}
```

Indeed a dyadic band with upper endpoint $`t`$ contributes $`O(t/M)`$ when $`t\ge\sqrt{M/2}`$, and zero otherwise.

## 2. Two anchors

Fix units $`x,y`$ and positive parameters $`P,Q\le N^{O(1)}`$. A common neighbor $`z`$ supplies reduced fractions

```math
x/z\equiv a/b,\qquad y/z\equiv c/d\pmod M,\qquad
0<|a|,|c|\le P,\quad 1\le b,d\le Q,\quad (abcd,M)=1.
```

Use any one such choice for each label. As in the [rational decomposition](../ratio-boxes/pairs.md#2-a-decomposition-with-two-anchors), put

```math
u=\gcd(a,c),\quad v=\gcd(b,d),\qquad
(a,c)=u(a_0,c_0),\quad (b,d)=v(b_0,d_0)
```

where the last two parentheses on each side denote ordered pairs. Then

```math
\frac{a_0 d_0}{b_0 c_0}
```

is a reduced fraction up to the sign of the denominator. With positive denominator it is a lift of $`x/y`$ of height $`H\le P Q`$. The four coprimalities between a factor in its numerator and one in its denominator follow from reduction and the definitions of $`u,v`$.

Given this lift, there are only $`N^{o(1)}`$ choices of $`a_0,b_0,c_0,d_0`$ by factoring its numerator and denominator and assigning signs. For each choice

```math
z\equiv \frac{x b_0}{a_0}\frac{v}{u}\pmod M,\qquad
v\le\frac Q{\max(b_0,d_0)},\qquad
u\le\frac P{\max(|a_0|,|c_0|)}.
```

This is a box of area at most $`PQ/H`$ on taking integer parts. In particular the number of common neighbors is at most

```math
N^{\rho+o(1)}
  \left(\frac{P Q}{H_M(x,y)}+\frac{(P Q)^2}M\right). \tag{2}
```

Here the second term bounds all labels using other lifts by (1). Whenever

```math
M\ge(P Q)^2 N^{\rho-1+\xi} \tag{3}
```

for fixed $`\xi>0`$, the other lifts account for at most $`N^{1-\xi+o(1)}`$ labels. All remaining neighbors lie in $`N^{o(1)}`$ boxes of area at most $`P Q/H_M(x,y)`$.

## 3. Descent with two lists

Take a left and a right list, each satisfying the size and multiplicity hypotheses. Suppose (3) holds and at least $`N^{2-o(1)}`$ ordered pairs $`(x,z)`$ from the left and right lists satisfy

```math
x/z\equiv a/b\pmod M,\qquad 0<|a|\le P,\quad 1\le b\le Q,\quad (ab,M)=1.
```

Then one of the following holds at each sufficiently large $`N`$, with losses tending to zero.

* A box of area at most $`P N^{o(1)}`$ contains $`N^{1-o(1)}`$ labels of the right list.
* A box of area at most $`Q N^{o(1)}`$ contains $`N^{1-o(1)}`$ labels of the left list.

By exchanging the lists and inverting fractions if necessary, take $`P\ge Q`$. Fix $`\eta>0`$. If the pair count is at least $`\lambda N^2`$, Cauchy on the right degrees gives at least $`\lambda^2 N^3`$ total common neighbors over ordered left anchor pairs. Thus at least $`\lambda^2 N^2/2`$ anchor pairs have at least $`\lambda^2 N/2`$ common neighbors. Here $`\lambda=N^{-o(1)}`$ suffices.

If some such pair satisfies $`H_M(x,y)\ge Q N^{-\eta}`$, Section 2 gives a box of area at most $`P N^\eta`$ containing $`N^{1-o(1)}`$ right labels. Otherwise the left list has $`N^{2-o(1)}`$ ordered pairs of height at most $`Q N^{-\eta}`$. Repeat with this list on both sides and both parameters equal to $`Q N^{-\eta}`$. Condition (3) persists since the product of the parameters decreases. At each further step both parameters decrease by a factor $`N^\eta`$ unless a box has already been found. A height below one is impossible, so this takes only a bounded number of steps for fixed $`\eta`$. Every box found after the first step has area at most $`Q`$.

Take $`\eta`$ tending to zero sufficiently slowly. This proves the two-list assertion. The losses are uniform over lists with common bounds on the initial density loss, parameters and multiplicity, by the numerical estimates at each step.

Taking $`P=Q=N^{\theta+o(1)}`$ gives the forward implication of Theorem 1, using half the margin $`\xi`$ in (3) if necessary. Conversely two labels in a common box of area $`AB`$ have height at most $`AB`$ by clearing denominators. A box contains at most $`2AB`$ distinct residues, so the assertions are impossible for $`\theta<1-\rho`$.

## 4. A pair bound for arbitrary moduli

For a list with multiplicity at most $`N^{o(1)}`$, put

```math
E(T)=\#\{(x,y):H_M(x,y)\le T\},\qquad
R=\max_{1\le T\le N}\frac{E(T)}{NT}.
```

Then

```math
E(T)\le NT N^{o(1)}\left(1+\sqrt{N^3/M}\right)
  \quad(1\le T\le N). \tag{4}
```

Indeed $`E(U)\le R N U`$ for $`1\le U\le N`$. For $`U>N`$ use $`E(U)\le N^2`$. Summing reciprocals of heights by dyadic bands up to $`T^2`$ gives

```math
\sum_{H_M(x,y)\le T^2}\frac1{H_M(x,y)}\le (R+1)N^{1+o(1)}.
```

By Cauchy the total common-neighbor count at height $`T`$ is at least $`E(T)^2/N`$. A common neighbor forces $`H_M(x,y)\le T^2`$. Applying (2) with $`P=Q=T`$ yields

```math
\frac{E(T)^2}N\le N^{o(1)}
  \left((R+1)NT^2+N^2T^4/M\right).
```

Choose a maximizing $`T`$, giving $`R^2\le N^{o(1)}(R+1+N^3/M)`$, as required.

## 5. Enlarging a box

For the rest of the proof take $`\rho=0`$, $`M\ge N^{3+\xi}`$ and $`Y=N^{1+o(1)}`$. Call a pair short when $`H_M(x,y)\le Y`$. Let a box have dimensions $`A,B`$ with $`AB\le N^{1+o(1)}`$ and scale $`h`$.

If $`w`$ has a short neighbor $`z`$ in this box, multiplying lifts of $`w/z`$ and $`z/h`$ gives a lift $`p/q`$ of $`w/h`$ with

```math
|p|\le YA,\qquad 1\le q\le YB.
```

This lift is unique within the indicated bounds, since two such fractions have determinant at most $`2Y^2AB<M`$ in absolute value. It follows that for **every** such neighbor, written $`z/h\equiv a/b`$ in the box in reduced form, the ordinary rational fraction $`p b/(q a)`$ has height at most $`Y`$. Indeed any short lift of $`w/z`$ multiplied by $`a/b`$ must reduce to this same $`p/q`$.

The cancellation factor in $`p b/(q a)`$ is $`\gcd(p,a)\gcd(q,b)`$. Counting the possible reduced pairs and then dropping coprimality gives at most

```math
Y\sum_{\substack{0<|a|\le A\\1\le b\le B}}
  \frac{\gcd(p,a)\gcd(q,b)}{\max(|p|b,q|a|)}
  \le Y N^{o(1)}\min(A/|p|,B/q)
```

possible residues. The last bound uses $`\sum_{a\le A}\gcd(p,a)\le A\tau(|p|)`$ and $`\sum_{a\le A}\gcd(p,a)/a\le(1+\log A)\tau(|p|)`$ for positive $`a`$, by summing over divisors, and the same estimates for $`b`$. Accounting for multiplicities still costs only $`N^{o(1)}`$. Consequently all labels with at least $`N^{1-o(1)}`$ short neighbors in the given box lie together in the box of scale $`h`$ with each dimension enlarged by a subpower factor. We may retain the initial box as well. The enlargement is uniform for a common threshold.

## 6. The sharp coefficient

We explain the transfer of the [rational partition proof](../ratio-boxes/pairs.md#5-recovering-the-sharp-coefficient). For fixed $`\lambda>0`$, suppose there are at least $`\lambda N^2`$ short ordered pairs. Let $`S`$ be the labels having at least $`\lambda N/2`$ short neighbors. There are at least $`\lambda N^2/2`$ short incidences from the whole list into $`S`$. Thus there are $`\gg_\lambda N^2`$ ordered anchor pairs with $`\gg_\lambda N`$ common neighbors in $`S`$. By (4) we can choose one with height at least $`N^{1-o(1)}`$, by taking the exponent loss tending to zero sufficiently slowly. Section 2 puts $`N^{1-o(1)}`$ of its common neighbors in one box of area $`N^{1+o(1)}`$. Denote those labels by $`S'`$.

There are at least $`\lambda N|S'|/2`$ short pairs from $`S'`$ to the list. Discard the vertices at the receiving end with fewer than $`\lambda |S'|/4`$ neighbors in $`S'`$. This costs at most $`\lambda N |S'|/4`$ incidences. By Section 5 one enlarged box therefore captures at least $`\lambda N/4`$ labels.

Now fix $`0<\eta<1`$. While the remaining list has at least $`\eta N^2`$ ordered short pairs, find such a box containing a set of at least $`\eta N/4`$ remaining labels. If more than $`\eta^2 N`$ other remaining labels each have at least $`\eta^2 N`$ neighbors in this set, add all such labels and enlarge the box by Section 5. Repeat until this rule stops, using at most $`\eta^{-2}`$ enlargements. At that point there are at most $`2\eta^2 N^2`$ ordered short pairs directed from the set to the other remaining labels. Remove the set as one part and continue. There are at most $`4/\eta`$ removals. Counting both directions and the final remainder leaves at most $`17\eta N^2`$ short ordered pairs outside the parts.

All box areas are at most $`N^{1+o(1)}`$ uniformly for this fixed number of applications. Letting $`\eta`$ decrease sufficiently slowly gives disjoint parts, each contained in one such box, accounting for all but $`o(N^2)`$ short ordered pairs.

If the proportions of the parts relative to $`N`$ are $`s_i`$ and $`s=\max_i s_i`$, the hypothesis of Theorem 2 implies

```math
\delta-o(1)\le\sum_i s_i^2
  \le j s^2+(1-js)^2,\qquad j=\lfloor 1/s\rfloor.
```

For the upper bound, fill the unused mass to one with additional parts at most $`s`$. Moving mass from a smaller part to a larger one until one reaches zero or $`s`$ never decreases the sum of squares. Inverting the continuous increasing function on the right gives $`s\ge\Lambda(\delta)-o(1)`$.

For sharpness put $`m=\lfloor1/\delta\rfloor`$ and take $`m`$ copies of $`[1,\lfloor\Lambda(\delta)N\rfloor]`$ and one of $`[1,\lfloor(1-m\Lambda(\delta))N\rfloor]`$, omitting an empty copy. Scale these copies by distinct powers $`N^{4i}`$ with $`0\le i\le m`$. Reduce modulo any prime larger than $`N^{4m+4+\xi}`$. All labels remain distinct units. A congruence of height at most $`N^{1+o(1)}`$ here is an integer equality by size. Within each copy all pair heights are at most $`N`$, whereas between copies the ordinary rational heights are at least $`N^3`$. Thus the limiting proportion at height $`N`$ is $`\delta`$ and no box of area $`N^{1+o(1)}`$ can meet two copies.
