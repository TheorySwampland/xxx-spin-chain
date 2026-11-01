# An explicit resolvent for the closed transported-source form

Date: 2026-11-01. Status: analytic Hilbert-space realization, selfadjoint interface completion, and evaluated surrogate resolvent, not independently reviewed. No numerical computation was performed.

The continuum Gram and signed temporal form in [the transported-current calculation](transported-current-drift.md) have an explicit realization on one scalar spin coordinate coupled to two half-lines. A specified selfadjoint completion of that form has a closed spin resolvent and a positive temporal spectral density. At a fixed regulator it has a diffusive small-momentum limit. Tuning the regulator with momentum can produce a cubic scaling clock, but its resulting profile has a different small-momentum power from the specified stationary KPZ function.

This evaluates a closed projected model. The actual spin evolution need not preserve the transported-source span. Its complementary dynamics, and the resulting resolvent memory, are not determined by the signed form. No bound on the actual spin resolvent follows from discarding that complement.

## Continuum kernel

Write

\[
a^2=\frac{3\nu}{2},\qquad a>0,\qquad d=u-v.
\]

The static kernel becomes

\[
\Gamma_\nu(u,v)=1+\frac{2uv}{a^2+(u-v)^2}.
\tag{1}
\]

The limiting temporal kernel is

\[
H_p(u,v)=
\frac{4\kappa}{3}
\frac{uv(u-v)(2uv-a^2)}{a^2+(u-v)^2}
-i\kappa p(u+v)\big[1+\Gamma_\nu(u,v)\big].
\tag{2}
\]

This is the complete mixed form, including the antisymmetric zero-momentum term. The physical normalized spin is the label \(u=0\).

## Gram Hilbert space

Let

\[
w_a(x)=\frac{e^{-a|x|}}a,\qquad
\mathcal H_a=\mathbb C\oplus L^2(\mathbb R,w_a(x)\,dx),
\qquad
e_u=(1,u e^{-iux}).
\tag{3}
\]

Use the inner product conjugate-linear in its first argument. Since

\[
\int_{\mathbb R}w_a(x)e^{i(u-v)x}\,dx
=\frac2{a^2+(u-v)^2},
\]

one has

\[
\boxed{\langle e_u,e_v\rangle_{\mathcal H_a}=\Gamma_\nu(u,v).}
\tag{4}
\]

The vectors \(e_u\) have dense span. Indeed \(e_0=(1,0)\), and
\((e_u-e_0)/u=(0,e^{-iux})\) for \(u\ne0\). If a tail vector is orthogonal to these exponentials, the Fourier transform of its product with \(w_a\), an \(L^1\) function by Cauchy–Schwarz, vanishes. That vector is zero.

This representation separates the physical spin coordinate from the orthogonal source correction. It realizes the positive kernel \(\Gamma_\nu-1\), without introducing a probability law for temporal evolution.

## Differential realization of the signed form

Put \(\mathfrak b_p=-iH_p\), the Hermitian form corresponding to the skew generator convention. On the tail define the formal expressions

\[
L_a=-2w_a^{-1}\partial_x(w_a'\partial_x)
-a^2\frac{w_a'}{w_a},
\qquad
P_a=-i\left(\partial_x+\frac{w_a'}{2w_a}\right).
\tag{5}
\]

The form of \(L_a\) is understood by integration by parts:

\[
\ell_a(f,g)=
2\int w_a'\overline{f'}g'\,dx
-a^2\int w_a'\overline f g\,dx.
\tag{6}
\]

For vectors \((c,f),(d,g)\), the required Hermitian form is

\[
\begin{aligned}
\mathfrak b_p((c,f),(d,g))
={}&\frac{2\kappa}{3}\ell_a(f,g)
+2\kappa p\langle f,P_ag\rangle_{w_a}\\
&-2\kappa p\big[\overline c\,g(0)+\overline{f(0)}\,d\big].
\end{aligned}
\tag{7}
\]

All terms extend continuously to the scalar coordinate plus weighted \(H^1\), with the momentum term written in its symmetric first-derivative form when necessary. For the exponential features,

\[
\int w_a'(x)e^{idx}\,dx
=-id\int w_a(x)e^{idx}\,dx,
\]

\[
\langle u e^{-iux},P_a(v e^{-ivx})\rangle_{w_a}
=-\frac{u+v}{2}\,\frac{2uv}{a^2+d^2}.
\]

Substitution proves

\[
\boxed{\mathfrak b_p(e_u,e_v)=-iH_p(u,v).}
\tag{8}
\]

The point coupling in (7) supplies the term \(-2\kappa p(u+v)\). The signed Sturm–Liouville form supplies the real-antisymmetric part of \(H_p\); omitting it would change the operator.

## A selfadjoint interface completion

Remove the weight by \(\psi=\sqrt{w_a}\,f\). Let

\[
b=\frac{4\kappa a}{3},
\qquad g=2\kappa p\sqrt a.
\tag{9}
\]

On \(\mathbb C\oplus L^2(\mathbb R,dx)\), define

\[
\boxed{
B_p(c,\psi)=
\left(
-g\psi(0),\
b\,\operatorname{sgn}(x)(\psi''+a^2\psi/4)
-2i\kappa p\,\psi'
\right).
}
\tag{10}
\]

Its domain consists of \(c\in\mathbb C\) and functions \(\psi\) that are \(H^2\) on both half-lines, belong to \(L^2(\mathbb R)\), and satisfy

\[
\boxed{
\psi(0+)=\psi(0-),\qquad
b[\psi'(0+)+\psi'(0-)]=g c.
}
\tag{11}
\]

The derivatives are the ordinary \(x\) derivatives on the two sides. The plus sign in the derivative condition is essential because the second-derivative coefficient changes sign.

This operator is selfadjoint. For a direct check, integrate the tail expression by parts separately on the half-lines. For continuous \(\psi,\chi\), the boundary form of the second-derivative term is

\[
-b\,\overline{\psi(0)}[\chi'(0+)+\chi'(0-)]
+b[\overline{\psi'(0+)}+\overline{\psi'(0-)}]\chi(0).
\]

The first-derivative boundary terms cancel between the two sides. Using (11), the remaining expression cancels exactly with the scalar coupling in (10). Conversely, testing an adjoint-domain vector against functions supported in either open half-line gives the same constant-coefficient differential expression and \(H^2\) regularity there. Arbitrary one-sided derivative traces first force continuity at zero. The remaining arbitrary common value and scalar test then force (11) and the scalar output in (10). Thus the adjoint domain is exactly the displayed domain.

The integration-by-parts form of this operator is (7) after the weight transform. In the unweighted variables its tail part is

\[
b\int\left[-\operatorname{sgn}(x)\overline{\psi'}\chi'
+\frac{a^2}{4}\operatorname{sgn}(x)\overline\psi\chi\right]dx
-2i\kappa p\int\overline\psi\,\chi'\,dx.
\tag{12}
\]

The cross term arising from differentiation of \(\sqrt{w_a}\) is an integral of \((\overline\psi\chi)'\) and vanishes. Equations (10)–(12) therefore specify a selfadjoint completion of the continuum weak kernel. The features need not lie in its operator domain: the original calculation gave a weak temporal form, not a finite second spectral moment.

The form domain here is precisely
\(\mathbb C\oplus H^1(\mathbb R)=D(|B_p|^{1/2})\), so the kernel agreement also holds in the signed spectral first-moment sense. One can verify this after the harmless gauge (13) below by folding the two half-lines. Write
\[
q(r)=\frac{\chi(r)+\chi(-r)}{\sqrt2},\qquad
r_*(r)=\frac{\chi(r)-\chi(-r)}{\sqrt2},\qquad r>0.
\]
The folded operator is the off-diagonal selfadjoint block associated with the closed map
\[
Tq=\left(-\frac g{\sqrt2}q(0),\,bq''+Eq\right),
\qquad D(T)=H^2(\mathbb R_+).
\]
Its adjoint has domain
\[
D(T^*)=
\left\{(c,r_*):r_*\in H^2(\mathbb R_+),\
r_*(0)=0,\ br_*'(0)=gc/\sqrt2\right\}.
\]
The graph norms are equivalent to the displayed Sobolev norms. Interpolation at exponent \(1/2\) gives \(H^1(\mathbb R_+)\) on the \(q\) side and
\(\mathbb C\oplus H^1_0(\mathbb R_+)\) on the \((c,r_*)\) side. For the latter statement, subtract a fixed smooth trace lift \(c\rho\) with
\(\rho(0)=0,\ b\rho'(0)=g/\sqrt2\); the remaining \(H^2\) function has both zero traces, whose halfway Sobolev interpolation imposes only its zero value. Unfolding gives the asserted continuous \(H^1(\mathbb R)\) domain. The spectral form of the selfadjoint block is continuous on that domain and agrees with (12) on its operator domain, hence everywhere by density.

The exponential features are dense in this form domain as well: Fourier superpositions approximate smooth compactly supported tails and their first derivatives, and such tails are dense in \(H^1\). Thus (10) is a concrete closure of the displayed weak form in this Sobolev realization, not merely a match of a finite collection of matrix elements.

This completion has no assertion of invariance under the physical spin group attached to it. The full physical generator can have additional matrix elements into the orthogonal complement even when all pairings in (8) are fixed.

## Removing the first derivative

The unitary gauge

\[
\psi(x)=\exp\!\left(i\frac{\kappa p}{b}|x|\right)\chi(x)
\tag{13}
\]

preserves both conditions in (11): the two extra derivative traces cancel in their sum. It turns (10) into

\[
\widetilde B_p(c,\chi)=
\left(-g\chi(0),\
\operatorname{sgn}(x)[b\chi''+E\chi]\right),
\]

\[
\boxed{
E=\frac{\kappa a^3}{3}+\frac{3\kappa p^2}{4a}>0.
}
\tag{14}
\]

The source vector remains \(e_0=(1,0)\). Thus the model consists of two half-lines with opposite dispersion signs, coupled at their common endpoint to one scalar coordinate.

## Evaluated spin resolvent

For \(\operatorname{Im}z>0\), define

\[
q_+(z)=\sqrt{\frac{z-E}{b}},
\qquad
q_-(z)=\sqrt{\frac{-z-E}{b}},
\tag{15}
\]

with the square roots having positive real part. The decaying homogeneous solution with endpoint value \(h\) is

\[
\chi(x)=
\begin{cases}
h e^{-q_+(z)x},&x>0,\\
h e^{q_-(z)x},&x<0.
\end{cases}
\]

The interface condition and scalar resolvent equation give

\[
b(q_--q_+)h=gc,\qquad -gh-zc=1.
\]

Therefore

\[
\boxed{
m_p(z):=\langle e_0,(\widetilde B_p-z)^{-1}e_0\rangle
=-\frac1{z+\dfrac{g^2}{b(q_-(z)-q_+(z))}}.
}
\tag{16}
\]

Let the closed skew evolution be \(\mathsf A_{\rm cl}=iB_p\). Its normalized spin Laplace resolvent is real and positive:

\[
R_{\nu,p}(s)
=\langle e_0,(s-\mathsf A_{\rm cl})^{-1}e_0\rangle
=-i\,m_p(is),\qquad s>0.
\]

Since \(q_-(is)=\overline{q_+(is)}\), equation (16) reduces to

\[
\boxed{
R_{\nu,p}(s)=
\frac1{s+M_{\nu,p}(s)},
\qquad
M_{\nu,p}(s)=
\frac{g^2}
{\sqrt{\,2b[\sqrt{E^2+s^2}+E]\,}}.
}
\tag{17}
\]

This is an evaluated positive resolvent of the specified selfadjoint completion. It is not obtained by substituting the signed mean frequency of one source into a scalar relaxation law.

## Positive frequency density

For \(p=0\), the source decouples and its frequency measure is \(\delta_0\). For \(p\ne0\), the source measure is absolutely continuous, even, and of total mass one. Write its density as \(\sigma_{\nu,p}(\omega)\).

Inside the two-channel overlap \(|\omega|<E\), put

\[
\gamma(\omega)=
\frac{g^2}{\sqrt b[\sqrt{E+\omega}+\sqrt{E-\omega}]}.
\]

The boundary value of (16) gives

\[
\boxed{
\sigma_{\nu,p}(\omega)
=\frac{\gamma(\omega)}
{\pi[\omega^2+\gamma(\omega)^2]},
\qquad |\omega|<E.
}
\tag{18}
\]

For \(|\omega|>E\), put

\[
\alpha(\omega)=
-\operatorname{sgn}(\omega)
\frac{g^2\sqrt{|\omega|-E}}{2\sqrt b\,|\omega|},
\qquad
\gamma(\omega)=
\frac{g^2\sqrt{|\omega|+E}}{2\sqrt b\,|\omega|}.
\]

Then

\[
\boxed{
\sigma_{\nu,p}(\omega)
=\frac{\gamma(\omega)}
{\pi[(\omega+\alpha(\omega))^2+\gamma(\omega)^2]},
\qquad |\omega|>E.
}
\tag{19}
\]

The density extends continuously across the thresholds, although its derivatives can have square-root singularities there. Its positive imaginary denominator excludes a real pole of the scalar resolvent. Directly, a real eigenfunction would need to vanish on at least one oscillatory half-line; continuity and the homogeneous equation then force the other half-line and, for \(g\ne0\), the scalar coordinate to vanish. The algebraic boundary values in (18)–(19) leave no singular source measure. Normalization also follows from \(m_p(z)\sim-1/z\).

In particular,

\[
\boxed{
\sigma_{\nu,p}(\omega)
\sim\frac{g^2}{2\pi\sqrt b}\,|\omega|^{-5/2}
\quad\text{as }|\omega|\to\infty.
}
\tag{20}
\]

The source measure has finite absolute moments of order less than \(3/2\), and divergent moments of order at least \(3/2\). This is consistent with a weak first-moment form and an infinite second moment.

## Fixed-regulator diffusion

At zero Laplace frequency,

\[
\boxed{
M_{\nu,p}(0)
=\frac{2\kappa a p^2}{\sqrt{p^2+4a^4/9}}.
}
\tag{21}
\]

Hold \(a>0\) fixed and set \(p=\varepsilon k\), \(s=\varepsilon^2z\). Equations (14) and (17) give

\[
\boxed{
\varepsilon^2R_{\nu,\varepsilon k}(\varepsilon^2z)
\longrightarrow\frac1{z+(3\kappa/a)k^2}.
}
\tag{22}
\]

Thus the closed model has a diffusive small-momentum limit with coefficient \(3\kappa/a\). Its positive temporal measures identify the corresponding limiting spin multiplier as
\(\exp[-(3\kappa/a)k^2|t|]\). The regulator dependence is explicit.

For all \(a,s>0\),

\[
0\leq M_{\nu,p}(s)\leq M_{\nu,p}(0)
\leq\sqrt3\,\kappa |p|^{3/2}.
\tag{23}
\]

The last maximum is attained at \(a^2=3|p|/2\), or \(\nu=|p|\). Therefore every member of this closed family obeys

\[
\boxed{
\frac1{s+\sqrt3\,\kappa |p|^{3/2}}
\leq R_{\nu,p}(s)\leq\frac1s.
}
\tag{24}
\]

These are positive bounds on the closed family alone. The appearance of a \(3/2\) power after optimizing its regulator is not a bound on the actual spin dynamics.

## Cubic scaling without the KPZ profile

The exact high-frequency tail also determines the short-time correlation of the closed model:

\[
F_{\nu,p}(t)
=\langle e_0,e^{itB_p}e_0\rangle.
\]

From (17), \(M_{\nu,p}(s)\sim g^2(2bs)^{-1/2}\) at large \(s\). Equivalently, using (20) in the convergent integral of \(1-\cos(\omega t)\),

\[
\boxed{
F_{\nu,p}(t)
=1-\frac{g^2}{\sqrt{2b}\,\Gamma(5/2)}
|t|^{3/2}+o(|t|^{3/2}).
}
\tag{25}
\]

The coefficient follows from
\(\int_0^\infty(1-\cos x)x^{-5/2}\,dx
=\pi/[\sqrt2\,\Gamma(5/2)]\), obtained by two integrations by parts followed by the elementary sine transform. The target scaling multiplier instead has

\[
\widehat f_{\rm KPZ}(A p|t|^{2/3})
=1-\frac{A^2p^2}{2}|t|^{4/3}+o(|t|^{4/3}),
\tag{26}
\]

because the prescribed profile has variance one. No constant rescaling of time or space changes these powers.

One can enforce cubic homogeneity within the closed family by choosing
\[
a=\xi\sqrt{|p|},\qquad \xi>0,
\qquad
E=\kappa |p|^{3/2}e_\xi,\qquad
e_\xi=\frac{\xi^3}{3}+\frac3{4\xi}.
\]

Then (17) is homogeneous:

\[
R_{\nu,p}(\kappa |p|^{3/2}z)
=\frac1{\kappa |p|^{3/2}}
\left[
z+\frac{\sqrt{6\xi}}
{\sqrt{\sqrt{e_\xi^2+z^2}+e_\xi}}
\right]^{-1}.
\tag{27}
\]

Its correlation has the form
\(F_{\nu(p),p}(t)=\Phi_\xi(\kappa |p|^{3/2}t)\). But (25) now implies, at any fixed nonzero time,

\[
\boxed{
F_{\nu(p),p}(t)
=1-\frac{\sqrt{6\xi}\,\kappa^{3/2}}
{\Gamma(5/2)}
|p|^{9/4}|t|^{3/2}
+o(|p|^{9/4}).
}
\tag{28}
\]

Its quadratic coefficient at zero momentum vanishes. It therefore cannot equal the Fourier transform of the specified nondegenerate variance-one KPZ profile. This is a profile-sensitive failure of the closed surrogate even when its regulator is tuned to display the desired cubic clock.

## What this evaluation leaves open

The calculation supplies an explicit Gram Hilbert space, a local selfadjoint completion of the complete weak temporal form, and its positive spin resolvent. It identifies precisely the result of closing this source space without an additional dynamical memory. The completion is mathematically well defined; identifying it with the physical long-time spin generator would still require a separate theorem.

The physical complement can modify the resolvent while leaving every static Gram and signed first-moment pairing above unchanged. Neither the density (18)–(20), the diffusion coefficient (22), nor the bounds (23)–(24) can be transferred to the original spin chain from the present data. The next dynamical estimate must determine that complement or prove an appropriate limiting decoupling. The evaluated model shows that simply omitting it would produce the wrong stationary profile.
