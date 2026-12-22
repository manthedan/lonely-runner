# Wave 62H — Short relations and a finite decision at each modulus

Step 1 [definitions]. Fix even \(q\ge6\), \(k=q-1\), positive speeds \(v_i\equiv i\pmod q\) for \(1\le i\le k\).
Write \(L=\max_t\min_i\|v_it+\alpha_i\|\), with distance to integers. Failure means \(L<1/q\).
For E1–E4 put \(q=md\). In order, the tuples (modulus factor, two mover slots divided by \(d\), two centers multiplied by \(m\)) are
\[
 (4,2,\pm1,2,2),\quad (4,1,3,s,s),\quad (6,1,5,s,s),\quad (6,2h,g,2rh,-rg)
\]
with signs \(s,h,g,r\in\{1,-1\}\), slots read modulo \(m\). Starts are within \(1/q\) of centers (strictly for the open boxes), zero elsewhere.

## THM_W62H_PIVOT

Step 2 [uses 1]. Set \(e=1/(8q^2),\ N=(16q)^6,\ T=qN\). Let \(E\) be the real common kernel of all integral relations
\(b\cdot v=0,\ |b|_\infty\le T\). Every \(y\in E\) is approximated modulo one within \(e\) in every coordinate by some \(tv\).
Indeed integrate over unit time the product over coordinates of
\[
 K(tv_i-y_i),\qquad K(x)=\left|N^{-1}\sum_{j=0}^{N-1}\exp(2\pi\mathrm i jx)\right|^{2q}.
\]
The coefficients are nonnegative, supported in \([-T,T]\), with constant at least \(1/T\) by Cauchy–Schwarz on the distribution of a sum of \(q\) uniform digits.
Surviving frequencies have phase one, giving integral at least \(T^{-k}\). One miss bounds the product by \((1/(2Ne))^{2q}<T^{-k}\) by the geometric sum.

Step 3 [uses 2, THM_VOLUME_ANCHOR]. Restrict coordinate functionals to \(E\) as rows \(a_i\) in a basis. All are nonzero since \(v\in E\).
Call a maximal parallel class of size at least \(q/2\) large. Without one, every nonempty sublist \(S\) satisfies
\(c|S|<\operatorname{rank}S\) for \(c=2/q+4e\), by checking rank one and rank at least two.
Thus THM_VOLUME_ANCHOR gives avoidance of width \(c\) on this torus for all starts. For completeness we reproduce its existence argument.
Choose an integral basis of the rational space as real coordinates, so integer changes of parameters preserve phases.
Minimize \(\log\det Q-c\sum_i t_i\) for \(t_i\ge0,\ Q=\sum_i\exp(t_i)a_i^Ta_i\).
Cauchy–Binet bounds the log determinant below by a constant plus the largest basis weight, equal by greedy selection to the integral from zero of the rank of \(\{i:t_i>u\}\) in \(u\).
Thus the objective grows at least as a positive multiple of \(\max t_i\) minus a constant. At a minimum \(w_i=\exp(t_i)\) satisfy \(w_i a_iQ^{-1}a_i^T\ge c\) by differentiation.

Step 4 [uses 3]. Minimize \(\sum_i w_i(a_ix+\alpha_i-n_i-1/2)^2\) over real \(x\) and integer labels. A minimum exists by periodicity after minimizing labels, since \(E\) has a rational basis, which we use.
If residual \(u_i\) occurs, changing label \(i\) by \(\pm1\) and reoptimizing \(x\) changes the minimum for those labels by
\(w_i(1\mp2u_i)-w_i^2a_iQ^{-1}a_i^T\) by completing the square. Thus \(1/2-|u_i|\ge c/2\).
Step 2 gives \(L>1/q+e\) for **all starts**.

Step 5 [uses 2–4]. For a large class \(F\), any point of \(E\) clearing \(c/2\) on \(F\) suffices.
Vary it along the kernel of one class row. Each outsider is nonconstant there, hence uniform modulo one under independent uniform coefficients on an integral basis of the real kernel inside \(E\).
Their total forbidden width is \(c(k-|F|)<1\). Apply Step 2. Consequently for \(q\ge18\) and closed exceptional boxes, \(L\le1/q+e\) requires the unique large class to meet every following indicated set of slots.
At time \(j/q\), the listed slots are the only possible losses at \(c/2\).
- E1 uses \(j=4,2\) giving respectively the stationary quarter and the moving quarter, as singletons.
- E2 uses \(j=2\) giving \(\{q/2\}\).
- E3 uses \(j=2,3\) giving \(\{q/2\},\{q/3,2q/3\}\).
- E4 uses \(j=-2r,3\) giving \(\{q/2\}\) and the stationary third alone.
Indeed nonzero stationary residues after multiplication are at least two units away, and unlisted mover centers after translation are at distance at least \(1/6\) by substitution.

Step 6 [uses 2–5]. Moreover \(\max_{i\in F}v_i/\gcd(v_i:i\in F)\le B=k!T^k\).
Take independent defining relations of rank \(l\) and pivot on a nonsingular minor of order \(l\). Setting one free coordinate to its determinant and the others to zero gives spanning integer vectors by Cramer, bounded by \(B\) (use coordinate vectors at rank zero).
One is nonzero on the class, hence proportional there to the speed vector. This proves the bound.
In particular absence of such a bounded sublist of size \(q/2\) gives all-start survival, and for exceptional boxes one may require the indicated slots on the large sublist.

## Simultaneous obstructions inside the all-start regime

Step 7 [uses 2–4]. We combine the constructions of Waves 58E and 60D, giving the arguments here. Take prime \(d\ge31\) and positive signs in Step 1.
Put \(M=\operatorname{lcm}(1,\ldots,d-1), R=qM\). Prescribe speeds modulo \(R\). At slots divisible by \(d\) take their indices except replace by \(3q/4\) in E1, \(3q/2\) in E2, and both \(2q/3,5q/2\) in E3–E4, each in its own slot.
At other slots take \(i\bmod d\) and \(j\bmod mM\) by CRT with \(1\le j\le m, j\equiv i\pmod m\), except prescribe \(mM\) in its own slot. Keep speed 1.

Step 8 [uses 7]. All \(a/(bq)\) with \(1\le b<d\) fail throughout the open boxes. At \(b=1\) a unit hits a mover center at zero. A nonunit gives a stationary zero unless the gcd is two in E1, then the quarter mover loses.
Reduce to \(2\le b<d,\gcd(a,b)=1\). If \(d\mid a\) use the \(mM\) slot. For \(f=\gcd(a,m)\ge b\) the triples \((m,f,b)\) are \((4,4,3),(6,3,2),(6,6,5)\), killed by the indicated replacements.
Otherwise \(0,a,\ldots,(m-1)a\) modulo \(mb\) are distinct with average gap \(b\), and equality of all gaps would give \(b\mid a\).
Thus \(ja\equiv u\bmod mb\) for \(1\le j<m,\ 0<|u|<b\). Take slot \(u/a\bmod d, j\bmod m\). Its speed times \(a\) is \(u\bmod bq\) by CRT, a strict stationary loss.

Step 9 [uses 7]. Set \(D=m-1,\ \eta=q^{-16}\). Choose the speeds divisible by \(d\) by adding the same \(10q^2R/\eta\) to their representatives of Step 7. Let \(z\) be the least stationary one.
Give every other slot \(jd+a\bmod q\), \(1\le j\le m, 1\le a<d\), layer \(J=j\), except speed 1 gets zero. Give the multiples layer one.
For nonmultiples other than speed 1 take the prescribed representative in \([jz+2RjP,jz+2RjP+R)\) for ranks \(|P|\le2d\) specified below.
Then \(|v_i/z-J_i|\le\eta/q\). Every short relation of Step 2 kills \(J\) by integrality and \(T\eta<1\).
Parallel rows must have the same \(J_i/v_i\), occurring at most \(m\) times by distinctness. Step 4 applies.

Step 10 [uses 9]. At \(t=r'/d+x/(qz)\), we force strict stationary failure for all integers \(r'\) and \(|x|\le(q-2)/D\).
Reflect to \(x\ge0\). Speed 1 kills \(d\mid r'\), and \(z\) kills \(x<1\). In units of \(1/q\), layer \(j\le D\) gives \(mr'a+jx\) up to \(\eta\).
For every multiple \(mk\) with \(d\nmid k\) use \(a=-k/r'\bmod d\). The nominal phases \(jx\) for \(1\le j\le D\) already lie in \([1,q-2]\), at distance at least one from zero and \(q\).
Thus survival forces gaps at least \(1-\eta\) among \(0,x,\ldots,Dx\) modulo \(m\). Summing gaps in both directions gives \(|x-h|\le D\eta\) for an integer \(1\le h\le\lfloor(q-2)/D\rfloor\).
It is a unit modulo \(m\), else some multiple through \(D\) comes within \(D^2\eta\) of zero. Layer \(m\) forces \(r'=-h\bmod d\) unless \(h=d\), by its missing slot.

Step 11 [uses 10]. Write \(h=mk+s\) with \(s=\pm1\), put \(a=-k/r', b=-(h-k)/r'\bmod d\). Here \(0\le k<d, 0<h-k<d\).
Let \(A_a=v_{1,a}/z\), \(A_0=1\) from \(z\), and \(C_b=v_{D,b}/(Dz)\) in layer notation.
The two residuals are \(s+A_ax-h,-s+D(C_bx-h)\), within \(D^2\eta+\eta<1\) of their signs. Survival needs \(s(A_a-C_b)\ge0\).
Orient the ranks to force \(s(A_a-C_b)<0\) for each possibility. For \(h\ne d\), \(a+b=1, ma=1-s/h\bmod d\).
Opposite orders on the same edge would require two such integers summing to a multiple of \(q\), impossible by size. For \(h=d\), \(a+b=0\) with one sign.
The edges lie on the path \(A_0,C_1,A_{-1},C_2,A_{-2},\ldots,C_{d-1},A_1\).
Use topological ranks minus the rank of \(A_0\), zero elsewhere. Step 9 realizes them since rounding costs less than \(R\). This completes THM_W62H_PIVOT.

## THM_W62H_FINITE

Step 12 [uses 6]. For fixed \(q\) we decide existence of failure over **all lifts** and independent rational intervals of starts (points and open ends allowed). Work with strict covers of \([0,1]\) by open bad arcs.
It suffices to try at least \(q/2\) fixed speeds bounded by \(qB(q^2)^k\).
Indeed begin with \(F\) of Step 6 and current gcd \(G\). Adjoin any outsider with \(G/\gcd(G,v_i)\le q^2\), updating the gcd, until none remains.
At any time clearing the enlarged list, translate by uniform multiples of \(1/G\). Each outsider loses at most \(2/q+1/q^2\) in probability, with total below one.
Thus failure already holds on the enlarged list. Multiply that list by \(s/G\), \(1\le s\le q, s\equiv G\pmod q\), preserving slots and failure by time scaling. Pad freely. The initial class now satisfies the bound by at most \(k\) gcd drops.

Step 13 [uses 12]. The remaining \(n<q/2\) rows have positive integer frequencies in specified progressions. We give the finite recursion including its auxiliary real problem.
In that problem variables \(z\) obey rational homogeneous linear constraints (strict or weak, including equalities). Finitely many closed intervals \([L_j(z),U_j(z)]\) with rational linear endpoints ordered by the constraints must each be covered.
On interval \(j\) row \(i\) of period \(p_i>0\) covers at
\[
 \left\|t/p_i+c_{ij}+A_{ij}\theta_i+\alpha_i\right\|<1/q .
\]
Here \(c_{ij}\) is rational, \(A_{ij}\) an integral row, \(\theta_i\) an unrestricted vector modulo one shared across targets of this row, and \(\alpha_i\) in its independent bounded rational interval.
The initial problem has one fixed target, no extra offsets, and integer frequencies instead of free reciprocal periods. Its fixed speeds are treated as slow below.

Step 14 [uses 13]. For the real problem normalize \(\max(|z|_\infty,\max_i p_i)=1\) by common scaling of time, periods and variables. Branch on a signed coordinate equal to one or a period equal to one, making that row slow.
With no rows left simply test whether there are no targets and the constraints are feasible. In either problem, slow rows have fixed integer speed or a period bounded below by a positive rational and above by one.
Over the bounded target range only finitely many bad intervals of each slow row matter. Endpoints are rational affine in the base variables \(X\) consisting of any target variables, slow periods and slow offsets multiplied by their periods (including starts).
Use representatives in \([0,1]\) for free offsets. All bounds are linear. Split by all endpoint orders including ties, also splitting weak constraints into strict inequalities or equalities.

Step 15 [uses 14]. On each nonempty relatively open cell the uncovered parts are a fixed list of closed gaps with affine endpoints, including isolated points. With no gaps accept, with gaps and no remaining rows reject.
For \(b\) remaining rows of periods at most \(P\), covering a gap of length \(l\) requires
\[
 (1-2b/q)l\le 2bP/q
\]
by whole periods and a remainder. Minimize the maximum gap length on the compact cell closure by rational linear programming.
If positive, this bounds some remaining period below by a computable positive rational. Branch over such a row, make it slow (enumerate bounded integer speeds in the initial problem), and repeat Steps 14–15 retaining old constraints.
Equivalently one may minimize the mean length instead since the zero face is the same and the maximum dominates the mean.
In the zero-minimum branch we will prove that existence is equivalent to existence with arbitrarily small remaining periods.

Step 16 [uses 15]. When the minimum is zero let \(F_0\) be the face of the closure with all lengths zero. Write its affine hull as \(X_0(u)\) with rational coefficients in free real parameters.
Each gap collapses there at \(t_j(u)=a_j+\sum_h b_{jh}u_h\) with integral \(b_{jh}\) after rescaling parameters and rational \(a_j\). Take \(D\) clearing all constant denominators.
Form a new real problem for the remaining rows. Its variables \(z'\) are increments of \(X\), subject to the homogeneous parts of every cell constraint tight throughout \(F_0\), with the original strictness.
If orders were encoded only as needed, retain active weak inequalities as weak. In particular the inherited ordering of each endpoint pair persists.
Use as targets the linear parts of the two gap endpoints applied to \(z'\), retaining the old parent target's row data for each gap.

Step 17 [uses 16]. Append to each row's free offsets a vector with coefficient row \((b_{jh})_h\) on gap \(j\).
For integer frequencies also branch per row on a residue \(s_i\bmod D\) compatible with its progression, adding \(s_i a_j\) to its constant.
For real frequencies instead append one further free offset with coefficient \(Da_j\).
Necessity is exact. Subtract any relative interior point \(X_0(u)\) from the original base variables. Translate each gap by \(-t_j(u)\), keeping periods. The new offsets are \(u_h/p_i\) and, in the real case, \(1/(Dp_i)\), modulo one.

Step 18 [uses 17]. Conversely fix a strict covering solution of this child. Choose a relative interior point with \(1,u_1,\ldots\) rationally independent by avoiding countably many proper hyperplanes.
Then \(X=X_0(u)+\lambda z'\) belongs to the original cell for all sufficiently small positive \(\lambda\). Each gap is its base point plus \(\lambda\) times its child interval.
For each child period \(p_i\) choose parent frequency \(f_i\) near \(1/(\lambda p_i)\) with relative error tending to zero, meeting the progression and residue if integral, so \(f_i u_h\) and, when real, \(f_i/D\) approach the appended offsets modulo one.
Indeed the integer progression averages every nonconstant character of the first vector to zero by a geometric sum. For real frequencies average the joint vector by integration, again with nonzero frequency.
Both limits are uniform in the starting point of long intervals. Thus every open box is visited, by testing a continuous nonnegative bump of positive integral inside it, uniformly approximated by trigonometric polynomials (convolve with products of the normalized squared geometric sums of Step 2 of increasing length, whose mass outside every neighborhood tends to zero).
Take intervals of length \(\lambda^{-1/2}\) starting at the prescribed frequencies. Keep the old offsets and starts. On the rescaled compact gaps the phases converge uniformly modulo one to the child's phases.
Strict open coverage has positive margin by compactness, even for a singleton. Thus the parent accepts. This proves the zero-minimum equivalence without replacing strict cover by closed cover.

Step 19 [uses 13–18]. The first passage from integer to real occurs at most once. Within a stage each new slow row reduces the number still free.
Between real stages the row count decreases if any row was slow. Otherwise a signed target-variable coordinate was fixed at normalization. Its increment vanishes, so eliminate that coordinate, strictly decreasing the variable count at equal row count.
All branchings are finite and all linear tests use rational elimination. Thus the decision terminates. Equivalently there is a computable finite speed cutoff per input, since on a yes answer one may enumerate lifts and test fixed-speed cells until a witness occurs.
For each entire E family, restricting to primitive lifts is equivalent. A common divisor is a unit modulo \(q\), and division permutes the slots, preserving each family after sign choices and mover exchange since units modulo \(m\) are signs.

Step 20 [scope]. The replay checks both obstructions together at \(d=31\), the dual certificate, slot tests, and finite examples of the contact recursion and its phase transfer.
In the replay, \(\texttt{visit}\) uses the minimum mean length on closure vertices. A strict inequality must hold at some vertex, simultaneously feasible by averaging vertices.
For the gap locations it parametrizes just the affine image of the face by rational elimination. Relative interior maps onto relative interior, since a point there can be expressed using every vertex with positive weight (extend the segment from the vertex average and mix back).
The code exercises the inner decision after fixing the bounded block. The outer enumeration is finite but impractical. Unrestricted survival across moduli remains open.
