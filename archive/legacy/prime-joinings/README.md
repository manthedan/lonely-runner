# A displacement and an arithmetic lattice under common scaling

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We determine the joint laws of a single real and finite displacement and a marked lattice under rational changes of scale, with the marginal assumptions below. There are two possibilities after retaining invariant data. Either the lattice is an independent Haar lattice, or the displacement specifies one vector in it and the rest of the lattice has precisely the Haar law with that vector prescribed. The distinction can be read from the primes at which the displacement vanishes modulo the prime.

## 1. Lattice data

Put $`K=\widehat{\mathbb Z}`$, with Haar probability, and let $`\mathbb A=\mathbb R\times\mathbb A_f`$ denote the adèles of $`\mathbb Q`$. Use row lattices of fixed rank $`r\ge2`$. Write $`L=(D,\theta)`$ for a unimodular real lattice $`D\subset\mathbb R^r`$ and a marking

```math
\theta=(\lambda,\rho):D\to K\times K^{r-1}
```

whose matrix of values on a positively oriented basis has determinant one, as in [the finite-level version](level.md) at every modulus. Extend it rationally to $`\mathbb Q D`$, into the finite adèles. Equivalently this gives the row lattice

```math
\{(v,\theta(v)):v\in\mathbb Q D\}\subset\mathbb A^r.
```

Haar law here means Haar on real lattices and, given the lattice, a uniform marking, using Haar on $`SL_r(K)`$ in any positive basis.

The first coordinate is physical. Write $`v=(v_1,v_*)`$ and $`R_t=\operatorname{diag}(t,1,\ldots,1)`$. For positive rational $`t`$ define $`T_t L`$ by applying $`R_t`$ to the real and finite rows simultaneously, using the new ordinary lattice

```math
\{v R_t:v\in\mathbb Q D,\quad
t\lambda(v)\in K,\quad\rho(v)\in K^{r-1}\}. \tag{1}
```

This indeed gives the same type of data. Before the real multiplication by $`R_t`$, the indicated subgroup has covolume $`1/t`$ by the local indices. The conditions on the finite basis at the finitely many exceptional primes may be imposed separately by the Chinese remainder theorem, so the resulting subgroup has the indicated local completions. A positively oriented basis change of determinant $`1/t`$ thus gives determinant one for the new marking as well.


For a prime $`p`$ put

```math
H_p=\{v\in D:p\mid\lambda(v)\},\qquad
U_p=\{v\bmod pD:\rho(v)\in pK^{r-1}\}.
```

Here $`p\mid c`$ means $`c\in pK`$ for $`c\in K`$. Then $`H_p/pD`$ is a hyperplane and $`U_p`$ is a transverse line in $`D/pD`$. Under Haar law, given $`D`$, these flags are independent across primes and uniform, by the Chinese remainder theorem and transitivity of determinant-one basis changes.

## 2. Hypotheses

Take a measure $`\mu`$ on $`(L,h,b)`$ with displacement $`h=(s,a)\in(0,\infty)\times K`$ and arbitrary extra labels $`b`$ in a standard Borel space. Assume the following.

1. The marginal of $`h`$ is $`dh=ds\,da`$.
2. On bounded real gaps, the marginal on $`D`$ and the whole sequence of flags $`(H_p,U_p)`$ is absolutely continuous with respect to that of Haar law. We require no density bound, and no absolute continuity after conditioning on the displacement.
3. For **positive integers** $`p,q`$, we have the change of scale

```math
\mu\big|_{a\in pK}\ \longrightarrow\
\mu\big|_{a\in qK},
  \qquad (L,h,b)\longmapsto (T_{q/p}L,(q/p)h,b), \tag{2}
```

meaning equality of the image and target measures.

These assumptions apply to a single lattice of a recurring class and a pair of points in [the marked process](../prime-contact/lattice.md#3-change-of-scale-for-ordered-pairs). See [the application](process.md) for the interpretation.


## 3. The joint law

For a primitive direction of $`D`$ use its primitive vector $`u`$ with $`u_1>0`$. All these first coordinates are almost surely nonzero. Call the direction aligned with $`h`$ if infinitely many primes satisfy

```math
p\mid a,\qquad u\in H_p.
```

**Theorem.** Almost surely there is at most one aligned direction. For such a direction, **all but finitely many** primes with $`p\mid a`$ satisfy $`u\in H_p`$. Define $`W=\dagger`$ if there is no aligned direction. Otherwise form the row

```math
\big((u_1/s,u_*),\,(\lambda(u)/a,\rho(u))\big)
  \quad\text{in }\mathbb A^r. \tag{3}
```

Division here is coordinatewise. The row is almost surely adèlic. Multiply by the unique positive rational making the finite coordinates integral and primitive at every prime, and denote the result by

```math
W=((x,y),(d,e)),\quad
x>0,\quad y\in\mathbb R^{r-1},\quad
(d,e)\in K\times K^{r-1}.
```

The joint measure on $`h,b,W`$ is $`dh\,d\pi(b,W)`$ for a probability law $`\pi`$. Given these data the conditional law of $`L`$ is as follows.

* For $`W=\dagger`$ it is Haar.
* Otherwise put

```math
j=\prod_p p^{\min(\nu_p(ad),\nu_p(e))},\qquad
v=(s x,y)/j,\qquad z=(a d,e)/j, \tag{4}
```

where the valuation of a tuple at $`p`$ is the minimum of its coordinate valuations there. The product is a finite positive integer almost surely. The conditional law is Haar with the primitive vector $`v`$ and its marking $`z`$ prescribed. More explicitly, use the [lattice law with prescribed primitive vector](palm.md), then at each level $`m`$ a uniform marking compatible with $`z\bmod m`$. These finite descriptions are consistent by [the marked vector argument](level.md#2-a-marked-vector).

In particular, absence of alignment gives full independence of the lattice from the displacement and labels on that part. The theorem leaves open which invariant laws $`\pi`$ can arise from a covering process.

## 4. Proof guide

* [Alignment](alignment.md) proves the finite exception result and the independence of $`h`$ and $`(b,W)`$.
* [Moving lattices](hecke.md), [one surviving vector](palm.md) and [finite markings](level.md) determine the laws obtained by adjoining a random line at a large prime.
* [Averaging the changes of scale](pairs.md) gives the stated conditional distribution, even when the original pair can depend on all the lattice data.

* [Several lattice factors](products.md) proves the product version and a full marking result without conditioning on a displacement.
* [Application to a recurring class](process.md) gives the pair laws for one class and for representatives of different blocks of linked classes.

## 5. Finite checks

Run [check.py](check.py) with Python 3.10 or later. It tests projective line incidences, shift characters, primitive normalization under two-prime transport, and lifts of marked shifts using exact integer and rational arithmetic. A sample run gives

```
incidences 3701 595
transports 51120 6526 5112
marked-lifts 20263
```

These checks exercise finite identities. The limiting arguments and measure classification inputs require the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
