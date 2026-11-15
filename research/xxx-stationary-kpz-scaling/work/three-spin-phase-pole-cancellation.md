# Exact phase-pole cancellation in the conditional current response

Date: 2026-11-15. Status: exact Floquet phase identity and compact-gap conditional estimate, not independently reviewed. No numerical computation was performed.

The apparent three-spin phase singularities at $\kappa=0$ and $\kappa^2=2$ are removable after reduction modulo $2\pi$. An explicit subtraction produces a continuously differentiable physical phase with a uniform logarithmic twist on every compact subset of $|\kappa|<2$. As a result, the actual conditional current estimate holds for the full third-spin azimuth whenever its neighboring gap $b$ is bounded below by a fixed positive constant, including the endpoint $b=2$. No cutoff near the former azimuth poles or conditional polar turning points remains.

## Exact residue identity

Use the invariant notation from [the Floquet reconstruction](three-spin-floquet-resolvent.md), and put $\epsilon=\sqrt E$, $\sigma=\kappa\epsilon$:

\[
R=\sqrt{1+2\kappa\epsilon},\quad
\lambda_\pm=1+\kappa\epsilon\pm R,\quad
c_\pm=\frac{\sigma-(1+\sigma/E)\lambda_\pm}{2},
\]

\[
A+B=2+\kappa\epsilon-\kappa^2/2,\qquad AB=E.
\tag{1}
\]

For either $\lambda=\lambda_\pm$ and its corresponding $c=c_\pm$, direct algebra gives

\[
\boxed{c^2=\frac{\lambda(\lambda-A)(\lambda-B)}{2E}.}
\tag{2}
\]

One way to verify (2) is to eliminate $\lambda^2$ using $\lambda^2-2(1+\sigma)\lambda+\sigma^2=0$, and then use the two relations for $A,B$ in (1). This is an exact identity, not a small-gap expansion.

Set $b_\theta=B\cos^2\theta+A\sin^2\theta$. Away from the coordinate poles, the two contributions to the phase are

\[
\Delta_+=2\sqrt{2E}c_+\int_0^{\pi/2}
\frac{d\theta}{\sqrt{b_\theta}(\lambda_+-b_\theta)},
\]

\[
\Delta_-=2\sqrt{2E}c_-\int_0^{\pi/2}
\frac{d\theta}{\sqrt{b_\theta}(b_\theta-\lambda_-)}.
\tag{3}
\]

## Upper pole

For $\lambda>B$, subtract the value $1/\sqrt\lambda$ from the first numerator in (3). The identity

\[
\frac{b^{-1/2}-\lambda^{-1/2}}{\lambda-b}
=\frac1{\sqrt b\sqrt\lambda(\sqrt\lambda+\sqrt b)}
\]

and the elementary integral

\[
\int_0^{\pi/2}\frac{d\theta}{\lambda-b_\theta}
=\frac\pi{2\sqrt{(\lambda-A)(\lambda-B)}}
\]

give, using (2),

\[
\boxed{
\Delta_+
=\pi\operatorname{sgn}c_+
+\frac{c_+}{\lambda_+}T
-2\sqrt{2E}\frac{c_+}{\lambda_+}
\int_0^{\pi/2}\frac{d\theta}{\sqrt{\lambda_+}+\sqrt{b_\theta}}.
}
\tag{4}
\]

The sign term changes by $2\pi$ across a pole and has no effect on the physical rotation. Replace it by $\pi$ and call the resulting expression $\Phi_+$. Every remaining denominator is bounded away from zero whenever $|\kappa|\leq\kappa_*<2$ and $E$ is sufficiently small. In particular this expression crosses the pole near $\kappa=0$ without singularity.

## Lower pole

For $\kappa\ne0$, put $q=E/\lambda_-$ and change from $b$ to $a=E/b$ in the lower integral. Subtracting $\sqrt q$ in

\[
\frac{\sqrt a}{q-a}
=\frac{\sqrt q}{q-a}-\frac1{\sqrt q+\sqrt a}
\]

gives the exact formula

\[
\Delta_-
=\pi\operatorname{sgn}c_-
-2\sqrt2\frac{c_-}{\sqrt{\lambda_-}}
\int_0^{\pi/2}
\frac{d\theta}{1+\sqrt{\lambda_-/E}\sqrt{a_\theta}},
\tag{5}
\]

where $a_\theta=B\cos^2\theta+A\sin^2\theta$. Since $\lambda_+\lambda_-=\sigma^2$, define

\[
C(\epsilon,\kappa)
=\frac{\sqrt2(1+R-\kappa^2)}{\sqrt{\lambda_+}},
\qquad
J(\epsilon,\kappa)
=\int_0^{\pi/2}
\frac{d\theta}{1+|\kappa|\sqrt{a_\theta}/\sqrt{\lambda_+}}.
\]

Replacing $\pi\operatorname{sgn}c_-$ by $\pi\operatorname{sgn}\kappa$ changes (5) by an integer multiple of $2\pi$. The resulting physical branch is

\[
\boxed{
\Phi_-(\epsilon,\kappa)
=\operatorname{sgn}\kappa[\pi-C(\epsilon,\kappa)J(\epsilon,\kappa)],
\qquad \Phi_-(\epsilon,0)=0.
}
\tag{6}
\]

This also removes the apparent singularity at $\kappa=0$. In fact $C(\epsilon,0)=2$ and $\partial_\kappa C(\epsilon,0)=0$ exactly. Rewriting (6) as

\[
\begin{aligned}
\Phi_-={}&\pi\operatorname{sgn}\kappa(1-C/2)\\
&+\frac{\kappa C}{\sqrt{\lambda_+}}
\int_0^{\pi/2}
\frac{\sqrt{a_\theta}}
{1+|\kappa|\sqrt{a_\theta}/\sqrt{\lambda_+}}\,d\theta
\end{aligned}
\tag{7}
\]

shows the cancellation directly. The first bracket is $O(\kappa^2)$ with first derivative $O(|\kappa|)$. In the second term the possible absolute-value corner is multiplied by $\kappa$, so its first derivative is continuous. The same expression crosses $\kappa^2=2$ without a pole.

## A uniform physical phase

Let $\Phi=\Phi_++\Phi_-$. For regular configurations, $e^{i\Phi}=e^{i\Delta\phi}$ exactly. The explicit formulas extend this physical rotation continuously through the azimuth-pole configurations.

For each $\kappa_*<2$, all sufficiently small $E$, and $|\kappa|\leq\kappa_*$, one has

\[
\boxed{
\Phi(E,\kappa)=\pi-F(\kappa)\ell_E+\mathcal R(E,\kappa),
\quad F(\kappa)=\frac{2\kappa}{\sqrt{4-\kappa^2}},
\quad \ell_E=\log(1/\sqrt E),
}
\tag{8}
\]

\[
\boxed{
|\mathcal R|+|\partial_\kappa\mathcal R|
+|E\partial_E\mathcal R|\leq C_{\kappa_*}.
}
\tag{9}
\]

To justify these derivative bounds, $B$ stays in a compact positive interval, $A=E/B$, and

\[
|\partial_\kappa a_\theta|+|\epsilon\partial_\epsilon a_\theta|
\leq C a_\theta.
\]

The regular integrals in (4) and (7) therefore have uniformly bounded first $\kappa$ derivatives and weighted $\epsilon$ derivatives. The functions $\epsilon c_+/\lambda_+$ and $C$ have the same property. In (4), the only unbounded factor is the explicit period contribution

\[
\frac{c_+}{\lambda_+}T
=-\kappa\sqrt{2/B}\,K(k)+O_{C^1}(\epsilon K(k)).
\]

The convergent elliptic series gives $K(k)=\log(4B/\epsilon)+O(E\ell_E)$ with the corresponding first $\kappa$ and weighted $\epsilon$ bounds. Subtracting $-F(\kappa)\ell_E$ leaves (9). The lower expression (7) is uniformly bounded with the stated derivatives and contributes no logarithmic factor.

Thus $\partial_\kappa\Phi=-F'(\kappa)\ell_E+O(1)$, where $F'=8/(4-\kappa^2)^{3/2}>0$. The monotone logarithmic twist now holds through the former phase-coordinate poles.

## Complete azimuth average with one lower gap cutoff

Fix $0<\beta<1$, let $b\in[\beta,2]$, and keep the first gap $a>0$ small. Away from $b=2$, the exact conditional coordinates are

\[
E=ab,\qquad
\kappa=\sqrt{ab}+D\cos\theta,
\qquad D=\sqrt{(2-a)(2-b)},
\qquad d\omega(p)=\frac{db\,d\theta}{4\pi}.
\tag{10}
\]

On the entire region, $|\kappa|\leq\kappa_*<2$ for small $a$. First restrict to $b\in[\beta,3/2]$. If $|\sin\theta|\geq1/2$, then $|\partial_\theta\kappa|=D|\sin\theta|$ is bounded below. Near either remaining polar interval, $|\cos\theta|\geq\sqrt3/2$ and

\[
\partial_b\kappa
=\frac{\sqrt{ab}}{2b}-\frac{D\cos\theta}{2(2-b)}
\]

is bounded away from zero for small $a$. Use a fixed finite partition between these two types of chart. Equations (8)–(9) imply that the derivative of the physical phase in the selected integration variable has magnitude comparable to $\ell_a=\log(1/\sqrt a)$. For the $b$ derivative, the additional fixed-$\kappa$ term is bounded:

\[
\partial_b\Phi
=(-F'\ell_E+\partial_\kappa\mathcal R)\partial_b\kappa
+\frac{F}{2b}+\frac{E\partial_E\mathcal R}{b}.
\tag{11}
\]

The endpoint $b=2$ is covered by a separate regular coordinate chart. For $b\geq1$, put $q=\sqrt{2-b}\cos\theta$ and $y=\sqrt{2-b}\sin\theta$. Then

\[
b=2-q^2-y^2,\qquad
d\omega(p)=\frac{dq\,dy}{2\pi},\qquad
\kappa=\sqrt{ab}+\sqrt{2-a}\,q.
\tag{11a}
\]

On this disk, $\partial_q\kappa=\sqrt{2-a}-\sqrt a\,q/\sqrt b$ is bounded below for small $a$, while $E=ab$ and $|\partial_q E|\leq2a$. Equations (8)–(9) therefore give $|\partial_q\Phi|\asymp\ell_a$, with a fixed sign. This remains true at $q=y=0$, which is $b=2$. To avoid a short-slice endpoint loss in the phase integral, cover the closed unit disk by finitely many fixed rectangles contained in $q^2+y^2<3/2$. On each rectangle $b>1/2$, and the positive integrand on its physical portion is bounded by its integral on the full rectangle. The coordinate formula corresponds to actual spins throughout these extensions, and the phase bounds remain uniform.

Thus a fixed finite chart covering admits the same phase-average estimate as the regular region in [the resonance-average note](three-spin-resonance-average.md), with no azimuth turning-point or $b=2$ exclusion. The actual time-odd impulse upper bound is unchanged because it depends on $\sin^2(\Phi/2)$, which is invariant under the removed $2\pi$ jumps.

For every bounded invariant cutoff $0\leq w(b)\leq1$ supported in $[\beta,2]$, every $0<z\leq1$, and sufficiently small $a$,

\[
\boxed{
\mathbb E_p[w(b)|K_zn|]
\leq C_\beta z\sqrt a\log\frac2{z\sqrt a\ell_a},
\qquad
\mathbb E_p[w(b)|K_zn|^2]
\leq C_\beta\frac{z\sqrt a}{\ell_a}.
}
\tag{12}
\]

The proof integrates the actual impulse bound, so it retains every resonance and does not assume phase independence. Rotation covariance and global-spin parity again give

\[
\boxed{
\mathbb E_p[w(b)K_zn]
=C_{w,z}(a)(n\times m),
\qquad
|C_{w,z}(a)|
\leq C_\beta z\log\frac2{z\sqrt a\ell_a}.
}
\tag{13}
\]

The constants are independent of the azimuth, including all phase resonances and the former coordinate-pole configurations. They still depend on the fixed neighboring-gap cutoff $\beta$. The limit $b\downarrow0$ includes a genuinely different simultaneous-gap degeneration, and no uniform estimate there is claimed. Neither (12) nor (13) supplies derivatives or high harmonic decay of the averaged coefficient.
