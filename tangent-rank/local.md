# Recovering a slope at the original determinant threshold

[Main results and proof index](README.md)

In the [weighted setting](sliding.md#1-weighted-reduction), fix an anchor $`x`$ and a triple gcd $`G`$. Use the matrix with rows $`y`$, columns $`z`$, entries $`g(x,G,y,z)`$ and rational slopes $`R=B/C`$ at its positive entries. Thus

```math
AX+BY=CZ,\qquad X=x/G,\quad Y=y/G,\quad Z=z/G.
```

Write $`\mu`$ for the limiting exponent of the largest normalized speed and $`\alpha`$ for the common coefficient exponent. Row positions are ordered and may have repeated labels. A common column has positive entries at all specified rows. For a positive integer $`P`$ require that $`X`$ and all entries $`B,C`$ in use are units modulo $`P`$. The projective class of a column is the tuple of its slopes modulo $`P`$ up to a common unit. For $`P=1`$ there is no condition.

Fix $`k\in\{6,7,8\}`$ and suppose

```math
X_*=\mu+[P]>\rho_k\alpha,\qquad
\rho_6=66/23,\quad \rho_7=82418/29689,\quad \rho_8=2416/893.
```

**Local assertion.** For each $`k+1`$ positions with labels, anchor data and projective class modulo $`P`$ fixed, there is a bounded list of nonzero homogeneous polynomial equations in the slopes, each on at most $`k-1`$ positions. Their degrees are bounded and the integer coefficients have polynomial height. A column succeeds on these positions if it satisfies some listed equation with all active partial derivatives nonzero there. An active position is one on which the polynomial depends. Each list uses only the indicated labels, anchor data and class.

For some sufficiently large fixed $`K_0`$, any incidence of $`K_0`$ rows with a common column that has no successful $`(k+1)`$-subset must have its tuple of signed labels

```math
h_i=\frac{B_i C_i}{\gcd(B_i,C_i)}
```

in the exceptional class of the [counting lemma](circuits.md#1-the-estimate) with $`r=k-1`$ and a fixed $`0<\delta<\alpha`$. The projective class on each subset here is its actual class at that column. The exceptional class of tuples depends only on the $`h_i`$, so one can exclude it before selecting the primes that form $`P`$.

## 1. One equation and its gradient

On any $`k`$ fixed positions in one prescribed class, the [original determinant](../height-cap/determinant.md) gives one nonzero homogeneous equation on all common columns in the class. For clarity use $`d`$ for the even degree parameter of that determinant. Write

```math
\mathcal E=\{e\in\{0,\ldots,d\}^k:\textstyle\sum_i e_i=kd/2\},
  \quad n=|\mathcal E|,\quad w=kdn/2-((d+1)^k-n)/2.
```

Since $`kdn/w\to\rho_k`$ as $`d`$ tends to infinity, fix $`d`$ sufficiently large that

```math
2<c_*=\frac{kdn}{w}<\min(3,X_*/\alpha),\qquad
\delta=(c_*-2)\alpha\in(0,\alpha).\tag{1}
```

These choices use only the limiting parameters. In particular $`w>dn`$.

Take the irreducible factors over $`\mathbb Q`$ of the equation supplied by the determinant. The [preparation of equations](../jet-height/nested.md#2-preparing-a-list-of-equations) allows bounded lists with all active partials nonzero. Indeed for a factor $`F`$ and active index $`i`$, the points with $`F=\partial_i F=0`$ lie on an equation on fewer positions, by eliminating $`i`$ between these relatively prime polynomials. Repeat on fewer positions. Homogeneity and polynomial coefficient bounds persist under these operations as in [the derivative argument](../jet-height/second.md#5-passing-to-the-cover).

For each full-support factor $`F`$ consider those columns where $`F`$ vanishes and all partial derivatives are nonzero. At the slope vector $`R`$ define $`u(F,R)`$ to be a primitive integral representative of

```math
\left(\frac{\gcd(B_i,C_i)}{C_i^2}\partial_i F(R)\right)_i.
```

It is defined up to sign. All entries are nonzero and $`u(F,R)\cdot h=0`$ by Euler's homogeneous identity. This vector is the gradient after the [integer perturbation](../jet-height/second.md#2-an-integer-perturbation) up to a common scalar, because the derivative of the perturbed slope map in coordinate $`i`$ is $`\gcd(B_i,C_i)XP/C_i^2`$.

We claim that the columns of this piece with $`\|u(F,R)\|_\infty>N^\delta`$ admit a bounded list of equations on at most $`k-1`$ positions. The next section proves the claim. Hence each common column has at least one of the following descriptions.

1. It satisfies a listed equation on at most $`k-1`$ positions with all active derivatives nonzero.
2. It satisfies a listed full-support equation $`F`$ with all partials nonzero and $`\|u(F,R)\|_\infty\le N^\delta`$.

Include equations of the first type directly in the lists for any $`k+1`$ positions containing these $`k`$. Every active support at a nonzero slope tuple has at least two positions since a nonzero homogeneous polynomial in one variable cannot vanish there.

## 2. Integer directions transverse to one equation

Take a nonempty collection from the claim, with $`\|u(F,R)\|_\infty>N^\delta`$ throughout. Write $`V_j`$ for the rational space of polynomials supported on $`\mathcal E`$ vanishing to order at least $`j`$ at every slope vector in this collection. Use the [coefficient vectors and multiplicity calculation](../jet-height/second.md#4-multiplicities-at-the-original-columns) on just this collection. We recall the needed facts.

At each column there are independent parameters $`t_i`$ with perturbed pairs

```math
\widetilde B_i=B_i+t_i B'_i,\qquad
\widetilde C_i=C_i+t_i C'_i,\qquad
B'_i C_i-B_i C'_i=\gcd(B_i,C_i)XP.
```

Write $`\mathcal T(t)`$ for the column vector whose entry at $`e\in\mathcal E`$ is $`\prod_i\widetilde B_i^{e_i}\widetilde C_i^{d-e_i}`$. Its coefficients at monomials of total degree $`j`$ are the vectors of order $`j`$. The vectors of orders below $`j`$ over all columns have annihilator $`V_j`$. Choosing a basis greedily by increasing order gives a nonzero integer determinant with sum of orders

```math
J=\sum_{j\ge1}\dim V_j.
```

For any selection of $`n`$ original coefficient vectors of total order $`J`$, the [determinant estimates](../jet-height/second.md#3-bounds-on-any-determinant-of-coefficient-vectors) give divisibility by $`X^wP^w`$ up to subpower losses, and real upper exponent

```math
kdn\alpha+(X_*-2\alpha)J-w(\mu-[X]).
```

The divisibility here can use a common divisor for all choices at the same bounded set of columns. At $`X`$ the losses come from gcds with the entries $`C_i,Y_i,Z`$ at those columns. The divisibility at $`P`$ is exact.

Suppose every member of $`V_j`$ is divisible by $`F^j`$ for all $`j>0`$. At each column the degree-$`j`$ part of the pairing of $`\mathcal T(t)`$ with a member of $`V_j`$ is a scalar multiple of

```math
(u(F,R)\cdot t)^j.
```

Indeed the pairing substitutes $`\widetilde B_i/\widetilde C_i`$ into that polynomial and multiplies by $`\prod_i\widetilde C_i^d`$. The leading possible degree $`j`$ uses only the constant prefactor and the linear part of the substituted $`F`$, since $`F(R)=0`$.

Thus modulo the span of all lower orders, all order-$`j`$ vectors at one column are spanned by one directional derivative of order $`j`$ there. Take the direction to be an integer vector $`v`$ with $`u\cdot v=1`$, where $`u=u(F,R)`$. Such a vector exists by primitivity. In fact pairing this derivative with a member of the annihilator gives $`j!`$ times the scalar above, which determines all order-$`j`$ pairings there. Consequently greedy selection using just these derivatives and the order-zero columns still yields a nonzero integer determinant of total order $`J`$. Every derivative is an integer combination of the original vectors of that order, so the divisibility bound holds.

For the real estimate replace each $`v`$ by $`u/\|u\|_2^2`$. Pairings at order $`j`$ with every member of $`V_j`$ are unchanged, so the difference lies in the span of earlier selected columns. The determinant is unchanged. The new directions have norm at most $`N^{-\delta}`$. Multilinearity in the $`j`$ directions expresses the new vector as a bounded sum of original order-$`j`$ vectors with coefficients $`O_{k,d}(N^{-j\delta})`$. Expanding the determinant gives the same real upper estimate with $`\delta J`$ subtracted. Comparison yields

```math
X_*w\le kdn\alpha+(X_*-2\alpha-\delta)J
  =c_*\alpha w+(X_*-c_*\alpha)J.
```

But $`V_j=0`$ for $`j>d`$ under divisibility by $`F^j`$, since $`F`$ has positive individual degree in each active variable. Thus $`J\le dn<w`$, a contradiction by (1).

It follows that some basis polynomial of $`V_j`$ has $`F`$-multiplicity $`e<j`$. An $`e`$th derivative in an active variable of $`F`$ is coprime to $`F`$, by differentiation modulo $`F`$ in characteristic zero. It vanishes on the whole restricted collection. Eliminating a variable with $`F`$ gives a smaller-support equation. Use bases from minors of the original coefficient vectors, which have polynomial height independently of the sizes of the integer directions. Factoring and preparing these equations proves the claim.

## 3. A specialization fact

We give the elementary elimination fact needed to handle several simultaneous gradients. Given a bounded list of polynomials of bounded degrees in a bounded number of variables, with integer coefficients of size $`N^{O(1)}`$, prescribe a conjunction of equalities and nonvanishing conditions over $`\mathbb C`$. Designate some variables as free. Then one of the following holds.

1. All free tuples lifting to a solution lie in the zero set of a nonzero polynomial of bounded degree with integer coefficients of size $`N^{O(1)}`$.
2. Every free tuple avoiding the zeros of a finite list of nonzero polynomials of bounded degrees lifts to a solution.

Here the bounds need only depend on the initial degree, list length and number of variables, and the initial height exponent for the height bound.

To prove this, eliminate one variable at a time. After multiplying all required nonzero polynomials together into $`B`$, work with equalities $`A_i=0`$ and $`B\ne0`$ in that variable. Branch on vanishing of coefficients to fix degrees, allowing identically zero polynomials. A zero $`B`$ is impossible. If all $`A_i`$ vanish identically, there is an allowed value because the field is infinite. Otherwise compute the monic gcd $`H`$ of the nonzero $`A_i`$ by Euclidean division, again branching on leading coefficients of remainders. A nonconstant gcd has a root off the zeros of $`B`$ exactly when it does not divide $`B^{\deg H}`$, by factorization into linear factors. For a constant gcd no root exists. These tests use a bounded number of arithmetic operations and equality tests in the remaining coordinates. Clearing denominators on the branches where they are nonzero gives bounded lists of polynomial conditions with the required bounds. Repeating yields finitely many such conjunctions in the free variables. Discard branches with an impossible constant condition and omit tautologies. A branch without any equality gives the second alternative. Otherwise multiply one nonzero equality from each branch for the first alternative, with the constant one allowed for an empty list of branches.

If all equalities are homogeneous and every nonvanishing condition is homogeneous as well, the free projection is closed under multiplication by a common nonzero scalar. Then any nonzero homogeneous component of the polynomial in the first alternative also vanishes on the projection.

## 4. Three independent gradients

At $`k+1`$ positions consider any three full-support equations from the $`k`$-subsets, viewed as equations in $`k+1`$ variables. At points where they all vanish and their gradients have rank three we can supply an equation on $`k-1`$ positions. Here the gradient rank is unchanged if we use the primitive rows $`u(F,R)`$ extended by zero to the $`k+1`$ positions. Indeed the change is one common invertible diagonal scaling of coordinates and separate nonzero scalings of the rows.

For the elimination, take the three coordinates of a nonzero Jacobian minor. At fixed values of the other $`k-2`$ coordinates the permitted triples have isolated solutions, by invertibility of the derivative in these three variables. Explicitly the linear part of the Taylor expansion at such a solution is bounded below in norm by a positive constant times the increment norm, whereas the higher-order remainder is quadratic. A discrete subset of complex three-space is countable by choosing an isolating ball with rational center and radius at each point. Thus if we keep those $`k-2`$ coordinates and just one pivot coordinate, their projection cannot contain the complement of the zero sets of finitely many nonzero polynomials. Otherwise some fixed values of the $`k-2`$ coordinates would permit all but finitely many values in the remaining coordinate.

Apply Section 3 to the three homogeneous equations and the nonvanishing of this minor. By the preceding paragraph we obtain a nonzero equation on these $`k-1`$ coordinates with all required bounds. It can be taken homogeneous since the nonvanishing condition too is homogeneous. Reduce to equations with nonzero partials as before, adding them to the local list. Take the union over the bounded choices of triples of equations and minors.

## 5. From local dependencies to a common matrix

Suppose no $`(k+1)`$-subset of $`K_0`$ positions succeeds. On every $`k`$-subset $`S`$ choose a small primitive gradient $`u^S`$ from Section 1 and extend it by zeros. Its support is exactly $`S`$. At every $`k+1`$ positions, the gradients chosen from the contained $`k`$-subsets have rank exactly two. The upper bound follows from Section 4 and the lower from their distinct supports.

Set $`r=k-1`$. The space of rational vectors $`v`$ annihilated by every $`u^S`$ projects bijectively onto any $`r`$ coordinates $`B`$. Indeed, assign these coordinates arbitrarily. For each further position $`j`$ use the equation on $`B\cup\{j\}`$ to recover its coordinate uniquely. To prove all equations hold, induct on $`|S\setminus B|`$, the case one being immediate. For $`|S\setminus B|\ge2`$, choose $`b\in B\setminus S`$ and distinct $`j,l\in S\setminus B`$. The two equations on $`S\cup\{b\}`$ omitting $`j`$ and $`l`$ respectively hold by induction. Their defining vectors are independent, hence span the equation on $`S`$ as well.

The solution space therefore has dimension $`r`$ and contains $`h`$. Write a basis of this space as the columns of a matrix. Every $`r`$ rows are independent and the primitive dependencies on any $`r+1`$ rows are exactly the $`u^S`$ up to sign. This proves the local assertion for the exceptional class of [the counting lemma](circuits.md#1-the-estimate).

For clarity, at each fixed $`x,G,z`$ use as the weight of a value $`h`$ the sum of $`g(x,G,y,z)`$ over all row labels $`y`$ giving that value. Its total is at most $`N^{\alpha+o(1)}`$, by the opposite-direction bound in [the weighted reduction](sliding.md#1-weighted-reduction). Each atom is at most $`N^{o(1)}`$, because $`|B|`$ divides $`|h|`$, hence has only subpower many choices and each fixed $`B`$ has the same subpower weight bound. Thus on $`K_0`$ positions the exceptional tuples have total weight at most $`N^{K_0\alpha-\eta}`$ per fixed $`x,G,z`$ for a sufficiently large fixed $`K_0`$ and some $`\eta>0`$.
