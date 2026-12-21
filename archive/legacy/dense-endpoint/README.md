# Dense slope families and the height exponent 2.708

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give a strict improvement on the [fourth-stage height bound](../fourth-stage/README.md) for weighted triples. The explicit exponent $`2.708`$ applies when the coefficients have size $`N^{1+o(1)}`$ and in a separate theorem on lifting modular ratios. For all allowed coefficient sizes we prove an absolute decrease in the earlier bound without evaluating that decrease.

The proof uses ten slopes at a time. When their algebraic equations have multiple branches, two conjugate solutions impose stronger vanishing conditions on a determinant. When each extra slope is a linear fractional expression in each of six base variables, the numerator and denominator matrices acquire low rank. A modular divisibility bound on their entrywise product then gives a contradiction.

## 1. Weighted triples

Take at most $`N`$ distinct positive integer speeds of polynomial size in $`N`$. Use the [weighted hypotheses](../fourth-stage/README.md#1-weighted-triples), which we recall here. Assign to each ordered triple $`(x,y,z)`$ in a family of triples of distinct speeds one primitive integer relation

```math
ax+by+cz=0,\qquad abc\ne0,\qquad
h=\max(|a|,|b|,|c|),
```

and a weight $`0\le w\le1/h`$. Write

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

* For some fixed $`\lambda>0`$ we have $`N^\lambda\le h\le N^{1+o(1)}`$, and all three coefficients agree in absolute size up to subpower factors.
* The two largest speeds agree up to subpower factors and all three pair gcds are $`\gcd(x,y,z)N^{o(1)}`$.
* For every fixed pair $`x,y`$ and positive integer $`n`$, $`\sum_{z:\,n\mid c}w(x,y,z)\le N^{o(1)}/n`$. Assume the analogous bounds at the other two pairs. All subpower estimates are uniform.

Put

```math
\beta_*=\frac{677}{250}=2.708,\qquad
b=\frac{5+c_6+c_7+c_8}{5}=2.709974204\ldots
```

with the [fourth-stage constants](../fourth-stage/README.md#1-weighted-triples).

**Theorem 1.** On any subfamily of weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N D\to\mu`$ and $`\log_N h\to\alpha`$,

```math
\alpha=1\quad\Longrightarrow\quad\mu<\beta_*.
```

In general there is an absolute $`\zeta>0`$ such that for some $`\eta>0`$ eventually

```math
\sum_{D>N^{b-\zeta}}w\le N^{2-\eta}.
```

Indeed near the earlier upper bound the [four-prime estimate](../fourth-stage/recovery.md#6-score) forces $`1-\alpha\le1.409(b-\mu)`$. The [normalization argument](triples.md#6-a-uniform-strict-improvement) gives the uniform gain even as the fixed height range varies.

## 2. Modular lifting

Let $`M\ge2`$ be arbitrary, and $`Y,Z`$ be sets of distinct units modulo $`M`$ of sizes $`N^{u+o(1)},N^{v+o(1)}`$ for fixed $`u,v\ge0`$. At $`N^{u+v-o(1)}`$ pairs prescribe nonzero reduced fractions

```math
R(y,z)=a/b'\equiv z/y\pmod M,\qquad
|a|\le N^{p_0+o(1)},\quad 0<b'\le N^{q_0+o(1)},
```

whose numerators and denominators are units modulo $`M`$. Set $`B=p_0+q_0`$, $`r=\frac12\min(B,u+v)`$ and suppose $`\log_N M\to\mu`$, allowing $`\mu=+\infty`$.

**Theorem 2.** The conclusion of [the general lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy) holds when

```math
\mu\ge2B-(4-\beta_*)r,
```

requiring strict inequality only for $`r=0`$. Thus for some unit $`h`$ modulo $`M`$ there are nonzero rational units $`Y_y,Z_z`$ of polynomial height lifting $`y/h,z/h`$ respectively, on subsets of the two lists, such that

```math
R(y,z)=Z_z/Y_y
```

as rational numbers at $`N^{u+v-o(1)}`$ prescribed pairs.

## 3. Consequences and proof map

**Pair heights and conditional moments.** Shrink the absolute $`\zeta`$ of Theorem 1 if necessary so $`b'=b-\zeta/2>\beta_*`$. The [fourth-stage applications](../fourth-stage/applications.md) to small pair heights, dense equations and conditional moments all hold with $`b'`$ in place of $`b`$, keeping their other hypotheses. Indeed the deletion at polynomial coefficient height there requires negligible central weight at $`D\ge N^{b'-o(1)}`$, which is now below $`N^2`$ by a fixed power by Theorem 1. The reductions at smaller coefficient heights still have $`b'>5/2`$.

The [rank-two representation](../level-pairs/collapse.md#1-statement) alone can use a fixed exponent $`\mu>\beta_*`$, by Theorem 2 in the [modular step](../level-pairs/collapse.md). Its two-list test with ratio exponents $`\sigma`$ and multiplicity exponents $`1-\sigma`$ then requires a modulus exponent strictly above $`\beta_*\sigma`$. The [full mixed third moments](../level-pairs/README.md#1-statements) can use $`\mu>b'`$, since the central deletion and conditional moments also enter there.

**Boxes and orders.** In the [applications to modular boxes, additive orders and multiplicities](../fourth-stage/modular.md#4-consequences) use $`\beta_*`$ for $`b`$, keeping the fixed positive margins and all other assumptions. The change of the lifting threshold is exactly that of Theorem 2. The subsequent enlargement and order arguments require only $`2<\beta_*<4`$.

**Proof map.**

* [Weighted triples](triples.md) excludes concentration on six slopes by repeating a support on many labels. In the complementary case it obtains equations on seven slopes and proves Theorem 1.
* [Conjugate branches](conjugates.md) shows those equations are linear in each variable. It uses a stronger derivative condition on two branches converging to the same point.
* [Pencils](pencils.md) bounds the combined dimension of the numerators and denominators. [Common divisors](contents.md) controls cancellations of polynomial values. [Modular minors](minors.md) bounds the rank of the entrywise product using the prime powers of the modulus.
* [Modular lifting](modular.md) proves Theorem 2, treating unequal side sizes and unequal bounds on numerators and denominators.

## 4. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_conjugates.py
python3 -IB check_constants.py
python3 -IB check_minors.py
```

The [conjugate calculation](check_conjugates.py) uses exact integers on 907,200 order cells and verifies the numerical bound in the ten-slot argument. The [constant checks](check_constants.py) give the remaining rational comparisons, including the first modular descent when the sides are unequal. The [minor tests](check_minors.py) check 76,427 congruences over 745 blocks with prescribed Smith factors. They include 165 examples where the basic valuation bound is attained at every prime of the modulus. The last tests illustrate the general argument.
