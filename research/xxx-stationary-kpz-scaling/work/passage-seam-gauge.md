# A local passage gauge and its boundary force

Date: 2026-11-01. Status: exact localized weak-generator decomposition, evaluated seam mark, and identification of the remaining singular boundary source; not a completed spatial susceptibility estimate. Not independently reviewed. No numerical computation was performed.

The passage integral defines a local cylinder primitive whose outgoing seam carries exactly the evaluated current impulse. Its regular interior error is small in $L^2$. Differentiating its dependence on the finitely many exterior spins, however, creates singular boundary currents. Those terms cannot be included in the interior error or removed by adding one more finite guard. This is the concrete limitation of using the actual passage comparison as an unconditional finite-range spatial error estimate.

## Smooth local source

Fix a dyadic scale $\epsilon$. Start with the shell source and its original local geometry cutoff. Replace its sharp scalar boundaries by smooth transitions of width $\delta$, and remove an angular band $|P_x|/|P|\lesssim\gamma$. Denote the resulting rotation-covariant finite-cylinder source by $\widetilde f_j$.

The exact difference from the sharp source is a finite-cylinder function supported on ordinary source collars. Its squared norm is bounded by

\[
\|f_j-\widetilde f_j\|_2^2
\leq C b_0^{-D}(\delta+\gamma),
\tag{1}
\]

for a fixed finite degree, after the collar widths are expressed in the fixed source coordinates. The current shell contributes probability $O(\epsilon^2)$ and squared amplitude $O(\epsilon^{-2})$, so these factors cancel in (1). A finite-range centered source has a spatial coefficient bound at most its range times its squared norm. Thus this smoothing error is an actual small spatial source when $\delta,\gamma$ are chosen as sufficiently small positive powers relative to the original cutoff. It is not silently discarded.

Choose smooth momentum and local gap cutoffs whose supports contain the retained source and vanish before the coordinate denominators degenerate. An additional finite number of internal gap cutoffs can be included when defining the primitive below. They alter (1) by further ordinary collar or bad-gap terms. They do not impose a bound on the current outside the outermost spin on which the primitive depends.

## Frozen primitive and evaluated seam

Use the local cylinder variables $P$, $x$, $y$, the invariant phase $\chi=y-tx$, and $t=P_y/P_x$. The frozen scaled velocity is

\[
V_x=-\frac{2\kappa P_x}{|P|^2}.
\]

For the right-going orientation $V_x>0$, write the frozen physical source as $\epsilon^{-1}\Gamma_\delta(x,\chi,P;\mathbf p)$, where $\mathbf p$ denotes the finite retained background-spin list and all smooth scalar source cutoffs. Define

\[
F(x,\chi,P;\mathbf p)
=\frac1{V_x}\int_{-\infty}^x
\Gamma_\delta(s,\chi,P;\mathbf p)\,ds.
\tag{2}
\]

The source support lies in $|x|\leq C\log\Lambda$. Choose an outgoing cutoff $\vartheta(x)$ which is one on this support, falls smoothly to zero on an outer matching collar, and vanishes beyond it. Set

\[
H_j=\vartheta(x)F,
\qquad
S_j=-\epsilon^{-1}V_x\vartheta'(x)F.
\tag{3}
\]

All cutoff factors needed to extend these expressions smoothly by zero are included in $\Gamma_\delta$ or $H_j$. The primitive is a bounded smooth finite-cylinder observable for each fixed collection of positive cutoffs. If $B_0$ denotes the frozen local differential field in physical time, then

\[
\boxed{B_0H_j=\widetilde f_j-S_j.}
\tag{4}
\]

On the outgoing seam, the integral in (2) has reached the complete frozen impulse $J_\delta$. Therefore

\[
\boxed{\int_{\rm one\ frozen\ seam}S_j\,dt=J_\delta.}
\tag{5}
\]

This is the reward in [the evaluated phase cocycle](full-passage-phase-cocycle.md), with its actual smooth source mask. The seam construction retains the invariant and incoming phase. It does not replace the impulse by its phase average.

The uniform spherical-length bound gives $|F|\leq2\pi\kappa^{-1}\sqrt{1+t^2}$ before multiplication by the fixed scalar cutoffs. Its finitely many derivatives have polynomial bounds in the inverse source, momentum, angular, and smoothing margins. The matching coordinate formulas and compact support are algebraic apart from logarithms, so one fixed degree suffices. The primitive and seam are local functions of the retained spin coordinates.

## Exact boundary term

Suppose the finite support of $H_j$ is the spin interval $[\ell,r]$. Write $D_iH_j$ for its tangential spin derivative, interpreted componentwise for a vector-valued primitive. With

\[
a_i=\frac{n_i+n_{i+1}}{1+n_i\cdot n_{i+1}},
\]

the actual chiral differential expression is exactly

\[
BH_j
=\kappa\sum_{i=\ell}^{r-1}(D_{i+1}H_j-D_iH_j)a_i
+\kappa D_\ell H_j a_{\ell-1}
-\kappa D_rH_j a_r.
\tag{6}
\]

Let $B_{\rm int}H_j$ be the sum over internal bonds in (6). Equations (4) and (6) give the exact weak decomposition

\[
\boxed{
\widetilde f_j
=BH_j+S_j+R_j^{\rm int}+R_j^{\rm bdry},
}
\tag{7}
\]

\[
R_j^{\rm int}=(B_0-B_{\rm int})H_j,
\qquad
R_j^{\rm bdry}
=-\kappa D_\ell H_j a_{\ell-1}
+\kappa D_rH_j a_r.
\tag{8}
\]

The equality holds in every $L^p$, $1<p<2$, on the fixed smooth cutoff domain, and as the corresponding integrated identity along the selected flow. It does not place the nonconstant cylinder $H_j$ in the $L^2$ generator domain.

The weighted outer-cylinder residual controls $R_j^{\rm int}$. The actual scaled interior field differs from the frozen cylinder by $C\epsilon^{1/3}$ times a fixed polynomial in the cutoffs on the matching tube. The physical residual is consequently bounded by $C\epsilon^{-2/3}$ times that polynomial. The canonical tube measure is at most $C\epsilon^2L$ times another cutoff polynomial. Thus, for fixed finite degrees,

\[
\boxed{
\|R_j^{\rm int}\|_2^2
\leq C\epsilon^{2/3}\Lambda^D\delta^{-D}L^D.
}
\tag{9}
\]

This finite-cylinder interior error has the same type of small spatial coefficient bound. The small positive power survives sufficiently small power choices of every cutoff and smoothing width. Formula (9) concerns only the internal sum in (6); it does not estimate either exterior current in (8).

## Conditional boundary law

Condition on all retained spins at the left endpoint. The fresh exterior spin is uniform. The current can be written

\[
a_{\ell-1}=n_\ell+v,
\qquad v\in T_{n_\ell}S^2,
\qquad
d\mathbb P(v)=\frac{d^2v}{\pi(1+|v|^2)^2}.
\tag{10}
\]

The radial part $n_\ell$ is killed by the tangential derivative. For a fixed derivative matrix $D_\ell H_j$, direct integration gives

\[
\mathbb E\bigl[|D_\ell H_jv|^2\mathbf1_{\{|v|\leq R\}}
\mid\text{retained spins}\bigr]
\]

\[
=\frac{\|D_\ell H_j\|_{\rm HS}^2}{2}
\left[\log(1+R^2)+\frac1{1+R^2}-1\right].
\tag{11}
\]

Unless this derivative vanishes, the conditional second moment diverges logarithmically. The right endpoint has the same law. The rare support of the primitive makes the divergence coefficient small, but does not make the second moment finite. For example the cutoff estimates imply

\[
\mathbb E\|D_\ell H_j\|_{\rm HS}^2
\leq C\epsilon^2\Lambda^D\delta^{-D}L^D,
\tag{12}
\]

so truncating the exterior current at a power of $\epsilon^{-1}$ would give a small $L^2$ quantity. Removing that truncation requires an estimate for its actual time response; (12) alone does not justify it.

This is the previously established finite-cylinder domain obstruction applied to the passage primitive. The general obstruction, recalled in [the short-window response note](short-window-spatial-response.md), forces a smooth finite-cylinder observable with $BH\in L^2$ to be constant. Extending the cutoff by one extra guard simply moves the derivative in (10) to the new outermost spin. No finite extension removes the issue.

## Remaining use

The corrector term itself has a controlled time integral:

\[
\int_0^hG_B(s)BH_j\,ds=G_B(h)H_j-H_j
\tag{13}
\]

in the weak-generator formulation, with an $L^2$ right-hand side. Translation covariance and unitarity also control its spatial coefficient norm from the static finite-range norm of $H_j$. The evaluated seam has the signed one-train bounds proved in [the actual passage estimate](actual-passage-current-bound.md), after the stated comparison. The interior residual and the static smoothing difference are genuinely small finite-range $L^2$ sources.

The term left by this construction is the explicit boundary-force response $R_j^{\rm bdry}$ in (8), together with the stationary accounting of all seam trains and their incomplete end pieces. A proof must either control that boundary response after actual time integration, retain cancellations when the seam fields are summed in space, or use a nonlocal primitive with a controlled boundary limit. The stopped local estimate (9) does not supply any of those steps. Accordingly the local gauge provides an evaluated seam and a precise residual source, but does not complete the translation-summed current susceptibility.
