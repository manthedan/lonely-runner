# Rational coordinates for a large part of the weight

[Main results and proof index](README.md)

Assume the [claim](README.md) fails and put $`B=\log T`$. We will retain at least $`N^2 B^{-40}`$ weight and find $`r\le T^{10}`$, integral vectors $`X,Y,Z`$ assigned individually to the speeds in their respective positions, positive integers $`d_x,d_y,d_z\le\exp(T^{14})`$, a fixed linear functional $`f`$ on $`\mathbb Q^r`$ and positive integer side bounds $`L_i`$ such that

```math
\begin{aligned}
  &x=f(X/d_x),\quad \gcd(X_1,\ldots,X_r,d_x)=1,\quad |X_i|\le L_i,\\
  &\prod_i(2L_i+1)\le N\exp(T^{30}),\qquad L_1\ge\exp(T^{100}),\\
  &a X/d_x+b Y/d_y+c Z/d_z=0.
\end{aligned}
```

The first line holds in all three positions.

## 1. A pair with many slopes

For fixed $`y,z`$ define the load of slope $`b/c`$ to be the total weight on triples with these labels and that rational ratio. Define the other two loads similarly. Call a load small if it is at most $`B^{-100}`$.

The triples with no small load have weight less than $`N^2 B^{-3}`$. Indeed, if this failed, use the proof of [the original coefficient estimate (7)](../short-span/slopes.md#3-proof-of-lemma-2-the-original-coefficients) with the three sets treated as distinct copies. Take each class to be a singleton with multiplier one. In that part of the proof only the fiber loads, the weight bound and primitivity are used, with no maximizing choice of classes.
With weights normalized on the subfamily we have $`D\le3\log B`$ in that proof and $`L\le100\log B`$ on each edge. It gives

```math
\mathbb E\big(\log\gcd(a,b)+\log(h/|a|)+\log(h/|c|)\big)\ll 1+\log B.
```

Outside a vanishing fraction, the sum inside this expectation is at most $`T^{1/10}`$. Then $`\log |c|`$ differs from $`\log H(a/b)`$ by at most $`2T^{1/10}`$, where $`H`$ denotes height in lowest terms. For fixed $`x,y`$ at most $`B^{100}`$ slopes are nonsmall by (2). The [window estimate](window.md) and (1) bound the remaining weight per pair by $`O(B^{100}T^{-1/1000})`$, impossible.

Permute positions so at least $`N^2/(4 B^2)`$ weight has small load at $`y,z`$. Restrict to these edges. Prune any vertex in any role whose current incident weight is below $`\delta N`$, where $`\delta=B^{-4}`$. This costs at most $`3\delta N^2`$. From now on use this pruned family, of weight at least $`N^2/(5 B^2)`$. The bound on slope loads persists.

## 2. The first represented set

Some fixed $`a,b,c`$ supports at least $`Ne^{-5T}N`$ distinct pairs $`x,y`$, since there are at most $`(2e^T+1)^3`$ choices, each pair determines $`z`$ and each weight is at most one. The sums $`a x+b y`$ over these pairs take at most $`N`$ values. The [graph argument](../short-span/dilate.md#7-a-large-dilate) gives a set $`A`$ of participating $`x`$ of size at least $`N\exp(-O(T))`$ and $`|A+A|\le\exp(O(T))|A|`$.

By [Sanders, Theorem 1.1](https://arxiv.org/pdf/1011.0107#page=1), $`2A-2A`$ contains a proper symmetric progression $`P`$ of rank $`O(T^6)`$ and size at least $`|A|\exp(-O(T^6\log T))`$. The subgroup is trivial in the integers. Also $`|P|\le N\exp(O(T))`$, and $`|A-P|\le|3A-2A|\le|A|\exp(O(T))`$ by Plünnecke–Ruzsa. Averaging the intersections of $`A`$ with translates of $`P`$, one translate contains at least $`N\exp(-T^8)`$ points of $`A`$. Append the translation as a new generator of half-length one and drop zero-length axes. We have a signed box with integral generators, half-lengths $`M_i\ge1`$ and volume $`\prod(2M_i+1)\le N\exp(T^2)`$.

Call a speed represented if it has been expressed by the generators with a vector of rational coefficients. We track the cost by the largest of the common positive denominator of one vector and the absolute values of its numerators divided by their respective $`M_i`$, maximized over all the vectors constructed so far. The initial cost is one. We may add an individual speed as a generator of half-length one, extending all old vectors by zero.

## 3. Growth by adding one speed at a time

Use the argument of [short-span §9](../short-span/paths.md#9-from-the-captured-centers-to-positive-mass), now for as many as $`2\lceil T^8\rceil`$ rounds. Count only active vertices of the pruned family, treating the three positions separately. Suppose a represented set of $`x`$ has size $`mN`$. If we have represented at least $`\delta N/2`$ vertices in some role, stop the growth.

Look at all edges using this set of $`x`$. If at least $`\delta N/2`$ distinct $`z`$ occur in pairs $`y,z`$ with two different slopes $`b/c`$ on these edges, solve the two equations for each such pair and stop. Each solve uses two old represented values for $`x`$, with a nonsingular integer matrix in $`y,z`$ by the different slopes. Otherwise delete the incident edges of these $`z`$ for this round only, losing at most $`m\delta N^2/2`$ by the $`x,z`$ pair bound. At least $`m\delta N^2/2`$ weight remains. Each $`y,z`$ uses just one slope and costs at most $`B^{-100}`$. Some fixed $`z`$ therefore reaches at least $`m\delta B^{100}N/2`$ distinct $`y`$. Add that $`z`$ as a generator and solve the individual equations for all these $`y`$.

Each represented $`y`$ has incident weight at least $`\delta N`$ in the pruned family. By the $`x,z`$ cap some fixed $`z`$ on these edges reaches at least $`m\delta^2 B^{100}N/2`$ distinct $`x`$. Add this $`z`$ and solve the equations. This more than doubles the represented $`x`$ count. Thus the stated round limit suffices. In a round without a two-equation solve, the cost is multiplied by at most $`(3e^T)^2`$, by direct substitution. The simultaneous solve occurs only at the stop, at most squaring the prior cost and multiplying by $`8e^{2T}`$ by Cramer's rule. Consequently when the growth stops our cost is at most $`\exp(T^{10})`$.

Temporarily rename the represented position $`x`$. Let $`D_y`$ be the weight at $`y`$ from represented $`x`$. We have $`\sum_y D_y\ge\delta^2 N^2/2`$. Each $`y`$ reaches at least $`D_y`$ choices of $`z`$ by the $`y,z`$ cap. Thus one $`z`$ as generator represents a set of $`y`$ with

```math
\sum_{\text{reached }y} D_y\ge N^{-1}\sum_y D_y^2\ge\delta^4 N^2/4.
```

Retain all edges between represented $`x`$ and reached $`y`$. Represent each third label via one such edge. Choose one representation per label per role. The cost is at most $`\exp(T^{12})`$, since each last step costs at most $`3e^T`$ times the square of the prior cost. The dimension $`d`$ is at most $`T^{10}`$, volume at most $`N\exp(T^{10})`$, and retained weight at least $`N^2 B^{-40}`$.

## 4. Projection and integral coordinates

Use the lattice $`\Lambda=\prod_i M_i^{-1}\mathbb Z`$ in $`\mathbb R^d`$, with linear functional mapping $`e_i/M_i`$ to the $`i`$th generator. Each represented speed is its value on $`v/q`$, with $`v\in\Lambda`$, $`\|v\|_2\le\sqrt d\exp(T^{12})`$ and $`1\le q\le\exp(T^{12})`$.

While the kernel contains a nonzero lattice vector of norm at most $`\exp(T^{13})`$, take a primitive one and project orthogonally along it. The functional descends. The projected lattice has covolume equal to the old covolume divided by the length of this vector, by extending it to a basis. At most $`d`$ steps give a lattice $`\Gamma`$ of dimension $`1\le r\le d`$ and inverse covolume at most $`N\exp(T^{24})`$. Norms of the projected numerators have not increased. In each retained equation clear the three denominators. The resulting kernel vector has norm at most $`3\sqrt d\exp(T+3T^{12})<\exp(T^{13})`$, and so is zero. We now have vector identities.

Take independent vectors $`b_i`$ of lengths the successive minima $`\lambda_i`$ of the Euclidean ball in $`\Gamma`$, in increasing order. They are at most one since the projected initial generators span. Minkowski's second theorem and the cube of side $`2/\sqrt r`$ in the unit ball give

```math
\prod_i\lambda_i\le r^{r/2}\det\Gamma.
```

Let $`J`$ be the index of their span over the integers in $`\Gamma`$. Hadamard's bound gives $`J\le r^{r/2}`$. Each projected numerator has integer coordinates in the basis $`b_i/J`$ by the index. Cramer's rule bounds their absolute values by

```math
\sqrt d\exp(T^{12})\frac{\prod_{j\ne i}\lambda_j}{\det\Gamma}
  \le\exp(T^{13})/\lambda_i.
```

Take $`L_i=\lceil\exp(T^{13})/\lambda_i\rceil`$. The volume bound follows from $`\prod\lambda_i\ge \det\Gamma`$ and the inverse covolume bound. Use the induced functional on these coordinates and divide each vector and denominator by their common gcd. The longest side $`L_1`$ must be at least $`\exp(T^{100})`$. Otherwise all possible rational vectors number at most $`\exp(T^{14})(3\exp(T^{100}))^{T^{10}}<N B^{-40}`$, whereas at least $`N B^{-40}`$ labels are needed in each role by (2). This proves all the stated assertions.
