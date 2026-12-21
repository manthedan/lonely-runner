# Integral points with a moving boundary and varying bad primes

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Main theorem

We assume [the field count (F)](../field-lifts/README.md#1-the-conditional-result) throughout the covering argument. For each fixed degree $`d`$ and $`\eta>0`$ the hypothesis bounds the number of degree-$`d`$ subfields of $`\overline{\mathbb Q}`$ unramified at finite primes outside the prime divisors of $`b`$ by $`O_{d,\eta}(b^\eta)`$.

Fix positive integers $`n,D`$ and real $`A,B,\epsilon>0`$. Let $`H\ge2`$.

* Let $`W\subseteq\mathbb P^n_{\mathbb C}`$ be cut out set-theoretically by homogeneous equations of degrees at most $`D`$. Their coefficients are arbitrary.
* Let $`G_j`$ be a nonempty finite family of integral homogeneous forms of degrees at most $`D`$ with coefficients of absolute value at most $`H^A`$. Write $`\Delta=V(G_j\text{ for all }j)`$ and $`W^\circ=W\setminus\Delta`$.
* Let $`1\le b\le H^B`$ be an integer. At each rational point $`P=[\mathbf p]\in W^\circ`$ use primitive integral coordinates $`\mathbf p`$ and put

```math
c(P)=\gcd_j |G_j(\mathbf p)|>0,\qquad
r(P)=\prod_{p\mid c(P)}p.
```

Here the product is over primes. The height is $`H(P)=\max_i |p_i|`$. We count points satisfying

```math
H(P)\le H,\qquad r(P)\mid b. \tag{1}
```

Thus the reduction of the primitive point avoids the common zero set at every prime outside $`b`$. The chosen integral equations specify the reduction condition.

**Theorem.** There is a constant $`C=C(n,D,A,B,\epsilon)`$ such that the points in (1) can be covered by at most $`CH^\epsilon`$ closed subvarieties $`Z`$ of $`W`$, defined over $`\mathbb Q`$, of degrees at most $`C`$. Each has a smooth geometrically integral projective birational model $`f:X\to Z`$ over $`\mathbb Q`$ such that

```math
U=X\setminus f^{-1}\Delta\ne\varnothing,\qquad
|\pi_1^{\mathrm{ét}}(U_{\mathbb C})|\le C. \tag{2}
```

Each covered point can be assigned to a model over whose isomorphism open it lies, with a rational lift in $`U`$. The models have bounded complexity and polynomial height as in [the projective covering theorem](../uniform-covers/README.md#1-main-theorem). The same assertion holds for any selected subset of the points.

The proof is in [open models](models.md). The essential change is to count the finite étale covers on $`U`$. A cover there can ramify at the boundary of the projective model. Condition (1) confines the bad primes in its fibers, uniformly in the point. For specialization of the open model we use generic topological local triviality over the complex numbers.

## 2. Consequences

For a complex variety $`T`$ write $`\mathcal E^\circ(T)`$ for the union of all images of nonconstant morphisms to $`T`$ from smooth connected complex quasi-projective varieties of finite étale fundamental group. For any morphism $`\phi:W^\circ\to T`$ one has

```math
\#\{\phi(P): P\text{ satisfies (1)},\
\phi(P)\notin\mathcal E^\circ(T)\}
  \ll_{n,D,A,B,\epsilon} H^\epsilon. \tag{3}
```

Indeed on each model the composite $`\phi f|_{U_{\mathbb C}}`$ is constant or all its values lie in the exceptional union. The morphism and target can vary freely. The estimate also applies to $`\phi`$ the identity.

[The bad-prime estimate](primes.md) gives the same results when all prime divisors of $`c(P)`$ lie in an arbitrary set $`S`$ of cardinality at most $`(\log H)^{1+o(1)}`$. There is no bound on the product of the primes in this version. We give an explicit bound for larger $`S`$, and a sharp example using rational $`S`$-units. Those elementary counts do not require (F).

[The applications](applications.md) include integral points on affine curves and surfaces. On an affine curve only components admitting polynomial parametrizations can account for more than a subpower number of integral points. On an affine surface the same kind of curves account for all but $`O(H^\epsilon)`$ integral points whenever the projective surface components have smooth models with infinite geometric étale fundamental group.

[A common number field](fields.md) gives (3) over an arbitrary one number field of bounded degree, uniformly even in the discriminant. In the affine application we obtain maps with coefficients and parameters in the ring of integers away from the designated places. Two parameters allow for nonprincipal ideals.

[Pencils on affine curves](pencils.md) treats points over **all** extensions of bounded degree of the common field. Outside $`O(H^\epsilon)`$ exceptions, each listed prime divisor is one fiber of a map sending the points at infinity to a single value. Along an arithmetic progression every geometric point of the fibers is integral away from the given bad places, with polynomial height bounds uniform in the curve. For a fixed curve and ground field [the last section](pencils.md#7-removing-f-for-a-fixed-curve-and-ground-field) removes (F) and gives a polylogarithmic bound for the exceptional count if the bad places too are fixed.

[Polynomial units](units.md) gives an unconditional bound on the extra classes introduced by the boundary within each ordinary linear equivalence class. In particular **the integral pencil theorem is unconditional and uniform in genus zero**, including varying curves and fields.

## 3. Background

For a fixed quasi-projective variety [Ellenberg, Lawrence and Venkatesh](https://arxiv.org/abs/2109.01043) prove sparsity of integral points using a geometric variation of Hodge structure with zero-dimensional period fibers. [Brunebarbe and Maculan](https://arxiv.org/abs/2205.05436) prove sparsity under largeness of the étale fundamental group. The latter hypothesis concerns the [image on fundamental groups](https://arxiv.org/pdf/2205.05436#page=3). Our conditional formulation uses finiteness on source varieties to locate the exceptional images. It keeps the ambient dimension, degrees and height exponents fixed while allowing the equations, boundary and bad primes to vary.

## 4. Finite check

Run the supplementary scripts with Python 3.10 or later.

```sh
python3 -IB check_progressions.py
python3 -IB check_local.py
python3 -IB check_pencils.py
```

[The progression script](check_progressions.py) checks 25,814 polynomial systems against direct evaluation, including repeated roots and simultaneous congruences. For each output progression it also checks divisibility of every substituted coefficient. Finally it checks 69 distinct rational units obtained by splitting a set of eight primes.

[The local script](check_local.py) compares the norm construction with 14,944 tests at split and inert primes in $`\mathbb Q(\sqrt 2)`$. In 16 cases the cross coefficients in the norm are needed to detect a unit. It also checks 5,101 admissible parameter values in a nonprincipal ideal of $`\mathbb Z[\sqrt{-5}]`$.

[The pencil script](check_pencils.py) uses the rational quartic parametrized in an affine chart by

```math
\left(x,x^{-1},x^2,x^{-2},
  \frac{(x+x^{-1})^2-9}{5}\right).
```

For the map given by $`x+x^{-1}=3+4t`$, the fibers at $`t=0,1`$ are integral and the one at $`t=2`$ is not. The script reconstructs the degree-four polynomial vector of the fibers, checks 4,221 coefficient evaluations and tests integrality on the progression $`t=25\ell`$. The finite calculations are independent of the proofs.
