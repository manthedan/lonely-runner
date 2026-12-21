# Separating the large Fourier values in a strip sum

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A harmonic sum of a Fourier transform on the two-torus has few large values if the transform is uniformly small, by [the strip estimate](../power-strips/README.md). Here we allow an arbitrary transform coming from a bounded selection in a box. We show that after removing a small number of cells, each of frequency width one over the corresponding side of the box, the remaining sum satisfies a power bound of the same form. The large cells can then be treated individually by [the shifted sampling estimate](../shifted-strips/README.md).

## 1. The result

Fix $`\epsilon>0`$ and let $`H\to\infty`$. Write $`L=(L_1,L_2)`$, $`\|Lx\|=\max_i L_i|x_i|`$, using distance modulo one on torus coordinates. Take

```math
L_i\ge H^{1+\epsilon},\qquad N=L_1 L_2,\qquad N\le H^C
```

for some fixed $`C`$. With $`e(t)=\exp(2\pi i t)`$, let

```math
F(v)=\frac1N\sum_{j} b_j e(j\cdot v),\qquad
j\in\mathbb Z^2,\quad (j_1,j_2)=1,\quad |j_i|\le L_i,\quad |b_j|\le1.
```

Use $`v`$ uniform on $`\mathbb T^2`$ or $`v=st`$ with $`t`$ uniform on $`\mathbb T`$ and $`s`$ a primitive integer vector with $`\max_i |s_i|L_i\asymp NH`$. Write $`\lesssim`$ for upper bounds allowing a factor $`H^{o(1)}`$.

Take a smooth nonnegative partition of unity on cells of bounded scaled diameter, with bounded overlap and centers on a regular grid of spacings comparable to $`1/L_i`$. Require uniformly bounded derivatives of each fixed order in scaled coordinates $`L_i v_i`$. For instance use translates of a smooth bump positive on a unit box and supported on twice that box, at grid spacing $`1/\lceil L_i\rceil`$, dividing by their sum.

Sum the partition functions of all cells whose supports meet $`\{|F|>H^{-\xi}\}`$ to form $`\chi`$. Put

```math
F_+=\chi F,\qquad F_-=F-F_+.
```

**Theorem 1.** For every sufficiently small fixed $`\xi>0`$ there is a $`c>0`$ such that the following holds. The cutoff $`\chi`$ uses $`O(H^{2\xi})`$ cells. Take $`1\le h\le H^{1+o(1)}`$ and any smooth $`\psi`$ supported on $`[1,2]`$ with $`H^{o(1)}`$ bounds for every fixed derivative including order zero. Then in either law

```math
\Pr\left\{\left|\sum_m\psi(m/h) F_-(mv)\right|> H^{-c}\right\}
  \ll \frac hN H^{-c}. \tag{1}
```

The same holds on fixed positive or negative bands away from zero by smooth splitting, scaling and reflection. A bounded scale $`h`$ is immediate from the supremum of $`F_-`$. The assertion is uniform along sequences, so at a fixed $`h`$ one may exclude the exceptional events for all positive integer divisors of the harmonic index used as follows. In the sum take only $`m`$ divisible by $`d`$, $`1\le d\le h`$. Apply (1) at $`dv`$ and scale $`h/d`$, then sum the costs using $`\sum_{d\le h}1/d\ll 1+\log h`$. This gives the simultaneous assertion with a smaller power.

The theorem does not use a bound for the absolute sum over all harmonics at full length. On a short band an absolute estimate will suffice.

## 2. Proof guide

* [Counting reduced ratios](ratios.md) controls the absolute sum for short bands. It also controls the derivatives of the removed cells on the winding.
* [Conditioning at a large divisor](contacts.md) bounds the probability that a lifted argument enters one of the removed cells. This is where a bound uniform over arbitrary translates is needed.
* [The harmonic estimate](estimate.md) combines this with the full-conductor inequality for the original transform. The parent sums and discarded harmonics allow an extra loss at a fixed small power. We finish by moving the winding through a small transverse interval.

## 3. Finite checks

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests count generators at 1,240 torsion points and check 17,826 pairs in cyclic groups. They also verify 53,428 conditional lift counts with 12,565 contacts, 270,725 branch calculations, 2,201 tests of the parent decomposition and 64,368 divisor splits. These are finite checks of identities used in the estimates.

OpenAI Codex and collaborating AI agents developed the arguments and checks under human direction. The short-band proof uses a collaborating agent's count of reduced ratios. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
