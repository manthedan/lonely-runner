# A coefficient cannot usually be recovered from its own speed

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We consider polynomially bounded labels $`x,y,z`$ with short relations $`a x+b y+c z=0`$. Opposite divisor bounds control the coefficient $`c`$ at fixed $`x,y`$. We show that $`c`$ also avoids any sufficiently small list depending on $`z`$, when the reduced maximum speed exceeds $`N`$ times the coefficient scale by a fixed power. The key step is additive energy of a set of products in one of the other positions.

## 1. The statement

Use three sets of at most $`N`$ distinct positive integers each, of size bounded by a fixed power of $`N`$. Use one label per set in each record

```math
a x+b y+c z=0,\qquad a b c\ne0,
```

where the normal $`(a,b,c)`$ is a primitive integer triple with $`a>0`$. Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`N^{o(1)}`$ as $`N\to\infty`$. For fixed $`\alpha>0`$, $`\mu>1+\alpha`$ set $`H=N^\alpha`$ and require

```math
\begin{gathered}
|a|,|b|,|c|\asymp_* H,\qquad
\max(x,y,z)/G\asymp_*N^\mu,\qquad G=(x,y,z),\\
(x,y),(x,z),(y,z)\lesssim G,
\end{gathered} \tag{1}
```

with parentheses denoting gcds. Give the records nonnegative weights such that at every fixed $`x,y`$

```math
\sum_{z,a,b,c:\ d\mid c} w\lesssim 1/d
  \qquad(d\in\mathbb N,\ d\ge1) \tag{2}
```

and similarly for the two other pairs. Call a restriction large if its weight is $`\gtrsim N^2`$.

**Theorem 1.** There is no large restriction on which $`c z`$ takes only $`\lesssim N`$ values. In particular there is no large restriction on which $`c`$ belongs to a list of $`\lesssim1`$ choices prescribed separately for each $`z`$. One may interchange the three roles.

Equivalently, for a given sequence there is $`\xi>0`$ such that eventually every set of at most $`N^{1+\xi}`$ products in any one role receives weight at most $`N^{2-\xi}`$. Indeed failure provides a subsequence contradicting the theorem by letting $`\xi`$ tend slowly to zero.

In the [shorter obstruction](../critical-triples/README.md#1-statement), use the polynomial labels after common division. The opposite divisor estimates there imply (2), since the omitted pair gcd factors are subpower and can be summed over their possible values. Thus on any part with uniform limiting exponents (1) and $`\mu>1+\alpha`$ this small-list restriction applies even to abstract weights. For example, if a prime factor of $`c`$ has exponent $`\alpha+o(1)`$, that prime alone cannot be specified by $`z`$ up to subpower multiplicity on a large restriction. The remaining factor would be subpower.

## 2. Products and progressions

Suppose a large restriction exists with $`|\{c z\}|\lesssim N`$. Pass to a subsequence and apply [the list preparation](../power-heights/reduction.md#1-dividing-out-a-common-factor) through the end of pruning in §2. This uses (1) and (2) alone. In particular one fixes $`G`$ at no more than subpower loss in the weight, divides all labels by it and keeps a large family. The product count bound persists. Write $`X,Y,Z`$ for the remaining lists after division. By [the modular progression exclusion](../power-heights/reduction.md#3-the-modulus), none contains $`\gtrsim N`$ elements on a translated progression of length $`\lesssim N`$. Indeed at each tested position, one of the other labels has exponent $`\mu`$ since the two largest terms have the same exponent by the relation. The dense denominator test there uses only $`\mu>1+\alpha`$, (1), (2) and the pruning.

Put $`U=\{-c z\}`$ over the remaining records. Choose an integer $`L\asymp_* H`$ bounding the absolute values of $`a,b,c`$. Put

```math
B=X[L]=\{a x:x\in X,\ 1\le a\le L\},
  \qquad M=NL.
```

Here $`B`$ consists of products with positive multipliers by our choice of sign. Each record now gives $`a x=u-b y`$ with $`u=-c z\in U`$.

There are $`\gtrsim N^2`$ pairs $`y,z`$ of weight $`\gtrsim1`$ by (2) with $`d=1`$. At such a pair there are $`\gtrsim H`$ different $`a`$ by (2) applied at $`d=a`$. Thus there are $`\gtrsim N^2 H`$ records. Given $`u,y,b`$ the possible records are specified up to a subpower factor. Indeed $`c z=-u`$ and $`a x=u-b y`$ determine both products as nonzero polynomially bounded integers, so this is the ordinary divisor bound. It follows that $`\gtrsim N^2 H`$ distinct $`(y,u,b)`$ occur. Consequently there are $`\gtrsim N^2`$ pairs $`(y,u)`$ for which $`u-y[-L,L]`$ contains $`\gtrsim H`$ elements of $`B`$.

For each $`y`$, group these pairs by the residue of $`u`$ modulo $`y`$. The sum over $`y`$ and residues of squared group sizes is $`\lesssim N^2`$. The diagonal costs $`|Y||U|`$ and two distinct $`u,u'`$ determine $`y`$ up to subpower multiplicity by $`y\mid u-u'`$. Hence by Cauchy there are $`\gtrsim N^2`$ nonempty groups. Choose one $`u`$ per group.

## 3. Energy of the products

For every chosen $`(y,u)`$ take all ordered pairs of distinct elements of $`B`$ in $`u-y[-L,L]`$. This gives $`\gtrsim N^2 H^2`$ ordered pairs with multiplicity. For any two such elements $`v,v'`$, their difference is $`d y`$ with $`0<|d|\le 2L`$, so only subpower many $`y`$ are possible. Also the residue of $`v`$ determines the selected group for that $`y`$. Thus $`\gtrsim M^2`$ different ordered pairs in $`B`$ have differences in a set of $`\lesssim M`$ integers, giving by Cauchy

```math
\#\{(v_1,v_2,v_3,v_4)\in B^4:v_1-v_2=v_3-v_4\}
\gtrsim M^3. \tag{3}
```

Use [the energy theorem for grids](../high-steps/README.md#1-statements) on $`B`$, with ambient size parameter $`M`$. Every element can be assigned to one of at most $`N=M^{1/(1+\alpha)+o(1)}`$ grids of length $`L=M^{\alpha/(1+\alpha)+o(1)}`$, of steps $`x\in X`$. By (3), $`\gtrsim M`$ products lie in one grid $`g[M^{1+o(1)}]`$.

For clarity, each product on this last grid provides a representation $`a x`$ with $`1\le a\le L`$. Since a given $`x`$ contributes at most $`L`$ choices, there are $`\gtrsim N`$ different $`x`$ with $`\gtrsim L`$ such $`a`$ apiece. For any one of these $`x`$, every such $`a`$ is divisible by $`g/(g,x)`$, so $`g/(g,x)\lesssim1`$. Also some $`a\gtrsim L`$ occurs, giving $`x\lesssim gN`$. Passing to a common value $`k=g/(g,x)\lesssim1`$ keeps $`\gtrsim N`$ labels. They belong to $`(g/k)[N^{1+o(1)}]`$, contradicting the progression exclusion in §2. This proves Theorem 1.

## 4. Scope and checks

[Coefficient recovery](../coefficient-recovery/README.md) excludes even lists at pairs for $`\mu>2`$ and $`0<\alpha\le1`$ in a two-cap formulation. Theorem 1 reaches $`1+\alpha<\mu\le2`$ for the one-label question with (1) and (2). The proof needs the product list to be small across all $`y`$ in the residue collision count. It does not give the two-label prediction result in that extra range. Nor does it settle the single-grid problem or the exact Lonely Runner conjecture.

Run [the finite checks](check.py) on Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests product lifts, multiplicities and the two uses of Cauchy on 189 systems. It counts 280,605 lifts to 172,372 distinct triples $`(y,u,b)`$, 16,147 selected residue classes with 101,496 ordered off-diagonal collisions, and 278,280 ordered differences coming from 210,484 distinct pairs. It also tests 126,186 grid extractions. These finite tests illustrate the intermediate steps independently of the asymptotic proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
