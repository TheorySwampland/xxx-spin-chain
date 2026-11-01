# The source cost of scalar cross-flow regularization

Date: 2026-11-01. Status: exact positive variational calculation for actual twist-character observables, not independently reviewed. No numerical computation was performed.

The scalar twist theorem gives an actual \(L^2\) derivative after averaging along the perpendicular commuting flow. The averaged source's physical contact must be tracked at the same time: for a scalar source with no joint invariant part, an increasingly narrow Abel filter loses all of that contact. The entire class of filters depending only on the perpendicular generator can nevertheless be optimized exactly. Its optimal source capacity depends on the radial spectral measure, and is generally smaller than the actual time resolvent.

This identifies a condition on using scalar energy or twist sectors in a domain lift. It does not extend spectral isotropy to vector spin observables, and it does not replace a spin-times-energy product by two independent time processes.

## Actual radial spectral data

Let \(\mathsf A=iH_A\) and \(\mathsf B=iH_B\) be the commuting selected generators. Let \(f\) be a globally rotation-invariant observable of one twist character, normalized by \(\|f\|_2=1\). By [the twist-character theorem](twist-invariant-spectrum.md), its joint spectral measure has a uniform angle at every positive radius:

\[
\mu_f(d\omega_A,d\omega_B)
=\eta_f(dr)\frac{d\phi}{2\pi},
\qquad
\omega_A=r\cos\phi,\quad\omega_B=r\sin\phi.
\tag{1}
\]

The radial measure \(\eta_f\) has mass one. Put \(m_0=\eta_f(\{0\})\), and suppose

\[
m_1=\int r\,\eta_f(dr)<\infty.
\tag{2}
\]

Centered bond-energy observables and finite energy packets satisfy (2), as proved in the cited note. Their low-radius measure, and hence their joint invariant part, remain dynamical quantities.

The actual \(A\)-resolvent is

\[
R_f(s)=\int\frac{\eta_f(dr)}{\sqrt{s^2+r^2}},
\qquad s>0.
\tag{3}
\]

All statements below use this actual joint spectral measure. No source-space closure or substitute time generator is introduced.

## Contact lost by an Abel filter

Let
\[
Q_\eta=\eta(\eta-\mathsf B)^{-1},\qquad \eta>0.
\]

Angular integration gives both source and derivative norms:

\[
\boxed{
r_\eta:=\langle f,Q_\eta f\rangle
=\|Q_\eta f\|_2^2
=\int\frac{\eta}{\sqrt{\eta^2+r^2}}\,\eta_f(dr),
}
\tag{4}
\]

\[
\boxed{
\|\mathsf A Q_\eta f\|_2^2
=\eta\int[\sqrt{\eta^2+r^2}-\eta]\,\eta_f(dr).
}
\tag{5}
\]

The imaginary part of the contact in (4) vanishes by the symmetric angular law. Formula (5) is the actual cross-flow smoothing identity; in particular its right side is at most \(\eta m_1\).

However \(r_\eta\to m_0\). If \(m_0=0\), the normalized unit-contact lift

\[
Y_\eta=\frac{Q_\eta f}{r_\eta},
\qquad \langle f,Y_\eta\rangle=1,
\]

has

\[
\boxed{
\|Y_\eta\|_2^2=\frac1{r_\eta}\longrightarrow\infty.
}
\tag{6}
\]

Thus the small unnormalized derivative in (5) is not a bounded-norm slow lift of that scalar source.

There is a sharper comparison when
\[
m_{-1}:=\int_{(0,\infty)}r^{-1}\eta_f(dr)<\infty,\qquad m_0=0.
\]
Dominated convergence in (4)–(5) gives

\[
r_\eta\sim\eta m_{-1},\qquad
\|\mathsf A Q_\eta f\|_2^2\sim\eta m_1,
\]

\[
\boxed{
\|Y_\eta\|_2^2\sim\frac1{\eta m_{-1}},
\qquad
\|\mathsf A Y_\eta\|_2^2
\sim\frac{m_1}{\eta m_{-1}^2}.
}
\tag{7}
\]

The unit-contact derivative then diverges. When \(m_0>0\), the filter instead retains the already jointly invariant projection. None of these conclusions assumes that the invariant algebra is trivial.

## Complete perpendicular-filter trial space

The Abel filter is only one possible choice. Consider the full cyclic space

\[
\mathcal V_B(f)=
\overline{\{h(H_B)f:\ h\text{ bounded Borel}\}}.
\tag{8}
\]

For \(y\in\mathbb R\), define the two nonnegative densities

\[
\rho_0(y)=\int_{r>|y|}
\frac{\eta_f(dr)}{\pi\sqrt{r^2-y^2}},
\qquad
\rho_2(y)=\int_{r>|y|}
\frac{\sqrt{r^2-y^2}}{\pi}\,\eta_f(dr).
\tag{9}
\]

The first is the nonzero-radius \(H_B\) spectral density. The second retains the conditional \(H_A^2\) weight. It is finite because \(\rho_2(y)\leq m_1/\pi\). Joint spectral calculus gives

\[
\|h(H_B)f\|_2^2
=m_0|h(0)|^2+\int |h(y)|^2\rho_0(y)\,dy,
\]

\[
\boxed{
\|\mathsf A h(H_B)f\|_2^2
=\int |h(y)|^2\rho_2(y)\,dy,
}
\tag{10}
\]

whenever the second integral is finite. This is an exact criterion for an actual \(A\)-domain vector in the trial class.

The restricted positive resolvent capacity is

\[
\mathcal C_B(s;f)=
\sup_{\substack{Y\in\mathcal V_B(f)\\Y\in D(\mathsf A)}}
\left[
2\operatorname{Re}\langle f,Y\rangle
-s\|Y\|_2^2-s^{-1}\|\mathsf AY\|_2^2
\right].
\tag{11}
\]

Pointwise optimization of \(h\) in (10) yields

\[
\boxed{
\mathcal C_B(s;f)
=\frac{m_0}{s}
+\int_{\mathbb R}
\frac{\rho_0(y)^2}
{s\rho_0(y)+s^{-1}\rho_2(y)}\,dy
\leq R_f(s).
}
\tag{12}
\]

The integrand is defined as zero where \(\rho_0=0\). On its positive set, let
\[
v(y)=\frac{\rho_2(y)}{\rho_0(y)}
=\mathbb E[\omega_A^2\mid \omega_B=y].
\]
An optimal filter is

\[
\boxed{
h_s(y)=\frac{s}{s^2+v(y)},
}
\tag{13}
\]

with value \(1/s\) on the joint zero atom. It is bounded by \(1/s\), and
\[
v(y)|h_s(y)|^2\leq\frac14.
\]
Thus it gives a genuine \(L^2\) generator-domain vector, even when \(f\notin D(\mathsf A)\). Its source contact and positive energy both equal (12). The upper bound in (12) follows because the unrestricted variational formula is the actual resolvent.

This optimization is over every perpendicular spectral filter, including signed, nonmonotone, and \(s\)-dependent filters. Knowing the single number \(m_1\) is not enough to evaluate it: the conditional radius distribution at each \(H_B\) frequency remains essential.

## A sharp distinction between one radius and a radial mixture

If the radial measure is supported on one positive radius \(R\), then
\[
v(y)=R^2-y^2,\qquad |y|<R.
\]
The optimal filter (13) is then a function of the exact \(H_A^2\) multiplier on this source, and

\[
\boxed{
\mathcal C_B(s;f)=R_f(s)=\frac1{\sqrt{s^2+R^2}}.
}
\tag{14}
\]

It concentrates near \(|\omega_B|=R\), where the perpendicular \(A\) frequency is small. This differs from an Abel filter, which selects \(\omega_B\) near zero.

For a radial mixture, \(H_B\) alone does not determine \(H_A^2=r^2-H_B^2\), and the inequality in (12) can be strict. The following exact low-frequency result makes this loss quantitative. Assume \(m_0=0\), \(m_1<\infty\), and \(m_{-1}<\infty\). Let
\[
R_*=\operatorname*{ess\,sup}_{\eta_f} r\in(0,\infty].
\]
Then

\[
\boxed{
\lim_{s\downarrow0}\mathcal C_B(s;f)
=
\begin{cases}
\eta_f(\{R_*\})/R_*,&R_*<\infty,\\
0,&R_*=\infty.
\end{cases}
}
\tag{15}
\]

In contrast, the actual response satisfies \(R_f(s)\to m_{-1}>0\). In particular a radial measure without an outermost atom loses all of this finite zero-frequency capacity when trials are restricted to \(\mathcal V_B(f)\).

Here is a proof of (15). First, \(\rho_0\in L^{3/2}(\mathbb R)\). The arcsine density at radius \(r\) has \(L^{3/2}\) norm \(C r^{-1/3}\), and Minkowski's inequality applies because the assumed inverse first moment bounds \(\int r^{-1/3}\eta_f(dr)\).

On any interval \(|y|\leq M<R_*\), positive mass at radii strictly above \(M\) gives a uniform lower bound \(\rho_2(y)\geq c_M>0\). The integrand in (12) tends pointwise to zero there and obeys
\[
\frac{\rho_0^2}{s\rho_0+s^{-1}\rho_2}
\leq\frac{\rho_0^{3/2}}{2\sqrt{\rho_2}}.
\]
Dominated convergence therefore removes every such compact interior interval.

For \(|y|>M\), only radii \(r>M\) contribute. The integral over this region is bounded by the unrestricted resolvent of that radial tail, hence by
\[
\int_{r>M}r^{-1}\eta_f(dr).
\]
If \(R_*=\infty\), let \(M\to\infty\); the bound tends to zero. If \(R_*<\infty\), let \(M\uparrow R_*\); the bound tends to \(\eta_f(\{R_*\})/R_*\). This proves the required upper limit.

For the matching lower limit at finite \(R_*\), use the admissible filter
\[
h_s(y)=\frac{s}{s^2+R_*^2-y^2},\qquad |y|\leq R_*.
\]
Since \(v(y)\leq R_*^2-y^2\), its actual positive energy is at most its source contact. Its variational value is consequently at least that contact, which equals
\[
\int
\frac{s\,\eta_f(dr)}
{\sqrt{(s^2+R_*^2)(s^2+R_*^2-r^2)}}.
\]
The integrand is bounded by \(1/\sqrt{s^2+R_*^2}\) and tends to zero except at \(r=R_*\), where it tends to \(1/R_*\). Dominated convergence gives the lower limit and completes the proof.

## Implication for a domain-lift route

The scalar cross-flow theorem does produce actual generator-domain vectors, and (12)–(13) give the best ones accessible from \(B\)-functional filtering of a specified scalar source. It does not, by itself, provide a bounded-norm source-preserving lift on a smaller frequency scale. The Abel tradeoff (6)–(7) is explicit, and a radial mixture can have the stronger capacity loss (15).

The assumptions on \(m_{-1}\) in (15) are not known for the energy packets of interest and must not be inserted silently. If that moment diverges, the low-radius sector is itself unresolved. Resolving that sector, or retaining enough joint radial information in a larger trial class, is precisely what would be needed to turn the scalar regularization into a useful low-frequency estimate.

For physical spin, the source is in a vector representation and the temporal frame survives the spatial twist. The radial formulas therefore do not apply to a spin-times-energy product. Such a product needs its own source Gram and a bound on the additional vector commutator. This is compatible with the nonlocal temporal-domain route in [the actual memory formulation](singular-source-memory.md) and with the finite-cylinder obstruction in the Owner-supplied [current-spectrum attempt](../input/README.md): none of the constructions above treats a nonconstant cylinder as an \(L^2\) generator-domain vector.
