# From the frequency estimates to the mixed moment

[Theorem](README.md) · [Incidence](incidence.md) · [Rows](rows.md) · [Insertions](early.md)

## 1. A finite expansion on each piece

Use the right vector $`f_{\mathrm{new}}`$ from [Input](input.md) and
the left vector $`g^{(L)}`$ from
[Incidence §3](incidence.md#3-lowering-operations-in-the-original-space).
As there take $`1_{\mathcal U_B}`$ on the horizontal indices and
work on each piece $`G`$ of this event, in the coordinates of (9).
Use the inner product linear on the first argument.

For any product or difference $`T(w)`$ from (24) write its finite
expansion at the output frequency $`\tau`$ as

```math
T(w)g^{(L)}=\sum_D c_D e^{i(\tau-w)\log a_D}\, L_D g^{(L)}.
```

For an input $`h`$ in the right interval define the corresponding
form

```math
\mathcal B(T;h,g^{(L)})=
  \sum_D c_D
\langle C D_{1/a_D} h,\ D_{1/a_D} L_D g^{(L)}\rangle,
  \qquad D_{1/a} h(\sigma)=e^{i\sigma\log a}h(\sigma). \tag{25}
```

The $`c_D`$ are real. They are zero outside the subsets in the
product or difference, and the nonzero ones are
$`a_D^{-1/2}\prod_{p\in D}(-v_{i(p)})`$ with $`p\in G_{i(p)}`$.
Thus $`D_{1/a}`$ in (25) acts at the frequency of the input
on which it is used. It represents the simultaneous normalized
real dilation of both the sparse and structural coordinates
on that side. In particular coefficient one at the empty set
gives the original pairing.

For the completed product use mesh $`i=L`$ and for $`T_i`$ use
mesh $`i`$. With $`h=f_{\mathrm{new}}`$, write $`h_J`$ for its part in
a mesh interval $`J`$. This part may involve many finer intervals.
Let $`P_J`$ be the cutoff used for (20) or (23), respectively.
Then $`P_J h_J=h_J`$ and $`P_J`$ commutes with $`C`$ and all frequency
multipliers. By the Cauchy formula the contribution of $`h_J`$
to (25) is

```math
\int_0^{2\pi}
  \left\langle C
  \left[\frac{h_J(\sigma)}
  {1-(\sigma-c_J)e^{i\theta}/d_i}\right],
\ P_J T(c_J+d_i e^{i\theta})g^{(L)}
\right\rangle\,\frac{d\theta}{2\pi}. \tag{26}
```

Indeed on each monomial conjugation of the second entry gives
$`e^{-i\tau\log a_D}`$ times the analytic function
$`e^{i w\log a_D}`$ evaluated at $`w=c_J+d_i e^{-i\theta}`$.
The Cauchy integral transfers its value at $`\sigma`$ to the
input. The denominator in (26) is bounded below by $`1/2`$ in
absolute value. No commutation with frequency projections is used.


Take absolute values after summing over $`J`$ and apply Cauchy.
The first entries in (26) have sum of squared norms at most
$`4\|h\|^2`$ on this piece, by contractivity and orthogonality
before applying $`C`$. For the second entries use (20) or (23),
integrated in $`\tau`$ and including the base factors. The bound
is the indicated scalar times the squared norm of $`g^{(L)}`$ on
the piece. All estimates are uniform in $`\theta`$. Sum over pieces
by Cauchy again.

Writing $`\mathcal B`$ also for the sum over pieces, (20) gives
$`\mathcal B(J_{\le L};f_{\mathrm{new}},g^{(L)})\to0`$ as $`L\to\infty`$
at fixed $`B`$. By (23), the total absolute contribution of $`T_i`$
for $`i>2B`$ is $`O(\sum_{i>2B}e^{-\eta i/2})`$. Consequently (24)
gives

```math
\lim_{B\to\infty}\limsup_{L\to\infty}
|\mathcal B(J_{\le 2B};f_{\mathrm{new}},g^{(L)})|=0. \tag{27}
```

## 2. The early product

The form in (27) uses only primes through stage $`2B`$.
For any of the left vectors $`g^{(L)},g^{(2B)}`$ or their difference
write $`g'`$ for that vector. Uniformly on each piece,

```math
\begin{split}
\sum_D |c_D|\,\|L_D g'\|
&\le
  \left(\prod_{p:\ i(p)\le 2B}(1+\lambda/p)\right)^{1/2}
  \left(\sum_D\lambda^{|D|}\|L_Dg'\|^2\right)^{1/2}\\
&\le e^{C_K\lambda B}\|g'\|.
\end{split} \tag{28}
```

Here only subsets of the early primes in $`G`$ are used.
For the second factor use the support bound, since $`L_D`$ is
isometric on its initial subspace and a pattern of positive
indices can contribute only for subsets of its at most $`2KB`$
positions. Thus this factor costs at most $`(1+\lambda)^{KB}`$
times the norm. The first factor uses (8).
The same bound for the norm of (25) follows on summing the
pieces.

Now fix $`\lambda`$ so small that $`C_K\lambda<\gamma/2`$
with $`\gamma`$ from (19). This is possible by the uniformity
in that estimate. Replace $`g^{(L)}`$ by $`g^{(2B)}`$ using (10),
then $`f_{\mathrm{new}}`$ by $`f_{\mathrm{term}}`$ using (19).
The cost tends to zero with $`B`$ by (28).


In this last form we may return to the original coordinates.
In fact all left entries with $`t(p)\le2B`$ on $`D`$ are the tests
of Incidence §3 including ordinary integral vertical indicators
at all active primes, and $`D_{1/a_D}`$ commutes with the finite
coordinate changes. Thus, when $`D`$ is fixed, summing the piece
restrictions simply imposes

```math
u\in\mathcal U_B,\qquad
v_p\in\mathbb Z_p^\times\quad (p\in D). \tag{29}
```

There are no further restrictions involving the primes after
stage $`2B`$. The sum now tests $`f_{\mathrm{term}}`$ against a fixed
vector of the original space at this $`B`$. Apply (18) and then
(27), dividing by the fixed $`\beta>0`$. This proves

```math
\mathcal B(J_{\le 2B};1_{\mathcal U_B}f,g^{(2B)})
  \longrightarrow 0\qquad(B\to\infty).
\tag{30}
```

Only the original, unmodified right input occurs here.
The limiting order in this step allows all the large-prime
corrections to use (23) with a modified input while the remaining
terms can be estimated on actual sparse counts.

## 3. Conclusion

By [the early insertion estimate](early.md) the contribution of
the nonempty $`D`$ in (30) tends to zero. The empty set term tends
to $`\langle C f,g\rangle`$ by (10) and the estimate for
$`\mathcal U_B^c`$ in Incidence. This proves (6).

The [real dilation and final passage](../prime-levels/README.md#3-proof)
now give (3). In fact (6) gives simultaneous real dilation
invariance on the original rectangle tests and the physical
size bound makes the dilated pairing tend to zero. In the
defining incidence form the conditional first moments with a
line color remove all single terms and the common-center
subtraction leaves the ordered pair on distinct centers.
Use linearity in the selection, fixed mesh approximation of the
intervals and the same structural election argument as in the
cited passage. The conditional $`L^1`$ change in the pair due to
the sparse deletion in (4) is $`O(\sqrt\delta)`$ before integrating
against the ordinary enclosing progression count. Sending
$`\delta`$ to zero proves the theorem with (2) and in approximation.
