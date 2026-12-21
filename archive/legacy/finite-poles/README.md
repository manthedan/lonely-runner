# Finite exceptions on a line of prime agreements

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a stationary point process with the prime projection laws, each pair agrees at an infinite set of primes. Three points may share infinitely many of these agreements. We prove that in this case the three agreement sets differ at only finitely many primes. In particular a locally finite configuration of adèlic ratios describes the entire line through each pair.

## 1. Statement

Use the [stationary model for prime agreements](../ratio-root/README.md#1-the-stationary-model). Write

```math
G=\mathbb R\times\mathbb A_f,\qquad H=\widehat{\mathbb Z}=\prod_p \mathbb Z_p.
```

Here $`\mathbb A_f`$ is the ring of finite adèles, the tuples of $`p`$-adic numbers that are integral except at finitely many primes. Give $`G`$ Haar measure for which $`[0,1]\times H`$ has volume one. Use a locally finite point process with intensity $`c\,dx`$, $`0<c<\infty`$, and ordered distinct pair intensity $`c^2\,dx\,dy`$. The law is invariant under translations and positive rational dilations on $`G`$. We allow the extra labels with product pair intensity in the cited model. No covering or third moment assumption is required.

For a pair of distinct points write

```math
A(x,y)=\{p:\nu_p(y_p-x_p)>0\},\qquad L(Q)=\sum_{p\le Q}\frac1p.
```

Here $`p`$ denotes a prime, $`x_p`$ the coordinate at $`p`$, and $`\nu_p(p)=1`$. Call a triple collinear when its three pairs have infinitely many common agreements. By [the finite or full alternative](../ratio-root/README.md#1-the-stationary-model), every pair has $`(1+o(1))L(Q)`$ agreements through $`Q`$ and each collinear triple has that many common agreements. Every pair lies on a unique maximal set with all its triples collinear, called its line.

**Theorem 1.** Almost surely, simultaneously for all distinct $`x,y,z`$, the following conditions are equivalent.

1. The three points are collinear.
2. We have $`\nu_p(y_p-x_p)=\nu_p(z_p-x_p)=\nu_p(z_p-y_p)`$ at all but finitely many primes.
3. The coordinatewise ratio $`r=(z-x)/(y-x)`$ is an adèle.
4. Both $`r`$ and $`1-r`$ are idèles, meaning invertible elements of $`G`$.

Each component of every difference is nonzero almost surely, by the pair law and countable exhaustion. For the same reason only finitely many primes have valuation at least two in any given difference, by $`\sum_p p^{-2}<\infty`$. Thus to prove 1 implies 2 it suffices to show that for a collinear triple only finitely many primes belong to $`A(x,y)`$ but not to $`A(x,z)`$, in each ordering. Clearly 2 implies 4, and 4 implies 3. In case 3, outside finitely many primes every agreement of $`x,y`$ is shared by $`z`$. This implies 1.

**Corollary 2.** At an ordered pair $`x,y`$ in the pair measure, normalize its entire line by subtracting $`x`$ and dividing by $`y-x`$ coordinatewise. This gives a locally finite configuration in $`G`$ with all mutual differences idèles. Its conditional law given the endpoints and their labels depends only on their labels and the sign of the real difference.

Indeed this is exactly [the configuration of all adèlic ratios at a pair](../ratio-root/palm.md#3-conditional-law-and-rerooting). For two normalized points other than the base points, their difference is a product of ratios on two triples. Theorem 1 gives the idèle property on both. The conclusion requires no a priori bound on the size of a line or a rule selecting any particular third point.

## 2. Argument

* [Pairing two extensions](pairing.md) removes one exceptional prime from each of two copies, then restores both. A counting argument bounds the total weight after restoration independently of the number of primes used.
* [Counting earlier agreements](earlier.md) forces the two extensions to agree too often at earlier primes. A moment bound on the maximum number of agreements makes this incompatible with the known asymptotic count on a line.

The use of actual configurations matters. There is a [symmetric measure on triples](../ratio-root/obstruction.md) with local absolute continuity on pairs and infinitely many exceptional primes. Theorem 1 excludes this behavior in the stated point processes. We do not rule out lines with more than two points or prove the unrestricted Lonely Runner conjecture.

## 3. Checks

Run [the arithmetic tests](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

They test simultaneous restoration, including prime squares and different choices of removed primes, and the estimate on the number of choices. The proof uses the full stationary laws.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
