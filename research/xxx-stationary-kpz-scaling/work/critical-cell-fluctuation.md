# Spin fluctuation on the critical giant-string cell

Date: 2026-10-29. Status: exact product-state limit and an explicit test of a proposed quasiparticle fluctuation model. No numerical computation or independent review was performed.

The physical spin field has a Gaussian static limit on cells of length \(h^{-2}\). The same cells contain only order-one giant strings in a fixed rescaled label bin according to the TBA density. Treating their counts independently and weighting them by the frozen dressed spin reproduces the susceptibility, but fails the higher static cumulants. Thus the usual fixed-field Gaussian normal-mode approximation is not automatically uniform at the critical giant-string scale. This does not contradict the two-point conjecture; it constrains the fluctuation theory proposed to derive it.

## Exact spin-field limit

In the product state proportional to \(e^{2hM}\), \(M=\sum_xS_x^z\), a single spin has

\[
m_h=\frac12\tanh h,\qquad
\operatorname{Var}_h(S_x^z)=\frac1{4\cosh^2h}.
\]

For fixed \(\ell>0\), let \(L_h=\lfloor\ell h^{-2}\rfloor\) and define the centered block fluctuation

\[
Z_h=h\left(\sum_{x=1}^{L_h}S_x^z-L_hm_h\right).
\]

Independence gives its characteristic function exactly:

\[
\log\langle e^{i\theta Z_h}\rangle_h
=L_h\left[
\log\cosh\left(h+\frac{i\theta h}{2}\right)
-\log\cosh h-\frac{i\theta h}{2}\tanh h
\right].
\]

Expanding the analytic one-site expression at \(h=0\), for fixed real \(\theta\), yields

\[
\boxed{
Z_h\ \Longrightarrow\ {\cal N}(0,\ell/4),\qquad
\log\langle e^{i\theta Z_h}\rangle_h
\longrightarrow-\frac{\ell\theta^2}{8}.
}
\tag{1}
\]

No Bethe ansatz or dynamical assumption enters this calculation. In particular every cumulant of order greater than two vanishes in the limit. The state with exactly \(h=0\), using \(h\) only as the scaling parameter in \(Z_h\), has the same centered limit.

For example, the one-site fourth cumulant is \(-1/8+O(h^2)\), so the exact block formula gives \(\kappa_4(Z_h)=-\ell h^2/8+O(h^4)\to0\). This is a direct cumulant calculation, not an inference of moment convergence from a weak limit.

The field version follows just as directly. For a real smooth compactly supported \(g\), set

\[
Z_h(g)=h\sum_xg(h^2x)(S_x^z-m_h).
\]

The logarithm of its characteristic function is a sum of one-site expressions. The quadratic term is
\(-\theta^2h^2\sum_xg(h^2x)^2/8+o(1)\), giving

\[
\log\langle e^{i\theta Z_h(g)}\rangle_h
\longrightarrow-\frac{\theta^2}{8}\int_{\mathbb R}g(X)^2\,dX.
\tag{2}
\]

Applying this to linear combinations of tests proves the joint Gaussian white-noise static limit with covariance \(1/4\). These are equal-time statements. They supply no joint long-time process convergence.

## Number of giant strings in the same cell

Use the explicit quantities in [the giant-string measure](giant-string-measure.md):

\[
\xi=(s+1)h,\qquad y=hu,\qquad
\rho_s^{\rm tot}(y/h;h)\sim h^2r(\xi,y),
\qquad
\vartheta_s\sim h^2\operatorname{csch}^2\xi.
\]

Define

\[
N(\xi,y)=r(\xi,y)\operatorname{csch}^2\xi,\qquad
q(\xi)=\xi\coth\xi-1.
\]

Then the particle density is \(\rho_s=\vartheta_s\rho_s^{\rm tot}\sim h^4N\). Summing over species and rapidity gives, on a compact label set \(K\subset(0,\infty)\times\mathbb R\),

\[
\sum_{s:\,(s+1)h\in K_\xi}\int_{hu\in K_y}\rho_s(u;h)\,du
\sim h^2\int_KN(\xi,y)\,d\xi\,dy.
\tag{3}
\]

In a localized quasiparticle picture, density times the cell length \(L_h\) would therefore give

\[
\ell\int_KN\,d\xi\,dy
\]

as the limiting mean count. It is finite, not divergent. Equation (3) is a statement about thermodynamic densities; no microscopic quantum particle-counting observable is asserted here.

This has a precise consequence for conventional cell averaging. Let \(b(h)\) be an intermediate cell length. To contain many particles in every fixed nonempty giant-label bin, one would need \(b(h)h^2\to\infty\). To remain small compared with the critical spatial variation length \(h^{-2}\), one would need \(b(h)h^2\to0\). These conditions are incompatible:

\[
\boxed{
\text{No intermediate cell is both small on the critical scale
and macroscopically occupied in each fixed giant-label bin.}
}
\tag{4}
\]

This rules out that specific scale-separation justification of a Gaussian occupation field. It does not rule out Gaussian fluctuations of the physical spin, which are proved in (1)–(2), or a different collective construction.

## Independent-count closure

Consider the following explicitly additional model: giant particles in disjoint label bins have independent dilute counts, with intensity
\(\ell N(\xi,y)\,d\xi\,dy\), and the centered physical spin is their linear sum with frozen dressed charge

\[
h\,m_s^{\rm dr}\longrightarrow q(\xi).
\]

The sign may be reversed to describe magnetization carried opposite to the reference vacuum; the fourth-cumulant conclusion below is unchanged. Such an independent-count limit gives the compensated Poisson characteristic exponent

\[
\log\mathbb E e^{i\theta Z_{\rm ind}}
=\ell\int_0^\infty d\xi\int_{\mathbb R}dy\,
N(\xi,y)
\big[e^{i\theta q(\xi)}-1-i\theta q(\xi)\big].
\tag{5}
\]

Compensation is necessary because the mean of the small-jump sector diverges. The integral in (5), however, converges: its integrand starts at order \(q^2\), and

\[
\int_{\mathbb R}N(\xi,y)\,dy
=\coth\xi\,\operatorname{csch}^2\xi
\sim\xi^{-3},\qquad
q(\xi)\sim\frac{\xi^2}{3}
\quad(\xi\downarrow0).
\]

At large \(\xi\), the intensity decays exponentially and \(q(\xi)\sim\xi-1\). Hence all cumulants of order \(r\geq2\) exist and are

\[
\kappa_r(Z_{\rm ind})
=\ell I_r,\qquad
I_r=\int_0^\infty
\coth\xi\,\operatorname{csch}^2\xi\,
(\xi\coth\xi-1)^r\,d\xi.
\tag{6}
\]

The previously evaluated susceptibility integral gives \(I_2=1/4\). Thus the variance in (5) agrees exactly with (1). But

\[
I_3>0,\qquad I_4>0.
\]

Both integrands are strictly positive and integrable. In particular

\[
\boxed{\kappa_4(Z_{\rm ind})=\ell I_4>0,}
\tag{7}
\]

whereas the exact spin limit has fourth cumulant zero. Giving particles independent symmetric signs cancels the odd cumulants but leaves (7) unchanged. The independent-count, frozen-charge model therefore fails even as a static representation of the physical spin field.

This argument does not show that actual Bethe quasiparticle counts are independent, nor that their local charge is exactly a fixed dressed number. Those are the assumptions being tested. The failure identifies the need for correlated counts, nonlinear screening/dressing, or another collective representation.

## Lévy-measure form

The jump size \(q(\xi)\) is strictly increasing:

\[
q'(\xi)=\coth\xi-\xi\operatorname{csch}^2\xi>0.
\]

After integrating out rapidity, the model (5) has Lévy density

\[
\Pi(a)=
\left.
\frac{\coth\xi\,\operatorname{csch}^2\xi}
{\coth\xi-\xi\operatorname{csch}^2\xi}
\right|_{\xi=q^{-1}(a)}.
\tag{8}
\]

In (8), \(a>0\) is the jump-size variable and \(q^{-1}\) denotes the inverse of the increasing function \(\xi\mapsto q(\xi)\). Its asymptotics are

\[
\Pi(a)\sim\frac1{6a^2}\quad(a\downarrow0),
\qquad
\Pi(a)\sim4e^{-2(a+1)}\quad(a\to\infty).
\]

This is an infinite-activity non-Gaussian law with finite variance. The infinitely many small strings do not make it Gaussian: their Lévy jump measure remains nonzero, while finite-\(\xi\) strings retain order-one jumps. This is another way to see the obstruction in (7).

## Why a small physical tilt is nonlinear for giant strings

The exact spin calculation also shows how a full thermodynamic resummation avoids the frozen-charge model. A real source \(\theta\) for \(Z_h\) changes the magnetic parameter from \(h\) to

\[
h_\theta=\left(1+\frac\theta2\right)h.
\]

For \(\theta\) in a fixed neighborhood of zero, the exact centered cumulant generating function tends to

\[
\log\langle e^{\theta Z_h}\rangle_h
\longrightarrow\frac{\ell\theta^2}{8}.
\tag{9}
\]

Although \(h_\theta-h=O(h)\), this is a finite relative change of the regulator. For a giant string with \((s+1)h=\xi\), the exact high-temperature \(Y\)-function gives

\[
\frac{Y_s(h_\theta)}{Y_s(h)}
\longrightarrow
\left[
\frac{\sinh((1+\theta/2)\xi)}
{(1+\theta/2)\sinh\xi}
\right]^2.
\tag{10}
\]

Its logarithm has first derivative \(q(\xi)\) at \(\theta=0\), explaining the dressed charge in the variance formula. It is not equal to \(\theta q(\xi)\) at finite \(\theta\); for example its second derivative at zero is

\[
\frac12\left[1-\xi^2\operatorname{csch}^2\xi\right]>0.
\tag{11}
\]

Thus freezing the dressed charge while applying a finite source to the critical-scale fluctuation discards leading-order thermodynamic terms. The full TBA state and its density of available states must change together. The quadratic physical free energy in (9) is a constraint on their complete contraction, not on an independent Poisson sum of fixed charges.

## Implication for the dynamical route

The critical cell in this note is the spatial cell \(X=h^2x\) used in the proposed giant scaling, with time \(T=h^3t\). Any candidate fluctuation theory should reproduce (2) for physical magnetization while respecting the nonuniform occupation count in (4). The susceptibility \(W=Nq^2\) by itself only fixes the quadratic static response.

For [the nonthermal boost](nonthermal-boost.md), this means that a functional velocity transformation is useful but must be paired with a correctly constructed invariant fluctuation law. For [the giant diffusion operator](giant-diffusion.md), a Gaussian linear covariance realization should not be silently promoted to the nonlinear microscopic noise law.

The [collective static law](giant-static-law.md) now gives an exact SU(2) radius-and-magnetization completion for the physical cell, including magnetic descendants that survive at this scale. It also derives the state-dependent Yang–Yang entropy and magnetic-tilt dilation behind (9). Those results do not yet construct the joint spatial giant-label measure or identify the block radius with a giant occupation functional.

The next task is to construct that collective giant-state measure, or its nonlinear charge functional, and evolve it with controlled giant dynamics. The static calculation does not prove or disprove the requested two-point limit, and it is not an objection based on higher transferred-current statistics. It identifies a concrete missing step in a proposed derivation of that limit.
