# Independent Poisson input

[Results](README.md) · [Pointwise randomness](marks.md) · [Several inputs](products.md)

## 1. Conditional prediction

Use the hypotheses on $`G,B,X`$ from [the attached variables theorem](marks.md#1-hypotheses), replacing $`Y,U`$ by a homogeneous Poisson process $`P`$ of finite intensity $`c>0`$ with independent marks of common law $`\mu`$ on a standard Borel space. Assume $`P`$ is independent of the background $`B`$. The joint law including $`X`$ has both symmetries. Then

```math
\mathbb E[X\mid B,P]
  = A(B)+\sum_{(y,t)\in P} a(B,y,t)\delta_y \tag{8}
```

where $`A`$ and $`a`$ are nonnegative and measurable. Thus even if $`X`$ has further randomness, its first moment uses the Poisson data only through contributions at their own positions. The formulas hold also for marked outputs by testing countably many mark sets as before.

For the proof begin with a homogeneous Poisson process $`Y`$ of intensity $`2c`$, independent of $`B`$. Use independent uniform bits at its points to retain each with probability $`1/2`$, with additional independent randomness to supply the desired marks. The retained marked process has the law of $`P`$. The rejected process, also marked independently, gives an independent copy $`P'`$ by Poisson splitting. For example, the joint generating function for disjoint cells follows by applying the Poisson generating function with the mark and bit averaged independently at each point.

Given the input $`B,P`$, sample $`X`$ with the specified conditional law. This construction has both symmetries by uniqueness of the conditional laws. Apply [the attached variables theorem](marks.md#1-hypotheses) with background $`(B,Y)`$, using that the conditional mean given this enlarged input with the attached variables is exactly $`M(B,P)=\mathbb E[X\mid B,P]`$. The mixed moment condition holds by Cauchy–Schwarz and (5). Almost surely $`M(B,P)`$ gives no mass to the rejected positions, by independence and diffuse intensity. The measure off the positions of $`P`$ therefore agrees with the measure off $`Y`$, which is determined by $`B,Y`$.

Swap the retained and rejected bits, leaving the marks unchanged. The same identity gives the same measure off the new retained positions from $`M(B,P')`$, since $`B,Y`$ are unchanged. The two measures in this equality are independent given $`B`$. Hence they are a function $`A`$ of $`B`$ alone, by testing on countably many bounded sets.


At a retained point $`y`$, the value $`M(B,P)\{y\}`$ is unchanged by swapping the bits at all other points by the own-point assertion. To see exactly what this gives, sum over retained points in a compact region. The law for such a distinguished point is obtained by inserting $`(y,t)`$ in an independent copy of $`P`$ and integrating with $`c\,dy\,d\mu(t)`$. This insertion identity follows on a fixed bounded window by conditioning on the count and using $`n\Pr(N=n)=\mathbb E N\,\Pr(N=n-1)`$ for its Poisson count. The exterior is independent. Thus

```math
M(B,P+\delta_{(y,t)})\{y\}
  = M(B,P'+\delta_{(y,t)})\{y\}
```

for almost every $`y,t`$, almost surely. Conditional independence gives the common value $`a(B,y,t)`$. The same insertion identity in reverse proves (8).

The terms can be taken equivariant almost surely under each fixed transformation, by the separate descriptions off and on the positions, independence from the diffuse Poisson process for $`A`$, and insertion for $`a`$.


## 2. Factors

In the absence of a background, $`A`$ is a constant multiple of Haar measure by translation invariance. The function $`a`$ depends only on the input mark up to null sets, again by translations. One can average the invariance identity over the translation and use Fubini to get equality for almost all pairs of positions at almost every mark.

Suppose in addition $`X`$ is itself determined by $`P`$ and is a simple point process. Then $`A=0`$ and $`a\in\{0,1\}`$ almost everywhere, so the result is just a fixed test of the individual marks. In the unmarked case it keeps either every point or none. With a background, after conditioning on $`B`$, a factor of this kind can only add choices at the points of $`P`$ to a point process determined by $`B`$.

For context, equivariant Poisson selections and splittings under various group actions have an extensive literature, including [Meyerovitch on Poisson products](https://www.bgu.ac.il/en/researcher/tom-meyerovitch/publications/349373446/) and [Janvresse, Roy and de la Rue on splittings](https://arxiv.org/abs/1811.08174). Those references provide context only. Our argument concerns conditional intensities with a variance bound for this particular affine group, and uses the two-copy construction above.
