# Lifting modular ratios through disjoint column classes

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We lower the modulus exponent for [dense graphs of short ratios](../dense-shift/README.md) from $`2.7`$ to $`2.698`$ and remove the extra term for unequal list sizes. The same exponent then rules out dense weighted triples at coefficient exponent one.

The proof uses an auxiliary prime twice. First it supplies enough residue information for a determinant test. Later we retain the earlier equations by partitioning the columns according to six reference slopes at that prime. Within each class it suffices to get a separate rational lift. Their pair quotients agree on enough shared rows to recover one lift on the original graph.

## 1. Rational lifts

Take two lists of distinct units $`y,z`$ modulo an arbitrary integer $`M\ge2`$, with respective sizes $`N^{u+o(1)},N^{v+o(1)}`$ for fixed nonnegative $`u,v`$. On $`N^{u+v-o(1)}`$ pairs prescribe reduced rational units

```math
R(y,z)=p/q\equiv z/y\pmod M,\qquad
0<|p|\le N^{p_0+o(1)},\qquad 0<q\le N^{q_0+o(1)}.
```

Thus both numerator and denominator are coprime to $`M`$. Set $`B=p_0+q_0`$, $`r=\min(B,u+v)/2`$ and $`\mu=[M]=\lim\log_N M`$, allowing infinity.

**Theorem 1.** If

```math
\boxed{\mu\ge 2B-1.302r}
```

with strict inequality when $`r=0`$, then there are a unit $`h`$ modulo $`M`$ and nonzero rational units $`Y_y,Z_z`$ of polynomial height on subsets of the two lists such that

```math
Y_y\equiv y/h,\qquad Z_z\equiv z/h\pmod M,\qquad R(y,z)=Z_z/Y_y
```

on $`N^{u+v-o(1)}`$ prescribed pairs. The last equality is over $`\mathbb Q`$.

In particular when $`p_0=q_0=u=v=1`$ the modulus threshold in exponents is exactly $`2.698`$. The [box and order consequences](applications.md#2-boxes-and-orders) include the sharp single-box coefficient at this exponent, also at the effective size for arbitrary multiplicities.

## 2. Dense weighted triples

Take [the weighted triple hypotheses](../three-omissions/README.md#1-weighted-triples), on ordered triples of distinct positive integers from a list of at most $`N`$ speeds of polynomial size. Let $`D`$ be the largest of the three speeds divided by their common gcd, and $`h`$ the sup norm of the chosen primitive integer relation.

**Theorem 2.** On a subfamily of total weight at least $`N^{2-o(1)}`$ with uniform limiting exponents,

```math
[h]=1\quad\Longrightarrow\quad [D]<2.698.
```

The [proof](applications.md#1-dense-weighted-triples) adjusts the slopes to unit fractions at a common modulus, then uses Theorem 1 to force exact rational quotients. For general coefficient exponents the [previous strict improvement](../dense-shift/README.md#1-weighted-triples) still applies. These results leave the Lonely Runner conjecture open.

## 3. Proof and computations

* [Column classes](classes.md) explains how one reduction in height can suffice even on a restricted graph, and how to combine separate lifts.
* [The projection tests](local.md) include a test using [eight positions](eight.md) when relations on six slots are known.
* [A determinant with derivative rows](powers.md) and [the rank argument](ranks.md) handle multiaffine equations. They allow a polynomial relation on one side of the graph.
* [The recovery proof](recovery.md) puts these steps together for Theorem 1.

Run the following with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_classes.py
python3 -IB check_eight.py
python3 -IB check_margins.py
python3 -IB check_powers.py
```

The [class tests](check_classes.py) check the unit reductions and compatibility of class lifts. The [eight-position calculation](check_eight.py) enumerates the order cells for the nonlinear estimate. The [margin tests](check_margins.py) use rational arithmetic throughout. The [power checks](check_powers.py) verify the rank table, matching counts and examples of ordinary and derivative determinants at a composite modulus. These checks supplement the asymptotic proofs.
