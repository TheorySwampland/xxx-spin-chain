# Uniform high temperature control of the auxiliary contour equation

Date: 2026-11-15. Status: analytic compact-contour construction and uniform endpoint estimate, not independently reviewed. No numerical computation was performed.

The compact-contour auxiliary equation has a uniformly small high-temperature branch, with bounded occupation factors and a uniformly analytic source kernel as the anisotropy approaches XXX from the massless side. Its linearization at infinite temperature has an exact nilpotence property. This gives elementary fixed-point and resolvent estimates without a spectral-gap assumption for an infinite auxiliary operator.

The constructed branch extends across the canonical strip outside the compact circle without zeros of $1+\mathfrak a$. Identification with the dominant thermal quantum-transfer-matrix branch is a separate physical input; the companion endpoint argument uses the applicable high-temperature theorem for that purpose. No long-time asymptotic is inferred from the contour estimates.

## Rescaled equation and contour

Use Sakai's [auxiliary equations (3.26) and (4.25)](https://arxiv.org/html/cond-mat/0703319v4), with coupling $J=1/4$, inverse temperature $\beta$, and fixed physical field $h_*>0$. Approach XXX through $\eta=-i\gamma$, $0<\gamma\leq\gamma_0$, so $\Delta=\cos\gamma$. The fixed field is only used in the auxiliary thermal approximation; $\beta h_*\to0$ in the final tracial limit.

Set $\lambda=\eta w$ and take the positively oriented circle $C:|w|=c=1/4$. Define

\[
K_\gamma(d)=
\frac{\gamma\sin(2\gamma)}
{\sin\gamma(d+1)\sin\gamma(d-1)},
\qquad
d_\gamma(w)=h_*+
\frac{\sin^2\gamma}{2\sin(\gamma w)\sin\gamma(w+1)}.
\tag{1}
\]

At $\gamma=0$, use the removable limits $K_0(d)=2/(d^2-1)$ and $d_0(w)=h_*+1/[2w(w+1)]$. On $X=C(C)$ with its supremum norm put

\[
(T_\gamma f)(w)=\oint_C K_\gamma(w-u)f(u)\frac{du}{2\pi i}.
\tag{2}
\]

The rescaled compact auxiliary equation is

\[
v=-\beta d_\gamma-T_\gamma\log(1+e^v),
\qquad \mathfrak a(\eta w)=e^{v(w)}.
\tag{3}
\]

The logarithm near $v=0$ is the branch equal to $\log2$ there. The kernel is analytic whenever $|w|,|u|\leq c$ for all sufficiently small $\gamma_0$, and

\[
\sup_{0\leq\gamma\leq\gamma_0}
(\|T_\gamma\|+\|d_\gamma\|_X)<\infty.
\tag{4}
\]

Only the circle boundary is used for $d_\gamma$; its pole at the origin is not removed.

## Exact nilpotence and a uniform fixed point

The function $T_\gamma f$ extends holomorphically to a disk strictly larger than $C$. Cauchy's theorem therefore gives

\[
\boxed{T_\gamma1=0,\qquad T_\gamma^2=0.}
\tag{5}
\]

The second identity holds on all of $X$, because the inner application produces an analytic function inside the contour. Thus $(I+T_\gamma/2)^{-1}=I-T_\gamma/2$ exactly.

Write

\[
N(v)=\log(1+e^v)-\log2-v/2.
\]

On a fixed small supremum-norm ball, $\|N(v)\|\leq C\|v\|^2$ and

\[
\|N(v)-N(w)\|\leq C(\|v\|+\|w\|)\|v-w\|.
\]

Applying the exact inverse to (3) gives the equivalent fixed-point equation

\[
\boxed{
v=-\beta d_\gamma+\frac\beta2T_\gamma d_\gamma
-T_\gamma N(v).}
\tag{6}
\]

Equations (4) and (6) make its right side a contraction on a ball $\|v\|\leq C_*|\beta|$ for $|\beta|\leq\beta_0$, with $\beta_0>0$ independent of $\gamma\in[0,\gamma_0]$. Choosing the fixed constants in that order proves a unique small solution and

\[
\boxed{
\|v_{\beta,\gamma}\|_X\leq C|\beta|,
\qquad
\left\|\frac1{1+e^{v_{\beta,\gamma}}}-\frac12\right\|_X
\leq C|\beta|.}
\tag{7}
\]

The same iteration proves analytic dependence on small complex $\beta$ and continuous, locally analytic dependence on the scaled kernel parameter. In particular $1+e^v$ stays uniformly separated from zero on the circle. Constants may depend on the fixed $h_*$.

## The uniformly analytic dressed source

Let $|q|\leq R_0=1/8$ and define the rescaled bare source

\[
s_\gamma(w,q)=
\frac{\gamma\sin\gamma}
{\sin\gamma(q-w)\sin\gamma(q-w+1)}.
\tag{8}
\]

It is uniformly bounded in $X$, analytic in $q$ on a slightly larger disk, and converges uniformly to its rational expression as $\gamma\to0$. With

\[
p_{\beta,\gamma}=(1+e^{v_{\beta,\gamma}})^{-1},
\]

the dressed source equation is

\[
g_{\beta,\gamma}=s_\gamma+T_\gamma(p_{\beta,\gamma}g_{\beta,\gamma}).
\tag{9}
\]

At $\beta=0$, the inverse of $I-T_\gamma/2$ is $I+T_\gamma/2$. For small $\beta$, its perturbation has norm $O(|\beta|)$ by (7). An ordinary Neumann series after this exact inverse gives

\[
\boxed{
\sup_{\gamma,|\beta|\leq\beta_0,|q|\leq R_0}
\|g_{\beta,\gamma}(\cdot,q)\|_X\leq C,
\qquad
\|g_{\beta,\gamma}-g_{0,\gamma}\|_X\leq C|\beta|.}
\tag{10}
\]

The bounds are uniform in $q$, and analyticity holds on its fixed disk. Thus the divided-difference bounds needed for the source alternant are uniform in the physical endpoint parameters. No source radius has to shrink with the integration order.

At zero inverse temperature the source has residue $-1$ at $u=q$, so $T_\gamma s_\gamma=-K_\gamma(w-q)$. Hence

\[
g_{0,\gamma}(w,q)
=-\gamma\cot\gamma(w-q)
+\frac\gamma2\cot\gamma(w-q-1)
+\frac\gamma2\cot\gamma(w-q+1).
\tag{11}
\]

Its limit is the previously evaluated kernel

\[
\boxed{
g_{0,0}(w,q)=\frac1{(w-q)((w-q)^2-1)}.}
\tag{12}
\]

In particular (10)–(12) give uniform convergence $g_{\beta,\gamma}\to g_{0,0}$ on the fixed evaluation/source contours as $\beta,\gamma\to0$.

## Extension to the canonical strip

Choose $b>c$ with $b+c<1$, for example $c=1/4$ and $b=1/3$. The region is

\[
\mathcal S_b=\{w:|\operatorname{Re}w|<b\},
\qquad |w|\geq c.
\]

Define the extension by the right side of (3), keeping its integration on $C$. For $w\in\mathcal S_b$ and $u\in C$, the shifted kernel poles stay outside since $b+c<1$. All other zeros of the sine factors also stay outside when $\gamma_0$ is sufficiently small. The driving poles at $w=0,-1$ are outside this exterior region.

The identity $|\sin(x+iy)|^2=\sin^2x+\sinh^2y$ gives a uniform bound for $K_\gamma(w-u)$ on this whole strip and for $d_\gamma(w)$ outside $C$. Subtracting the constant $\log2$ under the contour integral therefore gives

\[
\boxed{
\sup_{w\in\mathcal S_b,\ |w|\geq c}
|v_{\beta,\gamma}(w)|\leq C|\beta|.}
\tag{13}
\]

This extension is holomorphic in the strip outside the disk. It has no zeros of $1+\mathfrak a$ there, and the branch of $\log(1+\mathfrak a)$ remains the one close to $\log2$. The same construction with (9) extends the source kernel, with no exterior source poles.

For each fixed $\gamma>0$, as $|\operatorname{Im}w|\to\infty$,

\[
v_{\beta,\gamma}(w)+\beta h_*=O(e^{-2\gamma|\operatorname{Im}w|}),
\qquad
g_{\beta,\gamma}(w,q)=O(e^{-2\gamma|\operatorname{Im}w|}),
\tag{14}
\]

with constants allowed to depend on that fixed $\gamma$. This is enough for closing the canonical strip at its two ends before its contraction to $C$. Under $\lambda=-i\gamma w$, those are the two real ends of the massless canonical contour. The compact estimates (7) and (10), which are used for endpoint dominated convergence, are uniform in $\gamma$; no uniform end-decay rate as $\gamma\to0$ is required.

Contour deformation of (3) and (9) now recovers the canonical auxiliary equations for this constructed branch. Conversely, a physical canonical branch that is sufficiently close to zero on the compact circle and has the same exterior analyticity must agree with this branch by the contraction uniqueness.

## Physical scope

The lemma supplies three pieces needed by the all-order determinant estimate: a bounded occupation factor, a common analytic source disk for both source families, and exterior zero exclusion permitting contour contraction. The shifted source columns in Sakai's formula use $G(\omega,\zeta-\eta)$ times a column-only factor, so their common alternant structure is preserved at nonzero inverse temperature.

It remains necessary to identify the small branch with the dominant thermal quantum-transfer-matrix branch in a regime covered by a primary theorem. That is a physical branch-selection statement, not a consequence of local fixed-point uniqueness alone. Once that input is supplied, the compact estimates can be used before taking the high-temperature and isotropic endpoints. The local construction itself gives no KPZ-scale estimate and no rate uniform in a diverging physical time.

The [thermal branch note](thermal-annulus-branch.md) provides that physical input in the massless regime, and [the physical rational-source theorem](physical-rational-source.md) combines it with a uniform all-order bound. These estimates are thereby used before the two endpoint limits; the stationary profile remains a separate asymptotic problem.
