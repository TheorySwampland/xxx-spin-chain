# Separated source quadratic coefficient

Date: 2026-11-15. Status: exact one- and two-variable rational residue calculation, not independently reviewed. Symbolic rational simplification was used for the final two-variable identity; no dynamical simulation or numerical quadrature was performed.

This note evaluates the $n=1,2$ contributions to

\[
J_m=[t^2]\left.\partial_\kappa^2\mathscr Q_\kappa^{\rm rat}(m,t)\right|_{\kappa=1}
\]

at $m=1,2$. The rational candidate and its fixed source contours are those of [the determinant route](high-temperature-determinant-route.md), [the contour theorem](rational-source-contour.md), and [the convergence theorem](rational-series-convergence.md). The result is

\[
\boxed{J_1^{(1)}=0,\qquad J_1^{(2)}=-\frac18,
\qquad J_2^{(1)}=J_2^{(2)}=0.}
\tag{1}
\]

At $m=1$, a three-variable sector also survives the established source-degree cutoff and must be included before claiming the full source coefficient. This note does not compute that sector. At $m=2$, the shifted-sector vanishing below and the pure-source cutoff leave only $n=1,2$, so (1) does prove the full identity $J_2=0$.

## Notation

Write

\[
E(w)=\frac1{2w(w-1)},\qquad h(w)=\frac{w}{w-1},
\qquad g(w)=\frac1{w(w^2-1)},
\]

\[
\mathcal W(u,v)=g'(u)g(v)-g(u)g'(v),
\qquad d=u-v,\qquad P=(u-1)(v-1).
\tag{2}
\]

All $w$ integrals are over $|w|=c<1/2$, with source radii smaller than $c$. For a holomorphic function $F$ on the product $w$ disk, integration by parts gives

\[
\oint\frac{du\,dv}{(2\pi i)^2}F(u,v)\mathcal W(u,v)
=-[(\partial_u-\partial_v)F](0,0).
\tag{3}
\]

The identity uses $\operatorname{Res}_{w=0}g(w)=-1$. It is not applied to a factor with poles at $u=0$ or $v=0$.

## One-variable term

The one-variable formulas in [the zero-separation calculation](rational-source-first-jet.md) extend by including the spatial ratio:

\[
[t^2]\mathscr Q_\kappa^{(1)}(m,t)
=\frac{\kappa^{m-1}(\kappa-1)}4I_{0,m}
+\frac{\kappa^m(\kappa-1)}4I_{1,m},
\tag{4}
\]

\[
I_{0,m}=\oint\frac{dw\,da}{(2\pi i)^2}
\frac{(E(a)-E(w))^2}{(w-a)^2(w-a+1)}
\left(\frac{h(w)}{h(a)}\right)^m,
\]

\[
I_{1,m}=\oint\frac{dw\,db}{(2\pi i)^2}
\frac{(E(1+b)-E(w))^2}{(w-b-1)^2(w-b+1)}
\left(\frac{h(w)}{h(1+b)}\right)^m.
\tag{5}
\]

Taking the source residue first yields the following $w$ integrands:

| Source | $m=1$ | $m=2$ |
| --- | --- | --- |
| Unshifted | $-(w^3+3w^2+3w-3)/[4(w-1)^3(w+1)^3]$ | $w^2/[(w-1)^4(w+1)^4]$ |
| Shifted | $w/[4(w-1)^3(w+1)]$ | $0$ |

All four have zero residue at $w=0$. Thus the complete one-variable quadratic coefficient vanishes at both separations, before the counting derivative.

## Shifted source at separation two

Keep every shifted-source $b$ contour inside every unshifted-source $a$ contour. After the exact source factorization, all mixed denominators are holomorphic in $b$ inside its circle. The only negative powers of $b$ in a fixed quadratic-time coefficient come from $E(1+b)$ and have order at most two. The spatial source factor is

\[
h(1+b)^{-m}=\left(\frac{b}{1+b}\right)^m.
\tag{6}
\]

For $m\geq2$, (6) cancels every possible pole at $b=0$. Hence every sector containing a shifted source has zero quadratic-time coefficient. This argument uses the established factorization and the nested contour; it does not discard a pole lying inside the chosen cycle.

At $m=2$ the remaining all-unshifted sector has degree $n^2-2n$. The time-order test allows $n^2-2n\leq2$, hence only $n=1,2$.

## Mixed two-variable term at separation one

For analytic $A(a,b)$, expand the mixed source factor in the prescribed $|b|<|a|$ nesting. A direct residue identity is

\[
\begin{aligned}
&\oint\frac{da\,db}{(2\pi i)^2}
\frac{A(a,b)}{b-a}
\frac{(a-1)b}{a(1+b)}
\big[E(a)+E(1+b)-E(u)-E(v)\big]^2\\
&\hspace{30mm}=\frac{A_a(0,0)-A(0,0)}4.
\end{aligned}
\tag{7}
\]

To see this, the leading energy square divided by $b-a$ is $(b-a)/(4a^2b^2)$. Multiplication by the leading spatial ratio $-b/a$ leaves $1/(4a^2b)$ as its only term that can contribute. The next spatial factor is $1-a-b+O(a^2,ab,b^2)$, producing the subtraction in (7). The lower-degree energy term has no $b$ pole after the same multiplication.

Let

\[
\mathcal G(a,b;u,v)=\frac{\det[g(w_j-q_k)]_{j,k=1}^2}{b-a},
\qquad q=(a,b).
\]

At coincident sources,

\[
\mathcal G(0,0)=\mathcal W,
\qquad \mathcal G_a(0,0)=-\frac12(\partial_u+\partial_v)\mathcal W.
\tag{8}
\]

For the mixed sector, the explicit counting power at $m=1$ cancels its extra factor $\kappa$. Consequently the Hessian selects $2D_2$, where $D_2$ is the coefficient of $\kappa^2$ in $\det M_\kappa$. At sources $(0,1)$,

\[
D_2=\frac{2d}{P(1-d^2)},\qquad
\mathcal N=uvP,
\]

\[
h(u)h(v)\mathcal N D_2
=\frac{2u^2v^2d}{P(1-d^2)}.
\tag{9}
\]

The last function is holomorphic and starts at total degree five. Its $a$ source derivative remains holomorphic after multiplication by $h(u)h(v)\mathcal N$ and starts at total degree at least three. The term differentiating $\mathcal G$ in (8) can be integrated by parts and leaves a holomorphic scalar factor of degree at least four. Every term is therefore annihilated by (3). The mixed two-variable Hessian at $m=1$ is zero.

## Pure two-variable term at separation one

Use two unshifted sources $a,b$. Put

\[
V_\kappa(u,v)
=\left.\frac{\det M_\kappa(u,v;a,b)}{b-a}\right|_{a=b=0}.
\]

The explicit two-by-two determinant gives

\[
V_\kappa
=-\frac{(\kappa-1)d[2\kappa uv+\kappa u+\kappa v+\kappa-2uv+u+v-1]}
{u^2v^2(d^2-1)}.
\tag{10}
\]

The source-degree test at $m=1$ is saturated, so only the leading source part contributes. Its residue is

\[
\operatorname{Res}_{a=b=0}
\frac{(b-a)^2(a+b)^2}{4a^3b^3}=-\frac12.
\tag{11}
\]

Combining (11), the phase coefficient $-1/2$, and the original factor $\kappa^{-1}/16$ yields

\[
[t^2]\mathscr Q_\kappa^{(2;2,0)}(1,t)
=\frac1{64}\oint\frac{du\,dv}{(2\pi i)^2}
\kappa^{-1}uvP V_\kappa\mathcal W.
\tag{12}
\]

The Hessian of its scalar factor is

\[
H(u,v)
=-\frac{2(u-1)d(v-1)(2uv-u-v+1)}{uv(d^2-1)}.
\tag{13}
\]

This factor has poles, so (3) is not used. Direct rational residues give

\[
\operatorname{Res}_{u=0}H(u,v)\mathcal W(u,v)
=\frac{2(v^4+7v^3-4v-1)}{v^3(v-1)(v+1)^3},
\]

\[
\oint\frac{du\,dv}{(2\pi i)^2}H\mathcal W=-8.
\tag{14}
\]

Equations (12)–(14) prove $J_1^{(2;2,0)}=-1/8$. Together with the preceding mixed-sector vanishing, this is the complete two-variable answer at separation one.

## Pure two-variable term at separation two

At $m=2$, the explicit pure-sector counting power is one. Its Hessian therefore selects $2D_2$. For arbitrary unshifted sources, the all-$\kappa$ determinant coefficient has the simple quotient

\[
\frac{D_2}{b-a}
=\frac{d[2ab-(a+b)(u+v+1)+2uv+u+v+1]}
{(u-a)(v-a)(u-b)(v-b)(1-d^2)}.
\tag{15}
\]

Define the symmetric source function

\[
K(a,b)=h(u)^2h(v)^2
\frac{\prod_{w\in\{u,v\}}(w-a-1)(w-b-1)}{1-(a-b)^2}
\frac{D_2}{b-a}(1-a)^2(1-b)^2.
\tag{16}
\]

The source integrand is now $(b-a)^2K(a,b)\mathcal G(a,b)/(a^2b^2)$ times the energy square. Put $T=1+E(u)+E(v)$. For every symmetric analytic $B(a,b)$, its source residue is

\[
\begin{aligned}
&\operatorname{Res}_{a=b=0}
\frac{(b-a)^2B(a,b)}{a^2b^2}
\big[E(a)+E(b)-E(u)-E(v)\big]^2\\
&\qquad=-\frac12B_{ab}(0,0)
-T[B_a(0,0)+B_b(0,0)]-(2T^2+1)B(0,0).
\end{aligned}
\tag{17}
\]

Only the terms of total source degree two, one and zero respectively can contribute. In addition to (8), the needed confluent derivative is

\[
\mathcal G_{ab}(0,0)
=\frac16(\partial_u+\partial_v)^2\mathcal W
+\frac13\partial_u\partial_v\mathcal W.
\tag{18}
\]

This follows directly by expanding the two columns through third order. With $B=K\mathcal G$, insert (8), (18) into (17), and integrate every derivative of $\mathcal W$ by parts. Write $D_+=\partial_u+\partial_v$, and let $K,K_a,K_{ab}$ without arguments denote their values at zero. The final scalar factor is

\[
F=-\frac12K_{ab}-2TK_a-(2T^2+1)K
-D_+\left(\frac12K_a+TK\right)
-\frac1{12}D_+^2K-\frac16\partial_u\partial_vK.
\tag{19}
\]

The coefficient including its counting derivative and time normalization is $-\frac1{16}\oint F\mathcal W$.

For a transparent algebraic simplification, set

\[
R=2uv+u+v+1,\qquad S=u+v+1,
\]

\[
K=\frac{dR}{1-d^2},\qquad
L=\frac1u+\frac1v-\frac1{u-1}-\frac1{v-1}-2-\frac SR.
\]

Differentiating (16) gives

\[
K_a=KL,\qquad
K_{ab}=K\left(L^2-2+\frac2R-\frac{S^2}{R^2}\right).
\tag{20}
\]

Substitute (20) into (19). Rational simplification gives, with $s=u+v$ and $q=uv$,

\[
\boxed{
F(u,v)=\frac{d\{d^2(d^2-2q-s-5)-6q-3s\}}{3(d^2-1)^3}.
}
\tag{21}
\]

The apparent poles at $u=0$ or $v=0$ have canceled. Equation (21) is holomorphic on the product contour disk and starts at degree two, with leading term $u^2-v^2$. Thus (3) applies and gives zero. This proves $J_2^{(2;2,0)}=0$, and completes (1).

## Scope

These are coefficients of the compact rational candidate, with the physical counting normalization retained. They neither identify the entire rational generating function with the microscopic source nor establish an all-order time-jet identity. The $m=1$ conclusion still needs its allowed three-variable sector; no finite particle cutoff is inferred from the two counting derivatives. The long-time stationary-profile conjecture is unaffected by a finite number of matching short-time coefficients.
