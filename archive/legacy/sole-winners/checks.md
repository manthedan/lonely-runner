# Polynomial checks for the sole-winner criterion

[Statement and proof index](README.md)

Use [the pressure inequalities](pressure.md). In one variable the Bernstein basis of degree $`n`$ consists of

```math
{n\choose k}t^k(1-t)^{n-k},\qquad 0\le k\le n.
```

On $`[0,1]`$ these terms are nonnegative and sum to one. The same applies to the product basis on a box. We call the coefficients in this basis controls. The [replay](check.py) computes them with rational arithmetic by solving for the values at $`0,1/n,\ldots,1`$ in each coordinate separately. This is exact by polynomial interpolation. For reference we give all small tables and the minima of the larger ones.

## 1. Large indicator probability

In (5) parameterize

```math
\ell=x/2,\quad r=2\ell y,\quad
a=1-r/2+(\ell-r/2)z,\qquad (x,y,z)\in[0,1]^3.
```

The quotient $`(a-1+r^2/2)/\ell`$ is $`-y+(1-y)z+2\ell y^2`$. Substitute into the left side of (5). Use degree $`(4,5,4)`$, splitting only the $`z`$ interval into four equal parts. In order of increasing $`z`$, the minima of the 150 controls per part are

```math
1/16,\quad 1/16,\quad 15/2048,\quad 0.
```

In the last part all controls with index $`4`$ for $`x`$ are strictly positive. That face contributes positive weight whenever $`x>0`$, as required for strictness.

## 2. Smaller indicator probability

Write $`g=t/2`$ for $`0\le t\le1`$, $`d=2-g`$, $`b=3/8-g/2`$. Use $`D`$ in (7) and set

```math
D(a,b)=A a^2+B a+C,\quad
A=7(1-g)+2g,\quad B=-20(1-g)+8(1-g)b-2g,
  \quad C=D(0,b).
```

The controls below give strict positivity of each indicated polynomial, in the ordinary order from $`t=0`$ to $`t=1`$.

```math
\begin{array}{c|c|c}
  \text{polynomial}&\text{degree}&\text{controls}\\\hline
  4AC-B^2 &4 &(451/128,\ 9363/1024,\ 14959/1536,\ 8241/1024,\ 1287/256)\\
  D(1/2,d-1/2)&3 &(3/8,\ 35/24,\ 43/24,\ 3/2)\\
  2(1-g)/7-(d-b)^3/20-(1+g)b^2/2
  &3 &(61/71680,\ 1241/215040,\ 2327/215040,\ 83/71680)
\end{array}
```

The first two are used for the endpoints of the concavity comparison in §4. The third checks (8) and (9).

The last loop in the script illustrates the pointwise inequalities on a finite range of integer counts. Their general proofs are in §§3–4 of the pressure chapter.
