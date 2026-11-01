# Joint spectral isotropy for twist-invariant observables

Date: 2026-11-01. Status: exact spectral consequence of the selected commuting hierarchy, not independently reviewed. No numerical computation was performed.

The spatial twist rotates the two commuting time directions on the rotation-invariant observable algebra. If an observable is fixed by that twist, or transforms by one fixed circle character, its joint temporal spectral measure is rotationally symmetric. Its one-time covariance is therefore a mixture of Bessel functions, and its one-time spectral measure is absolutely continuous except possibly at zero. Every nonzero such observable has spectral weight arbitrarily near zero and cannot be an $L^2$ time coboundary.

Bond-energy observables satisfy these hypotheses. Their spatial covariance is exactly the same under the Ishimori and chiral flows. This distinguishes energy transport from the nonzero equilibrium spin-current drift of the chiral flow. It supplies a genuine invariant-sector response formula, but does not determine the physical spin profile.

## Rotating the commuting times

Let $G_A(t)$ and $G_B(s)$ be the selected critical groups constructed in [the twist hierarchy](twist-hierarchy.md), with unit coefficients for the local fields $A,B$. A common physical coefficient $\kappa$ can be absorbed into both time arguments. Let $\mathcal I$ be the Hilbert space of observables invariant under simultaneous global spin rotations. The anchored spatial twist $D_\theta$ induces a measure-preserving circle action on this quotient algebra.

The exact mixed-flow identification in the hierarchy note gives, at the level of configuration maps on the quotient,

\[
\boxed{
D_\theta\Phi_A(t)D_{-\theta}
=\Phi_A(t\cos\theta)\Phi_B(t\sin\theta).
}
\tag{1}
\]

The common temporal rotation disappears only on the quotient. On actual spin observables it must be retained. Using the group identity for $D_\theta$ and setting $\theta=\pi/2$ in (1) gives the companion identity for $\Phi_B$. Together they imply

\[
\boxed{
D_\theta\Phi_A(t)\Phi_B(s)D_{-\theta}
=\Phi_A(t\cos\theta-s\sin\theta)
\Phi_B(t\sin\theta+s\cos\theta).
}
\tag{2}
\]

The inverse rotation occurs if all identities are written in the opposite Koopman pullback convention; the rotational invariance below is independent of that choice.

Let $f\in\mathcal I\cap L^2$ satisfy $f\circ D_\theta=e^{im\theta}f$ for every $\theta$, for one integer $m$. The invariant case is $m=0$. Its joint covariance is

\[
C_f(t,s)=\langle f,G_A(t)G_B(s)f\rangle.
\]

Equation (2), invariance of the state and cancellation of the source's two character factors show that $C_f$ depends only on $\sqrt{t^2+s^2}$. By the joint spectral theorem for the two commuting groups, there is a finite positive measure $\mu_f$ on $\mathbb R^2$ such that

\[
C_f(t,s)=\int e^{i(t\omega_A+s\omega_B)}
\,\mu_f(d\omega_A,d\omega_B).
\tag{3}
\]

Uniqueness of the Fourier transform of a finite measure proves that $\mu_f$ is invariant under every planar rotation.

## Radial measure and exact Bessel representation

Let $\eta_f$ be the pushforward of $\mu_f$ under $r=(\omega_A^2+\omega_B^2)^{1/2}$. It has mass $\|f\|_2^2$. Rotational invariance makes the conditional angular measure uniform for every $r>0$. Define

\[
J_0(x)=\frac1{2\pi}\int_0^{2\pi}e^{ix\cos\phi}\,d\phi.
\]

Then

\[
\boxed{
C_f(t,s)=\int_{[0,\infty)}
J_0\!\left(r\sqrt{t^2+s^2}\right)\,\eta_f(dr).
}
\tag{4}
\]

This is the actual selected covariance, not a proposed closed model. The radial measure remains to be determined by the dynamics.

In particular the spectral measure of $f$ for either one of the two time groups is

\[
\boxed{
\nu_f(d\omega)=\eta_f(\{0\})\delta_0(d\omega)
+\left[\int_{r>|\omega|}
\frac{\eta_f(dr)}{\pi\sqrt{r^2-\omega^2}}\right]d\omega.
}
\tag{5}
\]

The expression in brackets is an integrable density, with possible integrable divergences. It follows by projecting uniform angular measure on a circle of radius $r$ onto one coordinate and then using Tonelli. Thus no nonzero temporal atom, and no singular continuous part away from zero, can occur for this source.

The angular representation also gives an exact positive resolvent formula:

\[
\boxed{
\langle f,(z-iH_A)^{-1}f\rangle
=\int_{[0,\infty)}\frac{\eta_f(dr)}{\sqrt{z^2+r^2}},
\qquad z>0,
}
\tag{6}
\]

where $G_A(t)=e^{itH_A}$. To verify it, integrate (4) against $e^{-zt}$, use the bounded angular representation of $J_0$, and evaluate

\[
\frac1{2\pi}\int_0^{2\pi}
\frac{z\,d\phi}{z^2+r^2\cos^2\phi}
=\frac1{\sqrt{z^2+r^2}}.
\]

The same formula holds for $H_B$. In joint functional calculus it is equivalently

\[
\langle f,(z-iH_A)^{-1}f\rangle
=\langle f,(z^2+H_A^2+H_B^2)^{-1/2}f\rangle.
\tag{7}
\]

Equation (7) is an identity of these source matrix elements. It is not an operator equality on the full spin Hilbert space.

## Positive regularization by the perpendicular flow

The same isotropy gives an actual positive estimate for a derivative that may have infinite instantaneous variance. Put $\mathsf A=iH_A$, $\mathsf B=iH_B$, and suppose

\[
\int r\,\eta_f(dr)<\infty.
\]

Define $Y_\eta=\eta(\eta-\mathsf B)^{-1}\mathsf Af$ first by joint spectral multiplication, with $\eta>0$. Angular integration gives exactly

\[
\boxed{
\|Y_\eta\|_2^2
=\int\frac{\eta^2\omega_A^2}{\eta^2+\omega_B^2}\,d\mu_f
=\eta\int\bigl[\sqrt{\eta^2+r^2}-\eta\bigr]\,\eta_f(dr)
\leq\eta\int r\,\eta_f(dr).
}
\tag{7a}
\]

Indeed on a circle of radius $r$ the angular average of the multiplier is

\[
\frac1{2\pi}\int_0^{2\pi}
\frac{\eta^2r^2\cos^2\phi}{\eta^2+r^2\sin^2\phi}\,d\phi
=\eta\sqrt{\eta^2+r^2}-\eta^2.
\]

Thus a derivative with divergent second moment can become a genuine $L^2$ vector after averaging along the other commuting time, with squared norm $O(\eta)$. More precisely,

\[
\boxed{\eta^{-1}\|Y_\eta\|_2^2
\longrightarrow\int r\,\eta_f(dr)
\quad(\eta\downarrow0).}
\tag{7b}
\]

This follows by dominated convergence, since $0\leq\sqrt{\eta^2+r^2}-\eta\leq r$.

When $f$ has an actual $L^p$ derivative $\mathsf Af$, $1<p<2$, the vector in (7a) agrees with the usual $L^p$ Abel integral $\eta\int_0^\infty e^{-\eta t}G_B(t)\mathsf Af\,dt$. To justify this without assuming an $L^2$ derivative, mollify $f$ by $e^{-\epsilon(H_A^2+H_B^2)}$. This is a positive Gaussian average of the two commuting Koopman groups and contracts every $L^p$. The mollified vectors have $L^2$ derivatives, while their derivatives converge to $\mathsf Af$ in $L^p$. Their Abel averages converge in $L^2$ by the integrable spectral multiplier in (7a), and in $L^p$ by isometry and the Abel integral. Both limits therefore represent the same observable.

The centered bond energy in (13) satisfies the first radial moment hypothesis. Its $L^q$ norm is finite for every finite $q$, and its energy-flux derivative belongs to $L^{3/2}$: each flux is a product of two tangent variables whose $3/2$ moments are finite. Consequently

\[
\|G_A(t)f-f\|_{3/2}\leq C|t|,
\qquad \|G_A(t)f-f\|_6\leq C,
\]

\[
\|G_A(t)f-f\|_2^2\leq C\min\{1,|t|^{4/3}\}.
\tag{7c}
\]

Interpolation gives the last inequality. Exponential time integration bounds the one-time frequency tail by $C\Omega^{-4/3}$ for $\Omega\geq1$, so its first absolute moment is finite. Angular integration then gives

\[
\int r\,\eta_f(dr)=\frac\pi2\int|\omega|\,\nu_f(d\omega)<\infty.
\tag{7d}
\]

Finite energy packets have the same conclusion. This proves cross-flow smoothing of their actual energy derivatives, rather than only a formal Ward identity. It does not prove the corresponding bound for the vector spin current: that source is affected by the temporal frame and does not satisfy the fixed-source hypotheses of the isotropy theorem.

## Long-time limit and the zero-frequency part

For every $r>0$, $J_0(rt)\to0$ as $|t|\to\infty$. This follows, for example, from the Riemann–Lebesgue lemma applied to the integrable arcsine density in (5) at fixed $r$. Since $|J_0|\leq1$, dominated convergence proves

\[
\boxed{
\lim_{|t|\to\infty}\langle f,G_A(t)f\rangle
=\lim_{|t|\to\infty}\langle f,G_B(t)f\rangle
=\eta_f(\{0\})
=\|P_{\ker H_A\cap\ker H_B}f\|_2^2.
}
\tag{8}
\]

The atom at zero for either individual generator equals the joint zero atom on this source. Centering $f$ removes its constant component, but does not prove that every remaining joint invariant projection vanishes. No ergodicity or complete mixing statement is assumed.

Polarization extends (4), (6), and (8) to cross correlations of any two globally rotation-invariant observables with the same twist character, with a signed radial cross measure. In particular the one-time groups have a weak limit on each such compressed character subspace, given by their common joint invariant projection. Cross correlations between different characters are not radial; the next argument handles their angular dependence separately.

## Extension to the whole rotation-invariant algebra

The absence of nonzero singular spectrum and the weak long-time limit extend beyond a single character. The twist circle acts strongly continuously on $\mathcal I$: this is immediate for bounded local cylinders from the finite-product construction, and density extends it to $L^2$. Hence every $f\in\mathcal I$ has orthogonal character components

\[
f_m=\frac1{2\pi}\int_0^{2\pi}e^{-im\theta}(f\circ D_\theta)\,d\theta,
\qquad f^{(M)}=\sum_{|m|\leq M}f_m\longrightarrow f\quad\text{in }L^2.
\tag{8a}
\]

For two character components, the joint cross-spectral measure on every circle of positive radius is an angular character times uniform angular measure. This follows from (2): rotating that measure multiplies it by the fixed character of index $m-n$. Its projection onto either coordinate is therefore absolutely continuous, since its absolute angular weight is bounded by a constant times the uniform-circle weight. At radius zero the cross measure vanishes unless $m=n$.

It follows that the one-time spectral measure of every finite character sum is absolutely continuous away from zero. This property passes to $f$: the difference of the scalar spectral measures of $f$ and $f^{(M)}$ has total variation at most

\[
\|f-f^{(M)}\|_2\bigl(2\|f\|_2+\|f-f^{(M)}\|_2\bigr).
\tag{8b}
\]

Thus every Lebesgue-null subset of $\mathbb R\setminus\{0\}$ has zero limiting spectral mass. For each character the zero spectral projection of either generator equals the joint zero projection, as seen from (5). Norm approximation extends this equality to all of $\mathcal I$. Therefore

\[
\boxed{
P_{\ker H_A}|_{\mathcal I}=P_{\ker H_B}|_{\mathcal I}
=P_{\ker H_A\cap\ker H_B}|_{\mathcal I},
}
\tag{8c}
\]

and, for every $f,g\in\mathcal I$,

\[
\boxed{
\lim_{|t|\to\infty}\langle f,G_A(t)g\rangle
=\lim_{|t|\to\infty}\langle f,G_B(t)g\rangle
=\langle f,P_{\ker H_A\cap\ker H_B}g\rangle.
}
\tag{8d}
\]

The Riemann–Lebesgue lemma for the absolutely continuous part proves this last statement, with polarization handling cross measures. No decay rate or triviality of the common invariant algebra is established. The explicit radial formulas (4)–(7) and the strict inverse-domain bound below still require a single character: angular weights of a general source may vanish at zero projected frequency, so that bound must not be extended merely from (8d).

## A strict coboundary restriction

Every nonzero fixed source described above has weight at arbitrarily small one-time frequency. If $\eta_f(\{0\})>0$, this is immediate. Otherwise some finite interval $0<r_0\leq r\leq r_1$ has positive radial mass. For $|\omega|<r_0/2$, its contribution to (5) gives

\[
\frac{d\nu_f}{d\omega}\geq
\frac{\eta_f([r_0,r_1])}{\pi r_1}>0.
\tag{9}
\]

Thus, in both cases,

\[
\boxed{f\ne0\quad\Longrightarrow\quad
f\notin\operatorname{Ran}H_A,
\qquad f\notin\operatorname{Ran}H_B.}
\tag{10}
\]

For a selfadjoint generator, existence of an $L^2$ solution to $H_Au=f$ requires zero invariant projection and finiteness of $\int\omega^{-2}\,d\nu_f$. Equation (9) excludes the latter. This is a restriction on an actual Hilbert-space time primitive, not on membership in the closure of the range or on a regularized resolvent.

More generally, when the joint zero atom vanishes, angular integration gives for $0<\alpha<1/2$

\[
\int|\omega|^{-2\alpha}\,d\nu_f
=\left[\frac1{2\pi}\int_0^{2\pi}|\cos\phi|^{-2\alpha}d\phi\right]
\int r^{-2\alpha}\,\eta_f(dr),
\tag{11}
\]

with equality also when the right side is infinite. For $\alpha\geq1/2$, the angular integral diverges for every positive radius. Thus even a fractional inverse of order at least one half cannot act on a nonzero such source in $L^2$.

As another consequence, the actual time integral has at least linear variance for all sufficiently large $T$:

\[
\boxed{
\left\|\int_0^T G_A(t)f\,dt\right\|_2^2\geq c_fT,
\qquad
\left\|\int_0^T G_B(t)f\,dt\right\|_2^2\geq c_fT.
}
\tag{12}
\]

If there is a zero atom the variance has a positive $T^2$ term. Otherwise restrict the integral $\int4\sin^2(\omega T/2)\omega^{-2}\,d\nu_f$ to $|\omega|\leq T^{-1}$ and use (9). The positive constant depends on the source's radial spectral mass; no uniform hydrodynamic rate follows from this argument.

## Application to bond energy

For the iid spin chain, put

\[
e_j=-\log\frac{1+n_j\cdot n_{j+1}}2,
\qquad f_j=e_j-1.
\tag{13}
\]

The bond energies are independent exponential variables along the infinite chain, by successive fresh-spin conditioning. Hence $f_j$ are centered $L^2$ observables with variance one. They are invariant under global rotation, and the spatial twist preserves each adjacent scalar product exactly. Any square-summable energy packet, and any bounded function of finitely many bond energies, satisfies the spectral hypotheses above.

Applying the cross-correlation version of (2) to $f_j$ and $f_0$ gives the exact identity

\[
\boxed{
\langle f_j,G_A(t)G_B(s)f_0\rangle
=\langle f_j,G_A(\sqrt{t^2+s^2})f_0\rangle,
\quad
\langle f_j,G_B(t)f_0\rangle
=\langle f_j,G_A(t)f_0\rangle.
}
\tag{14}
\]

The spatial twist commutes with a lattice shift modulo a common rotation, so the same statement holds in the energy's momentum fibers. No finite-ring rotational symmetry of the two frequencies is claimed: the spatial twist generally changes the periodic holonomy. The selected thermodynamic hierarchy is essential.

The original Ishimori flow is invariant under spatial reflection. Thus its bond-energy covariance, and by (14) the chiral flow's bond-energy covariance, is exactly even in displacement. Any weak scaling limit inherits that evenness. In particular a nonzero pure-advection Euler limit for the energy field is impossible. This does not exclude a spin-sector Euler drift, whose equilibrium current coefficient is two in the unit chiral clock. It excludes interpreting the chiral group as one translation acting uniformly on all local sectors.

There are bounded examples with nonzero character as well. In the established parallel-frame Hasimoto coordinates, the gauge-invariant scalar

\[
f_j=\frac{\overline\alpha_j\alpha_{j+1}}
{\sqrt{(1+|\alpha_j|^2)(1+|\alpha_{j+1}|^2)}}
\tag{15}
\]

has modulus at most one. The uniform frame phase cancels, so it is an observable of the global-rotation quotient. The exact modulation $\alpha_j\mapsto e^{i(j+1)\theta}\alpha_j$ gives $f_j\mapsto e^{i\theta}f_j$. Its autocorrelation therefore also has the radial representation and coboundary restriction above. This does not automatically impose the radial first-moment hypothesis used for the quantitative smoothing bound (7a); that hypothesis must be checked for any source to which that bound is applied.

## Scope for the spin problem

The physical spin component is not globally rotation invariant, and the temporal frame in the twist identity acts on it. Equations (4)–(14) therefore cannot be transferred to its spectral measure by dropping that frame. The result gives exact temporal information for invariant observables and a constraint on proposed energy-based correctors or universal translation replacements. Determining the physical spin's positive current response and the stationary KPZ profile remains open.
