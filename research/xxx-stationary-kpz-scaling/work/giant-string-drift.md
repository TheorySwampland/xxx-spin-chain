# Giant-string drift from an energy-current bias

Date: 2026-10-29. Status: analytical TBA/GHD calculation, not independently reviewed. The microscopic model and target remain those in [the input](../input/98-xxx-stationary-kpz-scaling.md). No numerical computation was performed.

## Result

The energy-current bias produces a common infinitesimal drift of every giant-string velocity. In the conventions below, for every compact set $K\subset(0,\infty)\times\mathbb R$ of rescaled string labels,

\[
\boxed{
\lim_{h\downarrow0}
\sup_{((s+1)h,\,hu)\in K}
\left|
\left.\partial_\nu v_s^{\mathrm{eff}}(u;h,\nu)\right|_{\nu=0}
-\frac14
\right|=0.
}
\tag{1}
\]

All source strings are included in (1); the proof below supplies a summable bound uniform in $h$. This is an equilibrium TBA response result. The coefficient matches the exact microscopic spin-current response in [the hydrodynamic note, equation (22)](hydrodynamic-route.md). It provides a positive candidate for an emergent boost generator.

A uniform analytic dressing estimate below also controls the Taylor remainder. For bounded $\eta$, it upgrades (1) to

\[
\boxed{
\frac{v_s^{\mathrm{eff}}(u;h,\eta h)}h
\longrightarrow V(\xi,y)+\frac{\eta}{4},
\qquad \xi=(s+1)h,\quad y=hu,
}
\tag{1a}
\]

uniformly on compact giant-label sets. Here $V$ is the unbiased rescaled velocity. This is a common boost of the equilibrium giant-string velocities. It does not by itself identify the nonlinear fluctuating hierarchy with scalar Burgers dynamics.

## Convention and exact microscopic anchor

Use the stationary family

\[
\rho_{h,\nu}\propto
\exp(2hM+\nu Q_3),\qquad
M=\sum_xS_x^z,\qquad
Q_3=\sum_x\boldsymbol S_x\cdot
(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2}).
\]

The commutation relations $[H,Q_3]=[M,Q_3]=0$ and the local trace calculation

\[
\left.\partial_\nu
\frac{\partial_\mu\langle j_0^z\rangle_{\mu,\nu}}
{\partial_\mu\langle S_0^z\rangle_{\mu,\nu}}
\right|_{\mu=\nu=0}
=\frac14
\tag{2}
\]

are exact finite-volume identities before taking their thermodynamic limit; here $\mu=2h$. Their derivation is in the linked hydrodynamic note. The rest of this file uses the thermodynamic Bethe-ansatz representation of this stationary ensemble.

Choose the rapidity orientation

\[
p_s'(u)=\frac{s}{u^2+s^2/4},\qquad
e_s(u)=-\frac{s}{2(u^2+s^2/4)}
=-\frac12p_s'(u).
\tag{3}
\]

With the sign of $Q_3$ above, its additive string charge is

\[
q_{3,s}(u)=-\frac12e_s'(u)=\frac14p_s''(u).
\tag{4}
\]

The normalization can be checked on one magnon: $H-L/4$ has eigenvalue $\cos p-1$, and the chirality sum has eigenvalue $(\cos p-1)(-\sin p)$ in the physical momentum convention. This equals energy times group velocity and gives (4) after the rapidity substitution. Fusion adds the one-magnon charge over a string. The derivative hierarchy of XXX conserved charges is the standard transfer-matrix construction; a primary general reference is [Grabowski and Mathieu, arXiv:hep-th/9411045](https://arxiv.org/abs/hep-th/9411045).

## Linear response of the dressing equation

Let $T$ be the positive XXX string scattering kernel, let $n$ multiply by the filling functions, and use

\[
D=(I+Tn)^{-1},\qquad T^{\mathrm{dr}}=DT.
\]

This sign convention differs from conventions that absorb a minus sign into $T$. Put

\[
P_s=(p_s')^{\mathrm{dr}}=2\pi\rho_s^{\mathrm{tot}},
\qquad
E_s=(e_s')^{\mathrm{dr}},
\qquad
v_s=\frac{E_s}{P_s}.
\]

At $\nu=0$, infinite-temperature fillings are rapidity independent:

\[
n_s(h)=\frac{\sinh^2h}{\sinh^2((s+1)h)},\qquad b_s=1-n_s.
\tag{5}
\]

Rapidity differentiation then commutes with dressing, so

\[
E_s=-\frac12P_s',\qquad
v_s=-\frac12\partial_u\log P_s.
\tag{6}
\]

The high-temperature fillings and dressing recurrence used here are given in [Ilievski–De Nardis–Medenjak–Prosen, arXiv:1806.03288v3, supplement, equation (75)–(82)](https://arxiv.org/html/1806.03288v3). The explicit density and its giant limit are also derived in [the giant-string measure note](giant-string-measure.md).

The TBA driving term for the bias is $-\nu q_3$. Differentiating the TBA equation and the dressing operation gives, at $\nu=0$,

\[
\dot n_s
:=\left.\partial_\nu n_s\right|_0
=n_sb_s q_{3,s}^{\mathrm{dr}}
=\frac14n_sb_sP_s',
\]

\[
\dot P=-\frac14T^{\mathrm{dr}}[nbPP'],
\qquad
\dot E=\frac18T^{\mathrm{dr}}[nb(P')^2].
\tag{7}
\]

Products in square brackets are pointwise in string index and rapidity; application of $T^{\mathrm{dr}}$ includes the sum and rapidity convolution. Therefore

\[
\boxed{
\begin{aligned}
\dot v_s(u)
={}&\frac{1}{8P_s(u)}
\sum_{j\geq1}\int d\lambda\,
T^{\mathrm{dr}}_{sj}(u-\lambda)n_jb_j[P_j'(\lambda)]^2\\
&+\frac{v_s(u)}{4P_s(u)}
\sum_{j\geq1}\int d\lambda\,
T^{\mathrm{dr}}_{sj}(u-\lambda)n_jb_jP_j(\lambda)P_j'(\lambda).
\end{aligned}
}
\tag{8}
\]

This formula has no two-mode closure. It is the full linear response of the infinite string hierarchy.

## Fixed-source factorization

Use $\widehat f(q)=\int e^{-iqu}f(u)\,du$, and write

\[
\kappa(q)=\frac{1}{2\cosh(q/2)},\qquad
L(q)=I-\kappa(q)I_{\rm adj}b.
\]

Here $I_{\rm adj}$ is adjacency on string indices $1,2,\ldots$, with index zero absent. Partial decoupling of the XXX kernel gives

\[
\widehat P(q)=2\pi\kappa(q)L(q)^{-1}e_1,
\qquad
\widehat T^{\mathrm{dr}}(q)=\kappa(q)L(q)^{-1}I_{\rm adj}.
\tag{9}
\]

These identities can also be read by first taking a finite string cutoff with the physical bounded boundary condition and then passing to its limit.

Let $u_j(q,h)$ solve the regular homogeneous recurrence

\[
u_0=0,\quad u_1=1,\qquad
u_{j+1}+u_{j-1}=\frac{u_j}{\kappa(q)b_j(h)}.
\tag{10}
\]

The other Green-function solution satisfies the physical boundary condition at large string index. For $s>j+1$, both source columns in (9) have this same large-$s$ solution. Their ratio is consequently

\[
\frac{\widehat T^{\mathrm{dr}}_{sj}(q)}
{\widehat P_s(q)}
=A_j(q,h)
:=\frac{u_j(q,h)}{2\pi\kappa(q)b_j(h)}.
\tag{11}
\]

At $q=h=0$, $b_j=j(j+2)/(j+1)^2$ and the regular solution is $u_j=j(j+2)/3$, giving

\[
A_j(0,0)=\frac{(j+1)^2}{3\pi}.
\tag{12}
\]

For fixed $j$, (10) depends analytically on $q^2$ and $h^2$ near zero, hence

\[
A_j(q,h)=A_j(0,0)+O_j(q^2+h^2).
\tag{13}
\]

Now take $\xi=(s+1)h$, $y=hu$ in a compact $K\subset(0,\infty)\times\mathbb R$. The exact density formula is

\[
P_s(u)=
\frac{\pi\sinh((s+1)h)}{\cosh h}
\left[
\frac{a_s(u)}{\sinh(sh)}
-\frac{a_{s+2}(u)}{\sinh((s+2)h)}
\right],
\qquad
a_s(u)=\frac{s}{2\pi(u^2+s^2/4)}.
\tag{14}
\]

In particular $P_s(y/h)/h^2$ tends uniformly on $K$ to a strictly positive function. Its Fourier transform is concentrated at $q=O(h)$. Equations (11)–(14) imply, for fixed $j$ and bounded $\lambda$,

\[
\frac{T^{\mathrm{dr}}_{sj}(y/h-\lambda)}
{P_s(y/h)}
\longrightarrow\frac{(j+1)^2}{3\pi}
\tag{15}
\]

uniformly on $K$. The factor is independent of both giant labels. A fixed rapidity translation contributes only $O(h|\lambda|)$ to the ratio; the multiplier correction in (13) contributes $O_j(h^2)$.

## Uniform source bound

To sum (15) over every source string, an integrable majorant is needed. Positivity is useful here. In real rapidity space, $\kappa$ is convolution with $1/(2\cosh(\pi u))$, and the Neumann representation of $L^{-1}$ has nonnegative kernels. Thus

\[
0\leq T^{\mathrm{dr}}\leq T,
\tag{16}
\]

where the upper bound follows from $T^{\mathrm{dr}}=T-TnT^{\mathrm{dr}}$.

For small source strings, a sharper estimate follows from the regular recurrence. The inequality $b_j(h)\geq b_j(0)$ and positive discrete comparison give $u_j(q,h)\leq u_j(q,0)$. At $a=|q|/2$, the sequence $e^{(j-1)a}j(j+2)/3$ is a supersolution of (10). Therefore

\[
0\leq A_j(q,h)\leq
\frac{(j+1)^2}{3\pi}e^{j|q|/2}.
\tag{17}
\]

For $s$ in the giant compact set, the Fourier transform of (14) obeys

\[
0\leq\widehat P_s(q)
\leq C_K(h+|q|)e^{-s|q|/2}.
\tag{18}
\]

If $j<s/2$, integrate the product of (17) and (18) to obtain

\[
\sup_w T^{\mathrm{dr}}_{sj}(w)
\leq C_K(j+1)^2h^2.
\]

For $j\geq s/2$, the bare scattering kernel is a finite sum of Lorentzians $a_r$, with no $a_0$ term. Its maximum is bounded by $C[1+\log(j+1)]$. Equations (16), (14), and $s\asymp_Kh^{-1}$ then give the global estimate

\[
\boxed{
\sup_w
\frac{T^{\mathrm{dr}}_{sj}(w)}
{P_s(y/h)}
\leq C_K(j+1)^2[1+\log(j+1)].
}
\tag{19}
\]

The logarithm is needed for this simple bound near coinciding large strings and rapidities; omitting it would overlook the logarithmic diagonal peak of the scattering kernel.

For completeness, (14) supplies uniform source-norm bounds. View its bracket as the difference of $a_r/\sinh(rh)$ at $r=j$ and $r=j+2$, and integrate its $r$ derivative. Since $h\coth(rh)\leq h+1/r$, Lorentzian scaling gives

\[
\|P_j\|_2\leq C(j+1)^{-3/2}[1+(j+1)h],
\]

\[
\|P_j'\|_2\leq C(j+1)^{-5/2}[1+(j+1)h].
\]

Also

\[
n_j(h)\leq
\frac{C}{(j+1)^2}
\left[\frac{(j+1)h}{\sinh((j+1)h)}\right]^2.
\]

Because $(1+x)^2(x/\sinh x)^2$ is bounded on $x\geq0$, these estimates imply

\[
n_jb_j\int|P_j'|^2
\leq C(j+1)^{-7},
\qquad
n_jb_j\int|P_jP_j'|
\leq C(j+1)^{-6}.
\tag{20}
\]

Combining (19) and (20) gives summable source majorants $(j+1)^{-5}[1+\log(j+1)]$ and $(j+1)^{-4}[1+\log(j+1)]$ in (8), uniformly as $h\downarrow0$. This closes the source-tail step rather than assuming that fixed strings dominate. Moreover $v_s(y/h)=O_K(h)$, so the second term of (8) vanishes uniformly.

## Evaluation of the common drift

At $h=0$,

\[
P_j(u)=\frac{j+1}{2}
\left[
\frac1{u^2+j^2/4}
-\frac1{u^2+(j+2)^2/4}
\right],
\qquad
n_jb_j=\frac{j(j+2)}{(j+1)^4}.
\]

Parseval's identity applied to

\[
\widehat P_j(q)=\pi(j+1)
\left[
\frac{e^{-j|q|/2}}j
-\frac{e^{-(j+2)|q|/2}}{j+2}
\right]
\]

gives

\[
\int_{\mathbb R}|P_j'(u)|^2du
=2\pi(j+1)^2
\left[
\frac1{j^5}+\frac1{(j+2)^5}
-\frac{2}{j(j+2)(j+1)^3}
\right].
\tag{21}
\]

By (15), (19), and (20), the uniform giant limit of (8) is therefore

\[
B=\frac1{12}\sum_{j=1}^\infty
\left[
\frac{j+2}{j^4}
+\frac{j}{(j+2)^4}
-\frac2{(j+1)^3}
\right].
\]

Writing the summand as

\[
\left[\frac1{j^3}+\frac1{(j+2)^3}-\frac2{(j+1)^3}\right]
+2\left[\frac1{j^4}-\frac1{(j+2)^4}\right]
\]

makes both sums telescope. They equal $7/8$ and $17/8$, respectively. Thus $B=3/12=1/4$, proving (1) within the stated TBA framework.

## Consequence for the giant hierarchy

At the unbiased reference state, $P_s=O_K(h^2)$ and $P_s'=O_K(h^3)$, while $n_s=O_K(h^2)$. Equation (7) gives the direct giant-filling response $\dot n_s=O_K(h^5)$. The dominant drift instead comes from how the bias changes the finite-string thermal background and hence dresses the giant velocities.

The response of the density denominator satisfies

\[
\frac{\dot P_s}{P_s}\longrightarrow0
\]

uniformly on $K$: use the second source majorant in (20), fixed-source factorization (15), and $\int P_jP_j'=0$. The numerator changes at leading order as $\dot E_s/P_s\to1/4$. Thus, to linear order, the perturbation acts along the momentum direction of the giant dressed energy, rather than changing the giant occupation distribution appreciably. In a frozen-background GHD convection equation, every giant mode consequently acquires the same infinitesimal advection speed.

This supplies a specific microscopic candidate for the boost transformation discussed in [the boost note](boost-identity.md). It does not identify a local energy-current density with the slow velocity field: the bias alters an entire stationary ensemble, and that ensemble includes faster conserved modes.

## Uniform finite-bias control

The natural strengthened statement is

\[
\frac{v_s(u;h,\eta h)}h
\longrightarrow V(\xi,y)+\frac{\eta}{4},
\qquad
V(\xi,y)=\lim_{h\downarrow0}\frac{v_s(u;h,0)}h.
\tag{22}
\]

Equation (1) proves the tangent at $\eta=0$, uniformly on compact giant labels. To infer (22) for fixed bounded $\eta$, it suffices to establish, for every fixed $c$,

\[
\sup_{\substack{((s+1)h,hu)\in K\\|\nu|\leq ch}}
|\partial_\nu^2v_s(u;h,\nu)|=o(h^{-1}).
\tag{23}
\]

In fact, an $O_K(1)$ bound follows from an analytic perturbation argument around the unbiased dressing operator. This argument does not assume that biased fillings remain rapidity independent.

Fix $0<h\leq h_0$ with a fixed sufficiently small $h_0$, and define

\[
w_s=\frac{1+sh}{(s+1)^2},\qquad
z_s=h+\frac1{s+1}.
\]

Let $X_h$ be the Banach space with norm

\[
\|f\|_{X_h}
=\max\left\{
\sup_s\frac{\|f_s\|_\infty}{w_s},
\sup_s\frac{\|f_s\|_1}{z_s}
\right\},
\]

and let $Y_h$ use only the weighted supremum part. Then $X_h$ embeds continuously in $Y_h$, with constants independent of $h$.

The proof of (19) extends to all target string indices:

\[
\|T^{\mathrm{dr}}_{0,sj}\|_\infty
\leq Cw_s(j+1)^2[1+\log(j+1)],
\qquad
\|T^{\mathrm{dr}}_{0,sj}\|_1
\leq Cz_s(j+1)^2.
\tag{24}
\]

The subscript zero denotes $\nu=0$. For $s>2j+2$, use (11), (17), and the global form

\[
\widehat P_s(q)\leq C(z_s+|q|)e^{-s|q|/2}.
\]

Integration proves the supremum bound; evaluation at $q=0$ proves the $L^1$ bound because the kernel is nonnegative. For $s\leq2j+2$, use $T^{\mathrm{dr}}_0\leq T$, the bare logarithmic maximum, and $\|T_{sj}\|_1\leq2\min(s,j)$. The inequalities $(j+1)^2w_s\gtrsim1$ and $(j+1)^2z_s\gtrsim\min(s,j)$ complete this case.

The explicit density (14) and its derivative give uniformly bounded $X_h$ norms for $P_0$ and $E_0$. Furthermore,

\[
n_{0,j}w_jz_j\leq C(j+1)^{-5}.
\tag{25}
\]

Equations (24)–(25) imply the uniform bilinear estimate

\[
\|T^{\mathrm{dr}}_0[n_0fg]\|_{X_h}
\leq C\|f\|_{Y_h}\|g\|_{X_h}.
\tag{26}
\]

Indeed, the source $L^1$ norm is at most $n_{0,j}w_jz_j\|f\|_{Y_h}\|g\|_{X_h}$; the kernel bounds leave the convergent sums $\sum_j(j+1)^{-3}[1+\log(j+1)]$ and $\sum_j(j+1)^{-3}$.

Introduce the logit perturbation

\[
\ell_s(u)=
\log\frac{n_s(u)}{1-n_s(u)}
-\log\frac{n_{0,s}}{1-n_{0,s}}.
\]

The logistic map $n=n(\ell)$ is analytic on a fixed small $Y_h$ ball, uniformly in $h$, because $n_{0,s}\leq1/4$ and $\sup_sw_s$ is bounded. It obeys

\[
|n(\ell)-n_0|
\leq Cn_0w_s\|\ell\|_{Y_h}.
\]

Consequently the operator

\[
\mathscr N(\ell)=
\left[I+T^{\mathrm{dr}}_0(n(\ell)-n_0)\right]^{-1}
\]

exists on $X_h$ for a fixed small ball, by (26) and a Neumann series. Set

\[
E(\ell)=\mathscr N(\ell)E_0,\qquad
P(\ell)=\mathscr N(\ell)P_0.
\tag{27}
\]

The charge identity (4) gives $q_3^{\mathrm{dr}}=-E/2$ at every bias, even though differentiation in rapidity no longer commutes with dressing. The biased TBA branch can therefore be constructed by the Banach-space ODE

\[
\frac{d\ell}{d\nu}=-\frac12E(\ell),\qquad
\ell(0)=0.
\tag{28}
\]

Its vector field is analytic $Y_h\to Y_h$, with uniform local bounds and a uniform radius. Hence there is a $\nu_*>0$, independent of $h$, on which $\ell$, $P$, $E$, and the first two $\nu$ derivatives of $P,E$ are bounded in the indicated weighted norms.

This is the local TBA solution, not just a formal auxiliary flow: differentiating the TBA residual gives

\[
(I+Tn)\partial_\nu\log Y
=\frac12e'=-q_3,
\]

which is precisely the derivative of the source $-\nu q_3$. The initial residual vanishes. Also $\ell_s=O(w_s)\to0$ at large $s$, so the magnetic-field boundary condition is preserved.

On a compact giant-label set, $w_s=O_K(h^2)$. Therefore

\[
P,E,\partial_\nu P,\partial_\nu E,
\partial_\nu^2P,\partial_\nu^2E=O_K(h^2)
\]

uniformly for small bias. If $|\nu|\leq ch$, then

\[
P_\nu-P_0=O_{K,c}(h^3),\qquad
P_\nu\geq c_Kh^2
\]

for small enough $h$. Differentiating $v=E/P$ twice now gives

\[
\sup_{\substack{((s+1)h,hu)\in K\\|\nu|\leq ch}}
|\partial_\nu^2v_s(u;h,\nu)|\leq C_{K,c}.
\tag{29}
\]

Taylor's theorem gives

\[
\frac{v_s(u;h,\eta h)}h
=\frac{v_s(u;h,0)}h
+\eta\,\dot v_s(u;h,0)+O_{K,c}(h),
\]

uniformly for $|\eta|\leq c$. Equations (1) and (6) prove the finite common boost (22).

## What the boost controls

The same estimates preserve the leading giant thermodynamic data under $\nu=\eta h$. In particular $P_\nu/h^2$ has the same compact-label limit as $P_0/h^2$. Since $E_0=O_K(h^3)$ and $E_\nu-E_0=O_K(|\nu|h^2)$, equation (28) gives $\ell=O_{K,c}(h^4)$ along this bias interval. Thus $n_\nu-n_0=O_{K,c}(h^6)$ and $n_\nu/h^2$ has the same leading limit as $n_0/h^2$.

The dressed scattering kernel also has an unchanged leading compact-label limit. Apply the resolvent identity

\[
T_\nu^{\mathrm{dr}}-T_0^{\mathrm{dr}}
=(\mathscr N(\ell)-I)T_0^{\mathrm{dr}}
\]

to a source column. Its $X_h$ norm is bounded by $C(j+1)^2[1+\log(j+1)]$ from (24), and $\|\mathscr N(\ell)-I\|=O(|\nu|)$. For source and target giant labels in fixed compact sets, this yields

\[
|T_{\nu,sj}^{\mathrm{dr}}-T_{0,sj}^{\mathrm{dr}}|
\leq C_K|\nu|\,[1+\log(h^{-1})]
=o(1).
\tag{30}
\]

This bound is uniform in the rapidity difference, and controls the difference even near the diagonal logarithmic peak. It is an equilibrium dressing statement; it does not construct a limiting collision or noise process.

There is therefore a controlled positive mechanism at the level of equilibrium giant-string data: a weak parity-odd bias leaves the leading occupations and scattering kernel unchanged while translating all rescaled velocities by $\eta/4$. The remaining step is to extend this equilibrium-state transformation to arbitrary slowly varying giant occupation fields, their nonlinear evolution, and the effective fluctuation law. Only that stronger functional covariance could provide the full boost Ward identity used to constrain the nonlinear coupling in [the boost note](boost-identity.md). The original microscopic KPZ limit remains unproved.
