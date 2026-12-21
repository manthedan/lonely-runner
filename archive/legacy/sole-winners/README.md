# A grid carrying many sole winners

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds. For uniform time $`t`$ modulo one, use

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V),\qquad
H(v,w)=\max(v,w)/\gcd(v,w).
```

The speeds almost cover if $`p_N(V)\to0`$. At each center $`n/v`$ elect the least speed with that center. The elected interval is the largest at the center. A sole winner means there is exactly one **active elected interval** in the entire list. Other speeds can still hit at that same center.

Write

```math
\begin{aligned}
  q_v&=\frac N2\Pr(v\text{ is the sole winner}),\qquad
    d[L]=\{di:1\le i\le L,\ i\in\mathbb Z\},\\
  D_\xi(V)&=\left\{v\in V:
    \#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\}\ge N^{1-\xi}\right\}.
\end{aligned}
```

Here $`d`$ is a positive integer. Let $`E(V)`$ count the ordered additive quadruples $`v_1+v_2=v_3+v_4`$ in $`V`$. Fix the exponent $`2.70<\beta<2.702`$ of [Residual grid](../residual-grid/README.md#1-statements).

## 1. Statements

**Theorem 1.** For each fixed $`C>0`$ there are $`c,\xi>0`$ such that for all sufficiently large $`N`$, if

```math
V\subseteq [1,N^C],\qquad
E(V)\le c N^3,\qquad p_N(V)<c,
```

then some $`d[N^\beta]`$ contains at least $`cN`$ distinct $`v\in V\setminus D_\xi(V)`$ with $`q_v\ge c`$.

In particular these labels each supply at least $`2c/N`$ of sole wins, in the original list. For arbitrary heights, an almost cover of energy $`o(N^3)`$ has an almost-covering sublist enjoying this conclusion, with the degrees still computed in the original list. The sole wins in this version are tested in the sublist.

**Theorem 2.** Apply the [minimal-prefix and presentation reduction](../raw-common/README.md#1-criterion) at polynomial height, writing $`V=W\sqcup G`$ for the pruned sparse list and the one-dimensional classes, with the further assumption that the higher-dimensional classes have total size $`o(N)`$ and have been discarded. Suppose the limiting probability of a hit from $`G`$ is below one. Then on this reduced list the same conclusion holds for some $`c,\xi>0`$, with all the labels supplied by $`W`$ and all certified times missed by $`G`$.

The restriction to no significant higher-dimensional classes is important in our argument. With arbitrary classes [the residual grid theorem](../residual-grid/README.md) gives a grid contributing to coverage on actual gaps. Its conclusion does not require sole wins. We do not prove single-grid concentration for general almost covers.

## 2. The effect of erasing speeds

For the labels supplied by either theorem, erase any subset $`S`$ and ask for times with no active retained winner, using the same election. The measure of these times is at least $`2c|S|/N`$. At every erased speed the conditional hit rate is at least the raw rate $`2/N`$ times

```math
\frac{c}{2|S|/N+p_N(V)}.
```

This holds simultaneously for every nonempty $`S`$. For small linear fractions erased, nearly all such times have exactly one active winner. See [the estimates](extract.md#3-simultaneous-amplification) for the error terms and scope.

## 3. Proof

Suppose the conclusion fails. We separate the sparse labels into a part $`A`$ where two cubic estimates are available and a part $`B`$ whose sole-winner probability tends to zero.

* [Grid extraction](extract.md) gives the partition by using both short grids and grids of length $`N^\beta`$. It also proves the arbitrary-height and amplification assertions.
* [Arithmetic inputs](inputs.md) supplies the pair laws and two upper bounds for the counts $`X`$ on $`A`$ and $`Y`$ on $`B`$. The cubic estimates are for three $`A`$ positions and two $`A`$ positions with one $`B`$ position. No upper bound on the third moment of $`Y`$ is needed.
* [The integer inequalities](pressure.md) force the raw mass $`2|B|/N`$ to be small under the no-sole assumption.
* [The common interval estimate](mesh.md) absorbs this remaining mass into a displacement. An initial absence of $`A`$ outside $`G`$ requires two hits from $`B`$. A final departure of $`A`$ may be met by a hit from $`B`$. These two costs complete a square with the usual arrival estimate.
* [Rational checks](checks.md) establish the polynomial signs. Run [check.py](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
