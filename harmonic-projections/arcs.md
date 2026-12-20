# Concentration on a short arc

[Main results and proof index](README.md)

## 1. Statement

Keep the parameters of [setup §3](setup.md#3-fixing-the-parameters). Let $`A`$ be any set from the cover in setup §1. We need the following uniform estimate at each integer $`1\le i\le d`$.

**Lemma.** For every $`U\subseteq A`$ with $`|U|\ge N X^{-3i}`$, the set of angles $`t`$ modulo one for which some arc of length $`1/X`$ contains the images $`tu`$ of at least a fraction $`X^{-\kappa/i}`$ of $`U`$ has measure at most

```math
N^{-1} X^{-10i-10}. \tag{13}
```

This holds for all sufficiently large $`N`$.

We argue by contradiction on any violating sequence. Put $`a=\kappa/i`$. Take the exceptional set of angles in the assertion and, at each such angle, choose a witnessing arc. The choice can be made measurable by using closed arcs starting at an image and ordering the possible starting labels. By averaging we can fix $`u_0\in U`$ and restrict to angles where $`t u_0`$ is in the chosen arc, keeping at least fraction $`X^{-a}`$ of their measure.

## 2. Choosing differences

Use the parameters

```math
R=\lceil 10/\beta\rceil,\qquad
q=\lfloor X^{1/2}\rfloor,\qquad Q=\lfloor X/(100R)\rfloor.
```

For a current tuple $`b_1,\ldots,b_j`$ of chosen differences $`u-u_0`$, where $`j\le R`$, put

```math
B_T=\{m_1 b_1+\cdots+m_j b_j:\ m_h\in\mathbb Z,\ |m_h|\le T\}
```

and start with the empty tuple giving $`B_T=\{0\}`$. At each step keep only angles where the image of the added label $`u`$ belongs to the chosen arc. We always choose from labels meeting this requirement at a fraction at least $`X^{-a}/2`$ of current angles.

There are at least $`|U|X^{-a}/2`$ such choices by averaging. At each remaining angle and each $`b\in B_Q`$ we have

```math
\|tb\|\le jQ/X\le1/100.
```

The exponential sum on $`B_Q`$ therefore has absolute value at least $`|B_Q|/2`$ there. Its square integral equals $`|B_Q|`$. By the measure retained so far,

```math
|B_Q|\le 4\cdot 2^j N X^{10i+10+(j+1)a}. \tag{14}
```

Continue to extend as long as some available choice increases $`|B_q|`$ by a factor greater than $`X^{1/4}`$. We must stop before $`j=R`$. Otherwise $`|B_q|>X^{R/4}\ge N^{5/2-o(1)}`$ whereas (14) gives $`|B_Q|\le N^{1+40\beta i+20a}`$ for large $`N`$, using (8). The latter exponent is less than two and $`Q\ge q`$.

At the stopping tuple, every available $`u`$ satisfies

```math
e(u-u_0)\in B_{2q}
  \quad\text{for some }1\le e\le2 X^{1/4}. \tag{15}
```

Indeed the translates of $`B_q`$ by the first $`\lfloor X^{1/4}\rfloor+1`$ nonnegative integer multiples of its difference cannot be disjoint. Fix an $`e`$ occurring for at least $`N X^{-3i-1}`$ distinct labels by the number of choices. In particular

```math
|B_{2q}|\ge N X^{-3i-1}. \tag{16}
```

This rules out the empty tuple. Every selected difference is nonzero by the strict increase.
