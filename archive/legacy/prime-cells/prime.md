# Excluding specified primes even when all coefficients are prime

[Main results and proof index](README.md)

We apply the two-edge count and final contradiction of [the auxiliary determinant argument](determinants.md), §§2–4, to an ordinary coefficient difference. This application does not require the full cofactor inequalities.

**Proposition 4.** Work in the initial setting of [the iteration](iteration.md). For any assigned $`n\mid c`$ with $`[n]<\alpha`$, neither $`p_a`$ nor $`p_b`$ can be specified by $`x,y,n`$ on a large family. In particular this holds at $`n=1`$ even when all cofactor exponents vanish.

## 1. Specification of the coefficients

Suppose $`p_b`$ is so specified. As in §1 of [the residual-divisor extension](residual.md), remove the full part of $`n`$ supported on primes of $`x`$, a subpower part. This preserves specification up to subpower choices. Put $`g=\alpha-[n]>0`$. By [the weighted path calculation](../high-primes/main.md#3-a-weighted-path-calculation) at $`d=n`$ with $`p_b`$ prescribed at the left, the residual left exponent is at most $`\gamma_b<1/2`$. If the residual sum is positive, the first crossing would give $`\mu\le2+\gamma_b<5/2`$ as in §3 of [the iteration](iteration.md). Hence $`b`$ is fully specified by $`x,y,n`$ and $`s=|c|/n`$ is specified by $`x,z`$. On a further large family, fix $`b,G`$ per $`x,y,n`$ and $`s`$ per $`x,z`$. Restrict to common dyadic speed bands in the three roles before pairing.

Restrict to one of the two divisibility cases for $`p_c`$ on a further large family. If $`p_c\mid n`$, then $`s\mid s_c`$ and $`g\le\gamma_c<1/2`$. This is excluded by [the small-height lemma](small.md) as in §1 of the residual-divisor extension.

## 2. An auxiliary prime dividing a difference

In the case $`p_c\nmid n`$, $`s_i=p_{c,i} t_i`$ with $`\pi_c=[p_{c,i}]>1/2`$, $`g=[s_i]`$, $`h'=[t_i]=g-\pi_c\in[0,1/2)`$. Choose

```math
\max(0,2g+1-\mu)<\tau<g+\pi_c-1=2g-1-h'.
```

This is possible because $`g\ge\pi_c>1/2`$ and $`\mu>2+h'`$. Also $`g\le\alpha\le1`$, so the upper endpoint $`g+\pi_c-1`$ is at most $`\pi_c`$ and $`\tau<\pi_c\le g`$.

Pair edges at $`x,y,n`$ with product weight $`n w_1 w_2`$. With signs fixed, the equation after subtracting and dividing by $`n`$ is

```math
k X+s_1 Z_1-s_2 Z_2=0,\qquad k=(a_1-a_2)/n\in\mathbb Z.
```

The pairings with $`k\ne0`$, having a prime divisor $`d\in[N^\tau,2N^\tau]`$ of $`k`$ with $`d\nmid z_1 z_2`$, still have large total weight. Indeed for each candidate $`d`$ discard edges with $`d\mid n z_i`$. All but subpower many primes leave at least half the total weight. At each setting pair edges with the same residue $`a_i\bmod d`$, so $`d\mid k`$. Cauchy on residues and on settings as in [the auxiliary determinant](determinants.md), §1 gives $`N^{2-\tau-o(1)}`$ weight per retained prime. The zero difference implies $`s_1 z_1=s_2 z_2`$ and costs at most $`N^{2-g+o(1)}`$ by the opposite cap with $`n s_2\mid c_2`$. The inequality $`\tau<g`$, the number of primes and the divisor bound on nonzero $`k`$ give the claim. Keep one eligible prime $`d`$ per selected pair before imposing the next deletions.

The projected weight at each $`x,z_1`$ with $`e\mid s_2`$ is at most $`N^{o(1)}/e`$ by using the first total cap and the second cap at $`x,y`$ with $`n e\mid c_2`$. The reverse estimate holds too. Therefore $`(s_1,s_2),(s_1,Z_2),(s_2,Z_1)`$ are subpower after negligible deletions, using the specification of $`s_1`$ at $`x,z_1`$ and conversely. The original gcd bounds also give $`(s_i,X),(Z_i,X)=N^{o(1)}`$.

## 3. Forcing the large primes

Use §§2–3 of the auxiliary determinant with $`B_i=s_i`$, $`C=k`$, $`D=d`$, and height exponent $`\beta=g`$. The argument there up to the bound

```math
f\ge 2\beta-1-\tau
```

uses no primality or factorization of $`B_i`$, only those gcds, the cap at $`x,z_1`$, the height conditions and $`\tau>2\beta+1-\mu`$. The bound $`[C]\le g`$ follows from the difference formula, with the improvement $`[C]\le g-[M/z_i]`$ if $`z_i`$ are slow by the equation. As $`f>h'`$, the resulting divisor of $`B_2`$ must now contain $`p_{c,2}`$. Reverse the roles to specify $`p_{c,1}`$ also by $`z_1,z_2,G,d`$.

Finish as in §4 there. For these fixed data, $`p_{c,1} t_1 Z_1\equiv p_{c,2} t_2 Z_2\pmod d`$. Both scalar coefficients are units since $`\tau<\pi_c`$ (using $`g\le1`$) and $`d\nmid z_1 z_2`$. The residuals $`t_1,t_2`$ have subpower gcd. Thus there are at most $`N^{(2h'-\tau)_++o(1)}`$ choices by spacing, and then subpower many $`x`$ by the nonzero difference. The aggregate bound for each projected triple is $`N^{-g+o(1)}`$, by the same reasoning as there. Hence the total is at most

```math
N^{2+\max(\tau,2h')-g+o(1)},
```

negligible because $`h'<\pi_c`$ and $`\tau<g`$. This contradiction and symmetry prove the claim.

## 4. An upper bound on specified factors

The proof of (5) in [the one-prime theorem, §4](../high-primes/main.md#4-what-specifying-a-divisor-costs) now works without assuming the existence of the extra divisor $`d_*`$. Its only use there was to rule out $`S=0`$ at $`d=1`$. This exceptional case would specify $`b`$ and hence $`p_b`$ at $`x,y`$, contradicting Proposition 4. The first-crossing bound (3) there therefore applies at $`d=1`$. If factors of $`b,c`$ are prescribed at $`x,y`$ and $`x,z`$ with exponents $`f,u`$, respectively, this gives

```math
\min(f,u)+2\max(f,u)\le L.
```

In particular $`f,u\le L/2`$. The remaining argument of (5) applies unchanged. For any $`n\mid c`$ with $`[n]\le L`$, every factor of $`b`$ specified by $`x,y,n`$ has exponent at most $`L-[n]`$, with the sharper bound $`L/2`$ at $`[n]=0`$.
