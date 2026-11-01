# The vector frame operator and its positive transverse response

Date: 2026-11-01. Status: exact rank-one spin-sector reduction and bounded-cutoff Schur formula, not independently reviewed. No numerical computation was performed.

The physical vector sector can be represented exactly by three globally rotation-invariant components in the frame of one adjacent spin pair. Its time generators are scalar quotient generators plus explicit antisymmetric matrix connections. The chiral current points along the axis of the pair's internal chiral rotation, so that rotation does not regularize the current. The remaining coupling to the other two frame components is an explicit exterior-spin response.

This gives a positive Schur operator for the ordinary chiral-filtered current, retaining the temporal frame. It also identifies the curvature that prevents the scalar twist-isotropy theorem from applying directly to vector observables. No estimate closing that positive Schur response at the KPZ frequency is proved here.

## An exact three-component representation

Use the selected commuting generators $\mathsf A,\mathsf B$ with common clock $\kappa>0$, as in [the current-gauge construction](commuting-flow-current-gauge.md). At the reference bond put

\[
p=n_{-1},\qquad q=n_0,\qquad x=p\cdot q,\qquad d=1+x,
\]

\[
a=\frac{p+q}{d},\qquad g=\frac{p\times q}{d},
\qquad \alpha=|a|=\sqrt{\frac2d},\qquad
\beta=|g|=\sqrt{\frac{2-d}{d}}.
\tag{1}
\]

Thus $\alpha^2-\beta^2=1$. Except on the probability-zero collinear set, the columns

\[
e_1=\frac a\alpha,\qquad e_2=\frac g\beta,
\qquad e_3=e_1\times e_2
=\frac{p-q}{|p-q|}
\tag{2}
\]

form an oriented orthonormal matrix $E(n)$. Its value on the null exceptional set can be chosen measurably. It is equivariant under a common rotation: $E(Rn)=RE(n)$.

Let $\mathcal H_1$ be the Hilbert space of equivariant vector observables $F(Rn)=RF(n)$, with norm $\mathbb E|F|^2$. Physical spins, currents, and compensated vector sources belong to this representation whenever square integrable. Define

\[
\boxed{\mathcal U F=E^TF.}
\tag{3}
\]

Each component of $\mathcal UF$ is globally rotation invariant. Conversely any three such scalar components give an equivariant vector $F=Ef$. Therefore $\mathcal U$ is unitary from $\mathcal H_1$ onto $\mathcal I\otimes\mathbb C^3$, where $\mathcal I$ is the scalar quotient Hilbert space of [the spectral-isotropy theorem](twist-invariant-spectrum.md). This is a full representation of the spin-one multiplicity space, not a projection that discards orientations. For example,

\[
\mathcal Ua=\alpha\mathbf e_1,
\qquad \mathcal Ug=\beta\mathbf e_2,
\qquad
\mathcal Uq=\frac1\alpha\mathbf e_1-\frac\beta\alpha\mathbf e_3,
\tag{4}
\]

where $\mathbf e_i$ now denotes a fixed coordinate basis. For equivariant $F,G$, rotational invariance gives $3\langle F^z,G^z\rangle=\langle F,G\rangle$.

## Physical matrix connection

For either $\mathsf X=\mathsf A,\mathsf B$, define the body angular velocity by

\[
E^T\mathsf XE=[\Omega_X]_\times,
\qquad [v]_\times w=v\times w.
\]

The actual closed physical generator, conjugated by (3), is

\[
\boxed{
\mathcal D_X=\mathcal U\mathsf X\mathcal U^{-1},
\qquad
\mathcal D_X f=\mathsf X_{\mathcal I}f+\Omega_X\times f
}
\tag{5}
\]

on its appropriate differentiability domain. The first equality defines the closed skew-adjoint operator without a core assumption; the second is its local differential expression. The physical $\mathcal D_A,\mathcal D_B$ commute strongly, since the selected physical groups do.

All connection coefficients can be written with four spins. Set

\[
g_L=\frac{n_{-2}\times p}{1+n_{-2}\cdot p},\qquad
g_R=\frac{q\times n_1}{1+q\cdot n_1},
\]

\[
u_L=p\times g_L,
\qquad u_R=-q\times g_R,
\qquad s_+=|p+q|,\qquad s_-=|p-q|.
\tag{6}
\]

The exact connections separate into an internal pair rotation and exterior terms:

\[
\boxed{
\Omega_A=-\kappa\alpha\mathbf e_1+h_A,
\qquad
\Omega_B=-\kappa\beta\mathbf e_2+h_B,
}
\tag{7}
\]

\[
h_A=\kappa
\begin{pmatrix}
e_2\cdot(g_L+g_R)/s_-\\
-e_1\cdot(g_L+g_R)/s_-\\
e_2\cdot(g_R-g_L)/s_+
\end{pmatrix},
\qquad
h_B=\kappa
\begin{pmatrix}
-e_2\cdot(u_L+u_R)/s_-\\
e_1\cdot(u_L+u_R)/s_-\\
e_2\cdot(u_L-u_R)/s_+
\end{pmatrix}.
\tag{8}
\]

To verify these formulas for a general pair velocity $P=\mathsf Xp$, $Q=\mathsf Xq$, use

\[
\Omega_X=
\begin{pmatrix}
-e_2\cdot(P-Q)/s_-\\
e_1\cdot(P-Q)/s_-\\
e_2\cdot(P+Q)/s_+
\end{pmatrix}.
\tag{9}
\]

The internal Ishimori bond rotates both spins with angular velocity $-\kappa a$; the internal chiral bond rotates them with angular velocity $-\kappa g$. The exterior pair velocities are respectively $(-\kappa g_L,\kappa g_R)$ and $(\kappa u_L,-\kappa u_R)$, giving (7)–(8).

The apparent singularity at a parallel pair in $s_-^{-1}$ belongs to the chosen frame chart. The physical vector formulas are interpreted through (3) and the actual unitary groups, not by dropping that chart term. Conditional exterior-spin moments and the uniform law of $d$ show that every coefficient in (7)–(8) belongs to $L^p$ for $p<2$. Thus the associated finite-dimensional frame equation is integrable along almost every one-parameter stationary trajectory. There is no assertion of an $L^2$ connection.

The source $g$ has only its second body component. Equation (7) consequently gives

\[
\boxed{
\mathcal D_B(\beta\mathbf e_2)
=(\mathsf B_{\mathcal I}\beta)\mathbf e_2
+\beta h_B\times\mathbf e_2.
}
\tag{10}
\]

The large internal rotation has canceled from this column because its axis is precisely $g$. Its orientation response under $B$ is determined entirely by the exterior frame terms. Equation (10) is a local differential identity; the two displayed derivatives need not be square integrable.

## A positive transverse Schur operator

Write $h_B=(h_1,h_2,h_3)$, and separate the current-axis component $s=f_2$ from the two transverse components $v=(f_1,f_3)^T$. Put

\[
C=\begin{pmatrix}-h_3\\h_1\end{pmatrix},
\qquad \omega=h_2-\kappa\beta,
\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Then the physical chiral matrix generator takes the exact block form

\[
\boxed{
\mathcal D_B=
\begin{pmatrix}
\mathsf B_{\mathcal I}&-C^T\\
C&\mathsf B_{\mathcal I}I_2+\omega J
\end{pmatrix}.
}
\tag{11}
\]

In particular the ordinary physical filter $Q_\eta=\eta(\eta-\mathsf B)^{-1}$ applied to $g$ is exactly the matrix response

\[
\mathcal UQ_\eta g
=\eta(\eta-\mathcal D_B)^{-1}(\beta\mathbf e_2),
\tag{12}
\]

initially in $L^p$, $p<2$. No covariantly rotated current has been substituted for it.

Here is a controlled Schur formulation. First truncate the real coefficients $C,\omega$ to bounded ones, preserving the antisymmetric block structure, and replace the source by $\beta_L=\min\{\beta,L\}$. Define

\[
\mathcal D_\perp=\mathsf B_{\mathcal I}I_2+\omega J,
\qquad R_\perp(\eta)=(\eta-\mathcal D_\perp)^{-1}.
\]

This is the actual skew-adjoint transverse generator: its group is scalar $B$ transport followed by a unitary two-dimensional rotation. Eliminating $v$ from the bounded-coefficient resolvent gives

\[
\boxed{
\bigl[\eta-\mathsf B_{\mathcal I}
+C^TR_\perp(\eta)C\bigr]s=\eta\beta_L,
\qquad
v=R_\perp(\eta)Cs.
}
\tag{13}
\]

The retained Schur term is positive in real part:

\[
\boxed{
\operatorname{Re}\langle Cs,R_\perp(\eta)Cs\rangle
=\eta\|R_\perp(\eta)Cs\|_2^2\geq0.
}
\tag{14}
\]

For this solution,

\[
\|s\|_2^2+\|v\|_2^2
=\operatorname{Re}\langle s,\beta_L\rangle.
\tag{15}
\]

These statements do not require the scalar transport to commute with the matrix coefficients. The transverse propagator in (13) retains their actual time dependence.

The coefficient cutoffs have an unambiguous limit. The coefficients in (8) are $L^1$, and their truncated tails tend to zero in $L^1$. Along any fixed stationary time interval the expected integrated coefficient error therefore tends to zero. The finite-dimensional unitary-cocycle Duhamel bound gives strong convergence of the cutoff groups on bounded sources, then on all of $L^2$ by density and unitarity. Their resolvents converge strongly as well. For each fixed $L$, (13) consequently converges to the actual matrix response to $\beta_L\mathbf e_2$. This defines the unbounded-coefficient Schur response through the full resolvent; it does not assume that the three individual unbounded factors in its Schur term have a common naive operator domain.

Finally $\beta_L\mathbf e_2\to\beta\mathbf e_2$ in every $L^p$, $p<2$, so the responses converge there to (12). A uniform Hilbert bound on the cutoff responses would establish $Q_\eta g\in L^2$. Such a bound, and its behavior on the selected filter window, are not proved here. Equations (11)–(14) identify the exact positive exterior memory that must be controlled.

## Twist covariance and vector curvature

The anchor pair $p,q$ is fixed by the spatial twist $D_\theta$, so its frame $E$, and the local vectors $a,g$, are fixed as well. Let $\mathcal R_v$ denote the field that rotates every spin by $v(n)\times n_j$. On equivariant vector observables it acts as multiplication by $[v]_\times$.

The full framed twist equation, rather than its quotient alone, gives the pushforward identity

\[
(D_\theta)_*\mathsf A
=\cos\theta\,\mathsf A+\sin\theta\,\mathsf B
+\kappa\bigl[\sin\theta\,\mathcal R_g
-(1-\cos\theta)\mathcal R_a\bigr].
\tag{16}
\]

The companion identity follows from the circle group law. Consequently the covariant pair

\[
\boxed{
\mathsf A_c=\mathsf A+\kappa\mathcal R_a,
\qquad
\mathsf B_c=\mathsf B+\kappa\mathcal R_g
}
\tag{17}
\]

rotates exactly as a planar pair under the twist. In the frame representation its differential expressions are simply $\mathsf A_{\mathcal I}+h_A\times$ and $\mathsf B_{\mathcal I}+h_B\times$: the internal pair rotations have been removed, while the exterior connection remains.

These covariant one-parameter groups can be defined by the scalar quotient transport and the integrable unitary frame equation, or equivalently by a common rotation added to the original selected flow. The corresponding mixed group uses the known selected mixed base flow and the same finite-dimensional rotation equation. Thus the twist covariance retains the frame; it does not depend on declaring a finite-cylinder Hilbert core.

The price is explicit curvature. Besides the cross-current identity $\mathsf Aa=-\mathsf Bg$ in [the gauge note](commuting-flow-current-gauge.md), direct local differentiation gives

\[
\mathsf Ag-\mathsf Ba=-2\kappa a\times g.
\tag{18}
\]

One can check (18) by splitting the two adjacent exterior contributions: their terms cancel in the difference. The internal bond contributes $-\kappa a\times g$ to $\mathsf Ag$ and $+\kappa a\times g$ to $\mathsf Ba$. For equivariant vectors, $[\mathcal R_a,\mathcal R_g]=\mathcal R_{a\times g}$. Hence the local covariant differential expressions satisfy

\[
\boxed{
[\mathsf A_c,\mathsf B_c]
=-\kappa^2\mathcal R_{a\times g},
\qquad
[\mathcal U\mathsf A_c\mathcal U^{-1},
\mathcal U\mathsf B_c\mathcal U^{-1}]
=-\kappa^2\alpha\beta[\mathbf e_3]_\times.
}
\tag{19}
\]

The curvature acts trivially on globally invariant scalar observables, recovering the commuting pair used in the scalar radial spectral theorem. It acts nontrivially in the physical vector representation. Moreover $\alpha\beta$ is not integrable at the antipodal endpoint. Equation (19) is a local differential identity or a localized classical identity; it is not an unqualified commutator identity on all Hilbert-space domains.

Thus the vector extension of scalar twist covariance gives a curved matrix pair, not two commuting selfadjoint time operators to which the scalar radial argument can be reapplied. The flat spectral-frame construction in [the flat-frame response note](flat-frame-response.md) is a different extension and retains its own frame remainder when compared with the physical generator.

## A positive scalar domination criterion

There is one rigorous comparison that does transfer through the frame. The covariant propagator preserves the pointwise vector length along the scalar base trajectory. Therefore its Abel resolvent satisfies

\[
\left|\eta(\eta-\mathcal D_B)^{-1}f\right|
\leq \eta(\eta-\mathsf B_{\mathcal I})^{-1}|f|
\tag{20}
\]

pointwise whenever the right side is defined. For the physical current source this gives

\[
\|Q_\eta g\|_2^2
\leq\left\|\eta(\eta-\mathsf B_{\mathcal I})^{-1}\beta\right\|_2^2,
\tag{21}
\]

with the possible value $+\infty$. Each $\beta_L=\min\{\beta,L\}$ is a globally invariant twist-fixed scalar source. If $\eta_L^{\rm rad}$ is its actual radial joint spectral measure from [the invariant-sector theorem](twist-invariant-spectrum.md), then

\[
\boxed{
\left\|\eta(\eta-\mathsf B_{\mathcal I})^{-1}\beta\right\|_2^2
=\lim_{L\to\infty}
\eta\int_{[0,\infty)}\frac{\eta_L^{\rm rad}(dr)}{\sqrt{\eta^2+r^2}}.
}
\tag{22}
\]

The limit exists by monotone convergence: the scalar Abel operator is a positive average of measure-preserving maps and $\beta_L\uparrow\beta$. Equations (21)–(22) are a sufficient scalar criterion for actual vector $L^2$ regularization. Radiality alone does not bound the limit uniformly in $L$.

This domination also loses orientation cancellation. Since $\mathbb E\beta=\pi/2$, its right side is at least $\pi^2/4$ for every $\eta>0$ whenever finite. It cannot by itself prove a vanishing $O(\eta)$ vector response. The exact matrix response (13) retains the additional orientation dynamics needed for that question. The [two-time energy identity](two-time-energy-toda.md) supplies a Toda equation and quantitative exterior transversality for the scalar amplitude route, but no bound on (22) is inferred from them.

## Domain and continuation

The adopted [current-spectrum attempt](../input/README.md) proves a sharp finite-packet $t^2\log(1/|t|)$ cusp and excludes nonconstant smooth finite cylinders from the $L^2$ generator domain. The closed physical operators here are defined by unitary conjugacy, and the auxiliary coefficient limits by actual unitary cocycles. The displayed local differential expressions must not be used to install the excluded cylinder core or to discard singular exterior terms.

The productive remaining estimate is now a specified positive matrix response: control (13) uniformly as its coefficient and source cutoffs are removed, then on the filter window that preserves the physical spin in [the commuting-current gauge](commuting-flow-current-gauge.md). The same matrix connection applies to compensated vector packets after the exact unitary map (3). No stationary KPZ profile, full-generator closure, or bound at the $\delta^3$ complementary frequency is established by the present reduction.
