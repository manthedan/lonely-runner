# Counting the lifted planes

[Theorem and proof guide](README.md) · [The lift](lift.md)

We have $`\gtrsim P^{2-4\eta}`$ distinct three-dimensional linear subspaces $`W_L`$, keeping one lattice at each. Each contains $`\gtrsim P^{-4\eta}S`$ distinguished nonzero vectors $`Z_L`$ from the common list of lifts, of total size $`\lesssim n=P^{2/3}S`$. In each $`W_L`$ any one-dimensional linear subspace contains at most $`P^{-\delta}S`$ members of $`Z_L`$ by the linear isomorphism [from the lift](lift.md#2-dimension).

## 1. Multiplicities

Map the lifted space by a generic linear map into $`\mathbb R^4`$ and intersect the resulting rays, treated as unoriented lines, with a generic affine hyperplane avoiding zero. This gives points and planes in affine three-space. The linear map preserves distinct spans $`W_L`$, is injective on each of them and preserves distinct directions in our list. These are finitely many rank conditions, since one can preserve linear independence of every subset of up to four vectors from the finite list. The affine hyperplane can meet every listed direction. Any point in one of the resulting planes carries at most $`P^{-\delta}S`$ distinguished vectors counting multiplicity.

In each plane group its distinguished directions by dyadic multiplicity in $`Z_L`$. Keep a group carrying at least a logarithmic fraction of its mass. Restrict to a common dyadic lower endpoint $`b`$ for $`\gtrsim P^{2-4\eta}`$ planes. Put $`s=S/b\ge P^\delta`$. Use the common set of points with **global** multiplicity at least $`b`$ among the lifts. This set has size $`m\lesssim P^{2/3}s`$. Each retained plane has

```math
\gtrsim P^{-4\eta}s
```

distinct distinguished points in this set. There may also be other points in the plane.

## 2. Other points on the same plane

Set $`a=\lfloor P^{-5\eta}s\rfloor`$. Each plane has at least $`a`$ distinguished points. Use a fixed small $`\beta>0`$ as in the [Elekes–Tóth theorem, stated here as Theorem 2.4](https://www.math.tau.ac.il/~michas/pthplane8.pdf#page=7).

First count planes containing a line with at least $`\beta a`$ of the common points. By the [Szemerédi–Trotter bound](../common-residues/tools.md) after generic projection into the plane, the number of these lines is

```math
O_\beta(m^2/a^3+m/a).
```

Indeed one compares the incidence bound with $`\beta a`$ times the number of lines, using $`a\to\infty`$. Each such line lies in $`\lesssim P^{4\eta}n/S`$ retained planes. Indeed each of these planes has $`\gtrsim P^{-4\eta} S`$ distinguished vectors projecting off the line, counting all multiplicities regardless of our dyadic choice. Every good triple captured in (6) supplies at least one such vector by independence, and each vector can occur in only $`\lesssim S^2`$ triples by (2). The off-line sets for distinct planes through the same line are disjoint, and there are at most $`\lesssim n`$ original lifts.

Every remaining plane is rich in at least $`a`$ points, and no line contains a $`\beta`$ fraction of its common points. The Elekes–Tóth theorem bounds the number of these planes by $`O(m^3/a^4+m^2/a^2)`$. Combining the two bounds gives

```math
P^{2-4\eta}
  \lesssim m^3/a^4+m^2/a^2+(m^2/a^3+m/a)P^{4\eta}n/S
  \lesssim P^{2+20\eta}/s+P^{4/3+10\eta}.
```

This is impossible by $`s\ge P^\delta`$ and [the choice of parameters (4)](sums.md#2-bounded-sums). It proves Theorem 1.
