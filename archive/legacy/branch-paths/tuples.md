# Lifting tuples of branches

[Main results and proof index](README.md)

[Candidate fractions](branches.md) · [Fine paths](fine.md)

We continue the proof of Lemma 4, adapting
[the common preimage construction](../fixed-margin/lifts.md).
The cost of prime powers shared between labels is allowed explicitly.

## 1. A common preimage

At a tuple counted by (7) write

```math
\mathbf p=(p_i)_i,\qquad
\Sigma=\prod_{i=1}^k p_i,\quad R_i=\Sigma/p_i,\qquad
\widetilde X=P^k Y.
```

At each prime dividing $`\Sigma`$ select the first index of maximum
valuation. Choose the least $`j\ge0`$ agreeing with $`I_i`$ modulo
the full prime power in $`p_i`$ for every prime selecting $`i`$.
The Chinese remainder theorem gives
$`j<\operatorname{lcm}(p_1,\ldots,p_k)\le\Sigma`$.
Set $`\mathbf w=(w_i)_i`$, $`w_i=(j-I_i)/p_i\bmod1`$.
Then

```math
\operatorname{den}(w_i)\le\prod_{h\ne i}\gcd(p_h,p_i)
  \le P^{2k\sigma},\qquad
  \frac{\Sigma}{\operatorname{lcm}(p_1,\ldots,p_k)}
  \le P^{k^2\sigma}.
```

Indeed every omitted prime power divides some other $`p_h`$,
and the second ratio divides the product of all pairwise gcds.
For

```math
u=(y+j)/\Sigma \quad\text{we have}\quad
x_i=R_i u-w_i+O(N^{o(1)}/X)\pmod1. \tag{8}
```

For each fixed $`(\mathbf p,\mathbf w)`$ use two partitions into
equal cells of widths comparable to $`1/\widetilde X`$ and
$`P/\widetilde X`$. A tuple gives an edge labeled $`q`$ from the
left cell of $`u`$ to the right cell of $`qu`$. At each left cell and
label there are $`\lesssim1`$ such tuples. Indeed $`y=\Sigma u\bmod1`$
is determined up to $`\lesssim1`$ choices by spacing and so are all
$`x_i`$ by (8). Conversely, at fixed $`y`$ there are
$`\lesssim\lambda^k`$ left cells in use. Each $`p_i,y`$ leaves
$`\lesssim\lambda`$ choices for $`x_i`$ by (4), and $`j`$ was chosen
deterministically from these edges. There are thus at most
$`\lesssim K P^{k\sigma}`$ occupied left cells per $`(\mathbf p,\mathbf w)`$.

## 2. Counting right cells

Sum the counts of occupied right cells over $`(\mathbf p,\mathbf w)`$.
For each cell take a contributing tuple, the cell $`z`$ containing
$`q y`$ from [§3](branches.md#3-adding-a-label) and the bins
$`b_i`$ of $`q x_i`$. Writing $`v=q u\bmod1`$, we have modulo one

```math
\Sigma v=q y,\qquad
R_i v=b_i+q w_i+O(N^{o(1)}/Y).
```

Each $`(p_i,b_i)`$ is counted by $`A_z`$. The possible choices for
all these pairs are thus at most $`A_z^k`$, and there are
$`\lesssim P^{6k^2\sigma}`$ choices for
$`(\mathbf w,q\mathbf w)`$, by the denominator bound on each
coordinate. Products $`q w_i`$ are used modulo one.

For these data
$`v=(z+j')/\Sigma+O(N^{o(1)}P/\widetilde X)`$ for some integer
$`j'`$ modulo $`\Sigma`$. Each $`R_i v`$ determines $`j'`$ modulo $`p_i`$,
since after multiplying by $`p_i`$ the combined error is
$`\lesssim P/Y`$, saving a power. Thus $`\lesssim P^{k^2\sigma}`$
right cells suffice per choice of these data. Summing gives
the upper bound

```math
\begin{aligned}
  P^{7k^2\sigma}
    \sum_{A_z\le P^{1+5\sigma}} A_z^k
  &\lesssim K P^{k+(7k^2+5k)\sigma}
\end{aligned}
```

up to subpowers, since $`\sum_z A_z\lesssim KP`$.

Discard $`(\mathbf p,\mathbf w)`$ with more than $`KP^\delta`$
occupied right cells. Per discarded choice the left cell bound
allows $`\lesssim KP^{1+k\sigma}`$ tuples. Hence we lose at most

```math
\lesssim K P^{k+1+(7k^2+6k)\sigma-\delta}
```

tuples, a power saving against (7) as $`\delta=10k^2\sigma`$.
There are $`\lesssim P^{k+4k^2\sigma}`$ remaining choices of
$`(\mathbf p,\mathbf w)`$ by the bounds in §1. Fix one giving
$`\gtrsim KP^{1-\delta/2}`$ edges, keeping only one tuple per left
cell and label. This is possible since
$`(4k^2+2)\sigma<\delta/2`$. Both vertex sets have size
$`\lesssim KP^\delta`$, the left set even $`\lesssim KP^{k\sigma}`$.
