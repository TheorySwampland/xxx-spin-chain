# A closed flow from commuting rapidity transformations

Date: 2026-10-29. Status: analytic operator and path-space construction at a fixed positive carrier label, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

At every fixed \(\xi>0\), the commuting Gaussian-noise transformations define a genuine continuous rapidity flow. Put

\[
S_h=\mathcal T_{\xi,h}\mathcal T_{\xi,0}^{-1},
\qquad U_hF=F\circ S_h,
\qquad U_0=I.
\]

Then, for every \(t\in\mathbb R\),

\[
\boxed{
U_h^{\lfloor t/h\rfloor}\longrightarrow G_\xi(t)
\quad\hbox{strongly in }L^2(\gamma),
\qquad h\downarrow0,
}
\tag{1}
\]

uniformly for \(t\) in compact intervals. The limit is a strongly continuous group of measure-preserving Koopman operators. Its \(L^2\) generator is closed and skew-adjoint, with an explicit dense core obtained by smoothing in the new group parameter.

The construction does not require the original Gaussian cylinders to have square-integrable rapidity derivatives. They belong instead to the generator domain in every \(L^p\), \(1<p<2\), where the current derivative from [the stationary tangent calculation](noise-transform-tangent.md) is integrable. Commutativity is what permits this weaker derivative to determine a unique group.

The resulting noise paths have a stationary continuity equation and a finite \(L^p\) current-energy bound on compact spatial intervals. This supplies a constructive fixed-label regularization and path tightness. It does not establish uniform control as \(\xi\downarrow0\), identify the flow with physical Hamiltonian time, or determine the KPZ profile. A later physical comparison can be formulated solely through the scalar averaged resolvent criterion at the end of this note.

## Input from the spatial construction

Let \(\gamma\) be three-component spatial white-noise measure, viewed on a standard distribution space. The [Burke construction](orientation-noise-transform.md) gives measure-preserving automorphisms \(\mathcal T_{\xi,y}\). Their [refactorization identity](orientation-refactorization.md) proves that all labels commute.

For fixed \(\xi>0\), the stationary common-noise derivative exists in \(L^q\) for every \(q<2\). If \(\omega=d\Omega\) and \(W=\mathcal T_{\xi,0}^{-1}\Omega\), the derivative of the centered curve is the distributional current

\[
v_\xi(\omega)=\partial_u\mathfrak J_\xi(\omega),
\qquad
\mathfrak J_\xi(\omega,u)=J_\xi(W,u).
\tag{2}
\]

For a smooth compactly supported packet \(g\),

\[
\langle v_\xi(\omega),g\rangle
=-\int g'(u)\mathfrak J_\xi(\omega,u)\,du.
\]

The current has finite moments below two, while every nontrivial smooth current test has infinite variance. Nevertheless, for every bounded smooth Gaussian cylinder \(F\),

\[
\boxed{
\frac{U_hF-F}{h}\longrightarrow DF
\quad\hbox{strongly in }L^p(\gamma),
\qquad1<p<2.
}
\tag{3}
\]

Here \(D\) is the chain-rule derivative with velocity (2). For a fixed \(p<2\), the product rule follows by using the tangent bounds in an intermediate \(L^q\), \(p<q<2\), and boundedness of the cylinder factors.

There is also an explicit nonlinear carrier core. A bounded polynomial in finitely many carrier coordinates whose labels are separated from \((\xi,0)\) has the derivative (3). The companion refactorization formula expresses its transform as a smooth rational function of \(N_{\xi,h}\) and the retained carriers; its denominator is uniformly separated from zero near \(h=0\). The same \(L^q\) tangent and chain rule apply. No coincident-label derivative is needed for the construction.

Enlarge these bounded observables by finite products, linear combinations, and all finite translates under the commuting transformations and their inverses. Denote the resulting bounded algebra by \(\mathcal A\). It is dense in every finite \(L^p(\gamma)\), invariant under every \(U_h^{\pm1}\), and still satisfies (3). Commutativity gives

\[
D(U_sF)=U_sDF
\qquad(F\in\mathcal A).
\tag{4}
\]

## A commuting-isometry lemma

The mechanism is an abstract statement useful beyond the present model. Fix \(1<p<\infty\). Suppose a commuting family of measure-preserving Koopman operators \(U_h\), \(h>0\), has \(U_0=I\), and a dense bounded invariant linear algebra \(\mathcal A\) satisfies

\[
D_hF:=\frac{U_hF-F}{h}\longrightarrow DF
\quad\hbox{in }L^p
\qquad(F\in\mathcal A).
\tag{5}
\]

Assume the same algebra is invariant under the inverse operators. Then \(D\) is closable, its closure and its negative are maximally dissipative, and the closure generates a positive isometric \(C_0\) group. The deterministic products in (1) converge to that group in \(L^p\). In the present probability-space setting, the group is a Koopman group and also acts unitarily on \(L^2\).

The proof below uses commuting Poisson resolvents. It does not assume a spectral derivative in advance. The standard generation and resolvent-approximation steps are the Lumer–Phillips and Trotter–Kato theorems; see [Engel–Nagel, *A Short Course on Operator Semigroups*, Theorems II.3.15 and IV.1.8](https://www.math.uni-tuebingen.de/de/forschung/agfa/members/a_short_course_on_operator_semigroups-1.pdf). The commutative resolvent estimate and domain construction needed to apply them are given explicitly here.

## Closability in the fractional-moment space

Use the normalized duality pairing with
\(J_p(F)=|F|^{p-2}\overline F\). Differentiability of the \(L^p\) norm and the isometry of \(U_h\) imply

\[
\operatorname{Re}\langle J_p(F),DF\rangle=0
\qquad(F\in\mathcal A).
\tag{6}
\]

Convexity of the norm therefore makes both \(D\) and \(-D\) dissipative.

For closability, suppose \(F_n\to0\) and \(DF_n\to H\) in \(L^p\). Apply (6) to \(F+\varepsilon F_n\), with fixed \(F\in\mathcal A\) and real \(\varepsilon\). Continuity of the duality map from \(L^p\) to \(L^{p/(p-1)}\) yields

\[
\operatorname{Re}\langle J_p(F),H\rangle=0.
\]

Density and continuity extend this to every \(F\in L^p\); choosing \(F=H\) proves \(H=0\). Thus \(D\) is closable. Write its closure as \(\overline D\).

## Commuting Poisson resolvent

For \(z>0\), the bounded difference generator has the explicit resolvent

\[
\boxed{
R_h(z)=(z-D_h)^{-1}
=\frac{h}{1+zh}
\sum_{n=0}^{\infty}(1+zh)^{-n}U_h^n,
\qquad \|R_h(z)\|_{p\to p}\leq z^{-1}.
}
\tag{7}
\]

It is positive and preserves the integral up to the factor \(z^{-1}\). All these resolvents commute. The resolvent identity therefore gives, on the differentiability algebra,

\[
\|(R_h(z)-R_k(z))F\|_p
\leq z^{-2}\|(D_h-D_k)F\|_p.
\tag{8}
\]

Thus \(R_h(z)\) converges strongly on \(\mathcal A\), and its uniform bound extends the limit \(R(z)\) strongly to all of \(L^p\).

For fixed \(h\), the geometric series in (7) converges in the graph norm of \(\overline D\) when applied to \(F\in\mathcal A\). Indeed (4) gives

\[
\overline D R_h(z)F=R_h(z)DF.
\]

Consequently

\[
\boxed{
(z-\overline D)R_h(z)F
=F+R_h(z)(D_hF-DF).
}
\tag{9}
\]

The right-side error tends to zero. Strong convergence of \(R_h\), including on the fixed vector \(DF\), and graph closedness give

\[
R(z)F\in\operatorname{Dom}\overline D,
\qquad(z-\overline D)R(z)F=F.
\]

The range of \(z-\overline D\) contains the dense algebra \(\mathcal A\). Dissipativity makes that range closed, because
\(\|(z-\overline D)F\|_p\geq z\|F\|_p\).
Hence the range is all of \(L^p\), and \(\overline D\) is maximally dissipative.

The inverse curve has derivative

\[
\frac{U_h^{-1}F-F}{h}
=-U_h^{-1}D_hF\longrightarrow-DF.
\]

The same argument makes \(-\overline D\) maximally dissipative. The two contraction semigroups are inverses, giving an isometric \(C_0\) group \(G(t)\). Positivity follows from the positive resolvents for both signs. The constant function and integral are preserved. Thus the group is a positive unital lattice automorphism group and is realized by measure-preserving transformations on the standard Gaussian probability space.

## Deterministic product convergence

The semigroup of \(D_h\) is the Poissonized iteration

\[
e^{tD_h}F
=e^{-t/h}\sum_{n=0}^{\infty}\frac{(t/h)^n}{n!}U_h^nF.
\tag{10}
\]

Strong resolvent convergence and the contraction bound give
\(e^{tD_h}F\to G(t)F\), uniformly on compact positive time intervals. The Poisson randomization can be removed quantitatively on \(\mathcal A\). If \(m=\lfloor t/h\rfloor\), then

\[
\begin{aligned}
\|U_h^mF-e^{tD_h}F\|_p
&\leq\mathbb E|\operatorname{Pois}(t/h)-m|\,
\|(U_h-I)F\|_p\\
&\leq(\sqrt{t/h}+1)h\,\|D_hF\|_p\longrightarrow0.
\end{aligned}
\tag{11}
\]

Density and the isometry bounds extend this to every \(L^p\) observable. Inverse powers treat negative times. For bounded observables the uniform \(L^\infty\) bound upgrades the \(L^p\) convergence to \(L^2\) whenever \(p<2\); density then proves (1) on all of \(L^2\).

Products of bounded observables pass through the strong limit, so the limiting operators preserve multiplication as well as positivity and the state. This is a genuine flow of the probability algebra, rather than only a unitary Hilbert-space evolution.

The construction is unique: it is the group generated by the closure of \(D\) on the invariant differentiability algebra. On that algebra,

\[
\boxed{
G(t)F-F=\int_0^tG(s)DF\,ds
\quad\hbox{in }L^p.
}
\tag{12}
\]

All fixed positive-label regularized groups commute with every original noise transformation and with one another, since the approximating products do.

## Spectral phase and a dense Hilbert-space core

Let \(\mathsf A_\xi\) be the skew-adjoint \(L^2\) generator of \(G_\xi\), and set \(\mathsf H_\xi=-i\mathsf A_\xi\). This does not put the original cylinders in \(\operatorname{Dom}\mathsf A_\xi\); their divergent second-moment tangents remain consistent with Stone's theorem.

The spectral phase derivative is a consequence, not an assumption. Define the principal spectral phase

\[
H_h=\frac1h\operatorname{Arg}(U_h),\qquad
U_h=e^{ihH_h},\qquad\operatorname{spec}H_h\subset[-\pi/h,\pi/h].
\]

If \(m=\lfloor t/h\rfloor\), the scalar inequality
\(|e^{ir\theta}-1|\leq(\pi/2)|e^{i\theta}-1|\),
\(|\theta|\leq\pi\), \(0\leq r\leq1\), gives

\[
\|e^{itH_h}F-U_h^mF\|_2
\leq\frac\pi2\|(U_h-I)F\|_2\longrightarrow0.
\]

Hence \(e^{itH_h}\to G_\xi(t)=e^{it\mathsf H_\xi}\) strongly, uniformly on compact \(t\)-intervals, and \(H_h\to\mathsf H_\xi\) in strong resolvent sense. In the common abelian spectral representation this means

\[
\boxed{\frac{\operatorname{Arg}U_h}{h}
\longrightarrow\mathsf H_\xi
\quad\hbox{in measure for every finite faithful spectral measure}.}
\tag{13}
\]

One can see the last statement from convergence of the resolvent multipliers: the map \(r\mapsto(r-i)^{-1}\) is injective on the real line, and the limiting spectral value is finite almost everywhere.

For an explicit bounded core, choose an even nonnegative Schwartz function \(\kappa\) with \(\int\kappa=1\) and compactly supported Fourier transform; a normalized square of a real even band-limited Schwartz function supplies one. For bounded \(F\in\mathcal A\), put

\[
C_RF=\int_{\mathbb R}R\kappa(Rt)G_\xi(t)F\,dt.
\tag{14}
\]

These are bounded spectral-cutoff vectors: \(C_R=\widehat\kappa(\mathsf H_\xi/R)\). Integration by parts gives

\[
\boxed{
C_RF\in\operatorname{Dom}\mathsf A_\xi,
\qquad
\|\mathsf A_\xi C_RF\|_\infty
\leq R\|\kappa'\|_1\|F\|_\infty.
}
\tag{15}
\]

As \(R\to\infty\), \(C_RF\to F\) in \(L^2\). The span of these vectors is a graph core for \(\mathsf A_\xi\): first smooth an arbitrary generator-domain vector, then approximate its unsmoothed vector in \(L^2\) by \(\mathcal A\), using the derivative bound in (15) for the second step. This gives the explicit Hilbert/core space that the unsmoothed cylinder tangent could not provide.

## Stationary continuity equation and path estimate

Write the probability-algebra flow as \(\Phi_\xi(t)\), so that
\(G_\xi(t)F=F\circ\Phi_\xi(t)\), and let
\(\omega_t=\Phi_\xi(t)\omega\). Linear spin packets also satisfy (3), with derivative (2). For these unbounded but integrable packets, the telescoping Euler identity passes directly to the limit because both the packet and its difference quotient converge in \(L^p\); it therefore supplies (12) without requiring boundedness. This gives the stationary distributional continuity equation

\[
\boxed{
\omega_t-\omega_0
=\partial_u\int_0^t\mathfrak J_\xi(\omega_s,\cdot)\,ds.
}
\tag{16}
\]

It holds against every smooth compactly supported spatial test, in \(L^p\), \(1<p<2\), and admits a common distribution-valued path version.

For a bounded interval \(I\), stationarity and the tangent moment formula give

\[
\boxed{
\mathbb E\int_0^T\int_I
|\mathfrak J_\xi(\omega_t,u)|^p\,du\,dt
=T|I|\,2^p\Gamma(1+p/2)\Gamma(1-p/2)<\infty.
}
\tag{17}
\]

Thus the time derivative in (16) lies in
\(L^p([0,T]\times\Omega;W^{-1,p}(I))\).
The same bound, with a finite constant, holds uniformly over the polygonal Euler paths formed from \(S_h\) at this fixed \(\xi\). Indeed their velocities are the finite-rapidity quotient currents, whose \(p\)-moments are uniformly bounded as \(h\to0\), and every discrete step preserves \(\gamma\).

In one spatial dimension,
\(W^{-1,p}(I)\) embeds compactly in \(H^{-s}(I)\) for
\(s>1/2+1/p\). The time Sobolev bound therefore gives tightness of these polygonal paths in

\[
\boxed{
C^\alpha([0,T];H^{-s}_{\mathrm{loc}}),
\qquad
\alpha<1-1/p,\quad s>1/2+1/p.
}
\tag{18}
\]

The stationary Gaussian initial law supplies the required spatial tightness. The strong Koopman convergence identifies every subsequential path law with the flow already constructed. Thus the energy estimate supports the actual fixed-label flow; it is not merely tightness of an unidentified family of effective equations.

No singular physical clock has been inserted into (16)–(18). Multiplying the generator by a \(\xi\)-dependent physical-time factor changes the energy bound by its \(p\)-th power. The estimates here do not control that singular limit or the fundamental quantum boundary.

## Exact Brownian rescaling

The positive-label groups are related by an exact dilation, which is distinct from a large-time limit. On Brownian heights define

\[
(\mathcal S_\xi W)(u)=\xi W(u/\xi^2),
\qquad C_\xi F=F\circ\mathcal S_\xi.
\]

Brownian measure is invariant under \(\mathcal S_\xi\). Scaling the carrier SDE and its output identity gives

\[
\mathcal T_{\xi,y}
=\mathcal S_\xi\mathcal T_{1,y/\xi}\mathcal S_\xi^{-1}.
\]

The deterministic product construction consequently yields, for the probability-space flow and its Koopman group respectively,

\[
\boxed{
\Phi_\xi(t)=\mathcal S_\xi\Phi_1(t/\xi)\mathcal S_\xi^{-1},
\qquad
G_\xi(t)=C_\xi^{-1}G_1(t/\xi)C_\xi,
\qquad
\mathsf A_\xi=\xi^{-1}C_\xi^{-1}\mathsf A_1C_\xi.
}
\tag{18a}
\]

Thus any proposed clock \(c_\xi=c_0\xi^{-2}\) has the exact form

\[
G_\xi(c_0T/\xi^2)
=C_\xi^{-1}G_1(c_0T/\xi^3)C_\xi.
\tag{18b}
\]

For a white-noise packet \(W(f)=\int f\cdot dW\),

\[
C_\xi W(f)=W(f_\xi),\qquad
f_\xi(v)=\xi f(\xi^2v).
\]

Its scalar resolvent therefore becomes

\[
\boxed{
\left\langle W(f),(z-c_0\xi^{-2}\mathsf A_\xi)^{-1}W(g)\right\rangle
=\left\langle W(f_\xi),
(z-c_0\xi^{-3}\mathsf A_1)^{-1}W(g_\xi)\right\rangle.
}
\tag{18c}
\]

With the convention \(\mathsf H_1=-i\mathsf A_1\), the last inverse is \((z-i c_0\xi^{-3}\mathsf H_1)^{-1}\). Equations (18a)–(18c) reduce a singularly clocked positive-label family to a large-time, small-momentum question for one fixed regularized flow. They do not prove the nontrivial limit of that resolvent or identify it with the microscopic Hamiltonian resolvent.

## Scalar resolvent target for physical matching

The regularized group commutes with spatial translations and global spin rotations. Its first-chaos compression therefore has a scalar Fourier multiplier \(F_\xi(p,t)\), with \(|F_\xi|\leq1\) and \(F_\xi(p,0)=1\). The reflection/inverse identity for the noise maps makes the centered rapidity group reflection invariant. Its real stationary covariance is consequently even in time and momentum.

For any chosen real clock \(c\), define the regularized scalar resolvent

\[
R^{\mathrm{reg}}_{\xi,c}(p,z)
=\int_0^\infty e^{-zt}F_\xi(p,ct)\,dt,
\qquad z>0.
\tag{19}
\]

This compression exists even though a linear white-noise packet need not belong to the \(L^2\) generator domain. By the spectral theorem it is an averaged Stieltjes transform of a symmetric probability measure and obeys \(0\leq R^{\mathrm{reg}}_{\xi,c}\leq z^{-1}\) almost everywhere in momentum.

Let \(R^{\mathrm{micro}}\) be the exact thermodynamic-first spin resolvent in [the averaged criterion](resolvent-criterion.md). On spatial scale \(\delta^2\) and physical-time scale \(\delta^{-3}\), the required microscopic quantity is

\[
\mathscr R_\delta(p,z)
=\delta^3R^{\mathrm{micro}}(\delta^2p,\delta^3z).
\]

A later proposed regularization and clock need only establish the scalar matching

\[
\boxed{
\int\psi(p)\left[
\mathscr R_\delta(p,z)
-R^{\mathrm{reg}}_{\xi_\delta,c_\delta}(p,z)
\right]dp\longrightarrow0,
\qquad\psi\in\mathcal S,\ z>0,
}
\tag{20}
\]

together with the corresponding averaged KPZ limit of the regularized resolvent. Explicitly, for one fixed \(a>0\), that second limit is

\[
\int\psi(p)R^{\mathrm{reg}}_{\xi_\delta,c_\delta}(p,z)dp
\longrightarrow
\int\psi(p)\int_0^\infty e^{-zt}
\widehat f_{\mathrm{KPZ}}(ap t^{2/3})\,dt\,dp.
\tag{21}
\]

The exact equivalence theorem in the linked note makes (20)–(21) sufficient for the original two-point claim. A full classical space-time convergence theorem is not required. Neither scalar limit follows from the construction above: fixed positive \(\xi\) integration, weak current matching, and microscopic Hamiltonian matching are distinct steps.

## Scope

The infinite stationary variance of the cylinder tangent is not a Stone-theorem obstruction. It instead selects the domain: the tangent is first integrated in \(L^p\), \(p<2\), using commutativity, and the resulting unitary group supplies its own dense bounded spectral-cutoff core in \(L^2\).

This constructs a concrete stationary rapidity dynamics and a distribution-valued continuity equation at every fixed positive label. It does not resolve the singular clock, the \(\xi\to0\) fundamental-spin boundary, or the microscopic two-variable resolvent estimate. Those remain the physical requirements that distinguish a useful regularization from a proof of stationary KPZ scaling.
