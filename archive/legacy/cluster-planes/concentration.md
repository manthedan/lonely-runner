# Individual concentration on an enlarged progression

[Theorem 1](README.md#1-the-characterization) · [Simultaneous values](common.md)

## 1. Fixed pieces with large counts

Assume (1). For any subset of role $`i`$ of size $`\rho N`$, the [raw cubic tail estimate](../raw-center-tail/tail.md#1-statement) for its count $`T`$ after deleting one center gives

```math
\Pr\{ T\ge K_i\}\lesssim\rho^2\sigma_i
  \quad\text{if }K_i\asymp_*N/L_i. \tag{5}
```

Indeed its mean before deletion is $`2\rho N/M_i`$, smaller than $`K_i`$ by a fixed power. Its logarithmic losses are harmless for nonempty sets. Taking the fixed exponent loss of that estimate arbitrarily small gives (5). Thus $`\sigma_i\gtrsim\sigma`$ for each $`i`$, and by the geometric mean,

```math
\sigma_i\asymp_*\sigma.
```

We can pass to a subset of $`E`$ still satisfying (1), with each $`V_i`$ replaced by a fixed subset of $`\gtrsim N`$ labels in one centered progression of volume $`\lesssim N`$. For this, in each role fix a small $`\lambda>0`$. As long as there is a progression of volume at most $`NH^\lambda`$ containing at least $`NH^{-\lambda}`$ remaining labels, take those labels out as a piece. Here we use the progressions

```math
a x+b y,\quad |x|\le I,\ |y|\le J,\qquad
(2I+1)(2J+1)\le N H^\lambda
```

of [Double Angles Theorem 2](../double-angles/README.md#1-results), with zero lengths or steps allowed. There are at most $`H^\lambda`$ pieces. On the remainder in each role, the same theorem, extended by [Active Lifts Corollary 2](../active-lifts/README.md#1-results), gives

```math
\Pr\{ T\ge H^{-\delta}N/L_i\}\le H^{-\delta}\sigma_i
```

for some $`\delta>0`$ depending on the fixed parameters, including $`\lambda`$.

For one role suppress the index and write $`Y=Nh_i`$, $`M=M_i`$, $`L=L_i`$, $`A=A_i`$ locally. The second most populated center of the full role has at most $`2\sqrt{Y/M}`$ hits, allowing ties. Indeed two distinct centers each with $`D`$ hits have reduced denominators at most $`Y/D`$ by counting multiples, and separation at most $`4/(Y M)`$ by their distances to $`t`$. This count bound is smaller than $`N/L`$ by a power, since

```math
\sqrt{Y/M}\,\frac L N
  =\frac1A\sqrt{h_i M/N}.
```

For any piece, its contribution after deletion of the most populated center of the entire role exceeds its own count after deletion by at most this bound. The same holds on the remainder.

Choose $`\lambda\downarrow0`$ sufficiently slowly that the exceptional sets for the remainders cost at most half of $`|E|`$ and all their indicated thresholds are negligible against the lower bounds in (1). This is possible at each fixed $`\lambda`$ by (5) and $`\sigma_i\asymp_*\sigma`$. The sum of the second-center errors over the subpower many pieces is also negligible. Consequently some piece in each role has count $`\gtrsim N/L_i`$ after its own deletion. There are subpower many choices of the tuple of pieces. Fix one tuple and retain a set of measure $`\gtrsim\sigma`$.

## 2. Normalizing a piece

Continue in the local notation. Write $`V'`$ for the retained piece, $`P=P(a,b;I,J)`$ for its containing progression. We may use integer lengths $`I\ge J\ge1`$ by rounding down, replacing a coordinate of length zero by length one with step zero, and exchanging the coordinates if needed. Still $`I J\asymp_*N`$, by $`|V'|\gtrsim N`$. Either step is at first allowed to vanish.

We can assume $`\max(|a|I,|b|J)\lesssim Y`$. If $`a\ne0`$, the number of representations with $`|a x+b y|\le Y`$ is $`O(J(1+Y/|a|))`$. Thus $`|a|I\lesssim Y`$ since $`I\gtrsim\sqrt N`$.
The same argument handles the shorter coordinate if $`J`$ grows by a fixed power. Pass to subsequences so either this holds or $`J\lesssim1`$. In the latter case a representation of a label with $`y\ne0`$ gives $`|b|\le Y+|a|I\lesssim Y`$. If there is none, set $`b=0`$. The bounds can also be seen without subsequences by applying the counting estimate whenever $`J`$ is larger than a sufficient subpower factor from the density, using the representation argument for all smaller $`J`$.

## 3. A plane of hits

We give the geometric argument for arbitrary integer steps, lengths $`I,J\ge1`$, $`I J\lesssim N`$, at any particular time with $`\gtrsim N/L`$ hits at radius $`1/M`$ after deletion on labels represented in the box. In fact it suffices to have $`\gtrsim N/L`$ distinct integer points

```math
(x,y,n),\qquad |x|\le I,\quad |y|\le J,\quad
|(a x+b y)t-n|\le 1/M \tag{6}
```

whose images $`(a x+b y,n)`$ span the plane. This holds by taking representations of the hits at two or more centers.

**Lemma 2.** All integer points (6) lie in a unique plane

```math
q n = r x+s y,\qquad q\ge1,\quad (q,r,s)=1,\quad
b r-a s\ne0 \tag{7}
```

with integer coefficients. They satisfy

```math
q\lesssim L,\qquad I|q a t-r|,\ J|q b t-s|
  \lesssim 1/A. \tag{8}
```

In particular $`a,b`$ are both nonzero.

**Proof.** Use the linear transformation

```math
B(x,y,n)=(x/I,\ y/J,\ M(n-(a x+b y)t)).
```

Its determinant is $`M/(I J)`$. The image points lie in the unit cube $`[-1,1]^3`$. If they spanned dimension three, their convex hull could be partitioned into $`\gtrsim N/L`$ tetrahedra with vertices among the points.
Indeed the origin is among the points, and one can triangulate the hull, then include each missing point by subdividing its containing face and the incident simplices. Every tetrahedron has volume at least $`M/(6 I J)`$, impossible since $`M N/(I J L)\gtrsim A`$ grows by a fixed power.

Thus the span has dimension two. Use its primitive normal $`(r,s,-q)`$ before transformation, at first with $`q\ge0`$. Triangulating the image in the plane gives $`\gtrsim N/L`$ nondegenerate triangles. Each triangle has area at least

```math
\frac{\det B}{2}\left\|B^{-T}(r,s,-q)\right\|_2
  =\frac{M}{2 I J}
  \left\|(I(r-q a t),J(s-q b t),-q/M)\right\|_2.
```

Indeed the cross product of two original edge vectors is a nonzero integral multiple of the primitive normal. The area of any plane section of the cube is bounded, giving (8). If $`q=0`$ then $`r=s=0`$ by (8), which contradicts primitivity. Since the images $`(a x+b y,n)`$ span the plane we have $`b r-a s\ne0`$. If $`a=0`$ then $`r=0`$ by (8), a contradiction, and similarly $`b\ne0`$.

## 4. Enlarging the progression

For each role, take a common sufficiently large subpower $`B_0`$ and put

```math
U_1=\lfloor A I/B_0\rfloor,\qquad
U_2=\lfloor A J/B_0\rfloor,\qquad P^+=P(a,b;U_1,U_2).
```

We continue to write $`A`$ for the level in the given role in this formula. By (8) we may arrange, uniformly for all retained times, that

```math
| q t(a x+b y)-(r x+s y)|\le 1/(100 k)
  \qquad(|x|\le U_1,\ |y|\le U_2). \tag{9}
```

Two pairs with the same image $`a x+b y`$ then have the same integer value of $`r x+s y`$. They coincide by (7). Thus $`P^+`$ is proper, has size $`\asymp_* N A^2`$, and lies in $`[-D,D]`$ with $`D\lesssim A Y`$. In particular $`h_i\gtrsim A_i`$ in each role.

Writing

```math
F_{P^+}(w)=\frac1{|P^+|}\sum_{v\in P^+}\exp(2\pi i v w),
```

we find $`|F_{P^+}(qt)|\ge9/10`$ by (9). We next use these large values for [all the roles simultaneously](common.md).
