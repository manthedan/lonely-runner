# Boundary terms for a sharp strip

[Theorems](README.md) · [Smooth estimate](transfer.md#3-smooth-functions)

## 1. A smoothing width

Fix a nonnegative smooth density supported in $`[-1,1]`$. Write $`\phi_\zeta`$ for the convolution of the indicator of $`I`$ with this density scaled to radius $`\zeta`$. For some fixed $`c_0>0`$ the smooth estimate applies to these functions at $`\zeta=H^{-\eta}`$ for **some fixed** $`\eta>0`$, which we can take smaller than $`\epsilon/10`$ and $`1/10`$.

Indeed choose $`c_0`$ smaller than the exponent just proved for smooth functions with subpower derivative bounds. If the assertion fails for every $`\eta`$ tending to zero through a sequence, choose failures along that sequence with $`H`$ strictly increasing. Every fixed derivative along the resulting sequence has bound $`O_k(1+H^{k\eta})=H^{o(1)}`$. This contradicts the smooth estimate. The argument can be made with a common support bound and fixed winding comparison constants.

For uniformity of the exponent in the bounds on the endpoints and in (2), one can allow these constants to grow subpolynomially in this contradiction argument. Indeed the fiber size and the density estimates in [Transfer §1](transfer.md#1-winding-with-primitive-support) then incur just subpower factors. The collision bound has the same change. In §3 there, subpower support radii still allow periodization, and the bounds on each fixed derivative of the transform and each fixed integration by parts cost only subpower factors. Thus a single $`\eta`$ works: otherwise for each term of a sequence $`\eta\downarrow0`$ fix failing constants and then choose a failure so large that those constants are at most $`H^\eta`$.

Put $`\tau=\eta/12`$. For either endpoint $`d`$ we must bound the normalized count

```math
\frac H N \#\{j:|H\langle j\cdot u\rangle-d|\le\zeta\}.
```

Take indices in the original box. The origin can be ignored at cost $`H/N`$.

## 2. Finding a rational direction

If there is no positive integer $`q\le H^{1+\tau}`$ with

```math
\|q u_i\|\le1/L_i \quad (i=1,2), \tag{11}
```

the normalized count is $`O(H^{-\tau})`$. This is the [separated-directions estimate](../lift-radial/sharp.md#1-separated-directions) at $`C_0=H^\tau`$, which is uniform. Indeed the squared normalized geometric sum of length $`\lfloor H^{1+\tau}\rfloor`$ at $`j\cdot u-d/H`$ majorizes the boundary indicator up to a constant. Its coefficients are $`O(H^{-1-\tau})`$. With a smooth box majorant the estimates for the corresponding frequencies sum to $`O(N)`$ by separation in the scaled torus.

Otherwise write $`q u=a+\Delta\bmod q`$, where $`a`$ is a pair modulo $`q`$ and $`|\Delta_i|\le1/L_i`$. Divide by the common divisor of $`a_1,a_2,q`$ to take a primitive residue pair at the resulting modulus. Under either law the probability for each $`q`$ in (11) is $`O(1/N)`$. For Haar measure this is immediate. For the winding use the [branch count](../lift-radial/sharp.md#2-rational-directions): in $`t\in[0,1)`$ there are $`O(qH)`$ intervals of length $`O(1/(NH q))`$, each with fixed $`a`$. In fact for $`qt=k+t'`$, $`k`$ an integer and $`0\le t'<1`$, write $`st'=n+\Delta`$. There are $`O(H)`$ possible determinants of $`s,n`$ and boundedly many $`n`$ per determinant by primitivity. The interval length follows from (2). We can thus discard $`q<H^{1-\tau}`$ with probability $`O((H/N)H^{-\tau})`$.

## 3. Counting on a branch

For $`H^{1-\tau}\le q\le H^{1+\tau}`$, any index contributing at that branch satisfies

```math
a\cdot j\equiv l\bmod q,\qquad |l|\ll H^\tau.
```

This follows by multiplying the boundary condition by $`q/H`$, since $`|j\cdot\Delta|\le2`$. Partition the integer box using blocks of $`q`$ consecutive integers on each side, extending partial blocks to full ones. Each congruence costs exactly $`q`$ points per full block by primitivity. Since $`q/L_2\le H^{\tau-\epsilon}`$, there are $`O(N H^\tau/q)=O(H^{2\tau} N/H)`$ candidates.

In the Haar case omit $`|j_1|\le H^{-5\tau} L_1`$. In the winding case omit $`|s\cdot j|\le H^{-5\tau} NH`$. Each omitted region lies in a strip of width $`O(H^{-5\tau})`$ in scaled box coordinates by (2). The full blocks meeting it occupy relative area $`O(H^{-5\tau}+q/L_2)=O(H^{-5\tau})`$, including edge blocks, so the omitted normalized count on any one branch is $`O(H^{-3\tau})`$.

For each remaining candidate on a winding interval the derivative of $`j\cdot st`$ has magnitude at least $`H^{-5\tau} NH`$. Its variation on the interval is $`O(1/q)`$. Thus the measure meeting the boundary condition is

```math
O\left(\frac{\zeta H^{5\tau}}{NH^2}\right)
  =O\left(\frac{H^{-6\tau}}{NH q}\right).
```

In the Haar case integrate first along $`u_1`$ with derivative at least $`H^{-5\tau} L_1`$, then along a length $`2/(q L_2)`$ in the other coordinate. This gives $`O(H^{-6\tau}/(N q^2))`$ per candidate in each residue rectangle.

Multiplying by the normalized candidate bound $`O(H^{2\tau})`$ and summing the $`O(qH)`$ winding intervals or at most $`q^2`$ rectangles per modulus, then summing the moduli, gives an integral at most $`O((H/N)H^{-3\tau})`$. Thus, except with probability $`O((H/N)H^{-\tau})`$, the normalized count is $`O(H^{-\tau})`$, by Markov's inequality and the preceding discards. Applying this at both endpoints and using the smoothed estimate proves (3), with a smaller positive exponent.
