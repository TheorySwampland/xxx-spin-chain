# Positive joint-frequency control of a regularized vector current

Date: 2026-11-01. Status: analytic \(L^2\) response estimate and fractional chiral primitive for the actual selected flow, not independently reviewed. No numerical computation was performed.

The quantitative perpendicular-current \(L^p\) rate can be converted into a positive \(L^2\) estimate after regularization in the other time direction. The conversion uses higher moments of the actual integrated point current, already contained in its spatial-gauge tail estimate. It controls the positive joint spectrum and gives a fractional chiral inverse of the Ishimori-regularized vector current.

The same result bounds the actual regularized area force in [the nonlinear current decomposition](chiral-current-area.md). It does not assert that the perpendicular Abel average of the instantaneous current itself has finite variance. The losses in the second time scale and in spatial summation still prevent a cubic-scale spin estimate.

## Actual current and quantitative input

Use unit clocks for the commuting generators:

\[
A n_j=g_j-g_{j-1},\qquad
B n_j=a_{j-1}-a_j,
\]

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\]

Write \(U_t=e^{tA}\), \(V_s=e^{sB}\), and

\[
Q_\eta=\eta(\eta-B)^{-1},
\qquad
I_T=\int_0^T U_tg_0\,dt,
\qquad
J_z=(z-A)^{-1}g_0
=z\int_0^\infty e^{-zT}I_T\,dT.
\tag{1}
\]

The singular-current integrals are first defined in \(L^p\), \(1<p<2\). The integrated-current theorem supplies their Hilbert-space versions.

The [quantitative cross-current theorem](quantitative-cross-current.md) gives

\[
\boxed{
\|Q_\eta g_0\|_p
\leq C_p\eta^{\xi_p}L_\eta^{1/4},
\qquad
\xi_p=\frac{2-p}{28-10p},
\qquad L_\eta=\log(e/\eta),
}
\tag{2}
\]

for every fixed \(1<p<2\) and sufficiently small \(\eta>0\). It is uniform in the spatial translate of the cut. The symmetric statement for an \(A\)-filtered chiral current holds as well.

## Higher moments of the integrated current

The tail optimization in [the integrated-current calculation](regularized-current-resolvent.md) supplies more than its stated second moment. For every \(q\in(1,2)\), its proof bounds

\[
\mathbb P(|I_T|^2>C T\sqrt{\log(e+T)}\,x)
\leq C(e+x)^{-r_0}
+C_qx^{-q}[1+\log x]^q,\qquad x\geq1,
\tag{3}
\]

where the Gaussian cutoff parameter can make \(r_0\) arbitrarily large. Constants absorb the fixed current normalization. Integrating this bound against \(x^{r/2-1}\) gives

\[
\boxed{
\|I_T\|_r
\leq C_r T^{1/2}\log(e+T)^{1/4},
\qquad T\geq1,\quad 2<r<4.
}
\tag{4}
\]

Indeed choose \(q\) with \(r/2<q<2\). The same argument gives locally bounded \(L^r\) norms for \(0\leq T\leq1\); no sharp small-time \(L^r\) asymptotic is needed here.

Minkowski's inequality in (1) consequently proves

\[
\boxed{
\|J_z\|_r
\leq C_r z^{-1/2}L_z^{1/4},
\qquad 0<z\leq1,\quad 2<r<4.
}
\tag{5}
\]

These are actual moments of the time integral and resolvent. They do not require an \(L^2\) instantaneous current or a finite-cylinder generator core.

## Positive \(L^2\) cross-flow estimate

Commutation of the selected groups and \(L^p\) isometry give

\[
\|Q_\eta I_T\|_p
\leq C_pT\eta^{\xi_p}L_\eta^{1/4},
\qquad
\|Q_\eta J_z\|_p
\leq C_pz^{-1}\eta^{\xi_p}L_\eta^{1/4}.
\tag{6}
\]

At the same time \(Q_\eta\) contracts \(L^r\), so (4)–(5) bound their \(L^r\) norms. Fix \(1<p<2<r<4\) and put

\[
\vartheta=\frac{1/2-1/r}{1/p-1/r}
=\frac{p(r-2)}{2(r-p)},
\qquad
\gamma=2\xi_p\vartheta>0.
\tag{7}
\]

Interpolation between the two actual norms yields

\[
\boxed{
\|Q_\eta I_T\|_2^2
\leq C_{p,r}\eta^\gamma T^{1+\vartheta}
L_\eta^{\vartheta/2}
[\log(e+T)]^{(1-\vartheta)/2},
\qquad T\geq1,
}
\tag{8}
\]

\[
\boxed{
\|Q_\eta J_z\|_2^2
\leq C_{p,r}\eta^\gamma z^{-1-\vartheta}
L_\eta^{\vartheta/2}L_z^{(1-\vartheta)/2}.
}
\tag{9}
\]

The unfiltered Hilbert-space bounds remain available by contraction. Thus the right side of (8) can be replaced by its minimum with \(CT\sqrt{\log(e+T)}\), and that of (9) by its minimum with \(Cz^{-1}\sqrt{L_z}\).

A simple explicit choice is \(p=3/2,r=3\), for which
\(\vartheta=1/2,\gamma=1/26\):

\[
\boxed{
\|Q_\eta J_z\|_2^2
\leq C\min\left\{
z^{-1}\sqrt{L_z},\
\eta^{1/26}z^{-3/2}(L_\eta L_z)^{1/4}
\right\}.
}
\tag{10}
\]

This is a positive estimate for the full physical current response. In particular it tends to zero at fixed \(z>0\) as \(\eta\downarrow0\), with an explicit power. No replacement of the vector current by a scalar twist character has been made.

## Fractional chiral primitive

Let \(H_B=-iB\), and let \(\nu_{J_z}^{B}\) be its finite positive spectral measure in one component of \(J_z\). Since the multiplier of \(Q_\eta^*Q_\eta\) is \(\eta^2/(\eta^2+\omega_B^2)\), equation (9) implies

\[
\boxed{
\nu_{J_z}^{B}([-\eta,\eta])
\leq C_{p,r}\eta^\gamma z^{-1-\vartheta}
L_\eta^{\vartheta/2}L_z^{(1-\vartheta)/2}.
}
\tag{11}
\]

The spectral atom at zero vanishes. Integrating (11) over dyadic frequency shells shows that

\[
\boxed{
|H_B|^{-\sigma}J_z\in L^2
\qquad\text{for every }0<\sigma<\gamma/2.
}
\tag{12}
\]

For example (10) gives every \(\sigma<1/52\). More quantitatively, the contribution from \(|\omega_B|\leq1\) is bounded by

\[
C_{p,r,\sigma}\,
z^{-1-\vartheta}L_z^{(1-\vartheta)/2},
\qquad
C_{p,r,\sigma}\leq
C_{p,r}(\gamma-2\sigma)^{-1-\vartheta/2}
\]
when \(\gamma-2\sigma\) is bounded above. Frequencies outside that interval contribute at most \(\|J_z\|_2^2\).

The parameters can be optimized within this interpolation argument. As \(r\uparrow4\),
\[
\gamma\uparrow
\frac{2p(2-p)}{(4-p)(28-10p)}.
\]
The maximum over \(1<p<2\) occurs at \(p=(7-\sqrt7)/3\), and equals
\[
\gamma_*=\frac{11-4\sqrt7}{9}.
\]
Since \(r<4\) is required, the conclusion is the strict range

\[
\boxed{
|H_B|^{-\sigma}J_z\in L^2
\quad\text{for every}\quad
0<\sigma<\frac{11-4\sqrt7}{18}.
}
\tag{13}
\]

This is a sufficient fractional inverse order from the present inputs, not a sharp dynamical exponent. In particular it does not provide a full \(H_B^{-1}\) primitive.

## Joint space-time spectral form

The estimate can also be expressed directly in the spin's actual joint spectrum. Let \(\mu_n\) be the joint spectral measure of \(n_0^z\) for lattice translation, \(H_A=-iA\), and \(H_B=-iB\). Its total mass is \(1/3\); its spatial marginal is \(dk/(6\pi)\). Denote the joint variables by \((k,\omega_A,\omega_B)\).

The regularized continuity equation is

\[
(I-\tau_{-1})J_z^z
=A(z-A)^{-1}n_0^z.
\]

The current \(J_z\) has no spatial invariant component. It is a translation-covariant zero-mean \(L^2\) observable of the ergodic iid spin state. Joint spectral calculus therefore gives the exact positive identity

\[
\boxed{
\|Q_\eta J_z^z\|_2^2
=\int
\frac{\eta^2}{\eta^2+\omega_B^2}
\frac{\omega_A^2}{z^2+\omega_A^2}
\frac{\mu_n(dk,d\omega_A,d\omega_B)}
{|1-e^{ik}|^2}.
}
\tag{14}
\]

The value at the zero spatial mode is understood through the spectral identity; there is no current atom there. The integral is finite because \(J_z\in L^2\). With common clock \(\kappa\), the right side is divided by \(\kappa^2\).

Equations (9) and (14) give a quantitative positive bound on simultaneous small chiral frequency and nonzero Ishimori frequency, including its physical momentum weight. This is more information than a signed mixed temporal moment. It is consistent with the already proved [equality of the physical invariant projections](frame-corrector-mixing.md); that equality is prior input, not a new conclusion of this note.

For a summable spin packet \(S_f=\sum_jf_jn_j^z\), the integrated continuity equation similarly gives

\[
\boxed{
\|Q_\eta(U_T-I)S_f\|_2^2
\leq C_{p,r}\|\Delta f\|_{\ell^1}^2
\eta^\gamma T^{1+\vartheta}
L_\eta^{\vartheta/2}
[\log(e+T)]^{(1-\vartheta)/2}.
}
\tag{15}
\]

This uses the actual translated current integrals and their ordinary norms. It is not a translation-summed susceptibility bound.

## Positive response of the area force

Use the exact notation of [the nonlinear chiral-current decomposition](chiral-current-area.md), at unit clock:

\[
b_{\eta,j}=(\eta-B)^{-1}a_j,\qquad
\widetilde n_{\eta,j}=Q_\eta n_j,\qquad
c_{\eta,j}=\widetilde n_{\eta,j}\times b_{\eta,j},
\]

\[
F_{\eta,j}
=(b_{\eta,j-1}-b_{\eta,j})\times B b_{\eta,j}.
\]

That decomposition gives the actual identity

\[
(z-A)^{-1}Q_\eta F_{\eta,j}
=Q_\eta J_{z,j}-\eta(z-A)^{-1}c_{\eta,j}.
\tag{16}
\]

The second term has squared norm at most
\[
C\eta z^{-2}L_\eta^{1/2}
\]
by the primitive bound and the \(L^2\) resolvent norm. Combining this with (9) proves

\[
\boxed{
\|(z-A)^{-1}Q_\eta F_{\eta,j}\|_2^2
\leq C_{p,r}\left[
\eta^\gamma z^{-1-\vartheta}
L_\eta^{\vartheta/2}L_z^{(1-\vartheta)/2}
+\eta z^{-2}L_\eta^{1/2}
\right].
}
\tag{17}
\]

Thus the previously isolated area force has a quantitative vanishing positive response at fixed \(z\). The whole area term is retained; no independent-time or scalar-isotropy substitution is made. Equation (17) still does not assert \(Q_\eta F_{\eta,j}\in L^2\) before the \(A\)-resolvent.

## Scale that remains uncontrolled

The gain in \(\eta\) comes with a loss in \(z\) or \(T\). For a physical packet of length \(\delta^{-2}\), preserving the source by the known chiral comparison requires
\[
\frac{\delta^2}{\eta_\delta}\sqrt{\log(e/\eta_\delta)}\to0.
\]
At \(z\asymp\delta^3\), neither (15) nor the point response (17), summed by the available \(\ell^1\) bound, tends to the required critical estimate. Optimizing the point-current gauge with its primitive cost likewise does not improve the existing unfiltered \(T\sqrt{\log T}\) variance bound using these exponents alone.

The missing information is still spatial covariance or a more efficient combined dynamical cancellation. The new result is a positive joint-frequency power bound, a genuine fractional chiral primitive for the \(A\)-regularized vector current, and a quantitative estimate for its nonlinear area response. It supplies an actual complementary-response input without identifying the KPZ profile.
