# The later digits need not come from one linear form

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [first-digit result](../prime-channels/README.md#1-result) permits a permutation of each output alphabet and a set of exceptional primes of finite reciprocal sum. We give examples with all the prime projection identities showing why one must distinguish the first digit from an entire finite-place label. In these examples **every** observed displacement recurs with its full vector of prime valuations, while **no** displacement recurs with its exact finite difference.

## 1. Assertions

For every $`r\ge2`$ choose a set $`E`$ of at most $`r-1`$ primes. There is a simple real stationary process of rate one with Haar labels $`\lambda\in\widehat{\mathbb Z}`$ and constant speed one satisfying all the [all-prime assumptions](../prime-hidden/README.md#1-setting) without coverage. In particular the factorial pair intensity is product and the law is unchanged by keeping any one residue at any prime and dividing the time and adjusted label by that prime.

In almost every real ergodic component the points lie in a single positive tight class with rational direction dimension $`r`$. In hidden coordinates the typical point is uniform on

```math
[0,1)^{r-1}\times\widehat{\mathbb Z}^{\,r}.
```

For $`p\notin E`$ the first digit of $`\lambda_p`$ is a permuted linear form of the hidden $`p`$-coordinate. However, even using all the other hidden places as extra observations, **no measurable function of one $`\mathbb Q_p`$-linear form** of the hidden $`p`$-coordinate can agree with $`\lambda_p`$ on a set of positive probability. The entire label can instead read all $`r`$ local coordinates by interleaving their digits according to a stationary schedule.

For $`p\in E`$ we use distinct real hidden coordinates for the corresponding entire labels. They are independent of the hidden finite coordinates, so all those primes genuinely require exceptions even for the first digit. This attains the bound of $`r-1`$ primes visible to the real hidden coordinates in [the finite observation theorem](../prime-rank/README.md#1-the-theorem). Any prescribed finite set of exceptional primes can occur by increasing $`r`$.

The examples do not give a covering of any fixed bounded radius almost surely.

## 2. A marked lattice

Put $`K=\widehat{\mathbb Z}`$ and $`H=\mathbb R^r\times K^r`$, with real coordinates $`(s,y)`$ of dimensions $`1,r-1`$ and finite coordinates $`v`$. Use product Lebesgue and Haar probability. Take a Haar random unimodular real row lattice $`\mathbb Z^r g`$, with a measurable choice $`g\in SL_r(\mathbb R)`$ of basis matrix. Independently choose $`k\in SL_r(K)`$ by Haar probability. The lattice

```math
\Gamma=\{(n g,n k): n\in\mathbb Z^r\}\le H
```

has covolume one and its law is independent of the initial representative, by invariance of the law of $`k`$ under integer determinant-one basis changes. Take a uniform random coset $`T`$ of $`\Gamma`$ in $`H`$, and use all its points with $`y\in[0,1)^{r-1}`$. Their times are the coordinates $`s`$. The sample is locally finite and stationary. Real times are distinct almost surely, since the first coordinate of $`m g`$ is nonzero for every nonzero integer row $`m`$ by absolute continuity of Haar in local coordinates and countability.

The mean of the sum of a nonnegative function $`h`$ on $`H`$ over nonzero elements of $`\Gamma`$ is

```math
\mathbb E\sum_{m\ne0} h(m g,m k)=\int_H h. \tag{1}
```

Indeed for primitive $`m`$ the vector $`m k`$ is uniform on primitive rows of $`K^r`$, those with no common prime divisor. This follows by completion to bases at each local place. For the real part use [Siegel's primitive mean formula](https://arxiv.org/pdf/math/9812088#page=19), giving $`1/\zeta(r)`$ times Lebesgue measure. Decomposing a nonzero integer row as a positive integer $`d`$ times a primitive row, the resulting weights in the real integral are $`1/(\zeta(r)d^r)`$. These are exactly the Haar masses of $`d`$ times the primitive set in $`K^r`$, since the primitive set has probability $`\prod_p(1-p^{-r})=1/\zeta(r)`$. The disjoint sets exhaust up to null sets by summation. This proves (1).

Integrating one uniform coset gives intensity equal to volume for its points. For ordered pairs use this same integration on the first point and then (1) on the displacement. Thus the factorial pair intensity before restriction and labeling is product volume.


## 3. The labels

For each $`p\notin E`$ take an independent schedule $`a_{p,1},a_{p,2},\ldots`$ in $`\{1,\ldots,r\}`$, invariant in distribution under the one-sided shift, with each symbol used infinitely often almost surely. A uniformly rotated period $`1,2,\ldots,r`$ works, as do independent draws with any fixed strictly positive probabilities. These choices are independent of the marked lattice and coset.

At step $`i`$ read the next unused base-$`p`$ digit of coordinate $`a_{p,i}`$ of $`v_p`$, reading least significant digits first. Put the digit in position $`i`$ of a $`p`$-adic integer with the same convention. This map from $`\mathbb Z_p^r`$ to $`\mathbb Z_p`$ is a Haar-preserving bijection. The first $`n`$ digits agree between two inputs if and only if the inputs agree on the product of congruences

```math
v_{p,j}\bmod p^{b_{p,j}(n)},\qquad
b_{p,j}(n)=\#\{i\le n:a_{p,i}=j\}. \tag{2}
```

For each $`p\in E`$ assign a distinct index in $`\{1,\ldots,r-1\}`$. Use the ordinary base-$`p`$ expansion after the radix point of that real hidden coordinate of $`y`$, with the terminating expansion in case of ambiguity. Read the successive digits as a $`p`$-adic integer, least significant digit first. The map sends uniform probability on $`[0,1)`$ to Haar probability.

Finally postcompose every output by an independent Haar random automorphism $`\sigma_p`$ of the rooted $`p`$-ary tree. Use the same maps at all points of a sample. Concretely these are independent uniform permutations of the child digits at each node, acting on digit sequences. This gives the invariant probability on each finite group of truncated tree automorphisms by the recursive description of that group, hence Haar on the inverse limit. The output is the label $`\lambda_p`$.

At fixed schedules and tree automorphisms this labeling sends uniform probability on the hidden window to Haar probability on $`K`$ by independence of its inputs. Thus the point intensity is $`ds\,d\lambda`$ and the factorial pair intensity is its product by §2.

## 4. Projection at a prime outside E

We first verify a lattice identity. Fix $`p`$ and $`j\in\{1,\ldots,r\}`$. Require $`v_{p,j}\in p\mathbb Z_p`$ and then apply the linear map $`A`$ given by
* division by $`p`$ in the first real coordinate,
* division by $`p`$ in coordinate $`j`$ at $`p`$,
* division by $`p`$ in coordinate one at every other finite place.

All other entries are unchanged. Each local determinant is $`1/p`$. Let $`B`$ be a positive determinant integer basis matrix of the rows $`n`$ with $`(n k_p)_j=0\bmod p`$. This is an index-$`p`$ group by invertibility. The new lattice has data

```math
g'=B g A_\infty,\qquad k'=B k A_f.
```

Here $`g'`$ has real determinant one and $`k'`$ has integral entries and determinant one at every finite place. In particular the integrality at $`p`$ follows from the definition of $`B`$.

The new lattice law equals the old one. To see this, the map intertwines the right action of $`SL_r(\mathbb R)`$ on the real coordinates with its conjugate by $`A_\infty`$. The original law is invariant for that action by the choice of independent finite frames. It is the unique invariant probability. Indeed on reduction of the frames modulo any $`m`$, the resulting space of pairs modulo simultaneous integer basis change is a finite cover of the real lattice space, homogeneous for that right action. For transitivity use the surjectivity of $`SL_r(\mathbb Z)\to SL_r(\mathbb Z/m)`$. Over each local finite ring, elementary row additions generate the special linear group by pivot reduction. A unit in a pivot column can be moved into position by a signed swap, and a diagonal pair $`u,u^{-1}`$ is elementary since

```math
\begin{pmatrix}0&u\\-u^{-1}&0\end{pmatrix}
  =\begin{pmatrix}1&u\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\-u^{-1}&1\end{pmatrix}
\begin{pmatrix}1&u\\0&1\end{pmatrix}.
```

Use this with the signed swap, and lift the row additions separately by CRT. Uniqueness now follows by Haar uniqueness on the finite covers, which together determine the law.

On uniform cosets, restriction and application of $`A`$ also give a uniform coset of the new lattice. Indeed every coset has representatives satisfying the restriction since $`\Gamma`$ maps onto the residue group. These representatives form a coset of the restricted lattice. This identifies the compact quotient with the quotient of the open subgroup by the restricted lattice, and $`A`$ then gives a group isomorphism onto the new quotient.


For the projection to a given label residue $`b\bmod p`$, take $`j=a_{p,1}`$ and let $`d`$ be the root digit sent to $`b`$ by $`\sigma_p`$. Translate the uniform coset first by subtracting $`d`$ in finite coordinate $`j`$ at $`p`$, then perform the restriction and transformation above. The original real window has not changed. At $`p`$ the new raw digit sequence is the old one after dropping its first digit. The subtree of $`\sigma_p`$ at the chosen input digit supplies an independent Haar tree automorphism of the remaining digits, so the new label is $`(\lambda_p-b)/p`$. The shifted schedule has the old distribution.

At each other prime $`q`$ we also need the output $`(\lambda_q-b)/p`$. This is a fixed tree automorphism on the old output there. The input rescaling in one coordinate is by a $`q`$-adic unit, which also induces a tree automorphism on the old raw sequence by (2), or acts trivially for a real input. Both changes are absorbed by invariance of Haar on tree automorphisms. Thus the transformed law is the original one. In particular, although the lattice transformation used the first schedule entry at $`p`$, its conditional output law is the same for every such entry. The independence of the new random data follows by conditioning on the schedules and the root permutation at $`p`$.

## 5. Projection at an exceptional prime

If $`p\in E`$, the digit $`d`$ used above restricts the assigned real coordinate $`y_j`$ to $`[d/p,(d+1)/p)`$. Send $`s`$ to $`s/p`$ and $`y_j`$ to $`p y_j-d`$. The linear map has real determinant one and the finite coordinates are unchanged, so this preserves the lattice and uniform coset law. The window is again the original one and the input has lost its first digit. Use the same subtree argument. At all other places the raw input is unchanged, so only the output permutation is needed. This proves every required projection law.

## 6. Real components and recurrences

At fixed lattice, schedules and automorphisms the real flow on the uniform coset is ergodic. Reduce the finite coordinates modulo $`m`$ for any positive integer $`m`$. Using the invertible frame, the resulting quotient is the real torus modulo $`m\mathbb Z^r g`$. The flow translates in direction $`e_1`$, whose coordinates $`e_1 g^{-1}`$ in the lattice basis are rationally independent almost surely by Haar absolute continuity and countability. Characters give ergodicity on these tori and hence on the full quotient by exhaustion. Thus these fixed parameters give ergodic laws of the observed process. Their mixture is an ergodic decomposition, allowing repetitions. The typical hidden law is the stated uniform one by integration over a fundamental domain.

All displacements are indexed by nonzero integer rows $`m`$, with distinct times $`h_m=(m g)_1`$. For any observed pair the two real windows overlap in positive volume for that displacement, since the intersection is nonempty and the cubes are half-open. The displacement therefore has positive rate in the component. There is one real class.

Here are details of tightness and dimension. For almost every $`g`$ the return times to the window are relatively dense for every initial coset. Indeed on the real torus the orbit is dense, and hitting a fixed nonempty open set whose representatives have time in $`(0,1)`$ and hidden coordinates strictly in the window gives a point within the next unit of time. Compactness gives a common bound on forward hitting times by a finite subcover. Thus the next-point reference displacement at distance $`t`$ lies in a translate of a fixed bounded box of the real lattice, with time within a fixed distance of $`t`$ and hidden entries bounded by one. The number of candidate vectors is uniformly bounded by discreteness. Hence the sum of the squared probabilities of these reference displacements is uniformly bounded below, proving [tightness](../prime-hidden/tubes.md#1-tightness) using existence of the limit there. Their integer row coordinates divided by $`t`$ converge to $`e_1g^{-1}`$. Rational independence gives the full dimension $`r`$ of the [direction space](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). The finite hidden variables in that construction can be taken to be $`v k^{-1}`$, so that their differences are the integer rows themselves. The invertible local change by $`k`$ preserves the assertions about linear forms.

For fixed $`m`$ at every $`p\notin E`$ the valuation of the finite difference depends only on $`m k_p`$ and the schedule by (2). At the finitely many other primes the valuation vector takes only countably many values. Consequently every observed pair has positive rate at its joint real displacement and valuation vector almost surely, by countable exhaustion of zero-rate exceptions. Equivalently these are recurring displacements for the marks reduced to all their difference valuations.


In contrast, no exact finite difference has positive rate for that displacement almost surely. At the first point of a pair of displacement $`m`$, prior to labeling the finite vector $`v`$ is uniform by the same fundamental-domain integration, since the two real windows impose no finite condition. At a prime $`p\notin E`$ not dividing the content of $`m`$, the first raw digit difference $`a=(m k_p)_{a_{p,1}}\bmod p`$ vanishes with probability

```math
\frac{p^{r-1}-1}{p^r-1}\le\frac1p
```

over the frame and schedule. When $`a\ne0`$, the output digit difference has the distribution, at the fixed root permutation $`\rho`$ of the tree, of

```math
\rho(T+a)-\rho(T),\qquad T\text{ uniform in }\mathbb F_p.
```

For $`p>3`$, the expected collision probability of this distribution over $`\rho`$ is at most $`3/p+1/(p-3)`$. Indeed for independent $`T,T'`$ the two input pairs meet with probability at most $`3/p`$. Otherwise after revealing three images the fourth has at most one successful value among $`p-3`$ possibilities. Along any sequence of such primes with summable reciprocals the collision probabilities thus tend to zero almost surely, including the $`a=0`$ cases. This holds simultaneously for all nonzero $`m`$. An atom of the entire finite difference would give a common positive lower bound on these collision probabilities, which proves the assertion.

## 7. Limits of one linear observation

Fix the data in a component and a prime $`p\notin E`$. Take any nonzero $`\mathbb Q_p`$-linear form of $`v_p`$ and choose an input coordinate $`j`$ with coefficient of largest absolute value. After dividing by that coefficient, replacing coordinate $`j`$ by the normalized form is an invertible integral change of variables. Given the form and any observations of all other places the remaining $`r-1`$ coordinates are independent Haar. Predicting the first $`n`$ output digits fixes at least their digits prescribed by (2), since the tree automorphism is invertible at level $`n`$. Thus the probability of success of any such prediction is at most

```math
p^{-\sum_{k\ne j} b_{p,k}(n)},
```

which tends to zero. The zero form is even less informative. This proves the advertised obstruction to representing the full label. For the cyclic schedule even the first $`r`$ digits distinguish all vectors modulo $`p`$, whereas a single integral row modulo $`p^r`$ gives only a cyclic quotient.

No fixed bounded radius $`R`$ gives coverage almost surely. Choose a positive integer $`J`$ so large that $`2(R+1)3^{r-1}<J`$. A real lattice with a nonzero vector of sup norm less than $`1/J`$ occurs with positive probability. On this event, if a point covers zero, adding the first $`J`$ nonnegative multiples of that vector gives $`J`$ distinct real coset points in

```math
[-R-1,R+1]\times[-1,2]^{r-1}.
```

Their expected count conditional on the lattice is the volume, strictly less than $`J`$. The conditional probability of covering zero is therefore less than one.


## 8. Finite checks

Run the [diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks include 11,552 shifts of interleaved digit sequences, 171,392 unit transformations of prefixes, 416 changes of basis with 35,528 transformed rows, and 1,493,760 digit difference comparisons. The probabilistic and infinite-place assertions require separate proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
