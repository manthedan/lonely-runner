# The final inequalities

[Main results and proof index](README.md)

Use (10)–(14) of [Levels](levels.md) and the alternatives (15) of [Directions](directions.md). In particular

```math
0<s\le\theta\le1,\qquad s\le\gamma_1,\qquad
  -\gamma_1<\ell\le1+s-3\gamma_1\le1-2s,\qquad
(2+\ell)u\le\theta(3\theta+2\ell+1-2s). \tag{17}
```

## 1. Excluding a large residue count

We show $`u<2\theta-s`$. Suppose otherwise and put $`r=s/\theta\in(0,1]`$. The last inequality of (17) is strict when $`u>0`$, since in [Levels §4](levels.md#4-additional-constraints-from-the-denominators) the chosen $`j`$ has $`j\theta>n+\ell>2+\ell`$. Thus

```math
(2+\ell)(2-r)<3\theta+2\ell+1-2s.
```

Using $`\ell\le1-2s`$ and $`s=r\theta`$ gives

```math
3(1-r)<\theta(3-2r-2r^2). \tag{18}
```

For $`r\ge1/2`$ this is impossible because $`3-2r-2r^2\le3(1-r)`$ and $`\theta\le1`$.

For $`r<1/2`$ we have $`2s<\theta\le\ell+2\gamma_1\le1+s-\gamma_1`$ by (12), so $`s<1-\gamma_1`$. Also $`s>2\gamma_1-1`$ by (17). Hence $`\gamma_1<2/3`$, and we may take $`h=3`$ in (12) since $`n>2`$. Thus $`2\theta\le\ell+3\gamma_1\le1+s<1+\theta/2`$, or $`\theta<2/3`$. Again (18) fails since

```math
3(1-r)-\tfrac23(3-2r-2r^2)
  =1-\tfrac53r+\tfrac43r^2>0.
```

## 2. The remaining planar inequality

Since $`\beta>1`$, the first alternative of (15) is excluded by §1. The second requires

```math
u\ge 2\theta-s+\tfrac12+\ell.
```

Thus $`t=-\ell-1/2>0`$. By (17), $`\gamma_1>1/2+t`$ and $`3\gamma_1\le3/2+s+t`$, so $`t<s/2`$. From (12) with $`h=2`$,

```math
s\le\theta\le\min(1,\ell+2\gamma_1)
  \le\min(1,\tfrac12+\tfrac23s).
```

Use $`u\ge2\theta-s-t`$ in (17). Rearranging gives

```math
\theta(3-3\theta+2s)\le(s+t)(3/2-t). \tag{19}
```

The left side is concave as a function of $`\theta`$. At the lower endpoint $`\theta=s`$ it equals $`s(3-s)`$. At the upper endpoint it equals $`3/4+s`$ if $`s\le3/4`$, and $`2s`$ otherwise. For $`0<s\le1/2`$ both endpoint values are at least $`5s/2`$, whereas the right-hand product is at most $`9s/4`$ by $`t<s/2`$. For $`1/2<s\le1`$ both endpoint values are at least $`2s`$, whereas the product is at most $`(s+3/2)^2/4<2s`$. This contradicts (19) in every case.
