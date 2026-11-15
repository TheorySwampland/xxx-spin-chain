# The antipodal residue of a local chiral current gauge

Date: 2026-11-15. Status: exact static gauge obstruction, not independently reviewed. No numerical computation was performed.

A smooth finite-range density gauge cannot lower the leading logarithmic spatial susceptibility of the instantaneous Ishimori current. After the same radial cutoff is applied to the current and to each chiral bond field, the coefficient is the original current coefficient plus a nonnegative Dirichlet energy on the antipodal sphere. This statement includes all spatial cross terms. It identifies a limitation of canceling the boundary forces in [the local passage gauge](passage-seam-gauge.md) by a fixed smooth translation-covariant cylinder correction. It does not obstruct temporal regularization or a cutoff-dependent sequence of singular or nonlocal corrections.

## Bond field

Let the spins be independent and uniform on $S^2$, and write

\[
u_j=\frac{1+n_j\cdot n_{j+1}}2,
\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

The chiral generator with clock $\kappa$ is $B=\kappa\sum_jL_j$, where the individual tangent bond field is

\[
L_jF=(n_j-a_j)\cdot D_jF+(a_j-n_{j+1})\cdot D_{j+1}F
=(D_{j+1}F-D_jF)a_j.
\tag{2}
\]

The derivatives in the last expression are tangential. The two radial terms in the first expression therefore drop from the action on $F$; they are retained there to display a tangent vector field.

Each $L_j$ preserves product area, $u_j$, and the entire vector $g_j$:

\[
\operatorname{div}L_j=0,\qquad L_ju_j=0,\qquad L_jg_j=0.
\tag{3}
\]

For the divergence, $a_j-n_j$ is the spherical gradient in $n_j$ of $\log(1+n_j\cdot n_{j+1})$, whose spherical Laplacian equals $-1$ away from the antipode. The two endpoint divergences in (2) are consequently $+1$ and $-1$. The other two identities follow by differentiating the dot product and cross product using (2). Since $u_j$ is constant along the bond field, integration by parts remains valid on $u_j\geq\epsilon$, with no flux across its boundary.

In particular, for every smooth cylinder $F$,

\[
\boxed{
\mathbb E\big[\mathbf1_{\{u_j\geq\epsilon\}}g_j^zL_jF\big]=0,
\qquad
\mathbb E\big[\mathbf1_{\{u_j\geq\epsilon\}}L_jF\big]=0.
}
\tag{4}
\]

The first identity says that the singular current is orthogonal to the range of its own bond field. It is stronger than an asymptotic cancellation of the leading coefficient.

## Translation-covariant density gauge

Fix a real $C^2$ cylinder density $h$, with finite support, and put $h_j=T^jh$. Its formal extensive sum $H=\sum_jh_j$ is used only inside a local derivative: $L_iH$ is a finite sum, since $L_i$ kills every translate not depending on either endpoint of bond $i$. Define

\[
b_i=L_iH,\qquad
r_{i,\epsilon}=\mathbf1_{\{u_i\geq\epsilon\}}
\big(g_i^z-\kappa b_i\big).
\tag{5}
\]

These are centered finite-range $L^2$ observables at every $\epsilon>0$, by (4). Their spatial susceptibility is

\[
\|r_\epsilon\|_0^2
=\sum_{d\in\mathbb Z}\mathbb E[r_{0,\epsilon}r_{d,\epsilon}].
\tag{6}
\]

The sum has only finitely many nonzero terms. This is also the susceptibility of the usual density-gauged current

\[
g_0^z\mathbf1_{\{u_0\geq\epsilon\}}-B_\epsilon h_0,
\qquad
B_\epsilon=\kappa\sum_i\mathbf1_{\{u_i\geq\epsilon\}}L_i.
\tag{7}
\]

Indeed their sums over a periodic chain agree exactly. Taking its length to infinity at fixed $\epsilon$, finite-range covariance gives equality of the two susceptibilities. Formula (7) is a static, consistently cut generator expression; no identification with a cutoff dynamical flow is required.

For distinct bonds $i\ne j$, the cross term in (6) is bounded uniformly as $\epsilon\downarrow0$. Smoothness and locality give

\[
|r_{i,\epsilon}|\leq C_h(1+u_i^{-1/2}).
\tag{8}
\]

The product of the right sides for two different bonds is integrable. For neighboring bonds, condition on their shared spin: the two endpoint integrations make the two $u$ variables independent uniform variables on $[0,1]$. For disjoint bonds independence is immediate. Thus

\[
\sum_{d\ne0}\mathbb E[r_{0,\epsilon}r_{d,\epsilon}]=O_h(1).
\tag{9}
\]

This retains the spatial cross terms instead of presuming their cancellation or their positivity.

## Exact logarithmic coefficient

Condition on all spins other than the two endpoints of bond zero. Parametrize the pair by

\[
n_0=n,\qquad
n_1=(2u-1)n+2\sqrt{u(1-u)}e,
\tag{10}
\]

where $n$ is uniform on the sphere, $e$ is uniform on the unit tangent circle at $n$, and $u$ is uniform on $[0,1]$. The corresponding bond fields are

\[
a_0=n+\sqrt{\frac{1-u}{u}}e,
\qquad
g_0=\sqrt{\frac{1-u}{u}}\,n\times e.
\tag{11}
\]

Let $f(n;\omega)$ be the restriction of the finite part of $H$ meeting the two endpoints to $n_0=n$, $n_1=-n$, with the remaining local environment denoted by $\omega$. Adding any term independent of the two endpoints does not change its spherical gradient. The chain rule gives

\[
\nabla_nf=D_0H-D_1H
\quad\text{on the antipodal pair}.
\]

Consequently, uniformly in the local environment,

\[
b_0=-u^{-1/2}e\cdot\nabla_nf+O_h(1),
\qquad u\downarrow0.
\tag{12}
\]

The $O_h(1)$ remainder follows from the bounded second derivatives of the fixed cylinder density. Averaging the tangent direction gives $\mathbb E_e|e\cdot v|^2=|v|^2/2$. Hence

\[
\mathbb E[\mathbf1_{\{u_0\geq\epsilon\}}b_0^2]
=\frac12\mathcal E_h\log(1/\epsilon)+O_h(1),
\quad
\mathcal E_h=\mathbb E_{\omega,n}|\nabla_nf(n;\omega)|^2.
\tag{13}
\]

For the current, rotational invariance and (11) give exactly

\[
\mathbb E[\mathbf1_{\{u_0\geq\epsilon\}}(g_0^z)^2]
=\frac13[\log(1/\epsilon)-1+\epsilon].
\tag{14}
\]

The mixed term in the square of (5) vanishes exactly by (4). Combining (9), (13), and (14) proves

\[
\boxed{
\|g_0^z\mathbf1_{\{u_0\geq\epsilon\}}-B_\epsilon h_0\|_0^2
=\left(\frac13+\frac{\kappa^2}{2}\mathcal E_h\right)
\log(1/\epsilon)+O_h(1).
}
\tag{15}
\]

For a vector density gauge, summing the three Cartesian component norms replaces $1/3$ by $1$ and replaces $\mathcal E_h$ by the sum of the three antipodal Dirichlet energies.

There is a geometric interpretation of the nonnegative correction. The current coefficient on the antipodal sphere is $e_z\times n$, a divergence-free rotation field. The singular part of a smooth scalar primitive is a spherical gradient. Their $L^2(S^2)$ pairing vanishes. Thus the transverse current coefficient cannot be canceled by a globally smooth scalar primitive, even after translating and summing the density.

## Consequence for the passage route

For any fixed smooth finite-range $h$, the leading susceptibility divergence in (15) is at least the original $\frac13\log(1/\epsilon)$. Spatial summation therefore does not repair the instantaneous domain obstruction by itself. A local passage primitive can move part of a shell into its seam, but its remaining singular boundary force cannot be discarded merely because all translated primitives are summed.

The remainder in (15) depends on the fixed density and its derivatives. The theorem does not provide a uniform lower bound for a sequence $h_\epsilon$ with growing range or growing derivatives; in particular it does not exclude the cutoff-dependent passage construction. It also says nothing negative about the actual time-integrated boundary force, for which endpoint differences of bounded primitives remain square integrable. The positive short-window transfer and the power-current theorem are unchanged.

The additional conclusion is specific: any successful cancellation through this route must use temporal dynamics, a nonlocal limit, or a controlled cutoff-dependent seam construction. A fixed smooth finite-range extensive primitive has the exact residue (15).
