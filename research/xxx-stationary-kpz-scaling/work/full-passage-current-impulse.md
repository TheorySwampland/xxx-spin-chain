# The vector current impulse of a full cylinder passage

Date: 2026-11-01. Status: exact evaluation for the leading isolated-defect cylinder and an explicitly conditioned fresh-spin mean, not independently reviewed. No numerical computation was performed.

The full leading Ishimori-current impulse carried by a directional chiral defect is not phase centered. For a passage from $A=-p$ to $B=w$, with cylindrical slope $\rho$ and retained phase $\chi$, it is

\[
\boxed{
I(p,w;\rho,\chi)
=\frac\rho\kappa(p+w)
-\frac{1+\rho^2}{\kappa}\partial_\chi\mathcal A(p,w;\rho,\chi).
}
\tag{1}
\]

The second term is centered under uniform cylindrical phase, but is generally not centered when the physical incoming phase is held fixed and only $w$ is averaged. Below its complete Fourier coefficients are evaluated by Gamma and hypergeometric functions, and that latter conditional mean is also evaluated.

The whole impulse has a useful uniform positive bound,

\[
\boxed{|I(p,w;\rho,\chi)|\leq\frac{2\pi}{\kappa}\sqrt{1+\rho^2},}
\tag{2}
\]

independent of the separation of the two punctures and of the phase. Thus no fresh-gap cutoff is needed for the second moment at a fixed slope. The large-slope, near-grazing sector is a different issue. These are leading full-passage formulas, not an assertion that successive actual passages have independent exterior spins or phases.

## Orientation and Möbius normal form

Use the cylinder from [the antipodal chiral model](antipodal-chiral-scattering.md). Orient the passage from

\[
A=-p\quad(x=-\infty),\qquad B=w\quad(x=+\infty),
\qquad y=\rho x+\chi.
\tag{3}
\]

If the physical passage runs in the opposite direction, reverse this oriented integral or interchange its incoming and outgoing endpoints. The coefficient $\kappa$ is the common physical clock of the chiral equation.

For distinct, nonantipodal endpoints put

\[
s=\sqrt{\frac{1-A\cdot B}{2}},\qquad
t=\sqrt{1-s^2},\qquad
e_1=\frac{B-A}{2s},\quad
e_3=\frac{A+B}{2t},\quad e_2=e_3\times e_1.
\tag{4}
\]

Here $t$ is a geometric parameter, not physical time. Then $A=t e_3-s e_1$ and $B=t e_3+s e_1$. A convenient phase convention is

\[
\boxed{
u(x,y)=\frac{
s\sinh x\,e_1-s\sin y\,e_2
+(t\cosh x-\cos y)e_3}
{\cosh x-t\cos y}.
}
\tag{5}
\]

Its squared numerator equals its squared denominator, and

\[
1-A\cdot u=\frac{s^2e^x}{\cosh x-t\cos y},\qquad
1-B\cdot u=\frac{s^2e^{-x}}{\cosh x-t\cos y}.
\]

Thus $x=\tfrac12\log[(1+p\cdot u)/(1-w\cdot u)]$ is exactly the previously chosen real cylinder coordinate. Direct differentiation gives

\[
u_y=u\times u_x,\qquad
|u_x|=|u_y|=\frac{s}{\cosh x-t\cos y}.
\tag{6}
\]

The sign of $y$ in (5) fixes the impulse convention below. The antipodal endpoint case $t=0$ is obtained by a continuous choice of transverse frame. The coincident-puncture case $s=0$ is excluded from the cylinder, but the bound (2) is uniform as it is approached.

## Endpoint term and retained phase term

The rescaled central current satisfies $\Gamma=-\kappa^{-1}u\times u_\tau$ along the leading chiral flow. Its full passage integral is consequently

\[
I=-\frac1\kappa\int_{-\infty}^{\infty}
u\times(u_x+\rho u_y)\,dx
=\frac1\kappa\int(\rho u_x-u_y)\,dx.
\tag{7}
\]

Since $d u(x,\rho x+\chi)/dx=u_x+\rho u_y$,

\[
\int u_x\,dx=B-A-\rho\int u_y\,dx.
\]

Define the absolutely convergent vector potential

\[
\mathcal A(p,w;\rho,\chi)
=\int_{\mathbb R}
\left[u(x,\rho x+\chi)
-A\mathbf1_{\{x<0\}}-B\mathbf1_{\{x\geq0\}}\right]dx.
\tag{8}
\]

For fixed distinct endpoints the integrand and its phase derivatives decay exponentially at both ends. Therefore $\partial_\chi\mathcal A=\int u_y\,dx$, proving (1). In particular

\[
\boxed{
\frac1{2\pi}\int_0^{2\pi}I(p,w;\rho,\chi)\,d\chi
=\frac\rho\kappa(p+w).
}
\tag{9}
\]

The nonzero term is an endpoint difference for the spin path, $B-A$, multiplied by the retained slope. It must not be removed by declaring the full vector impulse phase centered.

The positive bound (2) follows without estimating separate terms in (1). Equations (6)–(7) give

\[
|I|\leq\frac{\sqrt{1+\rho^2}}\kappa
s\int_{\mathbb R}\frac{dx}{\cosh x-t}.
\]

The substitution $z=\tanh(x/2)$ evaluates the integral:

\[
s\int_{\mathbb R}\frac{dx}{\cosh x-t}
=4\arctan\sqrt{\frac{1+t}{1-t}}\leq2\pi.
\tag{10}
\]

This also supplies uniform absolute integrability when the outgoing endpoint is subsequently averaged. It is an upper bound on the entire leading vector impulse, so it avoids a geometric logarithm that can arise from bounding incomplete pieces separately.

## Evaluated phase Fourier coefficient

For $0<t<1$, define

\[
R_t(x)=\frac{\cosh x-\sqrt{\cosh^2x-t^2}}t,
\qquad
K_n(t,\rho)=\int_{\mathbb R}R_t(x)^n\cos(n\rho x)\,dx,
\quad n\geq1.
\tag{11}
\]

The letter $R_t$ here denotes a scalar Fourier-expansion parameter, not a spin rotation. The Poisson-kernel expansion and its two parameter derivatives are

\[
\frac1{\cosh x-t\cos y}
=\frac1{\sqrt{\cosh^2x-t^2}}
\left[1+2\sum_{n\geq1}R_t(x)^n\cos(ny)\right],
\]

\[
\partial_xR_t(x)^n
=-\frac{n\sinh x}{\sqrt{\cosh^2x-t^2}}R_t(x)^n,
\qquad
\partial_tR_t(x)^n
=\frac{n\cosh x}{t\sqrt{\cosh^2x-t^2}}R_t(x)^n.
\tag{12}
\]

Substitute (12) into (5), integrate by parts in $x$ for its $e_1$ component, and differentiate the phase. This gives the complete nonconstant part needed in (1):

\[
\boxed{
\begin{aligned}
\partial_\chi\mathcal A
={}&-2s\sum_{n\geq1}nK_n(t,\rho)\cos(n\chi)
\left(\rho e_1+t^{-1}e_2\right)\\
&+2s^2\sum_{n\geq1}\partial_tK_n(t,\rho)
\sin(n\chi)e_3.
\end{aligned}
}
\tag{13}
\]

For each fixed $t<1$, $R_t(x)\leq t/(1+s)<1$, and the tails in $x$ decay exponentially. The series in (13), including the displayed derivatives, is absolutely convergent. It provides an exact vector impulse after insertion into (1).

The coefficients themselves are evaluated functions, rather than unevaluated trajectory integrals. Put

\[
a_n=\frac{n(1+i\rho)}2.
\]

Then

\[
\boxed{
K_n(t,\rho)
=\frac{t^n\Gamma(a_n)\Gamma(\overline a_n)}{2\Gamma(n)}
\,{}_2F_1(a_n,\overline a_n;n+1;t^2).
}
\tag{14}
\]

One derivation expands

\[
R_t(x)^n
=\left(\frac t{2\cosh x}\right)^n
{}_2F_1\left(\frac n2,\frac{n+1}2;n+1;
t^2\operatorname{sech}^2x\right).
\]

For each term use the beta integral

\[
\int_{\mathbb R}\operatorname{sech}^{v}x\,e^{ikx}dx
=\frac{2^{v-1}}{\Gamma(v)}
\Gamma\left(\frac{v+ik}{2}\right)
\Gamma\left(\frac{v-ik}{2}\right).
\]

The duplication identity $(n/2)_j((n+1)/2)_j=(n)_{2j}/4^j$ cancels the remaining factors and gives (14). Absolute convergence for $t<1$ justifies termwise integration. As endpoint checks of the formula,

\[
K_1(t,\rho)=\frac{\pi t}{2\cosh(\pi\rho/2)}+O(t^3),
\qquad
K_n(1,\rho)=\frac2{n(1+\rho^2)}.
\tag{15}
\]

The second value also follows directly from $R_1(x)=e^{-|x|}$.

For antipodal endpoints, $s=1,t=0$, equation (13) has the finite limit

\[
\boxed{
I=\frac{2\rho}{\kappa}e_1
+\frac{\pi(1+\rho^2)}{\kappa\cosh(\pi\rho/2)}
\left(\cos\chi\,e_2-\sin\chi\,e_3\right).
}
\tag{16}
\]

This example retains both the longitudinal endpoint term and the phase-dependent transverse impulse.

## Physical incoming phase when the next spin varies

Fix $A=-p$ and an oriented tangent frame $(e,J_Ae)$, where $J_Av=A\times v$. Define a physical asymptotic phase $\varphi$ by

\[
u-A\sim r_A\left[
\cos(\rho\log r_A+\varphi)e
+\sin(\rho\log r_A+\varphi)J_Ae\right],
\qquad r_A=|u-A|\downarrow0.
\tag{17}
\]

The dimensionless physical chord length $r_A$ fixes the logarithmic phase convention. A different reference length adds the corresponding constant to $\varphi$.

Let $B=w$ now be a uniform sphere variable, independent of these fixed incoming data. Parametrize it by $s\in(0,1)$ and azimuth $\gamma$ around $A$. Its law is $2s\,ds\,d\gamma/(2\pi)$. The tangent pointing toward $B$ is

\[
e_A=t e_1+s e_3
=\cos\gamma\,e+\sin\gamma\,J_Ae,
\qquad e_2=J_Ae_A.
\]

From (5), the incoming asymptotic is

\[
u-A=-2s e^x
\left[\cos y\,e_A+\sin y\,e_2\right]+O(e^{2x}).
\]

Comparison with (17) gives the necessary phase conversion

\[
\boxed{\chi=\varphi-\gamma-\pi+\rho\log(2s).}
\tag{18}
\]

Thus fixing the physical incoming phase while averaging $w$ is different from fixing the cylinder phase $\chi$. The convention-dependent factors in the following mean are determined by (17)–(18).

## Evaluated fresh-spin first moment

Represent a tangent vector $v_1e+v_2J_Ae$ by $v_1+iv_2$. Put $a=(1+i\rho)/2$. Under the specified independent uniform law of $B$,

\[
\boxed{
\mathbb E_B I
=-\frac\rho\kappa A
+\operatorname{Tan}_A\left(G(\rho)e^{i\varphi}\right),
}
\tag{19}
\]

\[
\boxed{
G(\rho)
=-\frac{i(1+\rho^2)\sqrt\pi}{4\kappa}
\frac{\Gamma(a)\Gamma(\overline a)\Gamma(a+2)}
{\Gamma(a+3/2)}.
}
\tag{20}
\]

Here $\operatorname{Tan}_A(z)=(\operatorname{Re}z)e+(\operatorname{Im}z)J_Ae$. In particular $G(0)=-3i\pi^2/(16\kappa)$, so the conditional transverse mean is nonzero even at zero slope.

The calculation retains the phase rather than averaging it away. Express $e_1=-sA+t e_A$ and $e_3=tA+s e_A$ in (13). The azimuthal integral with (18) kills every nonconstant axial term and every transverse harmonic except $n=1$. If $\chi_0=\varphi-\pi+\rho\log(2s)$, the retained transverse mean at fixed $s$ is

\[
\frac{1+\rho^2}{\kappa}e^{i\chi_0}
\left[\rho s tK_1
+i\left(\frac{sK_1}{t}+s^3\partial_tK_1\right)\right].
\tag{21}
\]

Its average against $2s\,ds$ is evaluated as follows. With $F(s)=s^2tK_1(t,\rho)$ and $t=\sqrt{1-s^2}$,

\[
\frac{sK_1}{t}+s^3\partial_tK_1=3stK_1-F'(s).
\]

Integrating by parts, with vanishing boundary terms, reduces the required integral to

\[
8i\int_0^1(2s)^{i\rho}s^2tK_1(t,\rho)\,ds.
\tag{22}
\]

Use (14), substitute $z=t^2$, and apply the beta integral followed by Gauss summation. The remaining scalar integral is

\[
\boxed{
\int_0^1(2s)^{i\rho}s^2tK_1(t,\rho)\,ds
=\frac{\sqrt\pi}{32}
\frac{\Gamma(a)\Gamma(\overline a)\Gamma(a+2)}
{\Gamma(a+3/2)}.
}
\tag{23}
\]

For example, before the Gamma duplication step it equals

\[
\frac{2^{i\rho}\Gamma(a)\Gamma(\overline a)
\Gamma(a+1)\Gamma(a+2)}{8\Gamma(3+i\rho)}.
\]

The minus sign from $e^{i\chi_0}=-e^{i\varphi}(2s)^{i\rho}$ proves (20). The endpoint term averages to $-\rho A/\kappa$ because $\mathbb E_B B=0$. Bound (2) justifies the azimuthal and separation integrations; the boundary values in (15) justify the integration by parts. This completes the derivation of (19).

Equation (19) is an explicitly conditioned single-passage mean. It does not assert that the actual stationary entry flux has an independent uniform $w$ after conditioning on its full past. Such a use requires the retained-background and frame law, including its invariants, rather than a renewal assumption.

## Conversion to the balanced transfer frame

The companion [full-passage phase cocycle](full-passage-phase-cocycle.md) uses a frame with axis $p=-A$ and its first tangent along the balanced incoming $X$. If that tangent has phase zero in its own frame, its physical incoming phase in the $A$-oriented convention (17) is

\[
\varphi_0=-\frac\rho2\log(\epsilon|C|).
\tag{24}
\]

Changing the oriented tangent plane from $A$ to $p$ complex conjugates its coordinate. Thus the same mean has longitudinal component $\rho/\kappa$ along $p$ and transverse complex component

\[
\boxed{
\overline{G(\rho)}
\exp\left[\frac{i\rho}{2}\log(\epsilon|C|)\right].
}
\tag{25}
\]

These phase factors are coordinate conversions, not randomizations. Equations (17), (18), and (24) specify the conventions needed to compare the Gamma coefficient with the deterministic frame transfer. If the incoming frame or logarithmic reference scale is changed, the corresponding phase must be changed consistently.

## Scope of the impulse law

The formulas evaluate the full leading vector source for one directional outer-cylinder passage. The adjacent crossover has the separate actual $O(\sqrt\epsilon+\epsilon T)$ pulse bound in [the crossover flux law](crossover-flux-law.md). Passing from these local formulas to a many-passage physical current requires the retained frame, the same invariant momentum, and a controlled comparison with the actual trajectory.

The uniform bound (2) gives a fresh-gap second moment at most $4\pi^2(1+\rho^2)/\kappa^2$ under any probability law for that gap. It removes a gap-cutoff logarithm but does not control averaging over unbounded slopes or establish decorrelation between passages. The stationary KPZ profile remains unresolved.
