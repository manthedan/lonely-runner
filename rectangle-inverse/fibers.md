# Bounding multiplicities in one residue class

[Statement and notation](README.md#1-statement) · [Four cycles](cycles.md)

**Lemma.** Under the hypotheses of the theorem there is a subset of $`W`$ still supporting $`\gtrsim N^4`$ rectangles and having $`\lesssim1`$ elements in each class modulo $`bc`$.

## 1. A single range of multiplicities

For nonnegative functions of finite support on the integers write

```math
R(f_1,f_2,f_3,f_4)=
  \sum_{t,x,y} f_1(t)f_2(t+bx)f_3(t+cy)f_4(t+bx+cy)
```

and $`R(f)=R(f,f,f,f)`$. Then $`R(f_1,f_2,f_3,f_4)\le\prod_i R(f_i)^{1/4}`$.
Indeed sum first on $`x`$ and $`t\bmod c`$, so that for these fixed data the two horizontal sides range independently. Cauchy–Schwarz gives the geometric mean of $`R(f_1,f_2,f_1,f_2)`$ and $`R(f_3,f_4,f_3,f_4)`$. On each apply the same argument fixing $`y`$ and $`t\bmod b`$.

Partition $`W`$ according to dyadic ranges $`[d,2d)`$ for the number of elements in the class modulo $`bc`$. There are $`O(\log N)\lesssim1`$ ranges, by (1) of the [statement](README.md#1-statement), for instance using the number of divisors of a power of two. Expand the count by these ranges and apply the inequality above. One range still supports $`\gtrsim N^4`$ rectangles. Keep it throughout. Every occupied class retains **all** its original elements. We prove $`d\lesssim1`$.

## 2. Two rectangles with a common side

For $`t\in W`$ use the sets $`X_t=\{x:t+bx\in W\}`$ and $`Y_t=\{y:t+cy\in W\}`$. Their sizes are $`\lesssim N`$. There are at most $`\lesssim N/d`$ classes of $`X_t`$ modulo $`c`$, each occupied class containing between $`d`$ and $`2d`$ elements, and likewise for $`Y_t`$ modulo $`b`$.

Count $`t,x_1,x_2,y`$ with

```math
x_i\in X_t,\quad x_1\equiv x_2\pmod c,\quad
y\in Y_t,\quad w_i=t+bx_i+cy\in W.
\tag{4}
```

There are $`\gtrsim N^4d`$ such choices. In fact sum squared counts of admissible $`x`$ over $`t,y`$ and the residue of $`x`$ modulo $`c`$. Their first-power sum is the rectangle count and there are $`\lesssim N^4/d`$ summands. Apply Cauchy–Schwarz.
The two products have $`w_1\equiv w_2\pmod{bc}`$, and any given such pair has $`\lesssim N^2`$ preimages in (4). Indeed $`w_1-cy`$ and $`w_1-bx_1`$ must both belong to $`W`$, giving $`\lesssim N`$ possibilities each. These determine $`t,x_1,y`$, then $`x_2`$.

Fix one representation $`w=m z`$ at each $`w`$, with $`m\lesssim N`$. We can suppose $`d\ge D^\epsilon`$ on a subsequence for some fixed $`\epsilon>0`$, or the lemma holds. The diagonal $`x_1=x_2`$ costs $`\lesssim N^4`$ and may be discarded.

For fixed $`z_1,z_2`$ the lattice of possible multiplier pairs is defined by

```math
m_1z_1\equiv m_2z_2\pmod{bc}.
```

Its covolume is $`bc/\gcd(bc,z_1,z_2)\gtrsim N^2`$. In the box $`1\le m_i\lesssim N`$ there are $`\lesssim1`$ solutions if the points span the plane, by triangulating with the origin and bounding area. In rank one all points lie on the multiples of one primitive integer vector, so at most $`L`$ of them have gcd below $`L`$.

Consequently we can retain $`\gtrsim N^4 d`$ tuples (4) satisfying

```math
g=\gcd(m_1,m_2)\gtrsim d.
```

Indeed for $`L=d/K`$ the loss is $`\lesssim N^4(1+d/K)`$ by the preimage bound, so choose a sufficiently large $`K=D^{o(1)}`$. Fix a $`t`$ giving $`\gtrsim N^2 d`$ retained tuples and abbreviate $`X=X_t,\ Y=Y_t`$.

## 3. Fixing the common divisor

For fixed $`x_1,x_2`$, the divisor $`g`$ divides $`b(x_1-x_2)\ne0`$, so there are $`\lesssim1`$ choices. Each choice imposes

```math
t+b x_1+c y\equiv0\pmod g
```

and hence restricts $`y`$ to one class modulo $`g/\gcd(g,c)`$. We have $`\gcd(g,c)\lesssim1`$ by the assumptions on $`W`$. Since there are $`\lesssim Nd`$ choices of $`x_1,x_2`$, we may retain $`\gtrsim N^2d`$ tuples for which the indicated class contains $`\gtrsim N`$ elements of $`Y`$, by discarding classes below a sufficiently small such threshold.

There are only $`\lesssim1`$ such divisors $`g`$ in total. Each supplies $`\gtrsim N^2`$ ordered pairs of distinct elements $`y,y'`$ with $`g\mid c(y-y')`$. Conversely a pair supplies $`\lesssim1`$ choices by (1). Fix one $`g`$ retaining $`\gtrsim N^2d`$ tuples.

For each value $`w_1`$ there are at most $`2d`$ choices of $`x_1`$, since it is specified modulo $`c`$. This fixes $`y`$. There are also at most $`2d`$ choices of $`x_2`$. We thus have $`\gtrsim N^2/d`$ distinct products $`w_1=g n z`$, with

```math
n\lesssim N/g,\qquad
w_1\bmod b\in S_b,\qquad w_1\bmod c\in S_c,
  \qquad |S_b|,|S_c|\lesssim N/d.
```

Here $`S_b`$ consists of $`t+cy\bmod b`$ for $`y\in Y`$, and $`S_c`$ is defined using $`X`$. The count of possible $`(n,z)`$ shows $`g\lesssim d`$ as well. Put $`M=N/d`$.

## 4. Two short multiplier lists

The last conclusion gives $`\gtrsim N M`$ pairs $`(n,z)`$ with $`n\lesssim M`$. For each admissible $`n`$ there are at most $`\lesssim M^2`$ choices of $`z`$, since its product has a prescribed pair of residues among $`\lesssim M^2`$ possibilities, $`\gcd(gn,bc)\lesssim1`$, and $`z\lesssim N^2`$. In particular $`M\gtrsim\sqrt N`$.

There are $`\gtrsim N`$ choices of $`z`$ with $`\gtrsim M`$ partners $`n`$. In each of $`S_b,S_c`$ take the set of residues realized by such a $`z`$. Each has size $`\gtrsim M`$ since $`\gcd(gz,bc)\lesssim1`$. Take their Cartesian product, allowing the two multipliers to be different. These products have size $`\gtrsim M^2`$ in an ambient set of size $`\lesssim M^2`$. Cauchy–Schwarz gives $`\gtrsim N^2`$ pairs $`z,z'`$ with intersection size $`\gtrsim M^2`$, by the same codegree count as in [the main proof](README.md#3-removing-the-translation).

Such a pair has $`\gtrsim M`$ distinct positive solutions $`n,n'\lesssim M`$ to

```math
g n z\equiv g n' z'\pmod b,
```

and separately at $`c`$. In each congruence the solutions have rank one. Indeed in rank two there are $`\lesssim1+M^2/N`$ by the area bound since the covolume is $`\gtrsim N`$. This is too small as $`M\gtrsim\sqrt N`$ and $`M/N=1/d\le D^{-\epsilon}`$.

Thus the primitive direction in each congruence has coordinates $`\lesssim1`$ by counting multiples. On dividing out a multiplier the congruence is still valid modulo $`b/\gcd(b,gn)`$ or $`c/\gcd(c,gn)`$ respectively, using any one solution in that role. The lost factors are $`\lesssim1`$. For fixed $`z`$ these congruences therefore give $`\lesssim1`$ possibilities for $`z'`$ modulo $`bc`$ by coprimality and the small sizes of the primitive coordinates. Each has $`\lesssim1`$ positive representatives in the allowed range. This contradicts the pair count and proves the lemma.
