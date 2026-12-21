# Testing an outside union against several residues

[Main results and proof index](README.md)

## 1. Statement

Take a positive integer $`g`$ and a vector $`\mathbf r`$ of $`b_0\ge1`$ integers, where $`b_0`$ may depend on $`N`$. Write $`|\cdot|_\infty`$ for the maximum absolute coordinate of a vector. Use $`W,H,Y`$ from [the product estimate](products.md#2-restricting-the-multipliers) with fixed $`C`$. Suppose

```math
\mathbf b\cdot\mathbf r\not\equiv0\bmod g
  \quad\text{for }0<|\mathbf b|_\infty\le N H^6,
  \qquad\mathbf b\in\mathbb Z^{b_0}. \tag{1}
```

Take a set $`V`$ of at most $`N`$ distinct positive integers, all of the form $`q u`$ with one common positive integer $`q`$ and $`u\le N^C`$. Put

```math
d_v=g/\gcd(g,v),\qquad
h(v)=\min\{\max(|a|,|\mathbf b|_\infty):
av\equiv\mathbf b\cdot\mathbf r\bmod g,\
a\ne0,\ \mathbf b\ne0\},
```

with integral coefficients. Assume

```math
d_v>H,\qquad
\min_{v\in V}h(v)\longrightarrow\infty.
```

Take arcs $`I_v\subseteq[-1/N,1/N]`$ of the circle. Let $`f(x,\mathbf y)\in[0,1]`$ be measurable on the torus $`\mathbb T^{1+b_0}`$ and a trigonometric polynomial of degree at most $`KN`$ in each coordinate of $`\mathbf y`$ at each fixed $`x`$, with $`K>0`$ fixed. No frequency restriction on $`x`$ is needed. We prove

```math
\boxed{\displaystyle
  \int_{\mathbb T} f(gt,\mathbf r t)\mathbf1_{\{\exists v\in V: vt\in I_v\}}\,dt
  \le\left(\int_{\mathbb T^{1+b_0}}f\right)\sum_{v\in V}|I_v|+o(1).} \tag{2}
```

Errors are uniform in the arcs, dimension and test. A common time translation in the outside tests is allowed by translating the arguments of $`f`$. The union in (2) permits us to merge contributions at common centers.

An arc indicator can be replaced by its Fejér convolution at degree $`Y`$ with $`L^1`$ error $`O(\log Y/Y)`$. Indeed the translation error at displacement $`u`$ is at most $`2\|u\|`$, and the Fejér kernel is bounded by $`O(\min(Y,1/(Y\|u\|^2)))`$ by the sine formula. The convolution preserves the integral, has values in $`[0,1]`$ and all coefficients bounded by the length.

## 2. Labels without a very short relation

For $`v`$ with $`h(v)>H`$, use the sum of the arc tests as an upper bound on their union. The Fejér replacements cost $`O(N\log Y/Y)=o(1)`$ in total. In the pairing with $`f(gt,\mathbf r t)`$, only frequencies $`a v`$ satisfying

```math
a v\equiv\mathbf b\cdot\mathbf r\bmod g,\qquad
|a|\le Y,\quad |\mathbf b|_\infty\le KN
```

can contribute. This follows by averaging over $`t\mapsto t+j/g`$. The constants give the main term since $`\int f(gt,\mathbf r t)\,dt=\int f`$ by (1). In all remaining terms $`a\ne0`$, but we allow $`\mathbf b=0`$.

Let $`S`$ consist of all solution vectors $`(a,\mathbf b)`$ in the displayed box, including zero. We claim $`|S|\ll Y/H`$. If $`S`$ lies on a line, every nonzero difference has maximum coordinate magnitude greater than $`H`$ by the two assumptions on $`v`$ and (1). As $`KN\le Y`$ this proves the claim.

Otherwise choose the direction of any two points and let $`m`$ count the parallel lines occupied in that direction, $`n`$ the largest number of points on one such line. Then $`m,n\ge2`$ and $`mn\ge |S|`$. For $`j=\lceil H\rceil`$ the sum of $`2j`$ copies of $`S`$ has at least

```math
(j(m-1)+1)(j(n-1)+1)
```

distinct vectors. Project along the chosen direction. The sums of $`j`$ projected vectors give at least $`j(m-1)+1`$ distinct values, and adding $`j`$ terms from the fullest line gives at least $`j(n-1)+1`$ vectors over each such value. Here $`|A+B|\ge |A|+|B|-1`$ for finite nonempty sets in a real vector space follows by ordering with a separating linear functional.

All these vectors are solutions with $`|a|\le 2jY`$ and $`|\mathbf b|_\infty\le 2j KN`$. By (1) there is at most one vector per $`a`$. Thus $`j^2|S|/4\le4jY+1`$, proving the claim.

Use [the restricted product estimate (3)](products.md#2-restricting-the-multipliers) with the allowed multipliers at each label. The absolute coefficient per product is at most $`2/N`$. By Parseval the sum of the nonconstant terms retained on the time circle has norm $`O(W^{-2})`$ in $`L^2`$. Cauchy against the bounded test proves (2) for these labels.

## 3. The remaining directions

For each remaining $`v`$ choose a shortest solution

```math
a v=\mathbf b\cdot\mathbf r+jg,\qquad a>0,\quad
0<|\mathbf b|_\infty\le H,\quad a\le H.
```

We have $`\gcd(a,b_1,\ldots,b_{b_0},j)=1`$. Write $`(j,\mathbf b)`$ as a signed integer multiple of a primitive integral vector $`(l,\mathbf s)`$, orienting the first nonzero entry of $`\mathbf s`$ positively. Group the labels by $`(l,\mathbf s)`$. Put

```math
B=|\mathbf s\cdot\mathbf r+l g|>0,\qquad s=|\mathbf s|_\infty,
  \qquad k=|\mathbf b|_\infty/s,\qquad v=k B/a,\qquad \gcd(a,k)=1.
```

In particular $`a\mid B`$ and $`k\mid v`$. We have $`s,k,a\le H`$ and

```math
\max(a,s k)=h(v)\longrightarrow\infty \tag{3}
```

uniformly. Each pair $`(a,k)`$ occurs for at most one label in the group. All the following constructions through Section 5 work in one such group.

For an integer $`d\mid B`$, $`1\le d\le H`$, and arc $`U`$, we can replace the test $`\mathbf1_U(Bt/d)`$ in pairing with $`f(gt,\mathbf r t)`$ by the function on the torus

```math
\frac1d\sum_{n=0}^{d-1}\mathbf1_U((Z+n)/d),
  \qquad Z=\sigma(\mathbf s\cdot\mathbf y+l x)\bmod1,\qquad
\sigma=\operatorname{sgn}(\mathbf s\cdot\mathbf r+lg), \tag{4}
```

paired with $`f(x,\mathbf y)`$. The error is $`O(\log Y_1/Y_1)`$ per term, with $`Y_1=\lfloor N H^3\rfloor`$. To see this use the degree $`Y_1`$ Fejér replacement on both sides. Both arguments of the arc are uniform, on the right using the average over $`n`$. For a frequency $`w`$ of the Fejér replacement and a frequency $`\mathbf b'`$ in $`\mathbf y`$, the left side needs $`\mathbf b'\cdot\mathbf r+w B/d=0\bmod g`$. After multiplying by $`d`$ this forces

```math
d \mathbf b'+\sigma w\mathbf s=0
```

by (1). The original congruence then gives $`d\mid wl`$, so $`d\mid w`$ by primitivity and $`d\mid w s_i`$ for all $`i`$. Precisely these terms remain on the right, with identical frequency in $`x`$. This proves (4), including with arbitrary measurable coefficients in $`x`$ by disintegration over $`gt\bmod1`$.

## 4. Rational centers in one direction

Fix small constants $`\delta,\epsilon>0`$ and a large constant $`C_*>1`$. First omit labels with $`|I_v|<\delta/N`$, at total cost at most $`\delta`$ over the whole proof. Assume a nonempty arc is represented by an interval in $`[-1/N,1/N]`$.

Use $`B t\bmod1`$ as the circle coordinate in this group. The test for label $`v=kB/a`$ has $`k`$ possible centers there, the fractions $`i/k\bmod1`$. Write a reduced center $`u/\ell\in[0,1)`$, so $`\ell\mid k`$ and $`\gcd(\ell,a)=1`$. For zero take $`u=0,\ell=1`$. Near this center write

```math
B t=n+u/\ell+z,\qquad n\in\mathbb Z.
```

The corresponding test is exactly

```math
a\mid \ell n+u,\qquad z\in(a/k) I_v. \tag{5}
```

Indeed $`k(n+u/\ell)`$ is integral and $`k/\ell`$ is prime to $`a`$. This decomposition follows also by writing the original center as $`m/v`$ and reducing $`a m/k`$. The test has measure $`|I_v|/k`$ per center. Distinct reduced centers in the group are separated by at least $`1/H^2`$, much more than the radii $`H/N`$.

Fix $`c_0=1/1000`$. Drop centers where

```math
\log(k/\ell)> C_* (\log(2k))^{c_0}. \tag{6}
```

This costs $`O(1/C_*)`$ in measure over all groups. At original centers $`m\bmod v`$, the quotient $`k/\ell`$ is $`\gcd(m,k)`$. Since $`k\mid v`$, its mean logarithm is at most

```math
\sum_{p\mid k}\frac{\log p}{p-1}
  \ll 1+\log\log(3k).
```

For example sum through $`\log(3k)`$ by dyadic prime counts, and use $`\sum_{p\mid k}\log p\le\log k`$ above it. Markov's inequality gives the claim since $`(1+\log\log(3k))/(\log(2k))^{c_0}`$ is bounded. All original center tests at a label have the same length.

At each surviving reduced center split (5) by dyadic width parameter

```math
R\le a/k<2R.
```

All intervals for this band lie in $`|z|\le 2R/N`$. They have length at least $`\delta R/N`$. For each $`a`$ take the union of the intervals occurring at that $`a`$. The condition $`a\mid\ell n+u`$ is identical for all of them. This produces a finite union of intervals with at most as many parts as input intervals.

We will dominate these tests outside further sets of total measure $`o(1)`$ by nonnegative weighted sums of tests

```math
d\mid \ell n+u,\qquad z\in J,
  \quad d\mid B,\quad d\le H,\quad \gcd(d,\ell)=1, \tag{7}
```

with $`J\subseteq[-2R/N,2R/N]`$. Each is a test of one arc at $`B t/d`$, so (4) applies. Its replacement has value $`1/d`$ on the interval $`J`$ at this center in $`Z`$, and zero elsewhere. The replacement has the same integral as the original test. We require that for each center and band the total integral be at most the total of the initial individual integrals (5).

For $`R<\epsilon s`$ use either the sum after taking unions at each $`a`$, or simply the whole window $`|z|\le 2R/N`$ with $`d=1`$, choosing the smaller integral. The resulting replacement has height at most $`4/\delta`$ since the sum after taking unions has integral at least $`(\delta R/N)\sum_a1/a`$ over the participating denominators.

## 5. Taller windows

For $`R\ge\epsilon s`$ we claim a replacement with height $`o_{\epsilon,\delta,C_*}(1)`$ per center and width band, with the same integral upper bound. Every participating denominator $`a`$ tends to infinity uniformly by (3) since $`a\ge\epsilon sk`$. Split the participating denominators further into dyadic bands $`A\le a<2A`$.

### A short sieve

Put

```math
Y_0=\exp(\sqrt{\log A}),\qquad
L=\sum_{p\le Y_0}1/p.
```

Then $`\frac12\log\log A-O(1)\le L\ll\log\log A`$. The lower bound follows by expanding the Euler product $`\prod_{p\le Y_0}(1-1/p)^{-1}`$ and retaining the harmonic sum through $`Y_0`$. The upper bound follows by dyadic prime counts.

Write $`\omega(a)`$ for the number of distinct prime divisors through $`Y_0`$. We have

```math
\sum_{\substack{A\le a<2A\\ \omega(a)<.8L}}1/a
  \ll (\log A)^{-1/200}. \tag{8}
```

Indeed use $`t_0=1/10`$ and sum $`(1-t_0)^{\omega(a)}`$ over integers through $`2A`$. Truncate the binomial expansion after the even term $`2\lceil5L\rceil`$ to get an upper bound, by Taylor's remainder sign. The $`j`$th binomial coefficient counts divisors formed by $`j`$ distinct small primes. Counting multiples of each such divisor by its reciprocal times $`2A`$ costs in total $`Y_0^{O(L)}=A^{o(1)}`$ in rounding. The main sum is at most

```math
2A\left(\prod_{p\le Y_0}(1-t_0/p)
  +\sum_{j\ge10L}(t_0 L)^j/j!\right)
  \ll A e^{-t_0 L}
```

by the factorial bound $`j!\ge(j/e)^j`$. Dividing by $`A(1-t_0)^{.8L}`$ proves (8) since $`t_0+.8\log(1-t_0)>.01`$.

Use the original tests after unions for these exceptional $`a`$. Their replacements have height at most the sum in (8). For the other $`a`$ define

```math
\mathcal P=\{p\le Y_0:p\mid B,\ p\nmid\ell\},\quad
M=\sum_{p\in\mathcal P}1/p,\qquad
T(n)=\#\{p\in\mathcal P:p\mid\ell n+u\}.
```

Here $`M\le L`$. On the condition $`a\mid\ell n+u`$ for uniform $`n\bmod B`$, all $`\omega(a)`$ small prime divisors of $`a`$ occur in $`T(n)`$ because $`a\mid B`$ and $`\gcd(a,\ell)=1`$. The primes of $`\mathcal P`$ not dividing $`a`$ occur independently with probabilities $`1/p`$. Also

```math
\sum_{p\mid a}1/p=O(1+\log\log\log A)=o(L)
```

by splitting at $`\log A`$ as before. Hence on this condition the mean of $`T(n)`$ is at least $`M+.8L-o(L)`$ and its variance at most $`L`$. The fraction on which $`T(n)<M+.5L`$ is $`O(1/L)`$. Delete those exceptions at each of these labels. The same proportion is lost at most in the length of its individual test (5), by independence of the local real coordinate $`z`$ and the uniform lift $`n`$. All such deletions over all groups cost $`o(1)`$ in total, since the total initial length was at most two.

### Replacing the remaining tests

On $`|z|\le 2R/N`$ the union of the surviving tests with $`\omega(a)\ge.8L`$ is bounded by

```math
\frac{\binom{T(n)}b}{\binom{\lceil M+.5L\rceil}b},
  \qquad b=\lfloor L/4\rfloor.
```

This is a sum of the form (7), with $`d`$ ranging over products of $`b`$ distinct primes of $`\mathcal P`$, coefficients at most one, and $`J`$ the entire window. There are at most $`Y_0^b=A^{o(1)}`$ terms, with $`d\le Y_0^b\le H`$ for large $`A`$. The height of this sum after replacement is its expectation over $`n\bmod B`$, at most

```math
\frac{M^b/b!}{\binom{\lceil M+.5L\rceil}b}
  \le \left(\frac M{M+.25L}\right)^b
  \le (.8)^b\ll(\log A)^{-1/100}.
```

For this part use either the displayed majorant or the sum after taking unions at each $`a`$, whichever has smaller integral. Thus we preserve the integral upper bound. The height in either case after replacement is $`O_\delta((\log A)^{-1/100})`$. Indeed if the original sum is chosen use its lower bound on the integral $`(\delta R/N)\sum_a 1/a`$ as in Section 4. Together with (8) this gives $`O_\delta((\log A)^{-1/200})`$ in the $`a`$ band.

At a fixed center $`u/\ell`$ and width band $`R`$, the number of $`a`$ bands used is $`O_{\epsilon,C_*}((\log A_{\min})^{c_0})`$ where $`A_{\min}`$ is the smallest of their lower endpoints. Indeed $`\ell\mid k`$, $`R\ell\le a<2R k`$, and

```math
\log a\le\log(2R\ell)+C_*(\log(2a/\epsilon))^{c_0}
```

by (6) and $`a\ge\epsilon k`$. Thus the largest and smallest logarithms of $`a`$ are asymptotic uniformly as the minimum tends to infinity, and differ by at most the indicated bound. Since $`c_0<1/200`$, summing gives the required $`o(1)`$ height.

The total number of arc terms used in (7) is at most $`N H^{1+o(1)}`$ up to a constant. Indeed there were at most $`N H`$ initial center tests and every nonempty subgroup uses at most $`H^{o(1)}`$ additional terms. Consequently all errors in the passage (4) cost $`o(1)`$ in total. Any choice of these majorants has all its arc coefficients at most one.

## 6. Orthogonality of the directions

In a group $`(l,\mathbf s)`$ let $`G`$ be the sum of all the replacement functions in (4), as a function on the single circle $`Z`$. It is nonnegative, and the sum of the integrals of these functions over all groups is at most the sum of the arc lengths. Write $`G=G_0+G_1`$ for the contributions from $`R<\epsilon s`$ and $`R\ge\epsilon s`$ respectively.

For the taller windows,

```math
\int G_1^2=o(1)\int G_1. \tag{9}
```

Indeed terms at different centers have disjoint supports. At a center in one width band put $`P_R`$ equal to the sum of the coefficients after replacement, so its height is bounded by $`P_R`$. The argument in Section 5 gives $`P_R=o(1)`$ uniformly. For the terms obtained from unions at a fixed denominator, there are at most $`4/\delta`$ disjoint intervals per denominator since each has length at least $`\delta R/N`$. Thus the same estimates on $`\sum_a1/a`$ apply to $`P_R`$ up to this fixed factor. Also the integral is at least $`(\delta R/N) P_R`$ because all intervals used have length at least $`\delta R/N`$. For $`R'\le R`$ the integral of the product of the two contributions is at most $`4(R'/N)P_{R'}P_R`$. Sum over the dyadic $`R'\le R`$ and then over $`R`$ to get (9). Here $`\delta,\epsilon,C_*`$ are fixed.

For the part $`G_0`$, smooth on the $`Z`$ circle with the Fejér kernel $`\Phi`$ of degree $`D_0=\lceil2KN/s\rceil`$. At each center the mass of $`G_0`$ is $`O_\delta(\epsilon s/N)`$ by summing the small widths and using the height bound in Section 4. It is supported within $`2\epsilon s/N`$ of the center. Since these centers are spaced by $`1/H^2`$ and $`H^2/D_0=o(1)`$, we have

```math
\|\Phi*G_0\|_\infty\ll_{K,\delta}\epsilon.
```

In fact the nearest center costs $`O_\delta(D_0\epsilon s/N)`$ and the others in total at most $`O_\delta((H^4/D_0)\epsilon s/N)`$ by the inverse-square bound. Hence

```math
\sum_{|b|\le KN/s}|\widehat G_0(b)|^2
  \ll_{K,\delta}\epsilon \int G_0 \tag{10}
```

by Parseval since $`\widehat\Phi(b)\ge1/2`$ in this range.

On the torus the nonconstant frequencies of different groups are disjoint. Indeed the directions $`(l,\mathbf s)`$ are primitive, distinct and oriented consistently, so two such lines meet only at zero. The test $`f`$ sees only frequencies whose $`\mathbf y`$ coordinates have magnitude at most $`KN`$, corresponding to $`|b|\le KN/s`$ on these lines. By (9) and (10) the square norm of the sum of these visible nonconstant terms over all groups is $`O_{K,\delta}(\epsilon)+o(1)`$. Cauchy against $`f`$ gives their total error $`O_{K,\delta}(\sqrt\epsilon)+o(1)`$. Constant terms cost no more than the main term in (2).

Adding the contributions of Sections 2 and 3–6 and the discarded lengths proves (2) up to

```math
O_{K,\delta}(\sqrt\epsilon)
  + O(1/C_*)+\delta+o_{\delta,\epsilon,C_*}(1).
```

Take $`N\to\infty`$ first, then send $`\epsilon\downarrow0`$, $`C_*\to\infty`$ and $`\delta\downarrow0`$. This proves the assertion.
