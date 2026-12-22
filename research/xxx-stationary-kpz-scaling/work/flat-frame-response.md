# A flat spin frame and its positive averaged current response

Date: 2026-11-01. Status: analytic commuting frame extension and positive spectral estimate, not independently reviewed. No numerical computation was performed.

The temporal rotation in the spatial twist can be retained in an actual commuting skew-product flow. At every real spectral label, the two time directions have a flat $\mathrm{SU}(2)$ connection. After adding a Haar frame and a Cauchy-distributed label, the extended twist rotates the two times exactly on the diagonal-rotation quotient. A body-frame spin source then has a radial joint spectral measure and an actual positive perpendicular-flow smoothing estimate.

This gives a Wilson-line-dressed regularization of the physical point current whose squared $L^2$ norm is $O(z)$ as the Abel frequency $z$ tends to zero. The corresponding ordinary-current gauge retains an explicit singular frame remainder. The physical unframed source is the zero-mass label section at infinity; the averaged estimate alone does not supply its current-response bound. The subsequent [spatial frame corrector](frame-corrector-mixing.md) does control that label trace for bounded sources and gives an actual physical weak long-time limit, while leaving the singular current remainder open.

The preceding attempt's [spin cusp and generator-domain results](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/output/report.md#exact-classical-short-time-cusp) are used with their stated scope. In particular, bounded physical spin packets have finite fractional temporal moments below order two, while their ordinary $L^2$ generator norm is infinite. No finite-cylinder $L^2$ core is assumed below.

## The flat pair of temporal connections

Use the unit-clock selected commuting fields of [the twist hierarchy](twist-hierarchy.md). At the reference bond write

\[
p=n_{-1},\qquad q=n_0,\qquad d=1+p\cdot q,
\qquad Q=\frac{p+q}{d},\qquad G=\frac{p\times q}{d}.
\tag{1}
\]

For a real parameter $\lambda$, set

\[
\boxed{
C_A(\lambda)=i a_\lambda\cdot\sigma,
\quad a_\lambda=\frac{Q-\lambda G}{1+\lambda^2},
\qquad
C_B(\lambda)=i b_\lambda\cdot\sigma,
\quad b_\lambda=\frac{\lambda Q+G}{1+\lambda^2}.
}
\tag{2}
\]

The first connection is the established unitary-axis time Lax matrix. The second gives the chiral time direction. Both satisfy spatial zero curvature for $L_\lambda(n)=\lambda I-i n\cdot\sigma$:

\[
A L_\lambda(n_j)=C_{A,j+1}L_\lambda(n_j)-L_\lambda(n_j)C_{A,j},
\]

\[
B L_\lambda(n_j)=C_{B,j+1}L_\lambda(n_j)-L_\lambda(n_j)C_{B,j}.
\tag{3}
\]

For the second identity, use $Q_j\cdot n_j=Q_{j+1}\cdot n_j=1$. The scalar part vanishes. The terms linear in $\lambda$ cancel by $Q_{j+1}\times n_j=-G_{j+1}$ and $n_j\times Q_j=-G_j$, and the remaining vector part is $-i(Bn_j)\cdot\sigma$.

The connection is also flat in the two time directions:

\[
\boxed{A C_B-B C_A+[C_B,C_A]=0.}
\tag{4}
\]

Indeed the local Ward identities are

\[
\boxed{AQ+BG=0,\qquad AG-BQ+2Q\times G=0.}
\tag{5}
\]

The first follows from commutation and continuity, with the centered local constant removed. Both can be verified directly at the reference bond. One convenient calculation writes $r=p\times q$, $c=p\cdot q$, and expresses the adjacent currents as

\[
Q_-=(1-\beta c)p+\beta q+\gamma r,
\qquad
Q_+=\delta p+(1-\delta c)q+\zeta r.
\]

The coefficients encode the two outer spins; the two displayed scalar constraints are $Q_-\cdot p=Q_+\cdot q=1$. Differentiation gives

\[
AQ=-BG
=\frac{(\beta-\delta)r+(\gamma+\zeta c)p-(\zeta+\gamma c)q}{d},
\]

\[
AG-BQ=\frac{2(q-p)}d=-2Q\times G.
\]

These identities extend by continuity across $p=q$. Substituting (5) into (2) proves (4).

## An actual commuting frame extension

The pointwise flatness can be promoted to selected global groups through commuting finite transformations. Let $z_0=h+i\eta$ be any positive carrier label and $M_0(z_0;n)$ its cut direction. Lift its Bäcklund map by the normalized Darboux matrix evaluated at the real spectral point $-\lambda$:

\[
U_{z_0}^{\lambda}(n)
=\frac{(\lambda+h)I-i\eta M_0(z_0;n)\cdot\sigma}
{\sqrt{(\lambda+h)^2+\eta^2}},
\]

\[
(n,V)\longmapsto
(\mathcal B_{z_0}n,U_{z_0}^{\lambda}(n)V).
\tag{6}
\]

The physical state space may use an $\mathrm{SO}(3)$ frame, so the immaterial spinor signs at the compactified real label are identified. The spinor expression in (6) is convenient for the algebra. Conditional on the spin configuration, multiplication preserves Haar frame measure; the full lift preserves the product of iid spin measure and Haar measure.

Exact Darboux refactorization implies the frame cocycle identity

\[
U_z^{\lambda}(\mathcal B_w n)U_w^{\lambda}(n)
=U_w^{\lambda}(\mathcal B_z n)U_z^{\lambda}(n),
\tag{7}
\]

with the same harmless central sign on both sides. Thus these lifted transformations commute. Centering the horizontal curve at the base label gives the frame tangent $C_A$; centering the radial curve gives $-C_B$. For example, at the predecessor spin $p$ the base factor is $(\lambda I-ip\cdot\sigma)/\sqrt{1+\lambda^2}$. Differentiating the carrier with horizontal tangent $G$ gives

\[
\frac{(I-iG\cdot\sigma)(\lambda I+ip\cdot\sigma)-\lambda I}{1+\lambda^2}
=C_A.
\]

The radial tangent uses $p+v=Q$, with $v=[q-(p\cdot q)p]/d$, and gives $-C_B$.

These derivatives exist in every $L^p$, $1<p<2$, by the carrier tangent bounds and the integrability of $d^{-p/2}$. Smooth bounded spin/frame cylinders, enlarged by the commuting maps, form a dense invariant differentiability algebra. The [commuting-isometry construction](regularized-rapidity-flow.md#a-commuting-isometry-lemma) therefore gives actual commuting measure-preserving lifted groups. Along their coordinate paths the frame satisfies

\[
\partial_t V=C_A(\lambda;n(t,s))V,
\qquad
\partial_s V=C_B(\lambda;n(t,s))V.
\tag{8}
\]

This construction avoids assuming a global smooth two-time solution from formal flatness alone.

On vector observables $F(n)\in L^2(\mu;\mathbb C^3)$, the induced body-frame generators are

\[
\boxed{
\mathsf A_\lambda F=AF+2a_\lambda\times F,
\qquad
\mathsf B_\lambda F=BF+2b_\lambda\times F.
}
\tag{9}
\]

Their selected groups are unitary and commute. They are Wilson-line propagators: for example

\[
\mathscr U_{A,\lambda}(t)F(n)
=\operatorname{Ad}(V_{A,\lambda}(t;n)^\dagger)
F(\Phi_A(t)n),\qquad V_{A,\lambda}(0)=I.
\tag{10}
\]

At $\lambda=\infty$, both connection vectors vanish and these are the original unframed groups. The flat label-dependent pair (9) is different from the fixed central pair $A+Q\times$, $B+G\times$, whose nonzero curvature is retained in the intrinsic vector-frame construction.

## Planar rotations after retaining the spectral label

Give the label the probability law

\[
\nu(d\lambda)=\frac{d\lambda}{\pi(1+\lambda^2)}.
\tag{11}
\]

Equivalently, $\lambda=\cot(\vartheta/2)$ has uniform angle $\vartheta\in[0,2\pi)$. For a spatial twist angle $\phi$, put $c=\cos(\phi/2)$, $s=\sin(\phi/2)$ and transform the extended state by

\[
\boxed{
(n,V,\lambda)\longmapsto
\left(D_\phi n,V,\frac{c\lambda+s}{c-s\lambda}\right).
}
\tag{12}
\]

The label angle becomes $\vartheta-\phi$, and (11) is invariant. The iid spin and Haar frame laws are also preserved.

The quotient now used is by simultaneous global rotation of both the spin configuration and the frame. On that quotient, (12) rotates the two commuting lifted time directions exactly. The connection algebra making this precise is, with $L=\cot(\phi/2)$ and $\lambda'=(c\lambda+s)/(c-s\lambda)$,

\[
\boxed{
\begin{aligned}
C_A(\lambda)-C_A(L)
&=\cos\phi\, C_A(\lambda')+\sin\phi\, C_B(\lambda'),\\
C_B(\lambda)-C_B(L)
&=-\sin\phi\, C_A(\lambda')+\cos\phi\, C_B(\lambda').
\end{aligned}}
\tag{13}
\]

The anchor spins $n_{-1},n_0$, and hence $Q,G$, are fixed by $D_\phi$. The transformed spin path acquires precisely the common rotation $C_A(L)$ or $C_B(L)$, and the transformed frame acquires the same rotation. They cancel on the diagonal-rotation quotient. Thus no frame has been omitted in obtaining its planar spectral symmetry.

The anchor body-spin difference

\[
\mathcal F(n,V,\lambda)
=\sqrt3\,e_3\cdot\operatorname{Ad}(V^\dagger)(n_0-n_{-1})
\tag{14}
\]

is fixed by (12) and is invariant under the diagonal global rotation. Its joint spectral measure for the lifted generators is therefore radial, exactly as in [the invariant-sector spectral theorem](twist-invariant-spectrum.md).

There is also a spatially extended fixed source. For each site, set

\[
\mathcal X_j(n,V,\lambda)
=\sqrt3\,e_3\cdot\operatorname{Ad}(V^\dagger)
(D_\vartheta n)_j,
\qquad \lambda=\cot(\vartheta/2).
\tag{15}
\]

Since $D_{\vartheta-\phi}D_\phi=D_\vartheta$, every $\mathcal X_j$ is fixed by the extended twist. At fixed $\lambda$, its covariance under the lifted $A,B$ times equals the ordinary spin covariance under the mixed time direction rotated by $\vartheta$. This follows from the exact rotating-frame identification in the hierarchy note and invariance of the iid state under $D_\vartheta$.

At the section $\lambda=\infty$, equation (15) is the ordinary body spin with a constant frame. Haar averaging gives the original normalized physical spin covariance. At finite $\lambda$, an untransformed spin source instead has the explicit Wilson-line insertion

\[
3\,\mathbb E_{n,V}
\left[(\operatorname{Ad}(V^\dagger)n_j)^z
(\operatorname{Ad}(V(t)^\dagger)n_0(t))^z\right]
=\mathbb E_n[n_j\cdot\operatorname{Ad}(V_{A,\lambda}(t;n)^\dagger)n_0(t)].
\tag{16}
\]

The right side equals the unframed covariance only at the vanishing-connection section or after a separately justified removal of the Wilson line.

## A positive covariant Laplacian matrix element

Let $\widehat H_A,\widehat H_B$ be the commuting self-adjoint generators of the lifted groups on the diagonal-rotation quotient. Their joint functional calculus defines the positive covariant radial operator

\[
\widehat\Delta=\widehat H_A^2+\widehat H_B^2.
\]

For a fixed source such as (14), or a finite packet of (15), let $\eta_{\mathcal F}$ be its joint radial spectral measure. Then

\[
\boxed{
\langle\mathcal F,(z-i\widehat H_A)^{-1}\mathcal F\rangle
=\int\frac{\eta_{\mathcal F}(dr)}{\sqrt{z^2+r^2}}
=\langle\mathcal F,(z^2+\widehat\Delta)^{-1/2}\mathcal F\rangle.
}
\tag{17}
\]

This is an actual source matrix element in the extended probability space. The label average is part of its definition. It is not an identity for the physical fixed-label resolvent.

The first radial moment is finite for (14). Its bounded source and uniform $L^{3/2}$ connection derivative give a squared temporal increment of order at most $|t|^{3/2}$ near zero, sufficient for the first absolute frequency moment. Equivalently, one can use the preceding physical-spin cusp result and the explicit uniformly integrable frame derivative. The same conclusion holds for finite packets of (15).

Consequently the positive perpendicular smoothing formula is

\[
\boxed{
\left\|z(z-\widehat{\mathsf B})^{-1}
\widehat{\mathsf A}\mathcal F\right\|_2^2
=z\int[\sqrt{z^2+r^2}-z],\eta_{\mathcal F}(dr)
\leq z\int r\,\eta_{\mathcal F}(dr).
}
\tag{18}
\]

Here $\widehat{\mathsf A}=i\widehat H_A$ and $\widehat{\mathsf B}=i\widehat H_B$. The derivative may fail to be an $L^2$ vector; the left side is defined by the joint multiplier and agrees with its $L^p$ Abel integral for $p<2$, by joint Gaussian spectral mollification. The same domain argument as in the invariant-sector theorem applies because the lifted groups commute.

For normalized smooth compact spin packets of length $N$, the first radial moment also has the upper bound

\[
\boxed{\int r\,\eta_N(dr)\leq C_f\frac{\sqrt{\log(e+N)}}N.}
\tag{19}
\]

To obtain it, use the preceding attempt's subquadratic current-field bound for the $A$ part and the same conditional-centered truncation for the $B$ residual in [the chiral Euler source](chiral-euler-source.md). Summation by parts gives, uniformly in the mixed angle,

\[
\| (\cos\vartheta A+\sin\vartheta B)Z_N(f)\|_{3/2}
\leq C_f\frac{\sqrt{\log(e+N)}}N.
\]

The product-state packet has uniformly bounded sixth moment. Interpolating the time increment between $L^{3/2}$ and $L^6$ gives a squared $L^2$ modulus bounded by $C\min\{1,(a_N|t|)^{4/3}\}$, where $a_N=\sqrt{\log(e+N)}/N$. Its frequency-tail integral bounds the first moment by $Ca_N$, proving (19). Combining (18) and (19) gives an actual momentum-sensitive, but label-averaged, positive derivative estimate of order $z\sqrt{\log N}/N$. It remains too weak at the KPZ frequency $z\asymp N^{-3/2}$.

## A dressed regularization of the point spin current

Return to the vector Hilbert space and put $F=n_0-n_{-1}$. In the angle coordinate,

\[
\mathsf A_\lambda=A+M_A(\vartheta),
\qquad
M_A(\vartheta)F=
[(1-\cos\vartheta)Q-\sin\vartheta G]\times F.
\tag{20}
\]

The anchor identity $Q\times(n_0-n_{-1})=2G$ implies the exact angular source formula

\[
\boxed{
G=-\int_0^{2\pi}\cos\vartheta\,
\mathsf A_{\cot(\vartheta/2)}F\,\frac{d\vartheta}{2\pi}.
}
\tag{21}
\]

The physical $AF$ term averages to zero. Define

\[
Y_{z,\vartheta}
=z(z-\mathsf B_{\cot(\vartheta/2)})^{-1}
\mathsf A_{\cot(\vartheta/2)}F,
\]

\[
\boxed{
\mathcal G_z=-\int_0^{2\pi}\cos\vartheta\,
Y_{z,\vartheta}\,\frac{d\vartheta}{2\pi}.
}
\tag{22}
\]

Haar-frame integration identifies the average of the squared vector norms with the extended scalar norm in (18). Thus Cauchy–Schwarz gives

\[
\boxed{
\mathcal G_z\in L^2(\mu;\mathbb R^3),
\qquad \|\mathcal G_z\|_2^2\leq C z.
}
\tag{23}
\]

This is an actual vector observable of the physical spin configuration: the Wilson line is a measurable functional of its selected path, and the angular average is taken after that functional is constructed. Moreover $\mathcal G_z\to G$ in $L^p$, $1<p<2$, as $z\to\infty$, by strong continuity of the covariant groups, (21), and the uniform fractional derivative bound. It is a genuine regularization of the current, although it is not the ordinary $B$-Abel average of $G$.

The exact ordinary-current gauge keeps the missing frame term visible. Let

\[
X_{z,\vartheta}
=z(z-\mathsf B_{\cot(\vartheta/2)})^{-1}F,
\quad
\beta_z=\int\cos\vartheta\,X_{z,\vartheta}\,\frac{d\vartheta}{2\pi},
\]

\[
E_z=\int\cos\vartheta\,
M_A(\vartheta)(X_{z,\vartheta}-F)\,\frac{d\vartheta}{2\pi}.
\tag{24}
\]

The flat generators commute, so $Y_{z,\vartheta}=\mathsf A_\lambda X_{z,\vartheta}$. Splitting that generator using (20) and using (21) gives

\[
\boxed{G=\mathcal G_z+A\beta_z+E_z.}
\tag{25}
\]

The primitive $\beta_z$ is bounded uniformly in $z$ because the covariant group only rotates the bounded source $F$. The frame remainder belongs to every $L^p$, $p<2$, by the same boundedness and the current tail. The identity is valid in those spaces. The bounded covariant resolvent vector lies in the ordinary $A$ domain there: its covariant derivative and the multiplication term in (20) are both $L^p$, and the frame variation formula subtracts the latter. Closedness then justifies the angular integration.

No vanishing $L^2$ bound on $E_z$ is proved. Equation (25) is therefore not a solution of the physical current-response problem. The positive estimate (23) controls one part of a specified nonlocal gauge, and the singular connection remainder is the explicit remaining term. The preceding attempt's finite-cylinder obstruction does not rule out this nonlocal primitive, but it also supplies no bound on its remainder.

## The fixed-label trace still costs control

The Cauchy measure assigns zero mass to the physical section $\lambda=\infty$, corresponding to $\vartheta=0$. Localize the label to an angular window of width $\epsilon$ with a normalized weight $w_\epsilon$, so $\int|w_\epsilon|^2d\vartheta/(2\pi)=1$ and $\|w_\epsilon\|_\infty^2\leq C/\epsilon$. Positivity and (18) give only

\[
\int |w_\epsilon(\vartheta)|^2
\|Y_{z,\vartheta}\|_2^2\,\frac{d\vartheta}{2\pi}
\leq C\frac z\epsilon.
\tag{26}
\]

Near that section the connection vectors have $L^p$ norm $O(\epsilon)$, uniformly for $1<p<2$. A bounded-source comparison between the covariant and unframed groups, using the frame equation and its unitary norm, is consequently small on the Abel time $z^{-1}$ under the sufficient condition $\epsilon/z\to0$. The estimate (26), by itself, tends to zero under the opposite sufficient condition $z/\epsilon\to0$. These two available bounds have no common window.

This is a limitation of the absolute-velocity frame estimate, not a proof that a fixed-label bound is impossible. The [ordered spatial frame corrector](frame-corrector-mixing.md) subsequently improves frame displacement to order $\epsilon\sqrt T\log(T)^{1/4}+\epsilon^2T$ in fractional norm. It opens the window $\epsilon=z^\alpha$, $1/2<\alpha<1$, for bounded-source label removal, proves equality of the actual $A$ and $B$ invariant projections, and yields their physical weak long-time limit. The derivation keeps the full ordered Wilson line. It does not directly bound the ordinary filtered singular current: the explicit $E_z$ term in (25) still requires positive control.
