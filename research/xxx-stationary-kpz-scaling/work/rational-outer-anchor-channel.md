# Rational outer-anchor channel

Date: 2026-11-15. Status: exact one-row channel identity and real-time outer-loop bound, not independently reviewed. Both source families and the full spin operation are retained when the result is applied to the source. No simulation or quadrature was performed.

The explicit translated phase in [the one-source channel evolution](rational-one-source-channel-evolution.md) has exactly the same exponential saddle as the shifted old anchor, at reversed time and with the same final spin-source sign. A companion outer loop is subexponential. An exact four-pole identity shows where the corresponding scalar-loop exponential cancellation occurs and distinguishes it from the signs in the actual marked density.

## Scalar channel and reflection

Use the notation of [the negative-anchor growth theorem](rational-negative-anchor-growth.md):

\[
E(b)=\frac{1-2b}{b(b+1)(b-1)(b-2)},
\qquad R(b)=\frac{b(b-1)}{(b-2)(b+1)},
\qquad \Psi_{m,t}(b)=R(b)^m e^{itE(b)}.
\tag{1}
\]

For $p\in\{-1,0,1,2\}$, let

\[
J_p(m,t)=\oint_{b\sim p}\frac{db}{2\pi i}\,\Psi_{m,t}(b),
\tag{2}
\]

with small positive circles excluding the other poles. The old shifted-source loop is $J_B=J_0$. The retained compact-row phase is

\[
J_C(m,t)=\oint_{w\sim0}\frac{dw}{2\pi i}
\frac{b_{m,t}(w)}{b_{m,t}(w+2)}=J_1(m,t),
\tag{3}
\]

because $b=w+1$ gives precisely the phase and spatial ratio in (1). The outer companion produced by $F_m(w+2)$ is

\[
J_O(m,t)=\oint_{u\sim0}\frac{du}{2\pi i}
\frac{b_{m,t}(u-2)}{b_{m,t}(u)}=J_{-1}(m,t),
\tag{4}
\]

where $b=u-1$.

Reflection obeys

\[
R(1-b)=R(b),\qquad E(1-b)=-E(b).
\tag{5}
\]

The map $b=1-z$ preserves the positive orientation of each loop but supplies $db=-dz$. Therefore the exact all-time identities are

\[
\boxed{
J_C(m,t)=-J_B(m,-t),\qquad
J_2(m,t)=-J_O(m,-t).
}
\tag{6}
\]

For real $t$, the coefficients of the defining rational functions are real, so $J_p(m,-t)=\overline{J_p(m,t)}$.

## Outer inverse branch

The outer loop $J_O$ has a real spectral contour and is subexponential. This property distinguishes it from the central loops $J_B,J_C$.

Set $x=b-1/2$. Then

\[
E(b)=-\frac{2x}{(x^2-1/4)(x^2-9/4)}.
\tag{7}
\]

Its critical points are

\[
x=\pm\alpha,\quad x=\pm i\beta,
\qquad
\alpha^2=\frac{5+2\sqrt{13}}{12},
\quad
\beta^2=\frac{2\sqrt{13}-5}{12}.
\tag{8}
\]

Their values are respectively $\pm\Gamma$ and $\mp i\gamma$, where

\[
\Gamma=\sqrt{\frac{35+13\sqrt{13}}{18}},
\qquad
\gamma=\sqrt{\frac{13\sqrt{13}-35}{18}}.
\tag{9}
\]

In particular, the only critical point in the upper $b$ half-plane is $b=1/2+i\beta$, and its energy is in the lower half-plane. The reverse statement holds for the lower $b$ half-plane.

Let $b_O(E)$ be the inverse branch at infinity corresponding to the pole $b=-1$:

\[
b_O(E)=-1-\frac1{2E}+O(E^{-2}).
\tag{10}
\]

This branch is holomorphic throughout the upper $E$ half-plane and takes values in the upper $b$ half-plane. To prove it, start at large upper-half-plane $E$, where (10) has positive imaginary part. Under continuation it cannot cross the real $b$ axis, since real $b$ has real energy. It cannot meet an upper-half-plane critical point, whose energy is instead in the lower half-plane. Finally, it cannot escape to infinity on a compact subset of the upper $E$ half-plane, because $E(b)\to0$ as $b\to\infty$; approaching a finite pole would instead force $|E|\to\infty$. Thus continuation has no obstruction or branch point there. The upper half-plane is simply connected, so monodromy gives one holomorphic branch. Complex conjugation gives its lower-half-plane continuation.

The two branches glue across the positive real axis, where $b_O(E)<-1$ and the real root is regular. They also glue across $E<-\Gamma$, where

\[
-1<b_O(E)<\frac12-\alpha
\]

is the regular root issuing from the same pole. Hence

\[
\boxed{
b_O\text{ is holomorphic on }\widehat{\mathbb C}\setminus[-\Gamma,0].
}
\tag{11}
\]

This proof explicitly excludes the imaginary critical values from the outer branch. Merely listing all critical values of the rational map would not justify that exclusion.

For a geometric description of the boundary, writing $x=s+iy$ gives the nonreal real-energy curve issuing to the left from $s=-\alpha$ as

\[
s=-\sqrt{U(y^2)},\qquad
U(Y)=\frac{5-4Y+2\sqrt{16Y^2+20Y+13}}{12}.
\tag{12}
\]

It approaches $s\sim-|y|/\sqrt3$ at infinity. Each of its two arcs maps to $[-\Gamma,0]$. The inverse branch in (11) occupies the component to the left of this curve, containing the pole $b=-1$.

## Outer-loop bound

Transforming the small positive loop at $b=-1$ by (10) reverses its winding. Thus

\[
J_O(m,t)=-\oint_{\Gamma_E}\frac{dE}{2\pi i}
e^{itE}R(b_O(E))^m b_O'(E),
\tag{13}
\]

where $\Gamma_E$ is any positive dogbone around $[-\Gamma,0]$. For every $\delta>0$, choose a fixed compact dogbone with $|\operatorname{Im}E|\leq\delta$. The remaining amplitude is bounded there, and therefore

\[
\boxed{
|J_O(m,t)|\leq C_\delta B_\delta^m e^{\delta|t|},
\qquad m\geq0.
}
\tag{14}
\]

Time subtraction changes only the constant in this bound. Applying the counting Hessian and centered spatial difference to a factor $(\kappa-1)\kappa^mJ_O/8$ gives the same bound multiplied by $C_\delta(m+1)B_\delta$. In particular these complete outer-loop sources are subexponential uniformly for $m=O(t^{2/3})$.

## Exact grouped cancellation

At infinity,

\[
R(b)=1+O(b^{-2}),\qquad E(b)=O(b^{-3}),
\qquad\Psi_{m,t}(b)=1+O(b^{-2}).
\tag{15}
\]

There is no $b^{-1}$ term. The sum of the four finite residues consequently vanishes, including at nonzero time when their isolated singularities are essential:

\[
J_{-1}+J_0+J_1+J_2=0.
\tag{16}
\]

Combining (6) and (16) gives the useful exact identity

\[
\boxed{
J_B(m,t)+J_C(m,t)
=J_O(m,-t)-J_O(m,t).
}
\tag{17}
\]

Thus the sum of the two central scalar loops is subexponential, although each has an $e^{\gamma t}$ saddle. Equivalently, $J_B+J_O$ is exactly even in time. The imaginary part of $J_B$ is controlled by the outer loop and is subexponential. These statements also hold after the complete spatial/counting mark and static subtraction, because the identities hold at every nonnegative generating separation and every time.

## Sign in the actual marked density

The scalar-loop cancellation (17) is not an opposite-sign cancellation between the old chamber anchor and the translated phase in the marked density. Their generating coefficients are different:

\[
Q_B^- =+\frac{(\kappa-1)\kappa^m}{8}J_B(m,t),
\qquad
Q_C=-\frac{(\kappa-1)\kappa^m}{8}J_C(m,t).
\tag{18}
\]

The first is the retained signed old anchor. The second is the exact coefficient of the translated phase in equation (24) of the one-source channel note. Therefore (6) implies

\[
Q_C(\kappa;m,t)=Q_B^-(\kappa;m,-t).
\tag{19}
\]

Let $S_C$ denote the full time-subtracted spin operation on $Q_C$, and let $S_B$ denote that same operation on $Q_B^-$. Then

\[
\boxed{
S_C(m,t)=S_B(m,-t)=\overline{S_B(m,t)}
\quad(t\in\mathbb R).
}
\tag{20}
\]

In the notation of the negative-anchor growth theorem, put $\rho=m/t$, let $y_\rho$ solve $f'(y_\rho)+\rho(\log R(y_\rho))'=0$, and put $\lambda_\rho=-f''(y_\rho)-\rho(\log R(y_\rho))''$. Its leading asymptotic is real, so uniformly for $1\leq m\leq Bt^{2/3}$,

\[
\boxed{
S_C(m,t)=
\frac{H_m(R(y_\rho))}{2\sqrt{2\pi t\lambda_\rho}}
e^{t f(y_\rho)+m\log R(y_\rho)}
[1+O_B(t^{-1})].
}
\tag{21}
\]

It has the same leading exponential and sign as $S_B(m,t)$. Establishing the behavior of the full original order-one coefficient additionally requires its other projected and Cauchy terms. Equations (11), (14), and (20) isolate the outer correction and exact phase-channel sign needed for that separate calculation.
