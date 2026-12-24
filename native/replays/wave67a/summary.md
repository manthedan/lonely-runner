# Wave 67A · A finite test for affine grids

**THM_W67A_AFFINE_DICHOTOMY** classifies fixed finite families of progressions with labels in $`(a_iN,b_iN]`$ and a specified residue $`h_i`$ modulo a fixed $`D`$. Each copy may have its own positive real scale.
For each unit $`u`$ modulo $`D`$, check whether the intervals $`(a_i/m,b_i/m]`$ with $`mu\equiv h_i\pmod D`$ cover $`(1/(D+1),1]`$. Only $`m\le(D+1)\max_i b_i`$ matter.

- A gap forces $`\Omega(N/\log N)`$ grids whenever $`L(V)\le1/N`$. Below the explicit count in Step 5, the strict clearance measure is $`\gg N^{-C}/\log N`$.
- Complete coverage gives a constructive $`O((1+\log N)^{1+\omega(D)})`$ cover of $`[N]`$, including the consecutive equality set. Bounded endpoint rounding does not change the dichotomy.

For dilates of $`\lfloor aN\rfloor+[\lfloor cN\rfloor]`$ the transition is at $`c=\max(m-a,a/m)`$ with $`m=\lfloor a\rfloor+1`$. At the threshold the consecutive set admits an $`O(\log N)`$ cover.
Free shifts permit a bounded number of blocks for the consecutive set at every fixed $`c>0`$. One homogeneous grid of length $`N`$ admits equality only at its first $`N-1`$ labels and excludes strict failure.

**BARRIER_W67A_WINDOW_RADIUS** gives primitive examples in $`[N]\cup2[N]`$ with linearly many omissions from every integer dilated prefix.
For terminal order $`Q=N-1`$ or $`Q=N`$, the first weak clearance among all samples $`\ell/q+x`$ with $`q\le Q`$ occurs at $`|x|=1/(NQ)`$. Strict clearance starts immediately beyond it.
This includes infinitely many prime terminal orders. The examples have $`L>1/N`$. The window obstruction survives adding composite orders and excluding near-prefix examples.

**OPEN_W67A_STRICT_AFFINE** asks for the grid lower bound under strict failure with unrestricted shifts and fixed linear length. The general conjecture remains open.
Both results are AI-audited. The lower bound uses the audited Wave 66A prime window, polynomial-height majority and the [fixed-modulus prime number theorem](https://academic.csuohio.edu/soprunov-ivan/wp-content/uploads/sites/93/2023/02/primes.pdf).
The standalone verifier checks finite cases with exact arithmetic. It does not certify asymptotics or replace independent review.
