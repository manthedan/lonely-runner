# Prime powers and real resolution

[Results](README.md) · [Quantized disclosure](counts.md)

## 1. Projecting around a point

Use the Palm law on $`G`$, centering the process at the $`G`$ position of a typical point. For nonnegative tests its integral is

```math
\frac1c \mathbb E\sum_{x:\ g_x\in D}
f(X-g_x,x).
```

By stationarity replacing $`D`$ by any measurable set of finite measure multiplies this expression by its measure. Assertions that hold almost surely for the Palm law therefore hold at every actual point simultaneously, by exhaustion.

Let $`U`$ multiply positions and $`K`$ labels by $`p`$. For $`d`$ coprime to $`p`$ let $`T_d`$ apply [(1)](README.md#1-setting-and-activity) with $`j`$ the residue of the root. In the Palm law we can replace every label by its difference from the root label. Use this convention from now on, so $`T_d`$ retains differences divisible by $`d`$, then simply divides by $`d`$. The operators commute, $`T_dT_e=T_{de}`$ and $`U`$ is invertible.

The recentered Palm law is preserved by all these operators. For $`T_d`$ sum over the $`d`$ root residues in the original process. For each such residue the projected root runs over $`D/d`$ of measure $`1/d`$ and the projected law before centering is the original one. The $`U`$ calculation uses $`|pD|=1`$.

Write $`\mathcal I`$ for the joint invariant field in this Palm law. For rational $`t`$ let $`f_t`$ test whether the root covers $`t`$ in the interior and no other closed interval with $`z\in\mathbb Z_p`$ covers $`t`$. Then activation is success of some $`f_t`$ after some $`T_d U^k`$. Equivalently, up to Palm null sets it is

```math
\bigcup_{t\in\mathbb Q}\{w_t>0\},\qquad
w_t=\mathbb E[f_t\mid\mathcal I]. \tag{3}
```

Indeed an activation after $`T_e`$ also gives one before it, so activation is invariant modulo null sets by measure preservation, and is also invariant under $`U`$. It contains every $`\{f_t=1\}`$, hence the sets on the right of (3) up to null sets. Conversely the zero set of $`w_t`$ is invariant and almost surely has no success of $`f_t`$ even after any fixed $`T_d U^k`$. In particular $`A`$ is stationary in $`G`$ and carried to exactly the activation selection in every projected process almost surely, by the Palm assertion at all actual points. The same holds for each selection $`\{w_t>\delta\}`$.

## 2. The prime products

Use the [random dictionary](../prime-recall/dictionary.md#3-the-dictionary) independently of the process. We recall the needed properties. Draw independent primes $`P_i`$, each by first drawing $`J_i`$ with $`\Pr(J_i\ge j)=1/j`$ for $`j\ge1`$, then choosing a prime uniformly by its index from $`2^{J_i-1}`$ through $`2^{J_i}-1`$. Write $`L_n=n\log n`$ and take $`n`$ dyadic. For each prime $`q`$ replace the usual Palm projection in that dictionary by

```math
V_q=T_q U^{\lceil 2\log_p q\rceil}\quad(q\ne p),
  \qquad V_p=U.
```

For a subset $`S\subseteq[1,n]`$ define

```math
V_S=\prod_{i\in S}V_{P_i}=T_{d_S}U^{k_S},\qquad
d_S=\prod_{i\in S:\ P_i\ne p}P_i,\qquad r_S=d_S/p^{k_S}.
```

The $`V_q`$ have precisely the invariant field $`\mathcal I`$ since $`U`$ is included and invertible.

For rational $`0<\alpha<1/4`$ take a uniform integer $`j\in[\alpha n,2\alpha n]`$ and a uniform subset $`S`$ of size $`j`$. By [the subset averaging proof](../prime-recall/dictionary.md#2-averages-over-subsets-of-independent-draws), which uses only commutation and preservation of the law, for every fixed bounded Palm test $`f`$

```math
\mathbb E_S f(V_S X)\longrightarrow
\mathbb E[f\mid\mathcal I]
  \quad\text{almost surely}. \tag{4}
```

Remove an index $`i_n`$ attaining the largest $`J_i`$ among the first $`n`$, with index tie breaking. Set

```math
M_n=\prod_{\substack{i\le n,\ i\ne i_n\\ P_i\ne p}}P_i.
```

Almost surely $`\log M_n\le C L_n`$ eventually for an absolute constant $`C`$. Also, after omitting any $`O(\log n)`$ draws, the remaining distinct primes different from $`p`$ have log product at least $`L_n/16`$ eventually. Both assertions follow from [Dictionary §3](../prime-recall/dictionary.md#3-the-dictionary). The second uses just the indices with $`(\log n)^2\le J_i\le\sqrt n`$, where automatically $`P_i\ne p`$ for large $`n`$.

Put $`\epsilon=10^{-3}`$ and $`\tau=\alpha/32`$. Use the subprobability $`\mu_n`$ obtained from the subset distribution by setting the weight to zero unless

```math
i_n\notin S,\qquad \tau L_n\le\log d_S\le\epsilon L_n. \tag{5}
```

The loss from the first restriction and the upper cutoff is at most $`(2+2C/\epsilon)\alpha`$ eventually, by the inclusion probabilities and Markov's inequality. The lower cutoff costs $`o(1)`$ almost surely. Indeed condition on a typical dictionary, use the draws in the range above and sum their log primes on the random subset. Its conditional mean at fixed $`j`$ is at least $`\alpha L_n/16`$ and its variance is $`O(\sqrt n L_n)`$ since those logs are $`O(\sqrt n)`$, their total is $`O(L_n)`$ and the inclusion indicators are negatively correlated. Apply Chebyshev.

Always take $`\alpha`$ small enough to leave total mass at least $`1/2`$ eventually. For all retained terms, $`d_S\mid M_n`$ and eventually

```math
e^{-3\epsilon L_n}\le r_S\le e^{-\tau L_n},\qquad
0\le k_S\le K_n=\lceil 3\epsilon L_n/\log p\rceil. \tag{6}
```

These follow from $`2\log d_S\le k_S\log p\le 2\log d_S+n\log p`$.

## 3. A simultaneous exception bound

Fix $`B>1`$. Given a candidate $`(u,\lambda)\in\mathbb R\times K`$, call a point $`y`$ exceptional at $`n`$ for this candidate if

```math
\begin{split}
|s_y-u|&\le B e^{-\tau L_n},\qquad z_y\in p^{-K_n}\mathbb Z_p,\\
\int 1_{\{\lambda_y\equiv\lambda\bmod d_S\}}\,d\mu_n(S)&\ge n^{-3}.
\end{split} \tag{7}
```

Fix any $`R<\infty`$. Almost surely, for every sufficiently large dyadic $`n`$, simultaneously for all $`\lambda`$, there is **at most one point** exceptional at either $`n`$ or $`2n`$ with this label and any $`|u|\le R`$.

Indeed each such point agrees with the candidate at all but $`O_\alpha(\log n)`$ of the first $`n`$ draws different from $`p`$, testing modulo each prime. Avoiding $`m`$ disagreeing draws in a subset at one scale has probability at most $`e^{-\alpha m}`$. Two such points would therefore agree with one another modulo a product of distinct primes of log at least $`L_n/16`$. The number of possible omission lists is $`\exp(O_\alpha((\log n)^2))`$. Conditional on a typical dictionary the expected number of ordered distinct pairs in $`[-R-B,R+B]\times p^{-K_{2n}}\mathbb Z_p`$ with this agreement is at most

```math
4(R+B)^2c^2p^2
\exp\big(6\epsilon L_{2n}+O_\alpha((\log n)^2)-L_n/16\big)
```

by the product pair intensity. This is summable, proving the assertion.

Moreover, if the same $`y`$ is exceptional infinitely often with candidate labels fixed at $`\lambda`$ and real coordinates approaching $`s`$, then $`s_y=s`$ by (7), and $`\lambda_y=\lambda`$. Indeed each fixed prime $`q\ne p`$ occurs with positive limiting frequency almost surely. The probability of using fewer than any fixed $`h`$ of these draws is exponentially small at fixed $`\alpha`$ by the same avoidance bound with $`n^h`$ choices of exceptions. Thus $`\lambda_y\equiv\lambda\bmod q^h`$ for every such prime and exponent.
