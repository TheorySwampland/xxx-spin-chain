# Rational one-source channel evolution

Date: 2026-11-15. Status: exact evolution and real-time estimates for the two actual source channels at original order one, not independently reviewed. No numerical simulation or quadrature was performed.

The source-integrated marked coefficient in [the obstruction note](rational-marked-source-obstruction.md) admits a closed two-channel evolution. The apparent missing zero Laurent modes are determined by the other source family. Its boundary drives reduce to ordinary Bessel functions, and its two physical-line Hardy norms have an exact identity with growth at most $M+C\sqrt{|t|}$. The full marked density consequently splits into controlled projected channels and one explicit shifted phase. That phase is retained; it is the remaining negative-anchor channel, not a null correction.

## Global source decomposition

For an integer $M\geq0$, define the actual unshifted source function and its shifted copy by

\[
f_M(u,t)=b_{M,t}(u)^{-1}
=\left(\frac{u-1}{u}\right)^M
\exp\left[\frac{it}{2u(u-1)}\right],
\qquad
g_M(u,t)=f_M(1+u,t).
\tag{1}
\]

Let $F_M=P_-f_M$ and $G_M=P_-g_M$ be their negative Laurent parts at zero. Each is holomorphic on $\mathbb C\setminus\{0\}$ and vanishes at infinity. The complete global decomposition is

\[
\boxed{
f_M(u,t)=1+F_M(u,t)+G_M(u-1,t).
}
\tag{2}
\]

To prove it, subtract the negative Laurent parts at the only two finite singularities, zero and one. The difference is entire and tends to one at infinity, hence is one. This uses both source families of the actual coefficient.

Put

\[
A_M(t)=F_M(1,t),\qquad B_M(t)=G_M(-1,t),
\qquad K_M(t)=1+A_M(t)+B_M(t).
\tag{3}
\]

Then the zero Laurent coefficients that occur under time differentiation are already closed:

\[
[u^0]f_M=1+B_M,\qquad [u^0]g_M=1+A_M.
\tag{4}
\]

## Finite-rank projected evolution

For any punctured analytic $f$ with negative part $F$, and any nonzero $a$ outside its initial Laurent circle,

\[
P_-\left(\frac f u\right)=\frac{F+[u^0]f}{u},
\qquad
P_-\left(\frac f{u-a}\right)=\frac{F(u)-F(a)}{u-a}.
\tag{5}
\]

The second identity follows by geometric expansion; its right side has only negative Laurent powers at zero and has its apparent pole at $a$ removed. Apply (5) to

\[
\partial_t f_M=\frac{i}{2}\left(-\frac1u+\frac1{u-1}\right)f_M,
\qquad
\partial_t g_M=\frac{i}{2}\left(\frac1u-\frac1{u+1}\right)g_M.
\]

Using (4) gives the closed pair

\[
\boxed{
\begin{aligned}
\partial_tF_M(u)
&=\frac{iF_M(u)}{2u(u-1)}
-\frac i2\left[\frac{1+B_M}{u}+\frac{A_M}{u-1}\right],\\
\partial_tG_M(u)
&=\frac{iG_M(u)}{2u(u+1)}
+\frac i2\left[\frac{1+A_M}{u}+\frac{B_M}{u+1}\right].
\end{aligned}
}
\tag{6}
\]

The two values in (3) are the only boundary feedback. No source moment hierarchy is hidden in (6). The initial data are

\[
F_M(u,0)=(1-u^{-1})^M-1,\qquad G_M(u,0)=0.
\tag{7}
\]

The spatial update also closes through a single boundary value:

\[
\boxed{
\begin{aligned}
F_{M+1}(u)&=(1-u^{-1})F_M(u)-\frac{1+B_M}{u},\\
G_{M+1}(u)&=\frac{u}{u+1}G_M(u)+\frac{B_M}{u+1}.
\end{aligned}
}
\tag{8}
\]

It follows from $f_{M+1}=(1-u^{-1})f_M$ and $g_{M+1}=u(u+1)^{-1}g_M$ using (5). Thus the generating separation and its physical three-point spatial stencil can be retained directly in this system.

## Exact boundary drive

Use the Bessel convention

\[
\exp\left[\frac{it}{2}(x+x^{-1})\right]
=\sum_{r\in\mathbb Z}c_r(t)x^r,
\qquad c_r(t)=i^rJ_r(t),\qquad c_{-r}=c_r.
\tag{9}
\]

The boundary sum has the exact form

\[
\boxed{K_M(t)=e^{-it}i^MJ_M(t).}
\tag{10}
\]

Indeed, the definitions and (4) give

\[
K_M=\oint\frac{du}{2\pi i}\frac{f_M(u,t)}{u(1-u)}.
\]

Under $x=u/(u-1)$, the differential becomes $dx/x$ and the source becomes $e^{-it}x^{-M}\exp[it(x+x^{-1})/2]$. Coefficient extraction proves (10).

The individual boundary values are equally explicit. For $M\geq1$, define $S_N(t)=\sum_{r=-N}^Nc_r(t)$ and obtain

\[
\boxed{
A_M=-\frac12\left[1+e^{-it}S_{M-1}(t)\right],
\qquad
B_M=\frac12\left[-1+e^{-it}S_M(t)\right].
}
\tag{11}
\]

For $M=0$, they are $A_0=B_0=(K_0-1)/2$. To verify (11), the same variable change gives

\[
A_M=-e^{-it}\sum_{r\leq M-1}c_r(t),
\qquad
B_M=-e^{-it}\sum_{r\geq M+1}c_r(t).
\tag{12}
\]

These absolutely convergent sums follow by expanding the Cauchy kernel near the origin. Symmetry $c_{-r}=c_r$ and $\sum_rc_r=e^{it}$ reduce them to (11).

In particular, the drives have a bound uniform in all real time,

\[
|A_M(t)|+|B_M(t)|\leq C\log(M+2).
\tag{13}
\]

For a self-contained estimate, $S_N$ is the integral of the unit-modulus multiplier $e^{it\cos\theta}$ against the Dirichlet kernel $D_N(\theta)$. Its bound $|D_N(\theta)|\leq\min(2N+1,|\sin(\theta/2)|^{-1})$ has integral at most $C\log(N+2)$. No estimate of an unspecified source amplitude is used.

There is also a finite differential form of the drive. The Bessel equation gives

\[
K_M''+\left(2i+\frac1t\right)K_M'
+\left(\frac it-\frac{M^2}{t^2}\right)K_M=0,
\qquad
K_M(t)\sim\frac{(it/2)^M}{M!}\quad(t\to0),
\tag{14}
\]

with the analytic solution specified by (10). The boundary values obey

\[
A_M'=\frac12\left(K_M'+\frac MtK_M\right),
\qquad
B_M'=\frac12\left(K_M'-\frac MtK_M\right).
\tag{15}
\]

At $M=0$, the terms $MK_M/t$ mean zero. At $M\geq1$ they have their removable analytic value at zero. The initial values are $A_M(0)=-1$, $B_M(0)=0$ for $M\geq1$, and $A_0(0)=B_0(0)=0$. Equations (14)–(15) close the boundary feedback with finitely many scalar variables at each fixed generating separation.

Let $R_M=[u^{-1}]F_M$ and $T_M=[u^{-1}]G_M$. The leading Laurent moments satisfy

\[
R_M'=-\frac i2K_M,\qquad T_M'=\frac i2K_M,
\qquad R_M+T_M=-M,
\tag{16}
\]

and hence

\[
R_M=-M-\frac i2\int_0^tK_M(s)\,ds,
\qquad T_M=\frac i2\int_0^tK_M(s)\,ds.
\tag{17}
\]

## Physical-line estimate

On $u=1/2+iy$, both the source spatial ratio and the source time phase have modulus one. Thus $|f_M(u,t)|=1$ for real $t$. In the decomposition (2), $F_M$ is the Hardy component analytic to the right of this line, and $G_M(u-1)$ is the component analytic to its left. They vanish at infinity and are orthogonal in the line $L^2$ norm. This can be proved without an abstract projection theorem: on the line,

\[
\overline{G_M(u-1)}=G_M^*(-u),
\qquad G_M^*(z)=\overline{G_M(\bar z)},
\]

so $F_M(u)G_M^*(-u)$ is analytic to the right and decays quadratically. Closing the contour there proves that its line integral vanishes.

Consequently the combined source norm is exact:

\[
\boxed{
\begin{aligned}
\mathcal N_M(t)
&:=\int_{\mathbb R}\left[
|F_M(1/2+iy,t)|^2+|G_M(-1/2+iy,t)|^2
\right]dy\\
&=2\pi M-2\pi\operatorname{Im}\int_0^tK_M(s)\,ds.
\end{aligned}
}
\tag{18}
\]

Indeed, orthogonality identifies the norm with $\int|f_M-1|^2dy=-2\operatorname{Re}\int(f_M-1)dy$. The last integral is understood symmetrically for its imaginary part. Closing the two projected components in their respective regular halfplanes gives $\int F_Mdy=\pi R_M$ and $\int G_M(u-1)dy=-\pi T_M$. Formula (17) proves (18).

The Bessel primitive is controlled uniformly in $M$:

\[
\boxed{
\left|\int_0^tK_M(s)\,ds\right|\leq2\sqrt{|t|},
\qquad
\mathcal N_M(t)\leq2\pi\left(M+2\sqrt{|t|}\right).
}
\tag{19}
\]

For a direct proof, (9) gives the Fourier representation

\[
\int_0^tK_M(s)\,ds
=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-iM\theta}
\frac{e^{it(\cos\theta-1)}-1}{i(\cos\theta-1)}\,d\theta.
\]

The absolute integrand is at most $\min(|t|,\pi^2/\theta^2)$. Its normalized integral is at most $2\sqrt{|t|}$, also when $|t|<1$ by the simpler bound $|t|$. This gives polynomial real-time control on the actual two-family projected source, with no small source radius in the estimate.

Cauchy's formula yields useful point estimates in the favorable halfplanes. If $\operatorname{Re}u>1/2$ and $\operatorname{Re}v<-1/2$, then

\[
\begin{aligned}
|F_M(u,t)|^2&\leq
\frac{M+2\sqrt{|t|}}{2(\operatorname{Re}u-1/2)},\\
|G_M(v,t)|^2&\leq
\frac{M+2\sqrt{|t|}}{2(-1/2-\operatorname{Re}v)}.
\end{aligned}
\tag{20}
\]

The spatial derivative needed by the marked coefficient is also controlled. Differentiation preserves the two Hardy components, and

\[
\boxed{
\int_{\mathbb R}\left[
|F_M'(1/2+iy,t)|^2+|G_M'(-1/2+iy,t)|^2
\right]dy=4\pi M^2+2\pi t^2.
}
\tag{21}
\]

To check the constant, along the divider the logarithmic derivative is

\[
\frac{\partial_uf_M}{f_M}
=-\frac{M}{y^2+1/4}
+\frac{ty}{(y^2+1/4)^2}.
\]

Its cross term is odd in $y$. The two squared terms integrate to $4\pi M^2$ and $2\pi t^2$.

## Complete marked density and retained phase

The exact normalized marked density from the obstruction note is

\[
\begin{aligned}
\mathscr D_{\kappa,M,t}(w)
=-\frac{\kappa-1}{2}b_{M,t}(w)
\bigg\{&\kappa^{M-1}F_M(w+1)\\
&+\kappa^M\left[
\frac14G_M(w+1)+\frac34G_M(w-1)-\frac12G_M'(w-1)
\right]\bigg\}.
\end{aligned}
\tag{22}
\]

Its original row contour, both source families, counting prefactor and occupation normalization are unchanged. Using (2) exactly, its bracket becomes

\[
\begin{aligned}
\kappa^{M-1}F_M(w+1)+\kappa^M\bigg[&
-\frac14F_M(w+2)-\frac34F_M(w)+\frac12F_M'(w)\\
&+\frac14f_M(w+2)+\frac34f_M(w)-\frac12f_M'(w)-1
\bigg].
\end{aligned}
\tag{23}
\]

On the prospective physical row line $\operatorname{Re}w=1/2$, all three projected evaluations in (23) lie in the controlled right halfplane or on its boundary. After multiplying by the row phase,

\[
b_{M,t}(w)f_M(w)=1,\qquad
b_{M,t}(w)f_M'(w)=\partial_w\log f_M(w)
\]

are explicit rational terms, while $|b_{M,t}(w)|=1$. The only remaining translated exponential in this decomposition is the explicit scalar phase

\[
\boxed{
b_{M,t}(w)f_M(w+2)=\frac{b_{M,t}(w)}{b_{M,t}(w+2)}.
}
\tag{24}
\]

It is retained, with its exact coefficient $-\kappa^M(\kappa-1)/8$. The phase is generally not of modulus one on that line and has the known negative-anchor singularities. Thus (23) does not silently assume a legal contour deformation or an estimate of this remaining phase. Counting differentiation, the physical spatial difference and time subtraction can all be applied to (22)–(24) without losing their source dependence.

This gives a concrete finite phase-channel system at one original row, rather than a generic Cauchy representation: the projected evolution, its scalar boundary feedback, its spatial update and its physical-line norm are explicit. The many-row determinant source has additional coupled source factors. No corresponding finite closure, uniform order bound after this continuation, or stationary KPZ asymptotic is inferred from the one-row result.
