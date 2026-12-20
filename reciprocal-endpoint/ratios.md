# Three denominators at the larger heights

[Main results and proof index](README.md)

Treat $`D>NH^2`$ and $`H^3>N`$. Work at each $`y`$ supplied by [Rows (5)](../reciprocal-pivot/rows.md#3-passing-to-units). We have $`nL\asymp_*D`$ and $`W=N/H`$.

## 1. Choosing slopes

Choose a uniform ordered triple of distinct denominators $`a,b,c\asymp_*H`$ in (5) with $`\gtrsim W`$ common representatives $`r\in R`$. The letters $`a,b,c`$ in this chapter refer to denominators in (5). Require additionally

```math
|a-c|,|b-c|\asymp_*H,\qquad
(a,b),(b,c),(a,c),(a-c,c-b),(c-b,n)\lesssim1.
```

One may fix common subpower bounds leaving $`\gtrsim H^3`$ triples. Indeed sum the cubes of the degrees of the representatives in (5). Triples violating any constraint with fixed power slack account for a power-small proportion, by interval counts and the divisor bound after fixing two entries, omitting equal entries first. Use a diagonal choice.

Put

```math
h=\frac{P}{Q}=\frac{b(a-c)}{a(c-b)},\qquad
P=b(a-c),\quad Q=a(c-b).
```

Then $`|h|\asymp_*1`$, $`(P,Q)\lesssim1`$ and $`(Q,n)\lesssim1`$. A given value of $`h`$ has subpower multiplicity. Indeed the unreduced numerator and denominator have subpower many choices by the gcd bound. As

```math
b\mid P,\qquad a\mid Q,\qquad c\mid P+Q,
```

and $`P+Q=c(a-b)\ne0`$, divisors suffice.

For the common representatives $`r,s`$ of a chosen triple, the expression

```math
\left(\frac1a-\frac1c\right)r
  +\left(\frac1b-\frac1c\right)s
```

agrees modulo $`n`$ and up to a real error $`\lesssim n`$ with a sum of two members of $`\mathcal X-\mathcal X`$, by (5). As in [the four sums argument](../reciprocal-pivot/ratio.md#2-consequences-for-the-representatives), the range of these chosen sums has size $`\lesssim N`$ by Plünnecke–Ruzsa. Cauchy gives $`\gtrsim W^4/N`$ collisions. Thus for each triple we have at least that many quadruples from $`R^4`$ with

```math
\begin{gathered}
u=r-r',\qquad w=s-s',\\
Q w\equiv P u\bmod n,\qquad |w-hu|\lesssim H n.
\end{gathered} \tag{1}
```

For these formulas multiply the congruence by $`abc`$ and use $`|1/b-1/c|\asymp_*1/H`$ for the real bound.

## 2. Two occupancy bounds

At each quadruple of representatives define

```math
\begin{gathered}
d=(u,n),\qquad
K\le\min(L,\max(1,HD/|u|))<2K,\qquad
B=d K,\qquad Z=\frac{n L}{B}\asymp_*\frac D B,
\end{gathered}
```

with dyadic $`K`$ and using $`L`$ at zero. The slopes satisfying (1) obey

```math
(n/d)\mid P Q'-P'Q,\qquad
|h-h'|\lesssim K/L
```

for any two choices. Use the two congruences to eliminate $`w`$. For the second bound use $`|h|\lesssim1`$ if $`K\asymp_*L`$, and otherwise the inequalities at $`u`$.

Thus distinct values have spacing $`\gtrsim (n/d)/H^4`$. Their number is $`\lesssim1+H^4/Z`$. Also for fixed $`b,c`$ the determinants are, up to sign,

```math
bc(c-b)(a-a').
```

Since $`b,c`$ are units modulo $`n`$ and $`(c-b,n)\lesssim1`$, distinct choices of $`a`$ are spaced by $`\gtrsim n/d`$. The bound on the difference of slopes gives $`|a-a'|\lesssim H K/L`$ by the same determinant formula. This gives $`\lesssim1+H/Z`$ choices per $`b,c`$. Altogether the probability of (1) at fixed $`u,w`$ is

```math
\lesssim\min\left(H^{-3}+H/Z,\ H^{-1}+1/Z\right). \tag{2}
```

## 3. Finishing

Use the concentration $`P(d,K)`$ for $`R`$ as in [A random ratio §3](../reciprocal-pivot/ratio.md#3-an-upper-bound-for-those-collisions). Use a sufficiently large common subpower factor in its intervals. Necessary conditions at the quadruple are

```math
|u|,|w|\lesssim H D/K,\qquad d\mid u,\qquad d/(d,Q)\mid w.
```

They cost at most $`\lesssim P(d,K)^2`$ as a fraction of $`R^4`$, because $`(d,Q)\lesssim1`$ and each reduced residue test uses at most that many residues modulo $`d`$. Allow all possible subpower divisors here. Summing (2) over subpower many choices of $`d,K`$ and using §1 gives some $`d,K`$ with

```math
P(d,K)^2\min\left(H^{-3}+H/Z,\ H^{-1}+1/Z\right)
\gtrsim1/N.
```

For $`B\le H^3`$, [Differences (7)](../reciprocal-pivot/differences.md#3-a-bound-for-the-representatives) gives $`B P(d,K)^2\lesssim H`$, so the left side is $`\lesssim H^{-3}+H^2/D`$, saving a power against $`1/N`$. For $`B>H^3`$ we have $`P(d,K)\lesssim H^{-1}`$ and the second estimate in the minimum thus requires

```math
B P(d,K)^2\gtrsim D/N.
```

This is [equation (14)](../reciprocal-pivot/ratio.md#3-an-upper-bound-for-those-collisions) at each retained $`y`$. The balance (15) there and [Steps](../reciprocal-pivot/steps.md) finish the proof.
