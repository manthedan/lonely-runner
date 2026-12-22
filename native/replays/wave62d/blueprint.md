# Wave 62D · Local sum uniqueness and unrestricted Fourier degree

## THM_W62D_LOCAL_SUMS

Step 1 [definitions]. All asymptotics concern \(k\to\infty\). Fix \(c>0,\ 0<\epsilon,\alpha\le1\) and set \(h=\lfloor k^\epsilon\rfloor\).
A \(B_h\) set has unique unordered length-\(h\) sums with repetitions (pad shorter equal lengths). Take at most \(k\) distinct positive integer speeds \(V\) with arbitrary phases.
Assume that for each fixed \(M\), eventually every nonempty subset of size at most \(M\) contains a \(B_h\) subset of at least fraction \(\alpha\).
We prove that the Haar probability on the unit circle of \(\|vt+\beta_v\|>c/k\) for every speed has liminf at least \(\exp(-2c)\). Double bars denote distance to zero.
We adapt the walk and pivot arguments of Wave 48B §§1–3, proving all estimates below because its global uniqueness hypothesis need not hold.

Step 2 [uses 1]. Fix an integer \(b\ge2\), set \(Y=\log k,\ X=k^{3b},\ z=k^{\epsilon/10},\ F=Y^3\). Constants may depend on fixed parameters.
For any fixed number \(m\ge1\) of anchors \(u_i\in V\) and any common positive integer \(a\), at most \(Km\) speeds satisfy
\[
afw=\sum_{i=1}^m c_i u_i,\qquad 1\le f\le z^2,\quad |c_i|\le k^{10b}
\]
with integers, where \(K\) is an integer greater than \(100b/(\alpha\epsilon)\), independent of \(m\).
Otherwise select \(Km\) speeds and then a \(B_h\) subset of size \(l\ge\alpha Km\). Take multiplicities through \(\lfloor k^{\epsilon/2}\rfloor\), total at most \(h\) eventually.
Record the total and the sum of the vectors \((c_i/f)_i\) with those multiplicities. Integer parts and total have at most \(k^{14bm}\) possibilities and fractional parts at most \(z^{2l}\) by reducing each multiplicity modulo its denominator.
There are more than \(k^{\epsilon l/2}>k^{14bm}z^{2l}\) inputs, contradicting uniqueness after canceling \(a\).

Step 3 [uses 2]. Call integers with no prime factor at most \(z\) rough, including one. The smooth part consists of all remaining factors with multiplicity.
The rough reciprocal sum through \(X\) is \(O(1)\) by multiplying by the harmonic sum through \(z\) and using unique products through \(Xz\).
In any interval in \([z,X]\) of endpoint ratio at most \(Y^{12}\) it is \(o(1)\).
Indeed the prime count through \(x\) is \(O(x/\log x)\) by bounding the product of primes in \((n,2n]\) by \(\binom{2n}n\le4^n\) and summing dyadically above \(\sqrt x\).
Removing a largest prime thus bounds rough count through \(x\in[z,X]\) by \(1+O(x/\log z)\) via the rough reciprocal sum. Sum over \(O(\log Y)\) dyadic intervals.

Step 4 [uses 2–3]. For fixed \(m\) anchors take distinct ordered lists of \(1\le r\le b\) speeds (fixed length), each assigned one \(n\le X\) positive with each speed times \(n\) an integral anchor combination of coefficient size at most \(k^{10b}\).
For any \(d\ge1\) sum \(1/n\) over lists with \(d\mid n\). The bound is \(O((Km)^r/d)\) with implied constant independent of \(m\).
Indeed if the smooth part of \(n/d\) exceeds \(F\), strip prime factors until their product \(f\) first exceeds \(F\), so \(f\le Fz\le z^2\) eventually.
Per remaining integer \(a=n/(df)\), Step 2 with multiplier \(da\) allows \((Km)^r\) lists, giving \(O((Km)^rY/(Fd))\).
Otherwise strip the full smooth part and sum over rough remainders. In particular for \(d=1\) the large smooth part costs \(o(1)\) at fixed \(m\).

Step 5 [uses 2–4]. Write \(H(x,y)=\max(a,p)\) for \(y/x=p/a\) reduced. The sum of \(1/H\) over ordered pairs with \(Y^5<H\le X\) is \(o(k)\).
Indeed incident weight is bounded by Step 4 using \(a\). Remove ratios outside \([Y^{-2},Y^2]\) at cost \(O(k/Y^2)\) by charging the smaller denominator in the appropriate orientation.
Remove either smooth part above \(F\) at cost \(o(k)\) by reversal. If still of order \(k\) on a subsequence, iteratively deleting vertices of sufficiently small weighted degree leaves a graph of minimum weighted degree \(\delta>0\) (each deletion costs twice its degree).
Walk \(l=\lceil40/\epsilon\rceil\) steps from one vertex. Exclude new denominators sharing a rough prime with earlier numerators, costing \(O(1/z)\) by Step 4 since integers through \(X\) have boundedly many rough prime factors.
Also exclude new rough numerator parts dividing the earlier denominator product. There are boundedly many possibilities \(w\), and the rough denominator part lies in \([w/Y^5,wY^5]\), exceeding one since otherwise \(H\le Y^5\).
For each rough denominator part Step 2 permits at most \(K\) neighbors. Step 3 makes this loss \(o(1)\).

Step 6 [uses 5]. Each step adds at least one uncanceled rough prime occurrence in the numerator since its rough part exceeds the earlier denominators in some valuation and later denominators are screened.
Thus the final reduced denominator \(D\) exceeds \(z^l/Y^{2l}\ge k^4/Y^{2l}\).
For each endpoint, \(D\) is fixed and the denominator product is a multiple of \(D\) through \(X^l\).
Each product allows \(O(F^l)\) factorizations by choosing smooth parts and distributing boundedly many rough prime occurrences, then at most \(K^l\) walks by Step 2.
Each walk weighs at most the reciprocal product. Summing gives \(O(kF^lY^{2l+1}/k^4)=o(1)\), contradicting total weight at least \((\delta/2)^l\).
Also each vertex has at most \(K\) neighbors of height through \(Y^5\) by Step 2 with \(a=1\) there. Hence the total weight above any fixed \(B\ge1\) through \(X\) is at most \(Kk/B+o(k)\).

Step 7 [uses 4,6]. Assume \(|V|\gg k\) and fix \(T>0,\ 2\le s\le b\). Over ordered distinct tuples of length \(s\) with all pair heights above \(B\), sum the numbers of nonzero integral relations in \([-Tk,Tk]^s\), allowing zero entries.
We claim an upper bound \(k^s(O_T(1/B)+o(1))\) with constant independent of \(B\).
For each contributing tuple take a row basis of the lattice generated by these relations, of rank \(1\le r<s\) (split off a least positive coordinate generator and recurse in the kernel).
Its absolute minors of order \(r\) are at most \(r!(Tk)^r\le X\) by comparison with independent box rows whose minors are common integral multiples.
Choose pivot columns of largest absolute minor \(n\) breaking ties deterministically. All other positions are anchors. Cramer's rule expresses each pivot times \(n\) in anchors with absolute coefficients the corresponding exchange minors.
There are at most \((2(r+1)Tk)^r/n\) relations. Indeed projected independent box rows of determinant magnitude \(D\) give a sublattice of index \(D/n\) in the projection by the volume formula for fundamental cells.
In each coset, translates of their half-open cell by projected box points are disjoint inside \([-(r+1)Tk,(r+1)Tk]^r\), and projection is injective.

Step 8 [uses 4,6–7]. Fix pivot positions and the \(j\ge1\) anchors with nonzero coefficients for the first pivot \(x\). We bound weight \(1/n\) summed over completions and averaged over anchors with divisor \(k^{s-r}\).
If \(j=1\), the reduced denominator of \(x\) relative to that anchor equals their height and divides \(n\). Step 4 bounds completion weight at fixed anchors and \(x\) by a constant over that height. Apply Step 6.
For \(j\ge2\), at fixed anchors and \(x\) let \(d\) be the gcd of all completion minors \(n\). Weight is \(O(1/d)\).
Also \(dx\) has an anchor representation of coefficient size at most \(3X^3\le k^{10b}\) by Bézout on at most \(X\) distinct minors, reducing all multipliers except the first modulo the first minor and adjusting the first (magnitude at most \(1+X^2\)).
Values \(d>kY^2\) cost \(O(Y^{-2})\) per anchor tuple. For \(k/Y^5\le d\le kY^2\), discard large smooth parts of \(n\) by Step 4.
The remaining rough parts have a rough divisor in \([k/Y^8,kY^2]\) from \(d\). Sum over divisor and rough quotient by Step 3, with boundedly many lists per rough part by Step 2, giving \(o(1)\).

Step 9 [uses 4,7–8]. For \(d<k/Y^5\) fix the inactive anchors. Independently sample \(R\) uniform speeds per active position with replacement, for any fixed integer \(R\ge1\) (empty \(V\) is trivial).
Over the \(R^j\) index choices sum completion weights by \(x\) as \(W_x\), ignoring repetitions in tuples. For each occurring \(x\) take the minimum \(d_x\) of its contributing gcds.
By Step 8 on the pooled anchors and Step 4 with list length one, \(\sum_x1/d_x=O(R)\) uniformly in fixed \(R\).
For one choice of indices condition on its sampled values. For the same \(x\) the expected weight from any different choice is \(O(1/|V|)\).
Indeed fix all but one fresh anchor, exchange that active anchor with \(x\) and use Step 4 on the new pivot lists with exchange minor \(n'\), since \(1/n\le1/n'\). Each list specifies the tuple.
The size assumption in Step 7 gives \(O(1/|V|)=O(1/k)\).
The identical choice costs \(O(1/d)\). Thus with \(W=\sum_x W_x\),
\[
(\mathbb EW)^2\le\mathbb EW^2\le O(R)\mathbb E\sum_x d_x W_x^2
\le O(R)(1+R^j/Y^5)\mathbb EW .
\]
Here use \(d_x\le d\) for the conditioned choice before averaging. Divide by \(R^j\) after cancellation and let \(k\) then \(R\) tend to infinity.
The resulting \(\mathbb EW/R^j\) is the sum per fixed inactive list divided by \(|V|^j\), hence dominates normalization by \(k^j\). Its limiting average vanishes since \(j\ge2\). Summing finitely many patterns and applying Step 7's packing proves its claim for sequences with \(|V|\gg k\).

Step 10 [uses 2,6–9]. Work on any subsequence approaching the avoidance liminf with \(|V|\gg k\). If the liminf is below one, such a subsequence exists by the union bound. Join pairs of height at most any fixed \(A\).
Any connected set of \(K+1\) vertices has heights at most \(A^K\) relative to one member by multiplying ratios along paths, violating Step 2 including the member itself. Thus every component eventually has size at most \(K\).
Pass diagonally to limits of ordered edge counts divided by \(k\) for every positive integer cutoff. These limits increase to at most \(K\).
Given \(\eta>0\), choose \(A\) so the limiting increase to any larger fixed \(B\) is below \(\eta\). Delete endpoints of edges in \((A,B]\), losing at most \(2c(\eta+o(1))\) avoidance probability by the union bound when restored.
Regroup remaining vertices at cutoff \(A\). Distinct groups have mutual heights above \(B\). In each group write speeds as \(a_v u\) for a positive integer \(u\), with \(1\le a_v\le C_A\) uniformly, by clearing reduced denominators relative to one member (their lcm divides that member).

Step 11 [uses 7–10]. For each group use the indicator on the phase \(ut\) of any hit at radius \((c+\rho)/k\), with fixed \(\rho>0\).
Independently translate each such indicator by noise of density \(F_J(x)=J^{-1}|\sum_{\ell=0}^{J-1}\exp(2\pi i\ell x)|^2\), where \(J=\lceil Dk\rceil\).
By the geometric sum and \(|\sin\pi x|\ge2\|x\|\), noise beyond \(\rho/(C_Ak)\) has probability at most \(C_A/(2D\rho)\).
Otherwise enlarged hits contain the original hits. By independence of noise and time, avoidance before smoothing on the remaining vertices is at least noisy avoidance minus \(2c C_A/(2D\rho)\).
The averaged indicators have degree below \(J\), coefficients bounded by their means \(p_g\le2K(c+\rho)/k\) and \(\sum p_g\le2(c+\rho)\).

Step 12 [uses 7–11]. In products on distinct groups, time integration retains only relations on their \(u\)'s. Each such coefficient vector maps injectively to a relation on chosen representatives \(v=a_v u\) by multiplying by the product of representative multipliers and dividing each coordinate by its multiplier.
Thus Step 7 on the original speeds with fixed \(T=(D+1)C_A^b\) bounds the total absolute errors from independent binomial moments through order \(b\) by \(O_{A,D,c,\rho,b}(1/B)+o(1)\).
Choose odd \(b\ge3\). Alternating truncation through \(b\) bounds avoidance below by Pascal cancellation. For independent events it differs from \(\prod(1-p_g)\ge\exp(-2(c+\rho)-o(1))\) by at most \((2(c+\rho))^{b+1}/(b+1)!\) using the next truncation.
Take the subsequential limit first, then \(B\to\infty\), then \(D\to\infty\). The errors can be made arbitrarily small by initially choosing \(\rho,\eta\) small and \(b\) large, proving Step 1.

Step 13 [uses 1–12]. For every \(\eta>0\), avoidance below \(\exp(-2c)-\eta\) forces a core of at least \(\eta k/(4c)\) speeds partitioned into nonempty pieces of bounded size \(M=M(c,\epsilon,\alpha,\eta)\), each having every \(B_h\) subset of fraction below \(\alpha\), for all sufficiently large \(k\).
Otherwise along increasing \(k\) take maximal disjoint packings of such pieces for \(M=j\to\infty\). Removing their vertices raises avoidance by at most \(\eta/2\) by the union bound, yet leaves Step 1 applicable, a contradiction.
Thus there are linearly many disjoint pieces. Each piece of size \(s\) supports balanced nonzero integral relations of length at most \(2h\) of rank greater than \((1-\alpha)s\).
Indeed deleting pivot columns for their span leaves a \(B_h\) subset since any nontrivial equal sums there contradict injectivity on pivots. Ranks add across pieces. Taking smaller \(\epsilon\) absorbs the factor two.
In particular a missed strict shifted target at \(1/(k+1)\) gives this conclusion with \(c=1,\ \eta=e^{-2}/2\).
Any fixed finite union of \(B_h\) sets has \(k\) times worst shifted clearance tending to infinity by pigeonholing in each subset and compactness.
The sets \(\{aR^i:1\le a\le3,0\le i<k/3\}\) for \(3\mid k,\ R>h+3\) integral illustrate this even with repeated Sidon violations \(1+3=2+2\) at every scale, by base-\(R\) uniqueness within colors.

## BARRIER_W62D_SIGNED_DEGREE

Step 14 [uses 11 for notation]. Let \(d\ge1,\ Q=2^{\lceil\log_2 d\rceil},\ L=1+\log_2 Q,\ n=m-1\ge10^{15}dL^2\).
We rule out any real trigonometric polynomial \(P\) of total Fourier degree at most \(d\) (maximum frequency one-norm) of positive Haar mean on the \(m\)-torus, nonpositive whenever any coordinate vanishes.
For powers of two \(1\le q\le Q\) use the kernels of Step 11 and put \(K_q=2F_{2q}-F_q,\ g_q=K_q-K_{q/2}\), taking \(K_{1/2}=1\).
The triangular coefficients \((1-|j|/q)_+\) of \(F_q\) show \(K_q\) reproduces evaluation at zero through degree \(q\), and \(g_q\) has no frequencies through \(q/2\).

Step 15 [uses 14]. Symmetrize \(P\) by permutations and put \(R(x)=-P(0,x)\ge0\) on \(n\) coordinates. Then
\[
-\int P=(n+1)\int_0^\infty (1+t)^{-n-2}\int R(x)\prod_{i=1}^n(1-t\sum_q g_q(x_i))\,dx\,dt .
\]
Indeed a restricted character on \(j\) nonzero coordinates returns \(w_j=(-1)^j/\binom nj\) by integrating \((-t)^j\) with the outer weight (substitute \(t=u/(1-u)\) and integrate by parts).
A character before pinning returns \(((m-j)w_j+jw_{j-1})/m=0\) for \(1\le j\le d\), and constants return themselves.
For every \(d<m\), restriction is invertible on symmetric polynomials between these dimensions. On permutation-averaged characters indexed by multisets of \(j\le d\) nonzero frequencies it is triangular with diagonal \((m-j)/m\), and it respects conjugation.
Hence at radius zero feasibility is equivalent to strict negativity of this functional on some symmetric nonnegative \(R\) of degree at most \(d\), by symmetry on all faces.
If \(R=0\), the mean vanishes. Otherwise scale it to integral one, scaling \(P\) too.

Step 16 [uses 14–15]. Write \(w=1+\sum_q y_qg_q,\ A(y)=\int R\prod_i w(x_i)\), and \(G(u)=\max_{\sum q|y_q|\le u,q'}|\partial_{q'}\log A(y)|\) for real parameters, \(0\le u\le1/16\).
Here and below the maximum ranges over all dyadic indices \(q'\) and all indicated vectors. Since \(|g_q|\le8q\), \(w\ge1/2,\ G(u)\le32dn\).
In each \(y_q\) the degree of \(A\) is at most \(2d/q\) by Fourier support. Under probability density \(R\prod w/A\) let \(J(f)=\mathbb E\sum_i f(x_i)/w(x_i)\).
Then \(J(g_q)=\partial_q\log A,\ J(1)=n-\sum y_q J(g_q)\). Since \(F_{2q}=(K_q+F_q)/2\) and \(F_1=1\), all \(J(F_j)\) for dyadic \(j\le2Q\) are at most \(n+2LG(u)\).
By differentiating twice and dropping the nonnegative variance,
\[
\partial_q^2\log A\ge-2J(g_q^2)\ge-500q(n+L G(u)).
\]
Indeed \(g_q^2\le8q(2F_{2q}+3F_q+F_{q/2})\) for \(q>1\), replacing the parentheses by \(2F_2+2F_1\) for \(q=1\).

Step 17 [uses 16]. A degree-\(p\) polynomial bounded by one on \([0,r]\) has absolute value at most \((6s/r)^p\) for \(s\ge r>0\), by Lagrange interpolation at \(p+1\) equally spaced nodes (sum at most \((ps/r)^p2^p/p!\), and \(p!\ge(p/e)^p\) by log integration, constants immediate).
Set \(a=10^{-6}/L,\ r=a/q\) and move in coordinate \(q\) with sign of the initial logarithmic derivative, from any point in the \(u\)-ball with \(u+2a\le1/16\).
If its magnitude exceeds \(6d/a+1000a(n+LG(u+2a))\), the directional logarithmic derivative stays above \(6d/a\) through distance \(2r\).
This contradicts interpolation from \([0,r]\) at \(2r\), since \(6>2\log12\). Hence
\[
G(u)\le6d/a+1000an+G(u+2a)/2,\qquad G(1/32)\le n/(8L).
\]
For the latter iterate \(20L\) times using Step 16, \(d\le2^{L-1}\) and Step 14. Consequently \(|\log A(y)|\le nt/8\) if \(\max|y_q|\le t,\ \sum q|y_q|\le1/32\).

Step 18 [uses 15–17]. Write \(\tau=1/(256d)\). Through \(t=\tau\) the integrand in Step 15 is positive, and through \(1/n\) its inner factor is at least \(\exp(-nt/8)\), giving contribution at least \(e^{-3}\) including the prefactor.
For \(\tau\le t\le1\) set \(y_q=-t\) if \(q\le1/(256t)\) and \(y_q=-s\) otherwise. For \(0\le s\le\tau\) the weighted size is at most \(2/256+4/256<1/32\).
As a polynomial in \(s\), \(A\) has degree at most \(512dt\) since each selected high frequency costs more than \(1/(512t)\).
Interpolation at \(s=t\) gives \(|A(-t\mathbf{1})|\le\exp(nt/8+512dt\log(1536dt))\le\exp(nt/4)\), using \(\log(1536d)\le 10L\).
Since \(\log(1+t)\ge t/2\), this part costs at most \(8\exp(-n\tau/4)\) in absolute value.
For \(t\ge1\) interpolate all coordinates together from \([0,\tau]\) at degree at most \(d\), giving bound \(\exp(n\tau/8)(1536dt)^d\).
After integration its cost is at most \(2\exp(n\tau/8)(1536d)^d 2^{-n-1+d}\) by \(t\le1+t\). Both costs are below \(e^{-3}/3\) by Step 14. Thus the mean of \(P\) is negative in the normalized case.

Step 19 [uses 14–18, THM_HARMONIC_TAPER for comparison]. Hence the unrestricted minimum degree is \(\Omega(m/\log^2 m)\) even at radius zero, thus also for nonnegative slab radii.
For radii at most fixed \(c/m\), the separate upper bound from THM_HARMONIC_TAPER is \((1+o(1))m/\log m\). Whether signed certificates save an unbounded factor remains open.
The condition here is positive mean with nonpositivity on the union. Literal strict separation of the origin from that union is impossible since it contains the origin.
