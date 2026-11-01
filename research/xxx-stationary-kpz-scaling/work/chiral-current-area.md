# A nonlinear remainder in chiral current regularization

Date: 2026-11-01. Status: exact nonlocal current decomposition and positive Hilbert-space bound for one term, not independently reviewed. No numerical computation was performed.

The chiral current primitive gives a second, nonlinear decomposition of the Ishimori current. One part of the chiral-filtered current is an explicit \(L^2\) vector whose squared norm is \(O(\eta\sqrt{\log(1/\eta)})\). The remaining force is a cross product of a bounded filtered-spin difference with a singular current derivative. It is a well-defined \(L^q\) observable, \(q<2\), rather than an unconstructed product of two singular derivatives.

This isolates a vector term to which scalar twist isotropy cannot be applied automatically. It does not yet give an \(L^2\) bound on the complete filtered current or a cubic-scale domain lift.

## Current and primitive

Use the two selected commuting generators, with common coefficient \(\kappa>0\),

\[
\mathsf A n_j=\kappa(g_j-g_{j-1}),
\qquad
\mathsf B n_j=\kappa(a_{j-1}-a_j),
\]

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

In particular \(g_j=n_j\times a_j\).

Let

\[
Q_\eta=\eta(\eta-\mathsf B)^{-1},
\qquad
b_{\eta,j}=(\eta-\mathsf B)^{-1}a_j.
\tag{2}
\]

The [commuting-flow current theorem](commuting-flow-current-gauge.md) constructs these primitives on the actual spin probability space and proves

\[
\boxed{
\|b_{\eta,j}\|_2^2
\leq\frac{C}{\kappa\eta}
\sqrt{\log(e+\kappa/\eta)},
\qquad 0<\eta\leq\kappa.
}
\tag{3}
\]

Their generator relation
\[
\mathsf B b_{\eta,j}=\eta b_{\eta,j}-a_j
\]
holds in every \(L^q\), \(1<q<2\). Neither \(a_j\) nor this derivative is asserted to be square integrable.

## A bounded difference of neighboring primitives

Apply the chiral resolvent to the spin continuity equation in (1). It gives

\[
\boxed{
\widetilde n_{\eta,j}:=Q_\eta n_j
=n_j+\kappa(b_{\eta,j-1}-b_{\eta,j}).
}
\tag{4}
\]

Because \(Q_\eta\) is an average of measure-preserving transformations,
\[
|\widetilde n_{\eta,j}|\leq1.
\]
Consequently the difference

\[
d_{\eta,j}=b_{\eta,j-1}-b_{\eta,j}
=\kappa^{-1}(\widetilde n_{\eta,j}-n_j)
\tag{5}
\]

has the pointwise bound \(|d_{\eta,j}|\leq2/\kappa\), even though the separate primitives are only controlled in \(L^2\). Also

\[
\mathsf B\widetilde n_{\eta,j}
=\eta(\widetilde n_{\eta,j}-n_j)
=\kappa\eta d_{\eta,j}
\tag{6}
\]

is bounded. These two facts make the following product identities legitimate in \(L^q\).

## Exact nonlinear current decomposition

Define

\[
c_{\eta,j}=\widetilde n_{\eta,j}\times b_{\eta,j},
\qquad
F_{\eta,j}=\kappa d_{\eta,j}\times\mathsf B b_{\eta,j}.
\tag{7}
\]

Then \(c_{\eta,j}\in L^2\), and \(F_{\eta,j}\in L^q\) for every \(1<q<2\). The product rule, using (6), gives

\[
\begin{aligned}
(\eta-\mathsf B)c_{\eta,j}
&=\eta n_j\times b_{\eta,j}
-\widetilde n_{\eta,j}\times\mathsf B b_{\eta,j},\\
g_j
&=\eta n_j\times b_{\eta,j}
-n_j\times\mathsf B b_{\eta,j}.
\end{aligned}
\]

Subtracting proves

\[
\boxed{
g_j=(\eta-\mathsf B)c_{\eta,j}+F_{\eta,j},
\qquad
Q_\eta g_j=\eta c_{\eta,j}+Q_\eta F_{\eta,j}.
}
\tag{8}
\]

The second equality follows by the \(L^q\) resolvent identity. The derivative of \(c_{\eta,j}\) is legitimate because its first factor is bounded with bounded \(\mathsf B\)-derivative, while the second factor and its derivative lie in \(L^q\). One may first use finite time differences and then pass in \(L^q\).

The force \(F_{\eta,j}\) has the explicit form

\[
\boxed{
F_{\eta,j}
=\kappa(b_{\eta,j-1}-b_{\eta,j})
\times(\eta b_{\eta,j}-a_j).
}
\tag{9}
\]

The bounded difference in (5) is essential. Treating the two \(b\)'s separately would obscure its integrability. In fact
\[
\|F_{\eta,j}\|_q
\leq2\|\eta b_{\eta,j}-a_j\|_q
\leq4\|a_j\|_q,
\tag{10}
\]
because \(\eta b_{\eta,j}=Q_\eta a_j\) and \(Q_\eta\) is an \(L^q\) contraction. This uniform bound has no small factor in \(\eta\).

The first term in (8) has a positive quantitative gain:

\[
\boxed{
\|\eta c_{\eta,j}\|_2^2
\leq\eta^2\|b_{\eta,j}\|_2^2
\leq\frac{C\eta}{\kappa}
\sqrt{\log(e+\kappa/\eta)}.
}
\tag{11}
\]

The force in (9) is a neighboring-primitive area term. Its smallness or its \(L^2\) regularization by \(Q_\eta\) is not implied by (10)–(11).

## Physical packet with retained source

For a summable packet \(S_f=\sum_j f_jn_j\), put \(\Delta f_j=f_j-f_{j+1}\). The actual chiral-filtered source satisfies

\[
\mathsf A Q_\eta S_f
=\kappa\sum_j\Delta f_jQ_\eta g_j.
\]

Equation (8) gives the full identity

\[
\boxed{
\mathsf A Q_\eta S_f
=\kappa\eta\sum_j\Delta f_jc_{\eta,j}
+\kappa Q_\eta\sum_j\Delta f_jF_{\eta,j}.
}
\tag{12}
\]

For a Schwartz packet \(f_{\delta,j}=\delta f(\delta^2j)\), the already proved source comparison is

\[
\|(I-Q_\eta)S_{f_\delta}\|_2^2
\leq C_f\frac{\kappa\delta^2}{\eta}
\sqrt{\log(e+\kappa/\eta)}.
\tag{13}
\]

Thus the source is retained in the established window
\(\delta^2\eta^{-1}\sqrt{\log(e+\kappa/\eta)}\to0\). Its comparison is uniform under all Ishimori evolution times.

At present the first term of (12) has the unconditional bound

\[
\left\|\kappa\eta\sum_j\Delta f_jc_{\eta,j}\right\|_2^2
\leq C\kappa\eta\sqrt{\log(e+\kappa/\eta)}
\|\Delta f\|_{\ell^1}^2.
\tag{14}
\]

This uses ordinary point norms only. It is not a spatial susceptibility estimate.

To display the scale of a useful additional estimate, suppose a low-momentum packet covariance bound of the form
\[
\left\|\sum_j h_jc_{\eta,j}\right\|_2^2
\leq
\frac{C}{\kappa\eta}\sqrt{\log(e+\kappa/\eta)}
\|h\|_{\ell^2}^2
\tag{15}
\]
were available for the required packet coefficients. Since
\(\|\Delta f_\delta\|_{\ell^2}=O_f(\delta^2)\), it would give squared norm
\[
C_f\kappa\eta\,\delta^4
\sqrt{\log(e+\kappa/\eta)}
\]
for the first term of (12). This explains the additional square-root gain potentially available from temporal regularization together with spatial covariance. Equation (15) is an explicit missing hypothesis, not a consequence of the one-point estimate (3). The second term of (12) still needs its own positive response estimate.

## A safe positive response formulation

Let the actual point-current \(A\)-resolvent regularization be

\[
J_z=(z-\mathsf A)^{-1}g_j
=z\int_0^\infty e^{-zt}
\left(\int_0^t U_rg_j\,dr\right)dt\in L^2,
\qquad z>0.
\]

This Hilbert-space vector is supplied by the time-integrated-current theorem. Since \(Q_\eta\) commutes with \(\mathsf A\), (8) implies

\[
\boxed{
(z-\mathsf A)^{-1}Q_\eta F_{\eta,j}
=Q_\eta J_z-\eta(z-\mathsf A)^{-1}c_{\eta,j}\in L^2.
}
\tag{16}
\]

Thus the area force has an actual regularized positive response even if \(Q_\eta F_{\eta,j}\) itself is not in \(L^2\). Equation (16) defines it without introducing a formal infinite-norm force resolvent. Its elementary bound follows from the two terms on the right, but does not improve the known critical-scale estimate.

The same statement holds for finite packets and extends to the summable smooth packets by the available \(L^q\) identities and the corresponding Hilbert-space current integrals. A successful domain lift must control the norm and spatial covariance of (16), retaining its interference with the first term in (12).

## Scope

The decomposition adds a concrete nonlinear vector force to the commuting-flow gauge. It neither assumes a chiral Euler translation theorem nor applies scalar radial isotropy to a vector observable. The current-spectrum attempt supplied by Owner already proves that smooth finite-cylinder corrections and deterministic linear spin gauges cannot resolve the singular current domain problem; its provenance is recorded in [the input guide](../input/README.md). The primitives here are nonlocal observables of the actual chiral time flow and are outside those restricted classes.

The remaining target is sharper than existence of a pointwise finite-variance residual. It is the spatially controlled response of the nonlinear force (9), or an equivalent positive estimate for the full right side of (12), in a filter window that retains the physical source. No such cubic-scale bound is proved here.
