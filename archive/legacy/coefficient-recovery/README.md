# Recovering one coefficient from a divisor of another

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose triples of positive integers satisfy $`ax+by+cz=0`$ at reduced height exponent $`\mu>2`$, with coefficients bounded by $`N^{1+o(1)}`$. At fixed $`x,y`$ assume that divisibility of $`c`$ by $`n`$ costs a factor $`1/n`$ in weight, and similarly for $`b`$ at fixed $`x,z`$. We show that $`b`$ cannot be recovered from $`x,y`$ and a divisor $`d`$ of $`|c|`$ that omits a factor of any fixed positive exponent. The conclusion holds even for lists of subpower size offered as predictions.

## 1. The weighted setting

Use the [anchored graph](../prime-threshold/paths.md#1-the-anchored-setting). We recall all assumptions here. There are at most $`N`$ distinct labels in each of three positions, all polynomially bounded positive integers. Edges have labels $`x,y,z`$, a positive common divisor $`G`$, integer coefficients $`a,b,c`$ and nonnegative weight $`w`$. Parallel edges are allowed. Write $`X=x/G,\ Y=y/G,\ Z=z/G`$ and use $`[u]=\lim\log_N|u|`$ for uniform limiting exponents as $`N\to\infty`$. Call a bound $`N^{o(1)}`$ a subpower bound.

* We have $`aX+bY+cZ=0`$ and

```math
|a|\le N^{\alpha+o(1)},\qquad [b]=[c]=\alpha,
  \qquad 0<\alpha\le1.
```

The coefficient $`a`$ may vanish.
* For a common scale $`M`$, we have $`[M/G]=\mu>2`$, $`x,y,z\le M N^{o(1)}`$, with limiting exponents for the three speeds. If $`[x/M]<0`$, require $`[y/M]=[z/M]=0`$.
* The gcds $`(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)`$ are subpower.
* At fixed labels as indicated, for every integer $`n\ge1`$ we have the bounds

```math
\sum_{x,y\ \mathrm{fixed},\ n\mid c} w\le N^{o(1)}/n,
  \qquad
\sum_{x,z\ \mathrm{fixed},\ n\mid b} w\le N^{o(1)}/n. \tag{1}
```

These include all choices of $`G`$.

Call a family large if the total weight is $`N^{2-o(1)}`$. A quantity is specified by some data if it belongs to a list of subpower size determined by those data. It is always permissible to restrict to a further large family and subsequence, for example to fix signs, dyadic ranges or limiting exponents.

**Theorem.** On a large family assign to every edge a positive divisor $`d\mid |c|`$ with $`[d]<\alpha`$. Then $`b`$ cannot be specified by $`x,y,d`$. The symmetric assertion holds on exchanging $`y,z`$ and $`b,c`$.

This extends the [own coefficient lemma](../one-anchor/no-own.md) from $`\mu>5/2`$ to every $`\mu>2`$. It also removes the restriction on the exponent of the omitted factor in [the shorter-range argument](../prime-threshold/prediction.md#1-a-short-part-cannot-be-omitted).

## 2. Proof

[Pairing](pairing.md) reduces the theorem to a second equation $`kX+hZ=sU`$ with $`h`$ specified by $`x,z`$, and with $`k,s`$ of common exponent $`g=\alpha-[d]`$. Both obey the individual multiplicity bounds at $`x,z`$. A prime $`D\mid k`$ can be imposed at an intermediate exponent $`\tau\in(0,g)`$ chosen to give

```math
1<jg-\tau<\mu-1
```

for some integer $`j\ge2`$.

[Counting paths](walks.md) proves the opposite inequality for this second equation. We use $`j`$ alternating steps between $`x`$ and $`u`$ at fixed $`z`$. Only the first interior vertex records $`D`$. The other steps can be reconstructed backwards from the terminal vertex and the coefficients remaining after cancellation of frequent factors. The first interior label can then be recovered by factoring one nonzero integer, even if many factors were canceled at its vertex.

## 3. Consequences

For every such $`d`$ and **every** divisor $`F`$ of $`|b|`$ specified by $`x,y,d`$,

```math
[F]\le\alpha-(\mu-2).
```

In particular $`\alpha\ge\mu-2`$. [Simultaneous bounds](consequences.md) gives the proof, an estimate for the large-prime part of $`c`$ in terms of individual prime factors of $`b`$, and a uniform power saving for prediction lists when the omitted exponent is bounded away from zero.

These are arithmetic restrictions on weighted families. They leave open families in which each coefficient retains substantial uncertainty. The result does not prove unrestricted concentration on a grid.

## 4. Finite checks

Run with Python 3.10 or later, assertions enabled.

```sh
python3 -IB check_paths.py
python3 -IB check_pairing.py
```

The [path checks](check_paths.py) test cancellation, product reconstruction and the exceptional determinant. The [pairing checks](check_pairing.py) test the auxiliary prime argument and a finite grid of exponent choices. These illustrate finite identities of the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
