# An antipodal logarithmic cusp in the three-spin resolvent

Date: 2026-11-15. Status: analytic obstruction for the actual open three-spin flow, not independently reviewed. No numerical computation was performed.

The smooth Abel detector of an isolated bond does not remain smooth after adding one interacting bond. For the open three-spin Ishimori chain, the normalized resolvent of any bare spin component fails to belong to angular $H^{1+\epsilon}$ for every $\epsilon>0$ and every fixed positive Abel frequency. A rapidly repeated excursion between the two nearly antipodal bonds produces a logarithmic cusp in the initial configuration. This rules out a general unweighted $H^r$, $r>1$, resolvent estimate for the interacting finite-chain class. It does not prove the corresponding nonregularity for the selected infinite chain.

## Actual three-spin scalar resolvent

Let $n,m,p\in S^2$ evolve under

\[
\dot n=\frac{n\times m}{a},\qquad
\dot m=\frac{m\times n}{a}+\frac{m\times p}{b},\qquad
\dot p=\frac{p\times m}{b},
\qquad
a=1+n\cdot m,\quad b=1+m\cdot p.
\tag{1}
\]

The product sphere measure is stationary. The invariants are total spin $S=n+m+p$ and $E=ab$. Almost every initial configuration has $E>0$; then both gaps stay at least $E/2$, so the trajectory exists globally without collision. Let $Q_z=z\int_0^\infty e^{-zt}V(t)\,dt$, $z>0$, be its normalized Abel resolvent.

Use the exact [elliptic orbit reduction](three-spin-elliptic-orbit.md). Put

\[
\sigma=\frac{|S|^2-1}{2},\qquad
h=2+\sigma-\frac{\sigma^2}{2E},\qquad
B=\frac{h+\sqrt{h^2-4E}}2,
\qquad
L=\log\frac{4B}{\sqrt E}.
\tag{2}
\]

When $h$ stays in a fixed compact subinterval of $(0,\infty)$ and $E\downarrow0$, the neighboring gap has orbit mean

\[
\overline b=\frac BL+O(E),
\qquad
T=2\sqrt{\frac{2E}{B}}\,[L+O(EL)].
\tag{3}
\]

The estimate is uniform in the initial phase. Since $n\cdot S=1+\sigma-b$, invariance of $S$ gives the actual scalar resolvent

\[
\boxed{
F_z(n,m,p):=S\cdot Q_zn
=1+\sigma-\frac BL
+O\!\left(E+z\sqrt E\right).
}
\tag{4}
\]

The error follows by integrating the bounded primitive of the mean-zero periodic gap. Positivity of $b$ sharpens the elementary $O(zT)$ bound: its centered primitive is at most $2T\overline b=O(\sqrt E)$, so the actual Abel error is $O(z\sqrt E)$. In particular no phase mixing or independent collision assumption enters (4).

## Two transverse coordinates

Fix a small smooth coordinate patch for $m$ and $p$ on which

\[
0<b_0\leq b=1+m\cdot p\leq b_1<2.
\tag{5}
\]

Choose a smooth orthonormal tangent frame $e_1(m),e_2(m)$ and write a spin near the antipode of $m$ as

\[
n(x,m)=-\sqrt{1-|x|^2}\,m+x_1e_1(m)+x_2e_2(m),
\qquad x\in\mathbb R^2,\quad r=|x|.
\tag{6}
\]

This is a regular product-sphere coordinate chart even at $x=0$; only the Hamiltonian flow is singular there. Write $p_\top$ for the two tangent components of $p$. A direct substitution gives the exact relations

\[
a=1-\sqrt{1-r^2},\qquad E=ab,
\qquad \sigma=E+x\cdot p_\top,
\qquad |p_\top|^2=b(2-b).
\tag{7}
\]

For $x=r(\cos\theta,\sin\theta)$, let $\theta_p$ be the angle of $p_\top$. Uniformly on the tangential patch and in $\theta$,

\[
\begin{aligned}
E&=\tfrac12br^2+O(r^4),\qquad \sigma=O(r),\\
h&=h_0(\theta;m,p)+O(r),\\
h_0(\theta;m,p)&=2-(2-b)\cos^2(\theta-\theta_p).
\end{aligned}
\tag{8}
\]

In particular $b_0\leq h_0\leq2$, so the uniform regime of (3) holds for all sufficiently small $r$. Also $B=h_0+O(r)$ and

\[
L=\log(1/r)+\log\frac{4h_0}{\sqrt{b/2}}+O(r).
\tag{9}
\]

For every fixed $z>0$, (4) therefore yields the uniform local asymptotic

\[
\boxed{
F_z(x;m,p)
=1-\frac{h_0(\theta;m,p)}{\log(1/r)}
+O\!\left(\frac1{\log^2(1/r)}+r+zr\right).
}
\tag{10}
\]

All constants can be chosen uniformly on a smaller compact tangential patch. Hence $F_z\to1$ as $r\to0$, but for sufficiently small $r$,

\[
\boxed{
\frac{c}{\log(1/r)}\leq|F_z(x;m,p)-1|
\leq\frac{C}{\log(1/r)}.
}
\tag{11}
\]

The lower bound holds in every transverse direction. The cusp is thus not a choice of a singular polar coordinate or a null-ray effect.

## Failure of every Sobolev order above one

Let $\epsilon>0$. On a two-dimensional disk, any $H^{1+\epsilon}$ function has a locally Hölder-continuous representative of every order $0<\alpha<\min(\epsilon,1)$. One elementary proof uses Fourier inversion and Cauchy–Schwarz: the factor $|e^{ik\cdot x}-1|\leq C_\alpha|k|^\alpha|x|^\alpha$ is square-integrable against $(1+|k|^2)^{-1-\epsilon}$ in two dimensions precisely when $\alpha<\epsilon$.

For every fixed $(m,p)$ in the patch, (10) fixes the continuous boundary value at $x=0$ to be one, while (11) violates every such Hölder bound. Consequently

\[
F_z(\,\cdot\,;m,p)\notin H^{1+\epsilon}_{\mathrm{loc}}(\mathbb R^2)
\quad\text{across }x=0.
\tag{12}
\]

This slice statement implies failure of the full product-sphere Sobolev norm. Indeed, after multiplying by smooth coordinate cutoffs, the Fourier inequality

\[
\int\|F(\,\cdot\,,y)\|_{H_x^{1+\epsilon}}^2\,dy
\leq\|F\|_{H_{x,y}^{1+\epsilon}}^2
\tag{13}
\]

follows from $(1+|k_x|^2)^{1+\epsilon}\leq(1+|k_x|^2+|k_y|^2)^{1+\epsilon}$ and Plancherel. Local smooth-coordinate norms are equivalent to the angular Sobolev norms on the product sphere. Equation (12) holds for a positive-measure set of tangential coordinates, contradicting (13) if the full norm were finite. Thus

\[
\boxed{S\cdot Q_zn\notin H^{1+\epsilon}((S^2)^3).}
\tag{14}
\]

Multiplication by the smooth vector $S$ preserves these spaces. If every component of $Q_zn$ were in $H^{1+\epsilon}$, (14) would be impossible. Global rotation covariance of the flow and rotation invariance of the Sobolev norm then show that every component fails:

\[
\boxed{
Q_zn^\alpha\notin H^{1+\epsilon}((S^2)^3)
\quad(z>0,\ \epsilon>0,\ \alpha=x,y,z).
}
\tag{15}
\]

Exchange of the endpoints gives the same result for $p$. The identity $m\cdot S=a+b-1$ and the same Abel averaging estimate give the center-spin result as well.

No $H^1$ membership claim is inferred from (10); the displayed remainder is an amplitude estimate, not a derivative estimate.

## Source dependence and the angular mode

For fixed real weights $c_1,c_2,c_3$, the scalar projection of $Q_z(c_1n+c_2m+c_3p)$ has the leading singular term

\[
\boxed{(2c_2-c_1-c_3)\frac{h_0(\theta;m,p)}{\log(1/r)}.}
\tag{16}
\]

Thus any weights with nonzero second difference inherit the obstruction. Equal weights give conserved total spin; affine weights cancel this particular scalar cusp and require a separate analysis. A small nonzero second difference changes the cusp amplitude but does not make a fixed detector belong to $H^{1+\epsilon}$.

The angular coefficient is

\[
h_0=1+\frac b2-\frac{2-b}{2}\cos2(\theta-\theta_p).
\tag{17}
\]

Its second angular harmonic is nonzero throughout (5). This matters for any proposed logarithmic refinement of the endpoint $H^1$ norm. The model cusp $h_0(\theta)/\log(1/r)$ has angular derivative of order $1/[r\log(1/r)]$, whereas its radial derivative is only of order $1/[r\log^2(1/r)]$. A threshold derived for a purely radial logarithmic cusp cannot therefore be transferred to this detector by ignoring its angular dependence.

The exact [negative-Sobolev source comparison](negative-sobolev-source-comparison.md) remains valid. Equations (14)–(16) identify why a general unweighted $H^r$, $r>1$, dual-resolvent bound cannot supply the missing propagation theorem. They do not exclude a bound after projection onto the actual current source sector.

## The current parity removes the displayed cusp

Let $\mathsf I$ reverse all three spins. It preserves the stationary measure, reverses the generator, and sends the bare spin to its negative. Split the resolvent into its symmetric and antisymmetric time parts:

\[
Q_z^+=z(z-\mathcal A)^{-1},\qquad
Q_z^-=z(z+\mathcal A)^{-1},\qquad
K_z=\frac{Q_z^+-Q_z^-}{2}
=z\mathcal A(z^2-\mathcal A^2)^{-1}.
\tag{18}
\]

The vector $K_zn$ is even under $\mathsf I$, while $(Q_z^++Q_z^-)n/2$ is odd. Every bond current $g_j$, its harmonic truncation, and the exact initial source error are even. Therefore their pairing with $Q_z^+n$ sees only $K_zn$, as recorded in [the parity-current reduction](parity-current-resolvent.md).

The scalar invariants in (2) are even under $\mathsf I$. Consequently the orbit-mean term responsible for (10) cancels exactly from

\[
S\cdot K_zn=\frac12\left[F_z(x)-F_z(\mathsf Ix)\right].
\]

There is an actual uniform bound on this scalar projection. Both forward and backward normalized Abel averages of $b$ differ from the same periodic mean by at most $CzT\overline b\leq Cz\sqrt E$. Since $S\cdot n=1+\sigma-b$,

\[
\boxed{
|S\cdot K_zn|\leq CzT\overline b
\leq C z\sqrt E
\leq C z r
}
\tag{19}
\]

on the patch (5) for small $r$. This is an estimate for the actual three-spin resolvent, uniform in the initial reduced-orbit phase. It is an amplitude bound, not a Sobolev estimate.

The transverse vector component of $K_zn$ still requires the rotation accumulated about conserved total spin during a reduced period. The periodic scalar calculation does not determine that rotation. Nor does the generic cusp establish failure of a logarithmically weighted norm after projection onto the current harmonics. Source-specific angular projection, weighted geometry, and direct comparison of the two singular resolvents remain viable targets.
