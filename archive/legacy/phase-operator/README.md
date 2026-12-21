# Short relations and growth under translations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Fix two speeds. For each possible third speed $`z`$ in a short relation, take a step by a small multiple of $`z`$. Subject to a divisor bound on the relations, these steps spread out every small set, wherever it lies. We give an operator estimate, including for perturbations that may be chosen separately at every step. The support cost involves just one side of a correlation. Iteration gives a bound for sums of steps even from different lists.

## 1. Setup

Fix positive integers $`x\ge y`$, put $`g=(x,y)`$ and $`X=x/g,\ Y=y/g`$, and choose $`jY\equiv1\bmod X`$. Parentheses denote gcd. Each record in a finite list has a positive integral third label $`z`$, an integral relation and a weight satisfying

```math
a x+b y+c z=0,\qquad (a,b,c)=1,\qquad
|b|,|c|\le H,\qquad c\ne0,\qquad w\ge0.
```

Here $`H\ge1`$ is integral. Use $`z`$ also as record index, allowing repetitions. Put

```math
G=(x,y,z),\qquad u=g/G,\qquad f=c/u,\qquad
W=\sum_z w,\qquad D_*=\max_{1\le d\le X}\sum_{z:\,f\mid d} w.
\tag{1}
```

Indeed $`u\mid c`$ since $`(u,z/G)=1`$. There is no size bound on $`x,y,z`$.

For an integer $`M\ge1`$ put $`R=\min(M,H)`$. In a discrete abelian group $`\Gamma`$ with a homomorphism $`\phi:\Gamma\to\mathbb R/\mathbb Z`$ take any steps $`s_{zm}`$ satisfying

```math
\|\phi(s_{zm})-m j z/x\|_{\mathbb R/\mathbb Z}
  \le C R/X\qquad(1\le m\le M).
\tag{2}
```

Here $`C\ge0`$ is fixed. For instance on the integers take $`\phi(v)=jv/x\bmod1`$ and

```math
s_{zm}=m z+k_{zm} y+l_{zm} x,\qquad
|k_{zm}|\le C R,\qquad l_{zm}\in\mathbb Z
```

with both integers varying freely subject to these bounds. Another option is to round $`m j z/x`$ to the nearest point on a cyclic grid of order $`Q\ge X/R`$.

## 2. The estimate

Use counting measure and $`T_s B(v)=B(v-s)`$. For a finite set $`U\subset\Gamma`$ let $`n(U)`$ be the least number of arcs of length $`\min(1,R/X)`$ covering $`\phi(U)`$. In particular $`n(U)\le |U|`$.

**Theorem 1.** For finitely supported complex functions $`A,B`$, put $`n=\min(n(\operatorname{supp}A),n(\operatorname{supp}B))`$. Then

```math
\sum_z w\sum_{m=1}^M |\langle A,T_{s_{zm}}B\rangle|^2
  \ll_C \left((M+H)D_*+\frac{WMH n}{X}\right)
\|A\|_2^2\|B\|_2^2.
\tag{3}
```

The supports may depend on all the records. A positive kernel on the frequency side allows even exact coincidences among the phases on either support.

For example, if $`W>0`$ and $`U`$ is nonempty and finite, set $`S=\{s_{zm}: w>0,\ 1\le m\le M\}`$. Using indicators of $`U+S`$ and $`U`$ in (3) gives

```math
|U+S|\gg_C
  \frac{|U|}{(1+H/M)D_*/W+H n(U)/X}.
\tag{4}
```

When $`M\le H`$ and $`HD_*/W\le K`$, this is at least a constant times $`\min(M|U|/K,X/H)`$. We can also test a different choice of popular multiples at each $`z`$. Each correlation of unit vectors exceeding $`\delta`$ in modulus costs at least $`w\delta^2`$ on the left of (3).

## 3. Covering all targets

There are two further consequences when $`X\ge H`$ and $`\delta=D_*/W`$ is small. Use

```math
O\left(1+\frac{\log(2+X/H)}{\log(1/\delta)}\right)
```

terms in either case.

* With $`M=H`$, even after retaining just a fixed positive fraction of the record and multiplier pairs by mass, sums of the remaining phases in (2) come within $`O(H/X)`$ of **every** point on the circle. Constants may depend on the fraction and on $`C`$.
* With $`|a|\le H`$ and common $`G`$, a **single fixed list** of third labels, together with $`x,y`$, represents every multiple of $`G`$ in $`[-x,x]`$ using signed integer coefficients of magnitude at most $`1+3H/2`$. Here we use free choice of the coefficients.

## 4. Proofs and checks

* [Proof of the operator estimate](operator.md)
* [Iteration, rounding and sharpness](growth.md)
* [Filling the circle under selection](circle.md)
* [Choosing the labels once](basis.md)
* [Application to simultaneous hits](hits.md)
* [Finite checks](checks.md)

The estimates alone give no upper bound on additive growth of an arbitrary list of third speeds. The unrestricted single-grid problem remains open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
