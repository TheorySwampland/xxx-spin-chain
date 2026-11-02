# An iid initial root field for many small defects

Date: 2026-11-01. Status: exact static root process, retained-core coverage, and independent-block estimate for initial-data passage approximants; not independently reviewed. The actual spatial-current comparison remains incomplete. No numerical computation was performed.

Adjacent products of normalized bond gaps give an initial defect detector of density \(O(\epsilon^2 p_+^2\log(1/\epsilon))\). It detects both an outer nearly antipodal pair and an adjacent-gap crossover. Connected components of the detector assign one root to the two overlapping detections created by a single tiny bond. The first three cluster probabilities are explicit.

Deterministic disjoint blocks then give centered, independent vector passage approximants from the original iid spin field, including a unique-root restriction. This removes a false independence assumption between conditioned roots. It does not make the stopped actual-minus-ideal error spatially local, and therefore does not yet prove the translation-summed actual current bound.

## Independent gap coordinates

At time zero set

\[
U_j=\frac{1+n_j\cdot n_{j+1}}2.
\tag{1}
\]

The complete sequence \((U_j)_{j\in\mathbb Z}\) is iid uniform on \([0,1]\). Indeed, conditional on spins through \(n_j\), the fresh uniform \(n_{j+1}\) makes \(U_j\) uniform independently of that past. Iteration proves the finite-dimensional statement, and a shift handles arbitrary integer intervals.

For \(0<q<1\), define

\[
B_j(q)=\mathbf1_{\{U_jU_{j+1}<q\}},
\qquad
R_j(q)=B_j(q)[1-B_{j-1}(q)].
\tag{2}
\]

A root is the leftmost index of a connected component of bad adjacent products. The product field is one-dependent, and its root field is two-dependent. Every connected component is finite almost surely: a run of \(m\) bad products contains at least \(\lfloor m/2\rfloor\) independent bad products, whose common probability is strictly less than one.

This construction is made in the original equilibrium configuration. It is not a point-process law imposed at a later passage or return.

## Retained outer and crossover cores are detected

The product threshold can be taken of order \(\epsilon^2p_+^2\), without a loss from the later fine background-gap cutoff.

For an outer cylinder, use the notation of [power-window tracking](power-window-defect-tracking.md):
\[
u+v=\epsilon Q,\qquad
L=\frac{1+p\cdot u}{2},\qquad
R=\frac{1-w\cdot u}{2},\qquad
S=\frac{1+p\cdot w}{2}.
\]
The conformal factor and tangent momentum satisfy
\[
H^2=\frac{4LR}{S},\qquad
|P|^2=H^2|Q_{\rm tan}|^2.
\]
On the retained small branch,
\[
U_{\rm def}=\frac{1+u\cdot v}{2}
=\frac{\epsilon^2|Q|^2}{4}
\leq\frac{\epsilon^2|P|^2}{2H^2}.
\tag{3}
\]

The elementary vector inequality
\[
|p+w|^2\leq2|p+u|^2+2|w-u|^2
\]
gives
\[
S\leq2(L+R)\leq4\max(L,R).
\]
Consequently

\[
U_{\rm def}\min(L,R)\leq\frac12\epsilon^2|P|^2.
\tag{4}
\]

The actual right gap \((1+v\cdot w)/2\) is comparable to \(R\) under the same retained outer-chart smallness condition used in the tracking theorem. Thus at least one of the two adjacent products containing \(U_{\rm def}\) is at most \(C\epsilon^2|P|^2\).

At a retained crossover,
\[
n_0+n_1=\sqrt\epsilon X,\qquad
n_1+n_2=\sqrt\epsilon Y,
\]
and the positive tangent graphs give
\[
U_0U_1
=\frac{\epsilon^2|X|^2|Y|^2}{16}
=\frac{\epsilon^2|C|^2}
{4(1+c_0)(1+c_1)}
\leq C\epsilon^2p_+^2.
\tag{5}
\]
Here the retained local momentum identifies \(|C|\leq Cp_+\); the source-sensitive matching in the tracking theorem supplies that identification. Equations (4)–(5) prove the detector coverage

\[
\boxed{
\text{Every retained initial outer or crossover core produces some }
B_j(q)=1,\qquad q=C\epsilon^2p_+^2.
}
\tag{6}
\]

The constant can be enlarged once to cover the fixed chart-comparison factors. This detects a core by a small product, rather than by the much more frequent condition \(\min U_j\lesssim\epsilon\). It is a coverage statement for retained cores, not a claim that every bad product is already a regular nonresonant defect.

## Exact root and overlap probabilities

Put \(L_q=\log(1/q)\). Direct integration of independent uniforms gives

\[
\boxed{
p_q:=\mathbb P(B_0=1)=q(1+L_q).
}
\tag{7}
\]

Two consecutive detections share one gap:

\[
\mathbb P(B_0=B_1=1)
=\int_0^1\min\{1,q/u\}^2\,du
=2q-q^2.
\tag{8}
\]

Thus the exact root density is

\[
\boxed{
r_q:=\mathbb E R_0
=q(L_q-1)+q^2.
}
\tag{9}
\]

The order-\(q\) overlap in (8) is not a second independent defect. It includes the two detections on either side of one gap \(U_1<q\).

For three consecutive bad products, integrate the two outer gaps first:

\[
\begin{aligned}
\mathbb P(B_0=B_1=B_2=1)
&=\iint_{\{uv<q\}}
\min\{1,q/u\}\min\{1,q/v\}\,du\,dv\\
&=q^2\left(1+2L_q+\frac12L_q^2\right).
\end{aligned}
\]

Hence

\[
\boxed{
\mathbb P(B_0=B_1=B_2=1)
=q^2\left(1+2L_q+\frac12L_q^2\right).
}
\tag{10}
\]

The contributions are \(q^2\) from \(u,v\leq q\), \(2q^2L_q\) from exactly one of them below \(q\), and \(q^2L_q^2/2\) from the remaining hyperbolic region.

Neighboring roots are impossible. For \(|i-j|\geq2\), the two events \(B_i\) and \(B_j\) depend on disjoint pairs of \(U\)'s, so

\[
\boxed{\mathbb E[R_iR_j]\leq p_q^2.}
\tag{11}
\]

For a window containing at most \(M\) candidate root sites, write \(N_M=\sum R_j\). Equations (9)–(11) give

\[
\mathbb E N_M\leq Mr_q,\qquad
\mathbb P(N_M\geq2)\leq\frac12M^2p_q^2.
\tag{12}
\]

A union bound using (10) also gives

\[
\boxed{
\mathbb P(\text{a bad-product cluster of length at least three
meets the window})
\leq C(M+1)q^2(1+L_q)^2.
}
\tag{13}
\]

Boundary enlargement by two sites covers clusters that start immediately outside the window. These bounds separate an ordinary one-core overlap from a genuinely extended detection cluster.

## Power-window arithmetic

For \(p_+\leq C\epsilon^{-\beta}\), choose \(q=C'\epsilon^{2-2\beta}<1/2\). Then

\[
\boxed{
r_q,\ p_q\leq
C\epsilon^{2-2\beta}\log(e/\epsilon).
}
\tag{14}
\]

If \(M\leq C\epsilon^{-f}\), the initial expected root count is at most
\[
C\epsilon^{2-2\beta-f}\log(e/\epsilon),
\]
the multiple-root probability is at most
\[
C\epsilon^{4-4\beta-2f}\log(e/\epsilon)^2,
\]
and the long-cluster probability is at most
\[
C\epsilon^{4-4\beta-f}\log(e/\epsilon)^2.
\tag{15}
\]

These are static probabilities in a finite initial window. The many-transfer regime uses small positive \(f,\beta\), so all these events are rare. They are not estimates under an incoming Palm law.

An end buffer of \(m\) candidate sites is hit by a bad product with probability at most \(mp_q\). In particular, deterministic blocks of length \(L\) with buffers of length \(m\ll L\) can separate interior roots from roots whose ideal path might cross a block boundary. Averaging the block origin over its \(L\) possible shifts makes the fraction of any fixed deterministic spatial coefficient mass lying in the buffers at most \(Cm/L\). This averaging changes no spin distribution.

## Local initial marks and fresh tags

For a component of length one or two, its root, length, and a choice of its smallest gap are determined by a fixed finite spin neighborhood. The retained initial cylinder or crossover chart can likewise be checked from finitely many nearby spins. Freeze the comparison momentum and frame from those local coordinates.

Conditional on this local neighborhood, all still untouched initial tags remain iid uniform. This is the conditional law needed by [the full-passage phase cocycle](full-passage-phase-cocycle.md). It does not require the root itself to have an unbiased mark, and does not condition on the exact open-window spectral zero.

The event that this is the only root in a whole block is not part of that conditional iid claim. Nor is the event that all later gaps are regular. Such events may be inserted only after a positive maximal estimate, by bounding their indicators by one.

## Independent blocks give an exact centered approximant

Partition the initial physical spin coordinates into deterministic disjoint blocks. In each block keep only roots whose entire chosen ideal tag window and finite initial layer lie inside that block. Declare its response zero unless there is exactly one retained root and its detection component has length at most two.

For that root, run the explicit retained-phase ideal passage construction using the actual initial tags of this block. A response may be a deterministic weighted sum of complete passage impulses, stopped at any index bounded by its tag-window length. Use the physical, rotation-covariant frame convention, and make every retained/discarded test rotation invariant. Denote the resulting vector by \(Z_{\mathcal B}\).

This is a specified measurable function of the original spins in one block. Therefore

\[
\boxed{
\mathbb E Z_{\mathcal B}=0,\qquad
Z_{\mathcal B}\ \text{and}\ Z_{\mathcal B'}
\text{ are independent for disjoint blocks.}
}
\tag{16}
\]

The mean vanishes because a rotation-invariant initial law and a rotation-equivariant vector output admit no nonzero mean vector. The unique-root restriction does not affect that argument. Block independence is ordinary independence of disjoint initial spin coordinates, not independence of defect returns.

There is also a positive way to estimate a block without conditioning its future tags to contain no other root. If \(J_i\) is the candidate ideal response started from root \(i\), then

\[
|Z_{\mathcal B}|^2
\leq\sum_{i\ {\rm internal}}
\mathbf1_{\{R_i=1,\ {\rm local\ retention}\}}|J_i|^2.
\tag{17}
\]

Condition only on each summand's finite initial layer, apply the cocycle maximal estimate to its untouched tags, and then integrate the biased local data. Every whole-block uniqueness or good-window indicator has already been removed on the right.

For example, suppose at most \(N\) passages are used and the retained slope obeys \(|t|\leq T_*\). The evaluated cocycle gives
\[
\mathbb E(|J_i|^2\mid{\rm initial\ layer})
\leq C(N+1)(1+T_*^2)
\]
for unit bond weights. Combining with (7) yields

\[
\boxed{
\mathbb E|Z_{\mathcal B}|^2
\leq C|\mathcal B|\,p_q(N+1)(1+T_*^2).
}
\tag{18}
\]

For arbitrary deterministic bond weights, use the weighted maximal estimate of the same cocycle before summing the candidate roots. The resulting quadratic bound contains the sum of squared weights over each candidate's possible passage interval, rather than the square of its absolute weight sum.

In particular, for \(B\) equal-length blocks of length \(L\), (16)–(18) imply

\[
\boxed{
\mathbb E\left|
\frac1{\sqrt{BL}}\sum_{\mathcal B}Z_{\mathcal B}
\right|^2
\leq Cp_q(N+1)(1+T_*^2).
}
\tag{19}
\]

There is no extra factor \(L\) from correlating distinct initial roots. Sharper integration of the actual local volume marks can replace the conservative slope cutoff in (18); it must retain the initial-volume law rather than substitute the incoming flux angle density.

## Initial and terminal partial passages

A bounded fixed-shell source has magnitude at most \(2/\epsilon\). Over physical duration \(h=\epsilon T\), an incomplete passage therefore has impulse at most \(2T\). Its full ideal geometric impulse also has magnitude at most \(C\sqrt{1+t^2}\). Hence its square is bounded by
\[
C\min\{1+t^2,T^2\}.
\tag{20}
\]

For a uniform initial momentum angle \(\psi\), \(t=\tan\psi\), and

\[
\boxed{
\int_0^{2\pi}
\min\{\sec^2\psi,T^2\}\,d\psi
\leq C T,\qquad T\geq1.
}
\tag{21}
\]

Split into \(|\cos\psi|\leq T^{-1}\), whose length is \(O(T^{-1})\), and its complement, where the integral of \(\sec^2\psi\) is \(O(T)\). Thus initial-volume endcaps need not be charged the crude inverse power of a nonresonance cutoff.

For genuinely complete cells, after the first and last partial cells are removed, the retained cylinder length and speed give
\[
N_{\rm complete}
\leq C\,\frac{T|\cos\psi|}
{|P|\log(1/\epsilon)}.
\tag{22}
\]
There is no additive one in this bound: each counted cell traverses a complete matching interval. Combining (22) with a reward variance proportional to \(\sec^2\psi\) and canonical volume proportional to
\(\epsilon^2\log(1/\epsilon)|P|\,d|P|\,d\psi\)
leaves only an angular integral of \(1/|\cos\psi|\). The condition that a complete cell fits inside the horizon supplies its lower cutoff. This explains the logarithmic, rather than power, angular cost available to a sharp one-root volume estimate.

Equations (20)–(22) concern the local ideal comparison and its finite-horizon counting. They do not identify terminal marks of different actual roots as independent, nor complete the stationary actual endcap sum.

## Cross-root Gram without an isolation condition

There is a second exact way to control interactions between the ideal initial roots. It does not require declaring that a root is isolated. For each canonical start \(i\), construct its retained ideal train from the finite initial neighborhood and at most \(M\) tags in either direction. Stop it at the next root, at the window boundary, or at rescaled time \(T=h/\epsilon\), whichever rule is prescribed. All tests and stopping rules are functions of this same initial window and are rotation invariant.

Let \(X_i(a)\) be its signed fixed-shell reward with deterministic bond weights \(a_j\), including the indicator \(R_i=1\). The ideal shell has amplitude at most \(2/\epsilon\), and only a bounded number of core bonds are active at one instant. Thus this concrete local construction has

\[
\boxed{
|X_i(a)|\leq CT\,R_i
\max_{|j-i|\leq M+c_0}|a_j|.
}
\tag{23}
\]

Here \(c_0\) accounts for the fixed finite initial layer. Each \(X_i\) is centered by rotation covariance. If the two initial windows are disjoint, the two variables are independent and their covariance vanishes.

Set \(A_i=\max_{|j-i|\leq M+c_0}|a_j|\). For distinct overlapping roots, (11) and (23) give
\[
|\mathbb E[X_i(a)\cdot X_j(a)]|
\leq CT^2p_q^2 A_iA_j.
\]
There are at most \(CM\) overlapping windows for each \(i\), while
\[
\sum_i A_i^2\leq CM\sum_j|a_j|^2.
\]
Hence, first for finitely supported weights and then by the same bound on partial sums,

\[
\boxed{
\left\|\sum_iX_i(a)\right\|_2^2
\leq\sum_i\|X_i(a)\|_2^2
+CT^2p_q^2M^2\|a\|_{\ell^2}^2.
}
\tag{24}
\]

This is an actual covariance estimate for the specified initial-data ideal approximants. It uses the exact joint root probability rather than independent-root sampling. No isolation event is imposed, so no enlarged absence-event support occurs.

For \(q=C\epsilon^{2-2\beta}\), \(M\leq C\epsilon^{-f}\), and \(h=\epsilon T\), the cross term after division by \(h^2\) is bounded by

\[
\boxed{
C\epsilon^{2-4\beta-2f}
\log(e/\epsilon)^2\,\|a\|_{\ell^2}^2.
}
\tag{25}
\]

It is summably small in the relevant small-power regime. The remaining ideal diagonal is the explicit quantity
\(\sum_i\|X_i(a)\|_2^2\).
If its initial-volume estimate is established with order
\(\epsilon^2T\) times fixed cutoff powers and logarithms, (24) immediately gives the corresponding complete ideal-root spatial bound. The local angular arithmetic in (21)–(22) explains that target, but a matched all-root volume-mark estimate for the chosen finite-neighbor masks is not asserted solely from the crude probability \(p_q\).

## The actual spatial comparison that is still missing

The initial detector and the block variables above are genuine constructions on the iid initial spin space. The [stopped actual passage theorem](actual-passage-current-bound.md) compares one retained actual train with its ideal counterpart. Those facts do not alone imply the analogous estimate for the sum of every actual train.

In particular, a per-block error estimate does not make those errors independent. If \(Y_{\mathcal B}\) is the actual block current and
\(\|Y_{\mathcal B}-Z_{\mathcal B}\|_2\leq e_\epsilon\), the bound supplied without additional spatial information is only
\[
\left\|\sum_{\mathcal B}c_{\mathcal B}
(Y_{\mathcal B}-Z_{\mathcal B})\right\|_2
\leq e_\epsilon\sum_{\mathcal B}|c_{\mathcal B}|.
\tag{26}
\]
It is not an \(\ell^2\)-coefficient bound uniform in the number of blocks. Stopping the local comparison on a good trajectory does not make its actual error a finite-range function of the initial spins.

To obtain the requested actual normalized spatial-current estimate, one must additionally establish:

* Coverage of all relevant activity in the time window by retained initial roots, with a spatially controlled remainder for new arrivals, initial bad cores, overlaps, and block-boundary crossings.
* An actual covariance or conditional-localization estimate for the stopped comparison error, strong enough to replace the \(\ell^1\) loss in (26) by an \(\ell^2\) bound.
* Compatible control of the initial and terminal partial-passage marks and finite-neighbor source masks in that same decomposition.

The static rare-root density, exact overlap probabilities, and independent centered block approximants are established here. The actual error covariance is not. No stationary susceptibility or KPZ profile is inferred from the block construction alone.
