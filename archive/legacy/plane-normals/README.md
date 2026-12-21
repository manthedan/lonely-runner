# Primitive normals to triples in a rational plane

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We study three rows in a two-dimensional box of volume $`N^{1+o(1)}`$. Low primitive height on a dense set of triples forces dense additive structure or a family whose integer speeds cover little time. We also control common prime divisors of the coefficients at larger heights. Neither argument requires a lower power bound on the shorter side. Each row may have its own denominator.

## 1. The inverse results

Write $`N\to\infty`$, and take three lists $`\mathcal X_i`$ each of $`O(N)`$ distinct nonzero rational vectors $`x`$ with

```math
x\in[-I,I]\times[-J,J],\qquad 1\le I\le J,\qquad
V_0=IJ=N^{1+o(1)},\qquad \operatorname{den}(x)=N^{o(1)}.
```

The denominator is the least positive integer clearing both coordinates. All subpower bounds in the hypotheses are uniform. Use only triples $`(x_1,x_2,x_3)`$ with all pair determinants nonzero. Write $`a=(a_1,a_2,a_3)`$ for either choice of primitive integer coefficients of their dependence $`\sum a_i x_i=0`$, and set

```math
h=\max_i|a_i|,\qquad \lambda=\log\max(2,h/N).
```

**Theorem 1.** Suppose $`\gg N^3`$ triples have $`h\le C N`$ for some fixed $`C`$. After passing to a subsequence at least one conclusion holds.

1. Each list has $`\gg N`$ rows in a set with $`O(N)`$ pair sums.
2. In at least one list there are $`\gg N`$ rows of the form

```math
x=u/d,\qquad d\asymp D,\qquad
u\in U,\qquad |U|\ll N/D, \tag{1}
```

where $`D\to\infty`$, $`d`$ is a positive integer, and $`U\subset\mathbb Q^2`$.

In the absence of rows on the long axis $`\{0\}\times\mathbb Q`$, the proof gives a common lattice $`\Gamma`$, scale $`D\gg1`$ and centered parallelogram $`P`$ of area $`\asymp N/D^3`$ relative to $`\Gamma`$. All three lists have $`\gg N`$ rows in $`P`$ with $`d x\in\Gamma`$ for some $`d\asymp D`$. The two conclusions distinguish bounded and diverging $`D`$.

**Theorem 2.** For any fixed $`\delta>0`$ and $`L\to\infty`$, only $`o(N^3)`$ triples have both $`\lambda\ge L`$ and

```math
\sum_{\substack{p>\lambda^2\\
p\mid(a_i,a_j)\ \text{for some }i\ne j}}
  \frac1p\ge\delta. \tag{2}
```

Here $`p`$ always denotes a prime, and parentheses on integers denote gcd.

The scale $`D`$ in (1) cannot be dropped from this description. For example, take $`S=\operatorname{lcm}(1,\ldots,2D)=N^{o(1)}`$ with $`D\to\infty`$ integral. Use the same list of rows $`(S/d)u`$ for $`D\le d\le 2D`$ and primitive positive $`u`$ in a square of side $`\lfloor\sqrt{N/D}\rfloor`$. There are $`\asymp N`$ distinct rows by coprime pair counting. Only $`O(D)`$ rows have any one direction, and $`d_i\det(u_j,u_k)`$ gives integral coefficients of size $`O(N)`$ for every triple. This realizes a growing denominator scale even with integral rows.

## 2. Nonzero levels and marks

Suppose $`x\mapsto v`$ is a common real linear form giving a positive integer on every row, injective on each list. Assume the speeds in at least one role satisfy

```math
\#\{v_1+v_2=v_3+v_4\}=o(N^3),
```

counting ordered quadruples in that role. Also assume for some fixed $`R`$ that in each role every sublist of $`\gg N`$ rows has

```math
\left|\bigcup_v \{t\in\mathbb T:\|vt\|\le R/N\}\right|\gg1 \tag{3}
```

where time has normalized length. The lower bound may depend on the lower density. These conditions pass to subsequences.

Give each row an interval $`I_i(x)\subset[-R,R]`$ and a mark $`f_i(x,n)`$ in $`[0,1]`$ periodic modulo the speed $`v`$ and depending only on the gcd $`(v,n)`$. In a given triple suppress the rows in this notation. For each integer $`\ell`$ use expectation $`\mathbb E_\ell`$ on vectors $`n`$ uniform modulo any common multiple of the three speeds subject to $`a\cdot n=\ell`$ modulo that multiple. Equivalently use a random integral vector in the affine lattice $`a\cdot n=\ell`$ reduced modulo the period. This gives the same law by primitivity.

**Corollary 3.** Summed over any subset of the stated triples,

```math
\sum_{\mathrm{triples}}\frac1{N^2|a|}
\sum_{\ell\ne0}
\operatorname{area}\{z\in\prod I_i:a\cdot z=-N\ell\}
\ \mathbb E_\ell\prod_i f_i(n_i)
  =
  \sum_{\mathrm{triples}}\prod_i
  \left(\frac{|I_i|}N\mathbb E_{n_i\bmod v_i} f_i(n_i)\right)+o(1).
\tag{4}
```

The norm and area are Euclidean. This evaluates all nonzero levels in the torus integral for the row relation.

## 3. Proof guide

* [Choosing a lattice](lattice.md) reduces to a well-connected part of a dense event, then optimizes local lattices over primes. [Local scores](finite.md) bounds common factors of the nonprimitive coefficients.
* [Real coordinates](real.md) and [congruence counts](budget.md) bound the combined information in angular and finite congruence restrictions. [Consequences](extract.md) proves both theorems away from the long axis.
* [The axis case](axis.md) applies a weighted gcd estimate twice, first to differences of parallel translates and then to their transverse coordinates. A triple has at most one row on the axis.
* [The level law](levels.md) deduces Corollary 3 with arbitrary gcd marks. It includes a criterion for (3) by limiting repeated centers.

## 4. Checks

Run the [finite checker](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests verify 5,832 rational changes of basis, 117 local line bounds, 16,125 instances of (11), 20,862 axis configurations and 1,708 finite level laws. The asymptotic statements use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
