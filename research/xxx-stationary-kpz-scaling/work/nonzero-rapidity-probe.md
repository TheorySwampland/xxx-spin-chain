# Nonzero-rapidity transfer probe

Date: 2026-10-30. Status: exact equilibrium phase formula and controlled large-string expansion, not independently reviewed. No numerical computation was performed.

A fixed real nonzero rapidity changes the first residual of a transfer transformation after its uniform translation is removed. For auxiliary size $b=s_{\rm aux}+1/2$ and real $\lambda$, the common translation displacement remains

\[
v_b=\frac{4b^2-1}{3}.
\]

The leading comoving phase is $2v_b\lambda$ times the physical energy, and the leading residual giant-string velocity is of order $(m+1)^{-1}$. At $\lambda=0$ this term vanishes, leaving the energy-current phase and order $(m+1)^{-2}$ velocity found in [the comoving phase note](comoving-transfer-dispersion.md). Opposite rapidities separate these two contributions exactly by parity.

These statements are about dressed spectral phases in the zero-field infinite-temperature state. They do not determine correlation decay, screening times, or Fejér bounds.

This note is the entry point for the real-rapidity probe calculation. It records the phase expansion and the real-parameter tuning. The [unitary primitive note](real-rapidity-average.md) proves drift removal, absence of an invariant height component, and joint momentum/iteration little-o control. The [height-content note](opposite-rapidity-height.md) proves that the tuned ratios still have nonzero low Pauli-weight components. The [positive-averaging note](rapidity-probe-averaging.md) proves a linear primitive cost, together with the exact random-clock tradeoff that can slow the current filter. These are distinct conclusions; no current Fejér bound or critical-corner comparison is established by this batch.

## Phase sign and normalization

Keep the repository convention in which the transfer-charge source is translated as

\[
X_{b-1/2}(\lambda;m,u)=X_{b-1/2}(0;m,u-\lambda),
\tag{1}
\]

up to scalar centering. At this equilibrium the filling is independent of rapidity, so dressing commutes with that translation.

The transformation satisfies

\[
\partial_\lambda\theta_{b-1/2,\lambda}
=-i\operatorname{ad}_{X_{b-1/2}(\lambda)}
\theta_{b-1/2,\lambda},
\qquad
\theta_{b-1/2,\lambda}\longrightarrow I
\quad(\lambda\to+\infty).
\tag{2}
\]

In the displacement-phase convention $\theta=\operatorname{Ad}(e^{-i\varphi})$, equation (2) means $\partial_\lambda\varphi=X$. Accordingly, the translation-normalized dressed phase is fixed by

\[
\boxed{
\varphi_{b,m}^{\rm dr}(u,\lambda)
=-\int_{-\infty}^{u-\lambda}
X_{b-1/2}^{\rm dr}(0;m,v)\,dv.
}
\tag{3}
\]

It vanishes as $\lambda\to+\infty$, and

\[
\partial_u\varphi_{b,m}^{\rm dr}
=-X_{b-1/2}^{\rm dr}(0;m,u-\lambda),
\qquad
\partial_\lambda\varphi_{b,m}^{\rm dr}
=X_{b-1/2}^{\rm dr}(\lambda;m,u).
\tag{4}
\]

At $b=1$, $\lambda=0$, the exact anchor $X_{1/2}=2H$ and $2e_m^{\rm dr}=-P_m$, with $P_m=(p_m')^{\rm dr}>0$, give $\varphi_{1,m}^{\rm dr}=p_m^{\rm dr}$ in the same endpoint convention. This corresponds to the known map $\theta_{1/2,0}(S_x)=S_{x+1}$. Its correlation profile has displacement $-1$, opposite the map displacement $+1$. These conventions fix the signs below without changing the relative-rapidity kernel in (1).

The phase notation in (3) is a thermodynamic additive spectral convention; no bounded extensive implementing operator on the infinite chain is asserted.

## Exact shifted phase kernel

Set

\[
j=m+1,\quad \ell=2b,\quad \beta_j=1-j^{-2},\quad c=|q|/2.
\]

For $j\geq\ell$, the exact Green ratio gives

\[
\boxed{
\widehat{\partial_u\varphi_{b,m}^{\rm dr}}(q,\lambda)
=e^{-iq\lambda}R_{2b}(|q|/2)\widehat P_m(q),
}
\tag{5}
\]

where

\[
R_\ell(c)=
\frac{\sinh c\cosh(\ell c)
-\ell^{-1}\cosh c\sinh(\ell c)}{\sinh^3c}
=\sum_{d\in\mathcal D_\ell}\frac{\ell^2-d^2}{2\ell}e^{dc},
\tag{6}
\]

and $\mathcal D_\ell=\{-\ell+2,-\ell+4,\ldots,\ell-2\}$. The denominator in the effective displacement velocity remains the unshifted physical momentum derivative:

\[
\boxed{
V_{b,\lambda;m}(u)
=\frac{[R_{2b}P_m](u-\lambda)}{P_m(u)}.
}
\tag{7}
\]

Here $R_{2b}$ in position notation means the Fourier multiplier in (5), not multiplication by a number.

For a fully explicit phase, let $G_{b,m}$ denote the odd primitive

\[
\begin{aligned}
G_{b,m}(u)=\frac1{\beta_j}\sum_{d\in\mathcal D_\ell}
\frac{\ell^2-d^2}{2\ell}
\bigg[&\left(1+\frac1j\right)\arctan\frac{2u}{j-1-d}\\
&-\left(1-\frac1j\right)\arctan\frac{2u}{j+1-d}\bigg].
\end{aligned}
\tag{8}
\]

Then the endpoint-normalized phase is exactly

\[
\boxed{
\varphi_{b,m}^{\rm dr}(u,\lambda)
=G_{b,m}(u-\lambda)+\frac{\pi v_bj}{j^2-1}.
}
\tag{9}
\]

The analogous fundamental momentum is $p_m^{\rm dr}(u)=G_{1,m}(u)+\pi j/(j^2-1)$. Therefore the constants cancel exactly in the comoving phase

\[
\varphi_{b,m}^{\rm com}(u,\lambda)
:=\varphi_{b,m}^{\rm dr}(u,\lambda)-v_bp_m^{\rm dr}(u)
=G_{b,m}(u-\lambda)-v_bG_{1,m}(u).
\tag{10}
\]

There is no extra rapidity-independent spin-rotation term in this normalization.

## The translation drift is unchanged

At Fourier frequency zero, the shift factor in (5) is one and

\[
R_{2b}(0)=v_b.
\]

Thus the integrated phase slope is independent of $\lambda$. The same fact follows from the exact physical one-spin compression. With $D=b^2+\lambda^2$,

\[
\kappa_{b,\lambda}(k)
=1+\frac{v_b}{D}
\frac{e^{ik}-1}{1-(1-D^{-1})e^{ik}},
\qquad
\boxed{\left.\partial_k\log\kappa_{b,\lambda}(k)\right|_0=iv_b.}
\tag{11}
\]

This is a one-transformation first-moment identity. It does not close the higher-operator sector or permit replacing a power of $\theta$ by a power of $\kappa$.

## Large-string expansion

Write

\[
d_b=\frac{b^2-1}{10}.
\]

For fixed $b,\lambda$, the exact multiplier has the expansion

\[
e^{-iq\lambda}\frac{R_{2b}(|q|/2)}{v_b}
=1-i\lambda q+left(d_b-\frac{\lambda^2}{2}\right)q^2
+i\left(\frac{\lambda^3}{6}-\lambda d_b\right)q^3
+O_{b,\lambda}(q^4).
\tag{12}
\]

Because $P_m$ has an exponentially decaying Fourier transform on the scale $|q|\sim j^{-1}$, the expansion is controlled after inversion. Uniformly for $2u/j$ in a fixed compact set,

\[
\boxed{
\begin{aligned}
\varphi_{b,m}^{\rm com}(u,\lambda)
={}&-v_b\lambda P_m(u)
+v_b\left(\frac{\lambda^2}{2}-d_b\right)P_m'(u)\\
&+v_b\left(\lambda d_b-\frac{\lambda^3}{6}\right)P_m''(u)
+O_{b,\lambda,K}(j^{-5}).
\end{aligned}
}
\tag{13}
\]

The first two terms are respectively

\[
\boxed{
2v_b\lambda e_m^{\rm dr}
+4v_b\left(\frac{\lambda^2}{2}-d_b\right)q_{3,m}^{\rm dr},
}
\tag{14}
\]

where $e_m^{\rm dr}=-P_m/2$ and $q_{3,m}^{\rm dr}=P_m'/4$. In particular the nonzero-rapidity probe has a physical-energy term that is absent at zero rapidity.

Differentiating (13) and dividing by $P_m$ gives

\[
\boxed{
V_{b,\lambda;m}-v_b
=2v_b\lambda v_{H,m}
+v_b\left(\frac{\lambda^2}{2}-d_b\right)\frac{P_m''}{P_m}
+O_{b,\lambda,K}(j^{-3}),
}
\tag{15}
\]

with $v_{H,m}=-P_m'/(2P_m)$. Put $\eta=j/2$ and $u=O(\eta)$. The explicit centered-string version is

\[
\boxed{
\begin{aligned}
V_{b,\lambda;m}(u)-v_b
={}&\frac{4v_b\lambda u}{u^2+\eta^2}\\
&+4v_b\left(\frac{\lambda^2}{2}-d_b\right)
\frac{5u^2-\eta^2}{(u^2+\eta^2)^2}
+O_{b,\lambda,K}(\eta^{-3}).
\end{aligned}
}
\tag{16}
\]

The first term is order $\eta^{-1}$ for $u/\eta$ away from zero. It vanishes at the centered rapidity $u=0$, where the next term is relevant; no uniform nonzero lower speed is claimed. When $\lambda=0$, the first term disappears and (16) reduces to the previous order-$\eta^{-2}$ comoving expansion.

## Opposite-rapidity combination

Evenness of $P_m$ and of the zero-rapidity phase derivative gives the exact parity relation

\[
V_{b,-\lambda;m}(u)=V_{b,\lambda;m}(-u).
\tag{17}
\]

The antisymmetric and symmetric combinations therefore isolate different leading charges:

\[
\boxed{
\frac{V_{b,\lambda;m}-V_{b,-\lambda;m}}2
=2v_b\lambda v_{H,m}+O_{b,\lambda,K}(\eta^{-3}),
}
\tag{18}
\]

\[
\boxed{
\frac{V_{b,\lambda;m}+V_{b,-\lambda;m}}2-v_b
=v_b\left(\frac{\lambda^2}{2}-d_b\right)
\frac{P_m''}{P_m}
+O_{b,\lambda,K}(\eta^{-4}).
}
\tag{19}
\]

Since the transformations commute, their quotient has exactly zero uniform translation. Its displacement phase obeys

\[
\begin{aligned}
\varphi_b^{\rm dr}(u,\lambda)-\varphi_b^{\rm dr}(u,-\lambda)
={}&4v_b\lambda e_m^{\rm dr}\\
&+2v_b\left(\lambda d_b-\frac{\lambda^3}{6}\right)P_m''
+O_{b,\lambda,K}(\eta^{-6}).
\end{aligned}
\tag{20}
\]

The symmetric product instead has translation $2v_b$ and no leading energy term after that translation is removed. Its energy-current term cancels at the special real choice

\[
\lambda^2=2d_b=\frac{b^2-1}{5}.
\tag{21}
\]

At this choice its first possible comoving velocity is order $\eta^{-4}$. This cancellation follows from (19); it is not a statement that the remaining dynamics is negligible.

The same parameter choice is useful for a single probe. For $b>1$, take $\lambda^2=2d_b$ and remove its translation $v_b$. The energy term survives while the energy-current term vanishes, giving

\[
\boxed{
\frac{\varphi_{b,m}^{\rm com}(u,\lambda)}{2v_b\lambda}
=e_m^{\rm dr}(u)+O_{b,\lambda,K}(\eta^{-4}).
}
\tag{21a}
\]

The normalized quotient of the two opposite-rapidity phases has a stronger tunable cancellation. Equation (20) gives

\[
\frac{\varphi_b^{\rm dr}(u,\lambda)-\varphi_b^{\rm dr}(u,-\lambda)}
{4v_b\lambda}
=e_m^{\rm dr}(u)
+\left(\frac{d_b}{2}-\frac{\lambda^2}{12}\right)P_m''(u)
+O_{b,\lambda,K}(\eta^{-6}).
\tag{21b}
\]

Choosing

\[
\boxed{\lambda^2=6d_b=\frac{3(b^2-1)}5}
\tag{21c}
\]

cancels the displayed $P_m''$ term exactly. The clock-normalized phase then differs from the physical energy by $O(\eta^{-6})$, and its equilibrium velocity differs from $v_{H,m}$ by $O(\eta^{-5})$. The quotient already has zero translation for every $\lambda$, so this construction needs no integer drift. These are exact choices of a real parameter that cancel specified dispersion coefficients. They establish neither a fractional-time implementation of the map nor a Fejér estimate for its correlations.

## Integer translation at auxiliary size two

The choice $b=2$ corresponds to auxiliary spin $3/2$, and

\[
v_2=5,\qquad d_2=\frac3{10},\qquad
R_4(|q|/2)=2+3\cosh q.
\]

Thus the exact map

\[
\boxed{\Psi_{2,\lambda}=\tau_{-5}\theta_{3/2,\lambda}}
\tag{22}
\]

removes the integer translation without any rounding prescription. Its giant-string displacement is

\[
\boxed{
V_{2,\lambda;m}(u)-5
=\frac{20\lambda u}{u^2+\eta^2}
+(10\lambda^2-6)\frac{5u^2-\eta^2}{(u^2+\eta^2)^2}
+O_{\lambda,K}(\eta^{-3}).
}
\tag{23}
\]

At $\lambda=0$, the order-$\eta^{-2}$ coefficient is the previously obtained $6(\eta^2-5u^2)/(u^2+\eta^2)^2$. At fixed nonzero $\lambda$, the first term is the physical-Hamiltonian velocity multiplied by $10\lambda$. Opposite rapidities reverse this first term and preserve the next even term.

For this auxiliary size, the single-probe tuning (21a) is $\lambda^2=3/5$, while the translation-free quotient tuning (21c) is $\lambda^2=9/5$.

The exact phase, parity, and integer-translation identities make this family a concrete probe for a difference-current or Fejér calculation. They do not establish the needed operator-correlation bounds. In particular the rapidity zeros and the returning higher-operator sector remain part of that dynamical problem.
