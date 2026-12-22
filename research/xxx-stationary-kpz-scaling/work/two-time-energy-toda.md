# A two-time Toda identity for the bond energy

Date: 2026-11-01. Status: exact local hierarchy identity and conditional transversality law, not independently reviewed. No numerical computation was performed.

The two commuting selected spin flows induce a two-dimensional Toda equation for their common bond energy. The same energy has an explicit conditional gradient in the two time directions: after division by the singular bond-current magnitude, it is the difference of two independent planar Cauchy variables. This supplies quantitative local transversality while retaining the exterior spins.

The second time derivatives in the Toda equation are not integrable equilibrium observables. The statement below is a classical finite-ring identity and a local differential identity for the selected infinite hierarchy. It is not an asserted Hilbert-space generator equation or an estimate for the negative fractional radial norm needed by current smoothing.

## Complex hierarchy direction

Use the selected $\kappa A$ and $\kappa B$ clocks of [the twist hierarchy](twist-hierarchy.md), and denote their generators here by $\mathsf A,\mathsf B$. In the compatible Hasimoto phase gauge,

\[
\mathsf A\alpha_j
=-\frac{i\kappa}{2}
\left[(1+|\alpha_j|^2)(\alpha_{j+1}+\alpha_{j-1})-2\alpha_j\right],
\]

\[
\mathsf B\alpha_j
=\frac\kappa2(1+|\alpha_j|^2)(\alpha_{j-1}-\alpha_{j+1}).
\tag{1}
\]

The uniform frame phase has no effect on the bond energies or on the identities below. Put

\[
\mathsf D_+=\mathsf B+i\mathsf A,
\qquad \mathsf D_-=\mathsf B-i\mathsf A.
\]

The two neighbor directions separate exactly:

\[
\boxed{
\mathsf D_+\alpha_j
=\kappa(1+|\alpha_j|^2)\alpha_{j-1}-\kappa\alpha_j,
\qquad
\mathsf D_-\alpha_j
=-\kappa(1+|\alpha_j|^2)\alpha_{j+1}+\kappa\alpha_j.
}
\tag{2}
\]

Complex conjugation interchanges $\mathsf D_+$ and $\mathsf D_-$ when acting on conjugate coordinates. Write

\[
e_j=\log(1+|\alpha_j|^2)
=-\log\frac{1+n_j\cdot n_{j+1}}2,
\qquad r_j=|\alpha_j|^2=e^{e_j}-1.
\tag{3}
\]

The gauge terms in (2) cancel in the first energy derivative:

\[
\boxed{
\mathsf D_+e_j
=\kappa(\alpha_{j-1}\overline\alpha_j
-\alpha_j\overline\alpha_{j+1}),
\qquad
\mathsf D_-e_j
=\kappa(\alpha_j\overline\alpha_{j-1}
-\alpha_{j+1}\overline\alpha_j).
}
\tag{4}
\]

Apply $\mathsf D_-$ to the first expression. Its first product contributes $\kappa^2(r_{j-1}-r_j)$, and its second product contributes $\kappa^2(r_{j+1}-r_j)$; the quartic terms cancel. Since the two time fields commute,

\[
\boxed{
(\mathsf A^2+\mathsf B^2)e_j
=\kappa^2(r_{j-1}+r_{j+1}-2r_j)
=\kappa^2(e^{e_{j-1}}+e^{e_{j+1}}-2e^{e_j}).
}
\tag{5}
\]

On every finite ring, the common conserved logarithmic energy bounds all bond denominators away from zero under both times. Hence its smooth commuting two-time solution obeys

\[
(\partial_t^2+\partial_s^2)e_j(t,s)
=\kappa^2(e^{e_{j-1}(t,s)}+e^{e_{j+1}(t,s)}-2e^{e_j(t,s)}).
\tag{6}
\]

For the selected infinite hierarchy, (5) is an identity of local rational differential expressions on the nonsingular configuration set and of the separate second derivatives at each fixed sampled state. It does not require asserting a globally smooth random solution over the entire two-dimensional time plane.

## Conditional two-time gradient

The first derivatives have a useful description without complex spin frames. Keep the bond $p=n_j$, $q=n_{j+1}$ fixed, and put

\[
x=p\cdot q,\quad d=1+x,\quad
g=\frac{p\times q}{d},\quad \beta=|g|.
\]

Let the exterior tangent vectors be

\[
u_L=\frac{n_{j-1}-(n_{j-1}\cdot p)p}{1+n_{j-1}\cdot p},
\qquad
u_R=\frac{n_{j+2}-(q\cdot n_{j+2})q}{1+q\cdot n_{j+2}}.
\tag{7}
\]

Direct differentiation of $e_j=-\log(d/2)$ gives

\[
\mathsf A e_j=\kappa g\cdot(u_L-u_R),
\qquad
\mathsf B e_j=\frac\kappa d(p\cdot u_R-q\cdot u_L).
\tag{8}
\]

The internal bond terms cancel in both expressions. For a noncollinear retained pair define

\[
k=\frac{p\times q}{|p\times q|},\qquad
h_p=\frac{q-xp}{\sqrt{1-x^2}},\qquad
h_q=\frac{p-xq}{\sqrt{1-x^2}}.
\]

Write $u_L=L_1h_p+L_2k$ and $u_R=R_1h_q+R_2k$, and put $\zeta_L=L_1+iL_2$, $\zeta_R=R_1+iR_2$. Conditional on the retained pair, these two variables are independent with density

\[
p(z)\,d^2z=\frac{d^2z}{\pi(1+|z|^2)^2}.
\tag{9}
\]

This follows from the stereographic tangent map of each independent uniform exterior spin. Its law does not depend on the retained pair. Since $\sqrt{1-x^2}/d=\beta$, equations (8) reduce to

\[
\boxed{
\mathsf B e_j+i\mathsf A e_j
=\kappa\beta\,\overline{Z},
\qquad Z=\zeta_R-\zeta_L.
}
\tag{10}
\]

Thus the conditional joint gradient is isotropic in its two time components, with the exact scale $\kappa\beta$. This local conditional identity is distinct from the global joint spectral isotropy in [the invariant-sector note](twist-invariant-spectrum.md).

## Quantitative transversality

The density of $Z$ is $q=p*p$, using the evenness of $p$. At zero,

\[
q(0)=\int_{\mathbb C}p(z)^2\,d^2z=\frac1{3\pi}.
\]

The density is smooth and radial near zero, with $q(z)=q(0)+O(|z|^2)$. Consequently

\[
\boxed{
\mathbb P(|Z|<\epsilon)
=\frac{\epsilon^2}{3}+O(\epsilon^4),
\qquad \epsilon\downarrow0,
}
\tag{11}
\]

\[
\boxed{
\mathbb E|Z|^{-p}<\infty\quad(0<p<2),
\qquad
\mathbb E|Z|^{-p}=\infty\quad(p\geq2).
}
\tag{12}
\]

The positive moments are finite precisely for $p<2$ as well, from the planar Cauchy tails. In particular, for $0<p<2$,

\[
\mathbb E\left[
\left.\frac{\beta^p}
{[(\mathsf A e_j)^2+(\mathsf B e_j)^2]^{p/2}}
\right|p,q\right]
=\kappa^{-p}\mathbb E|Z|^{-p}.
\tag{13}
\]

For a differentiable scalar function $F$, whenever either side is finite,

\[
\boxed{
\mathbb E\left[
\bigl((\mathsf AF(e_j))^2+(\mathsf BF(e_j))^2\bigr)^{p/2}\right]
=\kappa^p\mathbb E\bigl[\beta^p|F'(e_j)|^p\bigr]
\mathbb E|Z|^p,
\quad 0<p<2.
}
\tag{14}
\]

This is an evaluated conditional nondegeneracy statement, not an independence assertion about the time process $Z(t,s)$.

## Integrability boundary and use

At equilibrium $e_j$ is exponential with mean one, so $\mathbb E e^{e_j}=\infty$. The right side of (5) is not an $L^1$ vector: independent neighboring positive heavy-tailed terms do not make their signed difference integrable. Its expectation must not be interpreted as a cancellation of finite numbers. Likewise, (10) has an infinite second moment for any nonconstant smooth $F(e_j)$ whose derivative is nonzero on a set of positive probability, since $\mathbb E|Z|^2=\infty$.

This is consistent with the adopted [finite-cylinder domain obstruction](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/linear-current-gauge.md): smooth finite cylinders do not form a nontrivial $L^2$ generator core at the critical iid state. Equation (5) must be regularized in time, interpreted on suitable form domains, or used in a localized classical argument before taking expectations.

The Toda identity exposes a concrete relation between the radial two-time operator $-\mathsf A^2-\mathsf B^2$ and spatial differences of the exponential bond energy. The transversality law specifies the exterior variables in that relation and their inverse-moment threshold. Neither result yet bounds the scalar negative half-order norm needed to regularize $|g_j|$, or the matrix-valued response needed for the physical current. Moving $Z^{-1}$ through a temporal resolvent would introduce uncontrolled commutators. The long-time spin profile remains unresolved.
