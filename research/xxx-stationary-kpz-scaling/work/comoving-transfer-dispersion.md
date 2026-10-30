# Comoving transfer phase on large strings

Date: 2026-10-29. Status: exact equilibrium phase formula and controlled large-string expansion, not independently reviewed. The final kinetic comparison is explicitly conditional. No numerical computation was performed.

For a fixed auxiliary size $b=s_{\rm aux}+1/2$, the translation-normalized displacement of $\theta_{b-1/2,0}$ tends on large strings to

\[
v_b=\frac{4b^2-1}{3}.
\]

Subtracting this uniform translation leaves a velocity of order $(m+1)^{-2}$, with an explicit sign-changing rapidity profile. The leading residual phase is a multiple of the physical energy-current charge. These are spectral properties of the transformation in the equilibrium TBA background, not a dynamical screening theorem.

## Phase orientation

Use the rapidity orientation of [the energy-current note](giant-string-drift.md), in which the bare momentum derivative is $p_m'(u)=2\pi a_m(u)>0$, and put

\[
P_m(u)=(p_m')^{\rm dr}(u)=2\pi\rho_m^{\rm tot}(u).
\]

The exact transformation derivative is

\[
\partial_\lambda\theta_{b-1/2,\lambda}
=-i\operatorname{ad}_{X_{b-1/2}(\lambda)}\,
\theta_{b-1/2,\lambda}.
\tag{1}
\]

At the fundamental point, $X_{1/2}(0)=2H$ and $2e_m^{\rm dr}=-P_m$. We define the translation-normalized displacement phase $\varphi_b$ so that its fundamental representative is $\varphi_1=p$, and therefore

\[
\boxed{
(\varphi_b')^{\rm dr}=-X_{b-1/2}^{\rm dr}(0).
}
\tag{2}
\]

This fixes the sign by the fundamental map $\theta_{1/2,0}(S_x)=S_{x+1}$. A correlation profile moves with the opposite sign: $\tau(\theta_{1/2,0}(S_x)S_0)=\delta_{x,-1}/4$. Thus a positive map displacement $+1$ corresponds to a profile displacement $-1$. A Bethe eigenphase or Fourier-frequency convention can likewise use the negative of $\varphi$; no change of the relative-rapidity kernel is implicit in (2).

Only the derivative of a phase enters the displacement velocity. Below, its dressed primitive is fixed by the odd convention $\varphi_b^{\rm dr}(0)=0$.

## Exact phase potential

Set

\[
j=m+1,\qquad \ell=2b,\qquad \beta_j=1-j^{-2},
\qquad c=|q|/2.
\]

For $j\geq\ell$, the [discrete dressing Green ratio](boundary-charge-dispersion.md#exact-finite-auxiliary-green-ratio) gives

\[
\boxed{
\widehat{(\varphi_b')^{\rm dr}}(q)
=R_\ell(c)\widehat P_m(q),
\qquad
R_\ell(c)=
\frac{\sinh c\cosh(\ell c)
-\ell^{-1}\cosh c\sinh(\ell c)}{\sinh^3c}.
}
\tag{3}
\]

This ratio includes every string species in the dressing operation. It is not a bare one-particle approximation. The fundamental column is

\[
\widehat P_m(q)
=\frac{\pi}{\beta_j}
\left[
\left(1+\frac1j\right)e^{-(j-1)c}
-\left(1-\frac1j\right)e^{-(j+1)c}
\right].
\tag{4}
\]

The ratio has the finite positive expansion

\[
\boxed{
R_\ell(c)=\sum_{d\in\mathcal D_\ell}w_d e^{dc},
\qquad
\mathcal D_\ell=\{-\ell+2,-\ell+4,\ldots,\ell-2\},
\quad
w_d=\frac{\ell^2-d^2}{2\ell}.
}
\tag{5}
\]

For example, differentiate $\sinh(\ell c)/(\ell\sinh c)$, divide by $\sinh c$, and group its symmetric exponential terms. The coefficient of $e^{dc}$ is $(2/\ell)\sum_{r=|d|+1,\,\mathrm{step}\,2}^{\ell-1}r$, which is $w_d$.

Fourier inversion of (3)–(5), followed by integration from zero, gives the exact odd phase potential

\[
\boxed{
\begin{aligned}
\varphi_{b,m}^{\rm dr}(u)
=\frac1{\beta_j}\sum_{d\in\mathcal D_\ell}w_d
\bigg[&\left(1+\frac1j\right)
\arctan\frac{2u}{j-1-d}\\
&-\left(1-\frac1j\right)
\arctan\frac{2u}{j+1-d}\bigg].
\end{aligned}
}
\tag{6}
\]

All denominators in (6) are positive for $j\geq\ell$. At $b=1$, this reduces to the dressed momentum primitive

\[
p_m^{\rm dr}(u)
=\frac{j}{j-1}\arctan\frac{2u}{j-1}
-\frac{j}{j+1}\arctan\frac{2u}{j+1}.
\tag{7}
\]

The weights sum to

\[
\boxed{\sum_dw_d=R_\ell(0)=v_b=\frac{4b^2-1}{3}.}
\tag{8}
\]

In particular the exact endpoint relation is

\[
\varphi_{b,m}^{\rm dr}(\pm\infty)
=\pm\frac{\pi v_bj}{j^2-1}
=v_b p_m^{\rm dr}(\pm\infty).
\tag{9}
\]

The same number is the exact first-moment slope of the physical one-spin compression. With $\chi_b=(b^2-1/4)/3$, its symbol at zero rapidity is

\[
\kappa_b(k)
=1+\frac{4\chi_b}{b^2}
\frac{e^{ik}-1}{1-(1-b^{-2})e^{ik}},
\qquad
\left.\frac{d}{dk}\log\kappa_b(k)\right|_0=iv_b.
\tag{10}
\]

Equation (10) is a one-transformation cumulant slope. It does not replace the full transformation by powers of its one-spin compression.

## Controlled comoving expansion

The normalized weights $w_d/v_b$ define a symmetric finite probability law. Its moment-generating function is $R_\ell(q/2)/v_b$, and its variance in the variable $d/2$ is $(b^2-1)/5$. Thus

\[
R_{2b}(|q|/2)
=v_b+c_bq^2+O_b(q^4),
\qquad c_b=\frac{v_b(b^2-1)}{10}.
\tag{11}
\]

Define the equilibrium displacement velocity

\[
V_{b,m}(u)=\frac{(\varphi_b')^{\rm dr}(u)}{P_m(u)},
\qquad V_{b,m}^{\rm com}=V_{b,m}-v_b.
\]

Using the Fourier convention $\widehat f(q)=\int e^{-iqu}f(u)\,du$, multiplication by $q^2$ is $-\partial_u^2$. Consequently

\[
\boxed{
V_{b,m}^{\rm com}(u)
=-c_b\frac{P_m''(u)}{P_m(u)}+O_{b,K}(j^{-4}),
}
\tag{12}
\]

uniformly when $2u/j$ stays in a fixed compact set $K$. The bound follows directly from (5): the multiplier remainder is at most $C_b|q|^4e^{(b-1)|q|}$, while (4) decays at least as $e^{-(j-1)|q|/2}$. Its inverse transform is $O_b(j^{-6})$, and $P_m\geq c_Kj^{-2}$ on the indicated region.

At the phase level,

\[
\boxed{
\varphi_{b,m}^{\rm dr}(u)-v_bp_m^{\rm dr}(u)
=-c_bP_m'(u)+O_{b,K}(j^{-5}).
}
\tag{13}
\]

The physical energy-current convention is $q_{3,m}^{\rm dr}=P_m'/4$. Therefore the leading comoving phase is

\[
-\frac25v_b(b^2-1)q_{3,m}^{\rm dr}.
\tag{14}
\]

This identifies a spectral charge direction, without asserting that its associated equilibrium mode velocity determines a many-body decorrelation rate.

For a centered large string, put $z=2u/j$. From the exact rational density,

\[
\frac{P_m''(u)}{P_m(u)}
=\frac{16}{j^2}\frac{5z^2-1}{(1+z^2)^2}
+O_K(j^{-4}).
\]

Hence

\[
\boxed{
V_{b,m}^{\rm com}(u)
=\frac{8v_b(b^2-1)}{5j^2}
\frac{1-5z^2}{(1+z^2)^2}
+O_{b,K}(j^{-4}).
}
\tag{15}
\]

Equivalently, with $\eta=j/2$ and $u=O(\eta)$,

\[
V_{b,m}^{\rm com}(u)
=\frac25v_b(b^2-1)
\frac{\eta^2-5u^2}{(u^2+\eta^2)^2}
+O_{b,K}(\eta^{-4}).
\tag{16}
\]

The centered rapidity $u=0$ has positive residual displacement. The leading velocity changes sign at $|u|=\eta/\sqrt5$. At $b=1$ the residual vanishes identically. At $b=2$,

\[
R_4(|q|/2)=2+3\cosh q,\qquad v_2=5,
\]

and the prefactor in (16) is exactly $6$.

## Residual physical-charge velocity

For a second auxiliary size $a$, define the dispersion-corrected charge and its residual by

\[
K_a=\frac{X_{a-1/2}(0)}{2v_a},\qquad
D_a=H-K_a,
\qquad v_a=\frac{4a^2-1}{3}.
\tag{17}
\]

Then $K_1=H$, and (3) gives the exact dressed identity

\[
\widehat K_a^{\rm dr}
=\frac{R_{2a}(|q|/2)}{v_a}\widehat e_H^{\rm dr}.
\]

Since $e_H^{\rm dr}=-P_m/2$, the same expansion gives

\[
\boxed{
v_{D_a,m}(u)
=-\frac{a^2-1}{20}\frac{P_m'''(u)}{P_m(u)}
+O_{a,K}(\eta^{-5}).
}
\tag{18}
\]

Thus

\[
\boxed{
v_{D_a,m}(u)
=\frac65(a^2-1)
\frac{u(5u^2-3\eta^2)}{(u^2+\eta^2)^3}
+O_{a,K}(\eta^{-5}).
}
\tag{19}
\]

The physical Hamiltonian velocity is $v_{H,m}=2u/(u^2+\eta^2)+O_K(\eta^{-3})$. The residual's large-string velocity scale is therefore smaller by $O(a^2/\eta^2)$. This statement concerns the scale or the ratio away from zeros; both velocities vanish at $u=0$, and (19) has additional rapidity zeros.

## Conditional kinetic comparison

The following consequences require an additional kinetic closure. Assume that comoving transformation dynamics has screening time $\tau_s\asymp s^4$, that the physical-current variance weight per string is $w_H(s)\asymp s^{-3}$, and that rapidity integration introduces no additional singular bottleneck. None of these assumptions follows from (15). In particular the rapidity zeros of (16) must not be converted into an uncontrolled inverse-velocity integral.

Under that closure, a Laplace-weighted current sum has the schematic scaling

\[
G_H^\Psi(\varepsilon)
\asymp\sum_s\frac{w_H(s)\tau_s}{1+\varepsilon\tau_s}
\asymp\sum_s\frac{s}{1+\varepsilon s^4}
\asymp\varepsilon^{-1/2}.
\tag{20}
\]

The velocity suppression in (19) would correspond, within the same closure, to $w_{D_a}(s)\asymp a^4s^{-7}$ for $s\gg a$. Its large-string contribution would then scale as

\[
G_{D_a,\mathrm{large}}^\Psi(\varepsilon)
\asymp a^4\sum_{s\gtrsim a}\frac{s^{-3}}{1+\varepsilon s^4}
\asymp a^2\mathcal F(\varepsilon a^4),
\qquad \mathcal F(0)\in(0,\infty).
\tag{21}
\]

This suggests a crossover time of order $a^4$ and a finite zero-frequency large-string contribution of order $a^2$. A statement about the total current Green function also needs a bound on the sector $s\lesssim a$; (21) does not provide one. These conditional estimates motivate a possible dynamical calculation. The established result here is the exact phase representation (6) and its controlled expansions (12)–(19), not the screening law or the claimed transport asymptotic.

The same conditional closure has a useful planning implication. The transformation's own current would have string weight $s^{-5}$, from the extra squared velocity factor $s^{-2}$. Together with $\tau_s\asymp s^4$, this would give current correlation $C_\Psi(N)\asymp N^{-1}$ and marginal spreading variance of order $N\log N$. If the residual charge behaves like the physical current below its crossover scale, its correlation would instead behave as $N^{-1/2}$ up to $N\asymp a^4$, followed by $a^4N^{-3/2}$. Both time regions would contribute order $a^2$ to the integrated-current coefficient entering a Fejér average.

Suppose, in addition, that the moving-frame density primitive has squared norm bounded by $Cn\log n$, and that the residual current's Fejér average is bounded by $Ca^2/n$, with the momentum and parameter uniformity needed by the gauge comparison. On the physical critical scale, the squared coarse-packet error $\rho_\delta$ would then satisfy

\[
\rho_\delta\lesssim
\delta^4 n\log n+\delta^{-2}\frac{a^2}{n}.
\tag{22}
\]

For $1\leq a\leq\delta^{-1}$, taking $n\asymp a\delta^{-3}/\sqrt{\log(1/\delta)}$ would yield

\[
\boxed{
\rho_\delta\lesssim
\xi_\delta\sqrt{\log(1/\delta)},
\qquad \xi_\delta=\delta a.
}
\tag{23}
\]

Vanishing would require $\xi_\delta^2\log(1/\delta)\to0$. An $O(n)$ primitive bound would instead give $\rho_\delta\lesssim\xi_\delta$. All inputs leading to (22) remain conditional here. In particular this planning estimate supplies no fixed-positive-$\xi$ uniformity and no justified exchange with a fixed-label continuum-flow limit.
