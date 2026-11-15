# Rational order-one growth

Date: 2026-11-15. Status: exact source reduction and a uniform real-time asymptotic for the complete original order-one spin coefficient, not independently reviewed. Both source families, the physical counting Hessian, the spatial difference, and static subtraction are retained. No simulation or quadrature was performed.

The exponential saddle found in [the negative-anchor family](rational-negative-anchor-growth.md) survives the complete original order-one coefficient. Its centered free-line partner does not cancel it at that order. The exact source projection places the growing part at reversed time and leaves only polynomially bounded physical-line integrals and subexponential outer source loops. Thus any bounded physical result requires cancellation between different original orders. This result concerns $Q_1=\mathscr P_1(\zeta)$, which is independent of the positive-anchor fugacity; it does not evaluate the full sum $\mathscr P(0)$.

## Complete source reduction

For an integer generating separation $m\geq0$, abbreviate

\[
b(w)=\left(\frac{w}{w-1}\right)^m
\exp\!\left[-\frac{it}{2w(w-1)}\right],
\qquad f(w)=b(w)^{-1}.
\tag{1}
\]

Let $F=P_-f$ and $G=P_-f(1+\cdot)$ be the negative Laurent parts at zero. The exact [two-source channel identity](rational-one-source-channel-evolution.md) is

\[
f(w)=1+F(w)+G(w-1).
\tag{2}
\]

The complete one-row densities, with occupation factor $1/2$ included, are equations (2)–(3) of the negative-anchor note. Source integration therefore gives

\[
\boxed{
Q_1(\kappa;m,t)
=-\frac{\kappa-1}{2}
\left[\kappa^{m-1}I_A(m,t)+\kappa^m I_B(m,t)\right],
}
\tag{3}
\]

where the row contour is the original positive small circle about zero, and

\[
I_A=\oint\frac{dw}{2\pi i}\,
b(w)\,[F(w+1)-F(w)-F'(w)],
\tag{4}
\]

\[
I_B=\oint\frac{dw}{2\pi i}\,
b(w)\left[\frac14G(w+1)-\frac14G(w-1)-\frac12G'(w-1)\right].
\tag{5}
\]

These formulas use the full kernel $g$, including its Cauchy part. In particular, (5) has coefficient $-1/4$ at $G(w-1)$, whereas the separately marked regular-kernel expression has coefficient $3/4$ there. The partial fractions behind (4)–(5) are

\[
\frac1{d^2(d+1)}=-\frac1d+\frac1{d^2}+\frac1{d+1},
\qquad
\frac1{d^2(d+2)}=-\frac1{4d}+\frac1{2d^2}+\frac1{4(d+2)},
\tag{6}
\]

together with $\oint f(a)/(w-a)\,da/(2\pi i)=F(w)$ and $\oint f(a)/(w-a)^2\,da/(2\pi i)=-F'(w)$.

Define the two physical-line integrals on the upward line $V=\{\operatorname{Re}w=1/2\}$ by

\[
L_A=\int_V\frac{dw}{2\pi i}\,
b(w)[F(w+1)-F(w)-F'(w)],
\tag{7}
\]

\[
L_B=\int_V\frac{dw}{2\pi i}\,
b(w)\left[-\frac14F(w+2)+\frac14F(w)+\frac12F'(w)\right].
\tag{8}
\]

Both displayed differences decay as $O(w^{-3})$ at infinity. Put

\[
J_A=\oint_{u\sim0}\frac{du}{2\pi i}\frac{b(u-1)}{b(u)},
\qquad
J_O=\oint_{u\sim0}\frac{du}{2\pi i}\frac{b(u-2)}{b(u)},
\qquad
J_B=\oint_{u\sim0}\frac{du}{2\pi i}\frac{b(u-1)}{b(u+1)}.
\tag{9}
\]

Here $J_A$ and $J_B$ are exactly the source loops in the negative-anchor growth theorem; $J_O$ is its outer source channel, treated in [the outer-channel note](rational-outer-anchor-channel.md).

Moving (4) to $V$, closing to the left, crosses only the additional singularity of $F(w+1)$ at $w=-1$. Its loop is $J_A$, since $f(u)-F(u)$ is holomorphic near zero and $b(u-1)$ is regular there. Thus

\[
I_A=L_A-J_A.
\tag{10}
\]

For the shifted sector, use (2) inside (5). It gives

\[
\begin{aligned}
I_B={}&\frac14\oint_{w\sim0}\frac{dw}{2\pi i}\frac{b(w)}{b(w+2)}
-\frac12\oint_{w\sim0}\frac{dw}{2\pi i}\,\partial_w\log f(w)\\
&+\oint_{w\sim0}\frac{dw}{2\pi i}\,
b(w)\left[-\frac14F(w+2)+\frac14F(w)+\frac12F'(w)\right].
\end{aligned}
\tag{11}
\]

The omitted constant integrates to zero, and $\operatorname{Res}_{w=0}\partial_w\log f=-m$. The first loop in (11) equals $-J_B(m,-t)$: set $u=w+1$, then reflect $u\mapsto1-u$. The spatial ratio is invariant and the energy changes sign. The last loop becomes $L_B+J_O/4$, because its crossed singularity at $w=-2$ has coefficient $-1/4$. Consequently,

\[
\boxed{
I_B=L_B+\frac m2+\frac14[J_O(m,t)-J_B(m,-t)].
}
\tag{12}
\]

Combining (3), (10), and (12) gives the complete all-time formula

\[
\boxed{
Q_1=-\frac{\kappa-1}{2}
\left\{\kappa^{m-1}(L_A-J_A)
+\kappa^m\left[L_B+\frac m2+\frac{J_O-J_B(m,-t)}4\right]\right\}.
}
\tag{13}
\]

Every contour crossing in this formula is explicit. In particular, moving the projected $F(w+2)$ term to the physical line without its outer loop $J_O$ would change the coefficient.

## Polynomial physical-line bound

For real time, $|b(w)|=1$ on $V$. The channel theorem proves

\[
\|F\|_{L^2(V)}^2\leq2\pi(m+2\sqrt{|t|}),
\qquad
\|b'\|_{L^2(V)}^2=4\pi m^2+2\pi t^2.
\tag{14}
\]

The second identity follows also from $b'=-f'/f^2$ and $|f|=1$. Translations into the regular right halfplane contract the Hardy norm:

\[
\|F(\cdot+s)\|_{L^2(V)}\leq\|F\|_{L^2(V)},\qquad s\geq0.
\tag{15}
\]

This is the usual Fourier half-line contraction, or equivalently the halfplane Cauchy projection estimate for this actual $F$.

Use the fundamental theorem of calculus for the translated differences in (7)–(8), then integrate by parts on $V$. The decays above remove the boundary terms. One obtains

\[
L_A=\int_V\frac{dw}{2\pi i}\,b'(w)
\left[F(w)-\int_0^1F(w+s)\,ds\right],
\tag{16}
\]

\[
L_B=\frac14\int_V\frac{dw}{2\pi i}\,b'(w)
\left[\int_0^2F(w+s)\,ds-2F(w)\right].
\tag{17}
\]

Cauchy–Schwarz and (14)–(15) therefore prove the source-preserving real-time bound

\[
\boxed{
|L_A|+|L_B|
\leq C(m+|t|)\sqrt{m+\sqrt{|t|}}.
}
\tag{18}
\]

No unweighted bound is imposed on a small-circle spectator amplitude. The estimate applies only after the two actual source families have supplied the exact projected function in (2).

## Outer source bound

For every fixed $\delta>0$, the negative-anchor note and the outer-channel note respectively prove

\[
\boxed{
|J_A(m,t)|+|J_O(m,t)|
\leq C_\delta B_\delta^m e^{\delta|t|},\qquad m\geq0.
}
\tag{19}
\]

For $J_A$, the inverse energy satisfies a cubic with only real branch values. For $J_O$, the relevant outer inverse branch is analytic off a real slit, even though the inner branches have the complex critical values $\pm i\gamma$. The respective source loops become fixed arbitrarily thin dogbones around real spectral cuts. This branch distinction is essential: applying the outer estimate to $J_B$ would contradict its actual growing saddle.

## Centered free-line partner

The exact outer-channel identity is

\[
J_B(m,t)-J_B(m,-t)=J_O(m,-t)-J_O(m,t).
\tag{19a}
\]

Consequently (13) also separates into precisely its original chamber pieces:

\[
\boxed{
Q_1=Q_{1,-}+Q_{1,V},
\qquad
Q_{1,V}=-\frac{\kappa-1}{2}
\left\{\kappa^{m-1}L_A
+\kappa^m\left[L_B+\frac m2+\frac14J_O(m,-t)\right]\right\}.
}
\tag{19b}
\]

Here $Q_{1,-}$ is the complete two-family signed old-anchor contribution from the negative-anchor theorem, and $Q_{1,V}$ is the complete original one-row integral on the centered upward line. Equation (19b) identifies it by the exact first-chamber deformation, or by substitution of (19a) into (13).

After the full spin operation and time subtraction, $Q_{1,V}$ is subexponential by (18)–(19). It therefore supplies no opposite $e^{\gamma t}$ term. The old-anchor saddle survives its actual same-order free-line partner. This conclusion uses the grouped source reduction; the pointwise modulus of the translated phase alone would not give this result.

## Full spin asymptotic

Write $\delta_t X=X(m,t)-X(m,0)$, and define the complete order-one spin source by

\[
S_1(m,t)=2\Delta_m\left.\partial_\kappa^2
[Q_1(\kappa;m,t)-Q_1(\kappa;m,0)]\right|_{\kappa=1},\qquad m\geq1.
\tag{20}
\]

The exact formula (13) gives

\[
\boxed{
S_1(m,t)=S_B(m,-t)+\mathcal R_1(m,t),
}
\tag{21}
\]

where $S_B$ is the completely marked shifted negative-anchor term in the growth theorem, and

\[
\mathcal R_1
=2\Delta_m\left[-(m-1)\delta_tL_A
+(m-1)\delta_tJ_A-m\delta_tL_B-\frac m4\delta_tJ_O\right].
\tag{22}
\]

The explicit $m^2/2$ term in the counting Hessian disappears under static subtraction. Applying (18)–(19) at the three nonnegative generating separations gives

\[
|\mathcal R_1(m,t)|\leq
C_\delta(m+1)\left[(1+m+|t|)\sqrt{1+m+\sqrt{|t|}}
+B_\delta^{m+1}e^{\delta|t|}\right].
\tag{23}
\]

To state the leading term, retain the notation of the growth theorem:

\[
f_*(y)=\frac{2y}{(y^2+1/4)(y^2+9/4)},
\quad R_*(y)=\frac{y^2+1/4}{y^2+9/4},
\quad H_m(R)=m(R+R^{-1}-2)+(R-R^{-1}).
\tag{24}
\]

For $\rho=m/t$, let $y_\rho$ solve $f_*'(y_\rho)+\rho(\log R_*)'(y_\rho)=0$ near

\[
\beta=\sqrt{\frac{2\sqrt{13}-5}{12}},
\qquad
\lambda_\rho=-f_*''(y_\rho)-\rho(\log R_*)''(y_\rho)>0.
\tag{25}
\]

The scalar source has real rational coefficients, so $S_B(m,-t)=\overline{S_B(m,t)}$. Its saddle amplitude and exponent are real. Choose $0<\delta<\gamma$ in (23). For every fixed $B>0$, the remainder is exponentially smaller than that saddle, uniformly for integers $1\leq m\leq Bt^{2/3}$. Hence

\[
\boxed{
S_1(m,t)=
\frac{H_m(R_*(y_\rho))}{2\sqrt{2\pi t\lambda_\rho}}
\exp\!\left[t f_*(y_\rho)+m\log R_*(y_\rho)\right]
[1+O_B(t^{-1})].
}
\tag{26}
\]

In particular,

\[
\boxed{
\log|S_1(m,t)|
=\gamma t+m\log R_0+O_B(m^2/t+\log t),
\qquad
\gamma=\sqrt{\frac{13\sqrt{13}-35}{18}},
\quad R_0=\frac{\sqrt{13}-1}{\sqrt{13}+11}.
}
\tag{27}
\]

At $m=1$ the leading coefficient is negative; at every integer $m\geq2$ it is positive. None vanishes, because the zero of $H_m(R_0)$ as a function of $m$ lies strictly between one and two.

## Required cancellation

The source order $n=1$ has no positive-anchor slot and is independent of $\zeta$. Equations (26)–(27) show that recombining its centered free term and its old negative anchors does not remove the growing exponential. The full order-one coefficient therefore cannot be replaced by a bounded unitary one-particle kernel.

The actual physical correlation obeys $|4C(m,t)|\leq1$, while its normally convergent time-subtracted spin series has, for $m\geq1$,

\[
4C(m,t)=\sum_{n\geq1}S_n(m,t).
\tag{28}
\]

Consequently the exact remainder identity and a lower bound for the sum of absolute order contributions are

\[
\boxed{
\sum_{n\geq2}S_n(m,t)=-S_1(m,t)+O(1),
\qquad
\sum_{n\geq1}|S_n(m,t)|\geq2|S_1(m,t)|-1.
}
\tag{29}
\]

The $O(1)$ is uniform in $m,t$ and bounded by one. Normal convergence makes the order sum and the triangle inequality legitimate at each finite time. Equations (26)–(27) therefore imply

\[
\liminf_{t\to\infty}\ \inf_{1\leq m\leq Bt^{2/3}}
\frac1t\log\!\left(\sum_{n\geq1}|S_n(m,t)|\right)\geq\gamma.
\tag{30}
\]

Thus its other original orders must cancel the order-one exponential at physical fugacity one. The present theorem does not locate that cross-order cancellation, prove it inside the zero-positive-anchor sector alone, or evaluate the remaining positive-anchor correction. It identifies the required scope of the next resummation: even the leading order is exponentially large on the KPZ spatial window, after all same-order contour pieces and the full physical mark have been combined.
