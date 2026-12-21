# Progressions of residues

[Main results and proof index](README.md)

## 1. When the multiples alone almost cover

Use [the two settings of the theorem](README.md#1-the-set-of-speeds-and-the-two-scales), and take its constants with $`\alpha=1/2`$. Keep the notation $`B,G,W,K,X`$. Put

```math
r=\lceil A\log N\rceil,\qquad H=X.
```

There is a constant $`c>0`$ depending only on the setting and deletion margin with the following property.

For a family of moduli $`g`$, choose a positive integer $`m_g`$ for each, and a finite vector $`\mathbf t_g`$ of integers of any dimension. For each $`g`$ allow at most $`(\beta-\epsilon)N`$ exceptions among the speeds in $`V`$. On the other speeds suppose

```math
m_g v\equiv\mathbf b_v\cdot\mathbf t_g\bmod g,\qquad
\mathbf b_v\in\mathbb Z^{\dim\mathbf t_g},\qquad
|\mathbf b_v|_\infty\le J_g\le cB/G, \tag{1}
```

where $`|\cdot|_\infty`$ is the maximum absolute coordinate. The exceptions and vectors may vary with $`g`$. Assume

```math
\mathbf z\cdot\mathbf t_g\not\equiv0\bmod g
  \quad\text{whenever }0<|\mathbf z|_\infty\le 3(r+1)H J_g.
\tag{2}
```

**Corollary.** Each nonexceptional speed in $`W`$ has $`\mathbf b_v=0`$, and

```math
g/\gcd(g,m_g)\mid K G.
```

In particular the least common multiple $`Q`$ of these reduced moduli is finite, even for an arbitrary family. For any sequence $`L_N`$ of positive integers eventually divisible by each fixed positive integer,

```math
p_N\left(V\cap (Q/\gcd(Q,L_N))\mathbb Z\right)
  \longrightarrow0. \tag{3}
```

If the additive orders

```math
\frac g{\gcd(g,m_g v)}
```

that exceed one tend uniformly to infinity over all speeds and moduli, then $`p_N(V\cap Q\mathbb Z)\to0`$. This last condition can omit a common set of $`o(N)`$ speeds.

**Proof.** Fix one $`g`$. From $`W`$ delete its exceptional speeds and call the remaining list $`U`$. By (1) and (2) the coefficient vectors preserve every integer relation on $`U`$ with at most $`r+1`$ terms and coefficients of magnitude at most $`3H`$. Indeed their linear combination in that relation has maximum coordinate magnitude at most $`3(r+1)H J_g`$ and its dot product with $`\mathbf t_g`$ vanishes modulo $`g`$. Therefore by [the relation theorem](relations.md#2-maps-preserving-relations)

```math
\mathbf b_v=(v/d)\mathbf b_*,\qquad d=\gcd U,
  \qquad d\mid K G
```

for some integer vector $`\mathbf b_*`$. The [sample estimate](sampling.md#2-a-sample-for-all-small-tolerances) gives a $`v\in U`$ above $`B/(2K)`$. Thus $`v/d>B/(2K^2G)`$, and $`c=1/(2K^2)`$ forces $`\mathbf b_*=0`$. In particular $`g\mid m_g d`$, proving divisibility by the reduced modulus.

Since $`Q\mid K G`$, we have

```math
Q/\gcd(Q,L_N)\mid G/\gcd(G,L_N/K)
```

for large $`N`$, by prime valuations. The sequence $`L_N/K`$ still has every fixed divisor eventually. Apply [divisor tightness](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss) to $`G`$, which has at least $`m`$ multiples in the original list, to prove (3).

For the final claim choose $`L_N`$ to be factorials tending to infinity sufficiently slowly that they are smaller than every indicated nontrivial order outside the common exceptions. If $`Q/\gcd(Q,L_N)\mid v`$, then $`Q\mid L_N v`$. Thus every order at this label divides $`L_N`$, hence equals one outside the exceptions. All such labels are multiples of $`Q`$. Discarding the common exceptions costs $`o(1)`$ in covered measure, proving the claim.

## 2. Examples and scope

For a prime $`p`$ with $`m_p=1`$ and a nonzero scalar $`t_p`$ modulo $`p`$, condition (2) just requires $`p>3(r+1)H J_p`$. In particular $`p>N J_p(\log N)^{K+2}`$ suffices for $`J_p\ge1`$. Every nontrivial order is $`p`$. Thus if all but $`(\beta-\epsilon)N`$ speeds lie in the residue progression

```math
\{j t_p\bmod p:|j|\le J_p\},
```

the exact multiples of $`p`$ still almost cover. One can impose all such conditions simultaneously. By $`B/G\gg N`$ this allows progressions of length proportional to $`N`$ with a sufficiently small proportionality constant.

A common factor $`m_g`$ in (1) allows division by bounded integers in the congruences. For instance, let $`J_0`$ be a fixed positive integer. Suppose that the nonexceptional labels have relations

```math
a_v v\equiv\mathbf y_v\cdot\mathbf t_g\bmod g,
  \qquad 1\le a_v\le J_0,\qquad |\mathbf y_v|_\infty\le J_0.
```

Take $`m_g=\operatorname{lcm}(1,\ldots,J_0)`$ and $`\mathbf b_v=(m_g/a_v)\mathbf y_v`$. The coefficient bound in (1) holds for large $`N`$. If these moduli are coprime to $`m_g`$, there is no corresponding loss of modulus in $`Q`$.

Finally, the proof only needs the following restricted form of (2). For every exact integer relation on at most $`r+1`$ nonexceptional labels in $`W`$ with coefficients of magnitude at most $`3H`$, the same combination of their coefficient vectors must vanish as an integer vector. This can apply even if the given residue vectors have other short dependencies.
