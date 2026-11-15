# Rational pole trains and their exact propagation phase

Date: 2026-11-15. Status: exact phase and pole algebra for the rational generating coefficients, not independently reviewed. No numerical computation was performed.

The rational master coefficients contain a parabolic family of shifted poles at zero momentum. A consecutive train of rapidities has an exactly telescoping phase with dispersion $(\cos P-1)/s$, where $s$ is its length. This relates the escaping-rapidity sector to a possible collective pole organization. It does not prove that the relevant contour residues form such trains, determine their weights, or sum them into the stationary KPZ profile.

## Bare momentum coordinate

In [the high-temperature coefficient formula](high-temperature-determinant-route.md), the bare spatial and energy factors are

\[
h(w)=\frac{w}{w-1},\qquad
e(w)=\frac1{2w(w-1)},\qquad
b_{m,t}(w)=e^{-ite(w)}h(w)^m.
\tag{1}
\]

On the vertical line $w=1/2+iu$, $|h(w)|=1$. Write $h(w)=e^{ip}$, with momentum defined modulo $2\pi$. Then

\[
w=\frac{e^{ip}}{e^{ip}-1}
=\frac12-\frac i2\cot(p/2),
\qquad
\boxed{e(w)=\cos p-1.}
\tag{2}
\]

The phase in (1) is therefore the ordinary one-magnon phase in the input's coupling convention. Equation (2) is a parametrization of the rational factors, not permission to move any contour to this line through intervening poles.

For $m>0$, the two stationary rapidities are

\[
w_\pm=\frac{m+it\pm\sqrt{m^2-t^2}}{2m}.
\tag{3}
\]

In the window $m=Xt^{2/3}$, $X>0$, one of them escapes on the scale $t^{1/3}$. With $w=t^{1/3}u$ the leading phase is

\[
\log b_{m,t}(w)
=t^{1/3}\Phi_X(u)+O(1),
\qquad
\Phi_X(u)=\frac Xu-\frac{i}{2u^2}.
\tag{4}
\]

Its escaped saddle is $u=i/X$ and has $\Phi_X''(i/X)=-iX^4\ne0$. Thus this isolated bare saddle is quadratic. It does not supply a cubic Airy saddle by itself. Moreover, a coefficient contains both $b(w)$ and $b(z)^{-1}$, so choosing the same escaped saddle for both families brings their mixed poles into the analysis. A separated-variable saddle calculation cannot simply ignore them.

## Shifted poles become parabolic momentum maps

Put $q=h(z)$ and $p_*=h(w)$, using $p_*$ here as a complex momentum coordinate rather than the real angle $p$. Since

\[
w-z=\frac{q-p_*}{(p_*-1)(q-1)},
\]

the shifted pole equations become

\[
w-z=1\quad\Longleftrightarrow\quad q=\frac1{2-p_*},
\qquad
w-z=-1\quad\Longleftrightarrow\quad q=2-\frac1{p_*}.
\tag{5}
\]

The two transformations are inverse Möbius maps. The first, $\mathcal T(p_*)=(2-p_*)^{-1}$, has a double fixed point at $p_*=1$ and derivative one there. Its iterates are explicit:

\[
\boxed{
\mathcal T^s(1+\epsilon)
=1+\frac{\epsilon}{1-s\epsilon}.}
\tag{6}
\]

Thus order-one rapidity shifts remain relevant collectively near the small-momentum point. Treating a long sequence of shifted poles as a bounded perturbation of one isolated pole is not uniform in its length. Equation (6) is exact; it has no stochastic interpretation.

## Exact phase of a consecutive train

For an integer $s\geq1$, consider the algebraic train

\[
w,w+1,\ldots,w+s-1,
\]

away from the bare poles. The product and sum in (1) telescope:

\[
\boxed{
H_s(w):=\prod_{r=0}^{s-1}h(w+r)
=\frac{w+s-1}{w-1},
}
\tag{7}
\]

\[
\boxed{
E_s(w):=\sum_{r=0}^{s-1}e(w+r)
=\frac12\left[\frac1{w-1}-\frac1{w+s-1}\right]
=\frac{s}{2(w-1)(w+s-1)}.
}
\tag{8}
\]

Hence the complete train phase is exactly $\exp[-itE_s(w)]H_s(w)^m$. Introduce its centered rapidity $v=w-1+s/2$. Equations (7)–(8) read

\[
H_s=\frac{v+s/2}{v-s/2},\qquad
E_s=\frac{s}{2(v^2-s^2/4)}.
\tag{9}
\]

On $v=i\lambda$, $\lambda\in\mathbb R$, write $H_s=e^{iP}$. Then

\[
\boxed{
E_s=\frac{\cos P-1}{s},\qquad
\left|\frac{dE_s}{dP}\right|\leq\frac1s.}
\tag{10}
\]

This is the familiar bound-train dispersion, here obtained directly from the bare factors of the generating coefficients. A train of length $s\asymp t^{1/3}$ has maximal propagation distance of order $t/s\asymp t^{2/3}$. This is kinematic compatibility with the proposed window, not a proof of dominance or of a transport exponent. Fixed-length excitations near their zero-velocity momenta can also reach that spatial window.

## What a residue resummation must retain

The rational integrand has unshifted and shifted poles, two source-contour families, determinants, and a spin mark extracted by the [rooted-forest formula](rational-determinant-source.md). Equations (7)–(10) evaluate the phase *if* a residue organization produces a consecutive train. They do not establish that the corresponding residues are nonzero, exhaust the contour integral, or have a positive measure. Determinant zeros and source differences can cancel candidate poles.

A useful train reorganization must therefore evaluate the marked residues and their combinatorics, preserve both source-contour families, and control the sum over unbounded train lengths. Only after those steps could the slow train phase be used in a hydrodynamic asymptotic. The pole geometry and telescoping phase identify a concrete collective sector, while leaving its physical weight and its relation to the exact profile unresolved.
