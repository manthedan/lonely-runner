# Repair by testing the first forced hit on each line

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Given the ordinary real, residue and polynomial data of an almost cover, some primitive line must contain a selected hit with conditional probability one. We use only the horizontal positions and marks where such certainty occurs. This gives a repair criterion allowing a tail without any finite positive moment.

## 1. Statement

Let $`V_N`$ consist of at most $`N`$ distinct positive integers. Assume almost coverage and tightness,

```math
\Pr_t(\|vt\|>1/N\ \text{for every }v\in V_N)\longrightarrow 0,
  \qquad
  \lim_{C\to\infty}\limsup_N |V_N\setminus[1,CN]|/N=0.
```

Here $`t`$ is uniform modulo one and the norm denotes distance to the nearest integer.

Use the [horizontal limits](../moment-repair/input.md#2-the-marking-input) of these lists along subsequences. Write

```math
d\sigma=dx\,dJ\,d\nu(z)
```

for Lebesgue measure on positive positions, additive Haar probability on the profinite integers and the one-variable coefficient probability. At a primitive root with horizontal data $`(x,J,z)`$, write $`H_{[m]}`$ for the conditional probability that none of its first $`m`$ multiples is selected. Put

```math
L(x,J,z)=\min\{m\ge1:H_{[m]}(x,J,z)=0\}
```

with $`\min\varnothing=\infty`$. This definition uses all the horizontal data and does not condition on a width or vertical coordinate. A finite value $`m`$ says that the first $`m`$ multiples together guarantee a selection. The selected index within this set can still be random.

For $`j\ge0`$ put $`S_j=[2^j,2^{j+1})`$. Divide the data with $`x\in S_j`$ and $`L<\infty`$ into $`j+1`$ classes according to

```math
k=\min(j,\lfloor\log_2 L\rfloor),\qquad 0\le k\le j.
```

Let $`B_{jk}`$ be their respective $`\sigma`$-measures. Consider the condition

```math
\sum_{j\ge0}\sum_{0\le k\le j}
\sqrt{2^{j-k} B_{jk}}<\infty. \tag{1}
```

**Theorem.** Suppose every subsequence admits a further subsequence and horizontal limits as above satisfying (1). Then for every $`T_N\to\infty`$ there are sets of positive integers $`W_N`$ with

```math
V_N\cap[1,NT_N]\subseteq W_N\subseteq[1,NT_N],\qquad
|W_N\mathbin{\triangle}V_N|=o(N),\qquad
\max_t\min_{w\in W_N}\|wt\|<1/N
```

for all sufficiently large $`N`$.

**Divisibility exception.** One may omit from $`B_{jk}`$ all data with $`d\mid J`$ for some $`d`$ in a countable set $`\mathcal D_j`$ of positive integers, provided

```math
\sum_{j\ge0}\sum_{d\in\mathcal D_j}
\sqrt{2^j/d}<\infty. \tag{2}
```

Here $`d\mid J`$ means $`J\in d\widehat{\mathbb Z}`$. This exception treats concentration on rare residue classes, even if the allowed positions fill the shell.

The [proof](proof.md) separates lines that stay within the original vertical window from lines whose first forced hit enters that window after the change of frame. The [estimate for newly entering hits](remote.md) needs only finite total mass. It also applies to ordinary selections without any certainty condition.

## 2. Comparing the conditions

If $`H_{[m]}>0`$ for every finite $`m`$ almost everywhere above some fixed position, (1) holds. For instance write $`G=1-H_{\{1\}}`$ for the conditional selection probability of the root. It suffices to have

```math
\sum_{j\ge0} 2^j
\operatorname*{ess\,sup}_{x\in S_j,J,z}G(x,J,z)<\infty.
```

Indeed the probability of any selection on the line is at most $`\sum_{a\ge1}G(ax,aJ,T_a z)`$, where $`T_a`$ denotes substitution of $`a`$ times the variable. Each substitution preserves null sets under preimage, and there are at most $`2^{j+1}`$ values of $`a`$ with $`ax\in S_j`$ for $`x\ge1`$. Thus the sum is less than one almost everywhere for large $`x`$. As a comparison of profile tests, placing constant $`G=2^{-j}/j^2`$ on $`S_j`$ for $`j\ge2`$ satisfies this sufficient condition while the marginal has no finite positive moment.

The [adaptive moment condition](../moment-repair/weighted.md) also implies (1). Write $`F(x)=\int G(x,J,z)\,dJ\,d\nu(z)`$ and $`\mu_i=\int_{S_i}x F(x)\,dx`$. For $`k<j`$ use

```math
1_{\{2^k\le L<2^{k+1}\}}
  \le \sum_{1\le a<2^{k+1}} G(ax,aJ,T_a z).
```

For $`k=j`$ the corresponding bound uses all $`a\ge1`$. Substitution of $`t=ax`$, $`I=aJ`$ cancels the real Jacobian against the profinite density factor $`a`$, leaving the indicator $`a\mid I`$, and $`T_a`$ preserves $`\nu`$. In $`2^h\le a<2^{h+1}`$ the new positions lie in $`S_{j+h}\cup S_{j+h+1}`$. Thus

```math
2^{j-k}B_{jk}\le
  2^{-k}\sum_{h\ge0}(\mu_{j+h}+\mu_{j+h+1}).
```

For $`k<j`$ one uses this sum only through $`h=k`$. Taking square roots and summing these terms costs at most a constant times
$`\sum_{k\ge0}2^{-k/2}(k+1)\sum_i\sqrt{\mu_i}`$.
The terms $`k=j`$ cost at most a constant times $`(\sum_i\mu_i)^{1/2}`$. Both are finite when $`\sum_i\sqrt{\mu_i}<\infty`$.

For an example of (2), suppose $`G(x,J,z)`$ for $`x\in S_\ell`$ is supported on $`p_\ell\mid J`$, with $`p_\ell`$ a prime comparable to $`2^{3\ell/2}`$ for $`\ell`$ large. At $`x\in S_j`$ for large $`j`$, finiteness of $`L`$ requires $`G(ax,aJ,T_a z)>0`$ for some $`a`$. Then $`ax\in S_\ell`$ with $`\ell\ge j`$ and $`a<2^{\ell+1-j}<p_\ell`$. Thus $`p_\ell\mid J`$ almost everywhere on this event. We can take $`\mathcal D_j=\{p_\ell:\ell\ge j\}`$ in (2), at cost $`O(2^{-j/4})`$ per shell. Even the full indicator $`G=1_{\{p_\ell\mid J\}}`$ on the high shells passes this test, while its contribution to $`2^j B_{j0}`$ before the exception grows like $`2^{j/2}`$. As above this compares hypotheses on profiles alone.

## 3. Checks

Run the illustrative [finite checks](check_remote.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_remote.py
```
