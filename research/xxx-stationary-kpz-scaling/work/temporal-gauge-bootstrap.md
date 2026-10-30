# Abel temporal gauge and a controlled bootstrap condition

Date: 2026-10-29. Status: exact gauge identities, a uniform variational estimate, and a conditional power-law consequence; not independently reviewed. No numerical simulation is used. The conditional scalar-current hypothesis below has not been established by the present exploration.

## Result

An Abel temporal gauge reduces the zero-momentum spin-current norm to \(\eta\widetilde G(\eta)\), while preserving the extensive magnetization and the uncut contact overlap. Its density is itself an Abel average, so treating it as a generic large-norm density is unnecessary. Integrating the gauge difference by parts inside the product trial further controls its norm.

The remaining issue is precise: a finite separation profile need not preserve the contact overlap after temporal smoothing. A sufficient Lieb–Robinson buffer has width of order \(\eta^{-1}\) times a logarithm. Its mass cost and the finite-relative-momentum current response must be retained. Consequently \(\eta\gg z\) alone does not justify the formal same-frequency KPZ bootstrap.

The controlled inequality below still permits a conditional power improvement. If a scalar-charge gauge with \(D_a/C_a\lesssim a^{-2}\) and the stated quantitative locality control can be constructed, then every lower-bound power smaller than \(1/7\) follows by a two-frequency case split, without assuming regular variation or mixing. The scalar slowdown hypothesis is missing, so this is not an established power bound for XXX.

## Exact Abel gauge

Let \(S_x=S_x^z\), \(j_x=(\mathbf S_x\times\mathbf S_{x+1})^z\), and \(\delta=i[H,\cdot]\). For \(\eta>0\), define

\[
j_{\eta,x}=\eta\int_0^\infty e^{-\eta t}\alpha_t(j_x)\,dt,
\qquad
b_{\eta,x}=-\int_0^\infty e^{-\eta t}\alpha_t(j_x)\,dt.
\]

Integration by parts gives

\[
\delta b_{\eta,x}=j_x-j_{\eta,x}.
\]

The gauged spin density is

\[
S_{\eta,x}=S_x+b_{\eta,x}-b_{\eta,x-1}.
\]

Using \(\delta S_x=j_{x-1}-j_x\) in the same integral proves the stronger exact identity

\[
\boxed{S_{\eta,x}=\eta\int_0^\infty e^{-\eta t}\alpha_t(S_x)\,dt.}
\]

Thus \(\|S_{\eta,x}\|\leq1/2\), even though \(\|b_{\eta,x}\|\) can be of order \(\eta^{-1}\). The continuity equation is

\[
\delta S_{\eta,x}=j_{\eta,x-1}-j_{\eta,x}.
\]

At zero momentum, the extensive magnetization is unchanged. In the susceptibility Hilbert space,

\[
\chi_{S_\eta}=\frac14,\qquad
D_\eta:=\|j_\eta\|_0^2=\eta\widetilde G(\eta),
\]

\[
\|b_\eta\|_0^2=\frac{\widetilde G(\eta)}\eta
=\frac{D_\eta}{\eta^2},\qquad
\|\delta b_\eta\|_0^2=\frac18-D_\eta.
\]

These are spectral identities; they require neither decay of current correlations nor absence of a Drude atom. In particular \(0\leq D_\eta\leq1/8\).

## Locality with uniform amplitude

Let \(E_R\) be the product-trace conditional expectation onto an interval with buffer \(R\) around the original local support. Splitting the Abel integral at \(R/(2v)\), a Lieb–Robinson estimate gives

\[
\|S_\eta-E_RS_\eta\|+
\|j_\eta-E_Rj_\eta\|
\leq C\left(e^{-\mu R/2}+e^{-\eta R/(2v)}\right),
\]

\[
\|b_\eta-E_Rb_\eta\|
\leq\frac C\eta
\left(e^{-\mu R/2}+e^{-\eta R/(2v)}\right).
\]

Constants are independent of \(\eta\) in a fixed interval \(0<\eta\leq\eta_0\). Decomposing conditional expectations into successive range shells gives, for every fixed nonnegative integer \(m\),

\[
\sum_{r>R}(1+r)^m
\left(\|S_{\eta,r}\|_2+\|j_{\eta,r}\|_2
+\eta\|b_{\eta,r}\|_2\right)
\leq C_m\eta^{-(m+1)}e^{-c\eta R}.
\]

A polynomial factor from anchoring or a susceptibility norm can be included by increasing \(m\). Thus all required range errors can be made smaller than any prescribed polynomial in \(z,\eta\), and a profile decay rate, using a buffer

\[
R_\eta=O\!\left(\eta^{-1}
\log\frac{1}{z\eta\gamma}\right)
\]

with an additional logarithm of any polynomial charge-family prefactor. No operator-norm growth of \(S_\eta\) is introduced.

## Gauge integration by parts in the product

For a conserved scalar density \(q_x\), write

\[
B_f[S,q]=\sum_{x,r}f_r\frac{\{S_{x+r},q_x\}}2.
\]

The spatial gauge difference has the exact discrete integration-by-parts form

\[
\boxed{
B_f[S_\eta,q]
=B_f[S,q]+\frac1\eta B_{\Delta f}[j_\eta,q],
\qquad \Delta f_r=f_{r+1}-f_r.
}
\tag{1}
\]

Thus the gauge correction occurs only where the profile has a gradient. A flat plateau removes the correction from the contact region of localized spin and scalar clusters.

For the uncut constant profile, the total product is \(MQ\), so the contact overlap \(A_Q=(J,MQ)_\mathrm{dens}\) is unchanged. At a finite profile, however, its change is exactly

\[
\frac1\eta(J,B_{\Delta f}[j_\eta,q])_\mathrm{dens}.
\tag{2}
\]

It is not identically zero merely because the extensive magnetization is unchanged. Localizing \(b_\eta\) to \(R_\eta\), and placing every nonzero profile gradient outside the scalar range plus that buffer, kills the localized correction by product-trace factorization. The remaining overlap error is bounded by the range tails above. This is the controlled reason for the buffer.

## Exact relative-momentum identities

Let \(p\) denote the Fourier variable conjugate to cluster separation, and let \(R(p,\eta)\) be the microscopic density resolvent. Put \(\lambda(p)=4\sin^2(p/2)\). The Abel filter and spin continuity equation give

\[
\boxed{
\|S_\eta(p)\|^2=\frac14\eta R(p,\eta),\qquad
\lambda(p)\|j_\eta(p)\|^2
=\frac{\eta^2}{4}[1-\eta R(p,\eta)].
}
\tag{3}
\]

The second identity follows from
\(\mathcal L(p)(2S)=2i(1-e^{-ip})j\) and the spectral theorem. Also

\[
\|S_\eta(p)-S(p)\|^2
=\frac14[1-\eta R(p,\eta)],\qquad
\langle S_\eta(p),j_\eta(p)\rangle=0.
\]

The last equality is exact: the common filter modulus squared is an even function of the Liouvillian, and the original spin density and current have opposite Pauli-weight parity.

There is a useful bound in terms of zero-momentum data alone. The bounded-anchor comparison, now for the unprojected current filter, yields

\[
\|j_\eta(p)\|^2
\leq c\!\left(\frac{v(p)}\eta\right)D_\eta,
\qquad
c(t)=\left(\frac{\sqrt{t^2+4}+t}{2}\right)^2\leq2+t^2.
\]

Since \(v(p)^2=2\lambda(p)\),

\[
\boxed{
\int\frac{dp}{2\pi}|\widehat g(p)|^2\|j_\eta(p)\|^2
\leq2D_\eta\left(\|g\|_2^2+\eta^{-2}\|\Delta g\|_2^2\right).
}
\tag{4}
\]

For a smooth profile varying on length \(\gamma^{-1}\), \(g=\Delta f\) has \(\|g\|_2^2=O(\gamma)\) and \(\|\Delta g\|_2^2=O(\gamma^3)\). A derivative discontinuity at the edge of a flat plateau would give a worse estimate; a fixed smooth transition profile avoids it.

## A self-consistency functional before approximation

In the disconnected separated-cluster part of the product norm and commutator energy, let

\[
C_Q(p)=\|q(p)\|^2,\qquad D_Q(p)=\|\kappa(p)\|^2,
\]

where \(\kappa\) is the scalar continuity current. Equations (3) give the combined energy at variational frequency \(z\):

\[
\boxed{
\frac14\int\frac{dp}{2\pi}|\widehat f(p)|^2
\left\{
C_Q(p)\left[\eta^2+(z^2-\eta^2)\eta R(p,\eta)\right]
+\lambda(p)D_Q(p)\eta R(p,\eta)
\right\}.
}
\tag{5}
\]

The mixed term vanishes by the last identity after (3). Contact and overlapping-cluster terms are separate from (5), and must not be discarded.

At \(\eta=z\), the spin-density mass and spin-current gradient costs cancel their dependence on the unknown resolvent exactly:

\[
\frac14\int\frac{dp}{2\pi}|\widehat f(p)|^2
\left[z^2 C_Q(p)+\lambda(p)D_Q(p)zR(p,z)\right].
\tag{6}
\]

This removes an avoidable gauge-norm loss. It does not prove that a narrow profile retains the required numerator \(A_Q\). That question is precisely the three-point contact term (2). A proof that controls (2) on lengths much shorter than \(\eta^{-1}\) would improve the bootstrap materially; the present Lieb–Robinson estimate does not do so.

## Uniform variational estimate with a buffer

The following form keeps the losses explicit. Suppose a chosen scalar density/current gauge has susceptibility \(C_a\), contact \(A_a\), current ratio \(r_a=D_a/C_a\), and effective truncation range \(R_a\). Assume its density fibers satisfy \(C_a(p)\leq C C_a\) uniformly, and its local contact product obeys the same bound \(O(C_aR_a^3)\) as in [the charge-locality rate note](charge-locality-rate.md). Let its current fiber obey, after controlled truncation,

\[
D_a(p)\leq C C_a\left[r_a+\ell_a^2\lambda(p)\right].
\tag{7}
\]

The canonical gauge has \(\ell_a=O(1)\), because
\(\kappa(p)=\kappa(0)+i(1-e^{ip})T^\dagger q\). A different slow-current gauge must supply its own \(\ell_a\) and density-tail estimates; a small zero-momentum \(D_a\) alone is insufficient.

Choose a smooth profile equal to one through a plateau of width \(O(R_a+R_\eta)\), followed by decay on length \(\gamma^{-1}\). The exact full product is used; density truncations are only used to estimate it and its exact gradient commutator. Tail tolerances can be chosen so that the overlap is at least \(|A_a|/2\) and their norm errors are smaller than the terms displayed below. Then a constant \(c>0\), independent of \(z,\eta,\gamma,a\) under the stated uniform gauge bounds, gives

\[
\boxed{
\widetilde G(z)\geq
c\frac{A_a^2}{C_a}\,
\frac{z}{
z^2(\gamma^{-1}+R_\eta+R_a^3)
+D_\eta\gamma(1+\gamma^2/\eta^2)(1+z^2/\eta^2)
+r_a\gamma+\ell_a^2\gamma^3
}.
}
\tag{8}
\]

Here \(D_\eta=\eta\widetilde G(\eta)\), so (8) is a genuine two-frequency self-consistency inequality.

The terms have distinct controlled origins. The ungauged product has norm squared \(O[C_a(\gamma^{-1}+R_\eta+R_a^3)]\): only the original scalar contact region costs \(R_a^3\); the added spin buffer costs its length, not its cube. Equation (1), followed by (4), bounds the additional gauge norm by

\[
O\!\left(C_aD_\eta\eta^{-2}
[\gamma+\gamma^3/\eta^2]\right).
\]

The exact gradient commutator, estimated outside the buffer, has spin-current cost
\(O[C_aD_\eta(\gamma+\gamma^3/\eta^2)]\), and scalar-current cost
\(O[C_a(r_a\gamma+\ell_a^2\gamma^3)]\), using \(\|S_\eta(p)\|^2\leq1/4\). Combining mass and gradient terms proves the denominator in (8).

For completeness, the tail-error control is uniform rather than an interchange of limits. Products of a range shell with a local scalar density are bounded in susceptibility norm by its Hilbert–Schmidt norm times a square root of the combined support length. Summing the smooth-profile coefficients uses only
\(\sum|\Delta f|=O(1)\) and
\(\sum|\Delta f_r|\sqrt{|r|+1}=O(\sqrt{R_a+R_\eta}+\gamma^{-1/2})\), with analogous polynomial bounds for \(f\). The range-shell estimates in the locality section therefore make the contact, norm, and commutator errors polynomial prefactors times \(e^{-c\eta R_\eta}\). Choosing the logarithmic buffer with a sufficiently large fixed constant makes them smaller than any selected polynomial tolerance. Scalar-density tails are handled by the quantitative charge bounds in the linked rate note, or by the corresponding uniform bounds of a new gauge. Conservation of a truncated charge is never assumed.

## Why the naive same-frequency bootstrap is unavailable

Ignoring finite-range and finite-momentum errors would give the continuum expression

\[
\widetilde G(z)\gtrsim
\frac{A_a^2/C_a}
{\sqrt{\eta\widetilde G(\eta)+D_a/(4C_a)}}.
\tag{9}
\]

For fixed \(\eta\) and fixed charge, the corresponding iterated low-frequency statement is justified by the usual product construction. The difficulty is making the parameters vary together.

If the scalar current term is negligible, the optimal profile decay suggested by (9) is

\[
\gamma\asymp\frac z{\sqrt{D_\eta}}.
\]

At that choice, the bulk gauge-norm correction relative to the ungauged norm is only \(O[(z/\eta)^2]\), as the spatial integration by parts suggests. However, the current-fiber correction in (8) depends on \(\gamma/\eta\), and the buffer mass relative to the hoped-for denominator is

\[
\frac{zR_\eta}{\sqrt{D_\eta}}
\asymp\frac{z}{\eta\sqrt{D_\eta}}
\log\frac1{z\eta\gamma}.
\]

Thus \(\eta\gg z\) is not the sufficient condition: one needs, for these estimates, \(\eta\sqrt{D_\eta}\gg z\) with the stated logarithmic margin. Taking \(\eta=z\) fails in the subballistic case \(D_z\to0\).

The formal substitution \(\eta=z\) in (9) would suggest
\(\widetilde G(z)^3\gtrsim z^{-1}\). That inference is not justified. Equation (5) shows the more accurate finite-momentum energy, while (2) identifies the unproved contact preservation required to exploit it.

## Conditional power improvement without a scaling ansatz

The loss above does not forbid every power improvement. Here is a conditional consequence of (8), stated with all new hypotheses visible.

Assume a scalar-charge gauge family with

\[
\frac{A_a^2}{C_a}\geq c_*,\qquad
\frac{D_a}{C_a}\leq C_*a^{-2},
\]

and uniform density/current range tails with locality length
\(O[a^2\log(2a)]\) and only polynomial amplitude losses. Assume also the contact bound used in (8), and a fiber modulus (7) with \(\ell_a=O(R_a)\). These hypotheses include the needed locality of the new gauge; they do not follow just from its current norm.

Fix \(0<\alpha<1/7\), put \(L=\log(1/z)\), and choose

\[
a\asymp z^{-\alpha},\qquad
\eta=zaL^3,\qquad
\gamma=za,
\]

\[
R_a=O(a^2L^2),\qquad
R_\eta=O(L/\eta).
\]

The selected auxiliary sizes may be rounded geometrically. All tail errors can be made polynomially smaller by increasing the fixed constants in the cutoffs.

There are two exhaustive cases.

* If \(D_\eta\leq C a^{-2}\), each main term in the denominator of (8) is \(O(z/a)\). The relevant error ratios include
    \[
    z a R_a^3=O(z a^7L^6)\to0,
    \qquad
    z aR_\eta=O(L^{-2}),
    \]
    \[
    \gamma/\eta=L^{-3},\qquad
    z^2a^4\ell_a^2=O(z^2a^8L^4)\to0.
    \]
    Thus \(\widetilde G(z)\geq c a\).
* If \(D_\eta>C a^{-2}\), spectral positivity alone gives, since \(\eta\geq z\),
    \[
    \widetilde G(z)\geq\frac z\eta\widetilde G(\eta)
    =\frac z{\eta^2}D_\eta
    \geq\frac{c}{z a^4L^6}.
    \]
    This is larger than \(c'a\) when \(z a^5L^6\to0\), which holds for every \(\alpha<1/7\).

Consequently these additional scalar-gauge hypotheses would imply

\[
\boxed{\widetilde G(z)\geq c_\alpha z^{-\alpha}
\quad\text{for every }0<\alpha<1/7
\text{ and sufficiently small }z.}
\tag{10}
\]

No regular-variation assumption, no prescribed transport exponent, and no mixing assumption enters the case split. The scalar locality/contact condition limits this particular parameter choice to \(\alpha<1/7\). The two-frequency comparison and spin buffer alone would instead require \(\alpha<1/5\). Using only the weaker locality length \(O(a^3)\) would give \(\alpha<1/10\) with the same cubic contact estimate. These are sufficient ranges for this method, not universal exponent bounds.

## Remaining input

The established canonical scalar current bound is \(D_a\leq2C_a\). It does not satisfy the slowdown hypothesis in the conditional theorem. A different gauge must prove both that slowdown and its uniform density/current locality; a small Euler projection cannot silently replace the full current norm.

The most direct alternative is a stronger estimate on the exact contact correction (2), valid for profiles narrower than the Lieb–Robinson buffer. Together with the exact functional (5), such an estimate could bypass losses in the crude separated-cluster construction. It is a dynamical three-point problem, not a consequence of the zero-momentum susceptibility identity alone.

The unconditional results here are the Abel gauge, its uniform locality and convolution bounds, the finite-parameter inequality (8) under the existing admissible gauge bounds, and the identification of the specific missing contact/current information. The power statement (10) remains conditional, and none of these results establishes the stationary KPZ profile.
