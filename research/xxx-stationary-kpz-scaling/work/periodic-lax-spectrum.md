# Periodic Lax spectrum and Baxter branch selection

Date: 2026-10-29. Status: controlled logarithmic comparison, Floquet zero statistics, branch-point structure, and sectorial Baxter WKB convergence; not independently reviewed outside this exploration. No numerical computation was performed.

Periodic and fixed-Floquet-twist zeros have the same bulk intensity and the same long-cell fluctuation covariance as the randomized-boundary Lax zeros. The discriminant counts the periodic and antiperiodic conditions together: its intensity is twice the single-boundary intensity, while its fluctuation covariance is four times the single-boundary covariance because both share the same leading charge phase.

The Brownian spectral curve is not globally finite-gap. It has infinitely many simple nonreal branch points almost surely. Nevertheless, the finite-chain characteristic discriminants have a tight zero-free neighborhood of the inverted spectral origin, and this selects a convergent local algebraic quasimomentum germ. The actual highest-weight Baxter logarithmic derivatives converge to that germ in every fixed finite jet. A backward Riccati estimate strengthens this to locally uniform WKB convergence on nonreal exterior sectors. Tangential approaches to the real axis and continuation through interior cuts remain uncontrolled, so a full Bethe-root measure limit is not claimed.

## Cocycle and zero ensemble

Use the stochastic Lax cocycle

\[
dM_z=-\frac{i}{2z}\boldsymbol\sigma\cdot\circ dW\,M_z,
\qquad M_z(0)=I,
\qquad z=y+i\xi\in\mathbb H,
\]

and write

\[
t_T(z)=\operatorname{Tr}M_z(T),\qquad
\lambda(z)=\frac{\xi^2}{2|z|^4}.
\tag{1}
\]

For a fixed complex \(c\), let \(\mu_T^{(c)}\) count zeros of \(t_T(z)-c\), with multiplicity, in the upper half-plane. A real Floquet angle \(\theta\) imposes \(c=2\cos\theta\). Thus \(c=2\) and \(c=-2\) are the periodic and antiperiodic conditions, while \(c=0\) is the trace-zero condition.

The discriminant and its zero measure are

\[
d_T(z)=t_T(z)^2-4,
\qquad
\mu_T^{\rm disc}=\mu_T^{(2)}+\mu_T^{(-2)}.
\tag{2}
\]

These are different finite-interval ensembles from zeros of \(v^\dagger M_z(T)u\). Their bulk comparison will follow from an integrable endpoint estimate, not from an assumed equality of boundary conditions.

## A uniform affine-trace estimate

Let \(R_z=M_z(1,0)\). For every compact \(K\Subset\mathbb H\), bounded complex shift \(d\), and some \(\beta>0\),

\[
\boxed{
\sup_{\substack{z\in K,\ \|B\|_F=1\\ |d|\leq C}}
\mathbb E\left|\operatorname{Tr}(R_zB)+d\right|^{-\beta}<\infty.
}
\tag{3}
\]

The matrix \(B\) may have rank one. This uniformity is essential when \(B\) is a normalized long product.

Here is a proof. With \(k=-i/(2z)\), the three invariant diffusion fields are \(k\sigma_\alpha\); their brackets include \(2ik^2\sigma_\alpha\). Since \(\operatorname{Re}k\ne0\), these six real directions span \(\mathfrak{sl}(2,\mathbb C)\). The bracket bound is uniform for \(z\in K\). [Hörmander's smoothing theorem](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6044-11511_2006_Article_BF02392081.pdf) therefore supplies a smooth transition density, with locally uniform parameter bounds. The sum-of-squares semigroup is symmetric in Haar measure because \(\mathrm{SL}(2,\mathbb C)\) is unimodular. Its convolution identity and Cauchy–Schwarz give \(p_1(g)\leq p_1(e)\). The linear matrix SDE also gives positive moments of every matrix norm, uniformly on \(K\).

The remaining geometry is elementary. Cover the group by four pivot charts; after determinant-preserving unitary row and column permutations, one may use

\[
g=\begin{pmatrix}a&b\\c&(1+bc)/a\end{pmatrix},
\qquad |a|\geq1/\sqrt2,
\qquad dg\asymp|a|^{-2}d^2a\,d^2b\,d^2c.
\]

Multiplying the affine trace by \(a\) gives

\[
P=B_{11}a^2+B_{21}ab+B_{12}ac+B_{22}(1+bc)+da.
\tag{4}
\]

At least one \(B_{ij}\) has modulus at least \(1/2\). For \(0<\alpha<1\), integration of an affine factor in one complex variable and then its coefficient in another gives a uniform inverse-power bound. If \(B_{11}\) is the selected coefficient, factor the quadratic in \(a\) and use Cauchy–Schwarz; \(|a-r|^{-2\alpha}\) is integrable in the complex plane. These cases prove

\[
\int_{\|g\|_F\leq R}
|\operatorname{Tr}(gB)+d|^{-\alpha}\,dg
\leq C_\alpha R^{6-2\alpha}.
\tag{5}
\]

The estimate is uniform in \(B,d\); the chart permutations preserve \(\|B\|_F\). Hölder's inequality on dyadic matrix-norm shells combines (5), the bounded heat-kernel density, and arbitrarily high positive matrix-norm moments. Taking \(0<\beta<\alpha<1\) proves (3). Positive moments and (3) also bound every finite moment of
\(\log|\operatorname{Tr}(R_zB)+d|\).

## Logarithmic endpoint comparison

Condition on the last unit interval:

\[
M_z(T)=R_zA_z,\qquad A_z=M_z(T-1),\qquad T\geq1.
\]

Normalize \(B_z=A_z/\|A_z\|_F\). Since \(\det A_z=1\), \(\|A_z\|_F\geq\sqrt2\), so the shift \(-c/\|A_z\|_F\) remains bounded. Equation (3) controls

\[
\log|t_T(z)-c|-\log\|A_z\|_F
\]

in every finite \(L^r\), uniformly in \(T\) and \(z\in K\).

Two further comparisons are uniformly integrable. First, the law of \(A_z\) is invariant under conjugation by \(\mathrm{SU}(2)\). For any fixed unit spinor \(u\), this lets one average \(u\) uniformly when estimating
\(\log\|A_z\|_F-\log\|A_zu\|\). Conditional on \(A_z\), its upper bound is a constant plus \(-\tfrac12\log U\), with \(U\) uniform on \([0,1]\), from the overlap with the largest right singular direction. Second, the final unit-interval lognorm increment has the exact Gaussian law from the radial phase equation.

Therefore, for every fixed unit \(u\), every finite \(r\), and compact \(K\Subset\mathbb H\),

\[
\boxed{
\sup_{T\geq1,\ z\in K}
\mathbb E\left|
\log|t_T(z)-c|-\log\|M_z(T)u\|
\right|^r<\infty.
}
\tag{6}
\]

The exact radial formula is

\[
\log\|M_z(T)u\|
=T\lambda(z)+\frac\xi{2|z|^2}A_T,
\qquad A_T\sim\mathcal N(0,T).
\]

Combining it with (6) gives

\[
\boxed{
\mathbb E\log|t_T(z)-c|=T\lambda(z)+O_K(1),
\qquad
\sup_{z\in K}\mathbb E\left|
T^{-1}\log|t_T(z)-c|-\lambda(z)
\right|=O_K(T^{-1/2}).
}
\tag{7}
\]

The estimates hold for every fixed Floquet boundary value, not only after randomizing a boundary spinor.

## Bulk zero measure and the factor of two

Poincaré–Lelong and \(\Delta_z\lambda=|z|^{-4}\) now imply

\[
\boxed{
T^{-1}\mathbb E\mu_T^{(c)}
\longrightarrow\rho(d^2z):=\frac{d^2z}{2\pi|z|^4},
\qquad
T^{-1}\mathbb E\mu_T^{\rm disc}
\longrightarrow2\rho(d^2z).
}
\tag{8}
\]

The limits are vague on compact subsets of the upper half-plane. The second bound in (7) also yields convergence in \(L^1\) against every smooth compactly supported test, hence vague convergence in probability of these positive normalized zero measures. This is stronger than an expected-intensity identity.

The factor two comes from the union of periodic and antiperiodic conditions. Each separately has the same density as one randomized-boundary zero ensemble and the giant-particle intensity. Counting the discriminant zeros as individual particles would therefore introduce an extra factor of two. A proposal to associate one giant object with a pair of branch points needs an actual pairing construction; intensity alone does not provide one.

## Common fluctuation for every fixed boundary

Let \(P_z(T)=\mathcal Q_z(T)/\xi\) be the stationary normalized charge phase. The stationary-coupling estimate in the [stochastic Lax note](stochastic-spin-lax.md#charge-potential-and-zero-count-fluctuation), together with (6), gives

\[
\boxed{
\log|t_T(z)-c|
=T\lambda(z)+\frac12P_z(T)+E_T^{(c)}(z),
\qquad
\sup_{T\geq1,z\in K}\|E_T^{(c)}(z)\|_2<\infty.
}
\tag{9}
\]

Thus every smooth compactly supported zero linear statistic has the same leading martingale:

\[
\mu_T^{(c)}(\phi)-T\rho(\phi)
=\frac1{4\pi}\int P_z(T)\Delta\phi(z)\,d^2z
+O_{L^2,\phi,c}(1).
\tag{10}
\]

The long-cell central limit theorem consequently has the covariance

\[
\boxed{
\Sigma(\phi,\psi)
=\frac1{16\pi^2}
\iint\frac{\xi\eta}{|z|^2|w|^2}m(z,w)
\Delta\phi(z)\Delta\psi(w)\,d^2z\,d^2w.
}
\tag{11}
\]

This is the covariance already matched to the giant TBA density fluctuations in [the fluctuation comparison](lax-bethe-fluctuation.md). For any two fixed boundary values \(c,d\),

\[
\mu_T^{(c)}(\phi)-\mu_T^{(d)}(\phi)=O_{L^2,\phi,c,d}(1).
\tag{12}
\]

The same comparison holds with the randomized-boundary ensemble on the same physical noise. It is a bounded smooth-statistic difference, not an equality of the finite zero configurations.

For the discriminant, the leading phase in (9) is doubled. Hence

\[
\boxed{
\frac{\mu_T^{\rm disc}(\phi)-2T\rho(\phi)}{\sqrt T}
\Longrightarrow2\mathcal Z(\phi),
\qquad
\operatorname{Cov}(\mathcal Z(\phi),\mathcal Z(\psi))=\Sigma(\phi,\psi).
}
\tag{13}
\]

Its covariance is \(4\Sigma\), not \(2\Sigma\): periodic and antiperiodic zeros share the same leading bulk martingale. These endpoint estimates do not transfer extensive third cumulants; a bounded endpoint can still correlate with a squared bulk fluctuation at order \(T\).

## Infinitely many simple nonreal branch points

Use the entire coordinate \(w=1/z\), and write \(t_T(w)=\operatorname{Tr}M_{1/w}(T)\). Expansion at \(w=0\) gives

\[
\boxed{
t_T(w)=2-\frac{|W_T|^2}{4}w^2+O(w^3).
}
\tag{14}
\]

Since \(|W_T|>0\) almost surely, the trace is nonconstant. On the real axis the cocycle is unitary, so \(|t_T(w)|\leq2\). A nonconstant polynomial could not have that bound; therefore \(t_T\) is transcendental entire.

There are almost surely no nonzero real solutions of \(M_w=\pm I\). On a compact real parameter interval away from zero, \(M_w\) has the \(\mathrm{SU}(2)\) heat-kernel law with a uniformly bounded density. Localize the analytic parameter derivative at a finite bound. A hit of a fixed point then forces the image of a mesh point to lie in a ball of radius \(O(h)\). There are \(O(h^{-1})\) mesh points and each ball has probability \(O(h^3)\), so the hit probability vanishes. Since an \(\mathrm{SU}(2)\) matrix has trace \(\pm2\) only at \(\pm I\), the discriminant has no other real zeros.

Off the real axis, the noise fields \(wA_\alpha\), with \(A_\alpha=-i\sigma_\alpha/2\), and their brackets \(w^2A_\alpha\) span \(\mathfrak{sl}(2,\mathbb C)\). Their real coefficient determinant is \(\operatorname{Im}(w)|w|^2\), bounded away from zero on an off-real compact. Uniform Hörmander density bounds therefore apply. A two-dimensional parameter mesh against the six-dimensional group density first excludes all hits of \(\pm I\).

Away from those two central matrices, the complex trace map is a submersion. Localizing the matrix norm and its distance from the centers gives a uniformly bounded two-dimensional trace density. If \(t_T(w)=\pm2\) and \(t_T'(w)=0\), an analytic Taylor estimate makes the trace at a nearby mesh point differ from \(\pm2\) by \(O(h^2)\). The probability is \(O(h^4)\), while the mesh has \(O(h^{-2})\) points. Localizing the second derivative and then taking the mesh size to zero excludes every such multiple zero. Countable compact exhaustions remove the localizations.

Picard's theorem now applies at the essential singularity at infinity: at least one of the values \(2,-2\) is attained infinitely often. All resulting nonzero discriminant roots are nonreal and simple. The reality relation supplies conjugate pairs. Therefore

\[
\boxed{
t_T(w)^2-4\text{ has a double zero at }w=0
\text{ and infinitely many simple nonreal zeros almost surely}.
}
\tag{15}
\]

The normalized double cover \(v^2=t_T(w)^2-4\) has unbounded genus on compact exhaustions. Thus the Brownian spectral curve is globally infinite-gap. Returning to \(z=1/w\), the infinitely many branch points accumulate toward the boundary point \(z=0\), not inside the upper half-plane.

## Actual local branch compactness

The [finite-chain transfer limit](finite-transfer-lax.md) supplies normalized eigenvalue functions \(\mathfrak t_\varepsilon\) converging in holomorphic law to \(t_T\). Its centered Baxter coefficients \(c_{\pm,\varepsilon}\) converge to one. Define the centered characteristic discriminant

\[
\Delta_\varepsilon(w)
=\mathfrak t_\varepsilon(1/w)^2
-4c_{+,\varepsilon}(1/w)c_{-,\varepsilon}(1/w).
\tag{16}
\]

This is the discriminant of the frozen centered difference equation. It is not the Baxter polynomial itself. For even \(N\), all functions in (16) are entire in \(w\), and

\[
\Delta_\varepsilon\Longrightarrow t_T(w)^2-4
\]

in compact-open holomorphic law. Its local zero divisor therefore converges as well.

There is a precise selection condition at the inverted origin. On a total-spin-\(S\) eigenstate, the finite transfer expansion is exactly

\[
\boxed{
\mathfrak t_\varepsilon(1/w)
=2-\varepsilon^2S(S+1)w^2+O(w^3).
}
\tag{17}
\]

Indeed \(\sum_{x>y}\sigma_x\cdot\sigma_y=2S_{\rm tot}^2-3N/2\), and the scalar normalization cancels the \(3N/4\) term. Since \(c_+c_-=1+O(w^4)\),

\[
\frac{\Delta_\varepsilon(w)}{w^2}
\Longrightarrow
\frac{t_T(w)^2-4}{w^2},
\qquad
\left.\frac{t_T(w)^2-4}{w^2}\right|_{w=0}=-|W_T|^2\ne0.
\tag{18}
\]

Thus for every probability tolerance there is a deterministic radius \(r>0\) such that, with at least that complementary probability, the limiting and sufficiently small-\(\varepsilon\) characteristic discriminants have no additional zero in \(0<|w|\leq r\). This is actual tightness of the exterior branch data.

On that random zero-free neighborhood choose the square-root branch whose initial derivative gives

\[
\boxed{
2\cosh p_T(w)=t_T(w),\qquad
p_T(0)=0,\qquad p_T'(0)=-\frac{i|W_T|}{2}.
}
\tag{19}
\]

The corresponding finite algebraic characteristic germs converge to (19). Their slope is \(-i\varepsilon\sqrt{S(S+1)}\); the difference from \(-i\varepsilon S\) is at most \(\varepsilon/2\). This selects the branch through the exact total-spin Casimir, without assuming a Baxter WKB limit.

## Unconditional finite Baxter jet

For the actual highest-weight Baxter polynomial, let

\[
q_\varepsilon(z)=z^{-N/2}Q_N(z/\varepsilon),
\qquad
p_\varepsilon(z)=i\varepsilon\partial_z\log q_\varepsilon(z).
\]

Its expansion at infinity is

\[
p_\varepsilon(1/w)=\sum_{k\geq1}a_{\varepsilon,k}w^k,
\qquad a_{\varepsilon,1}=-i\varepsilon S.
\tag{20}
\]

The centered Baxter equation determines every fixed higher coefficient without a resonance. To see its triangular form, write the shifted ratio exactly as

\[
\log\frac{q_\varepsilon(z\pm i\varepsilon)}{q_\varepsilon(z)}
=\pm\int_0^1p_\varepsilon(z\pm i\varepsilon t)\,dt,
\qquad
(z\pm i\varepsilon t)^{-1}=\frac w{1\pm i\varepsilon tw}.
\tag{21}
\]

At order \(w^{k+1}\), the coefficient multiplying \(a_{\varepsilon,k}\), \(k\geq2\), is

\[
\boxed{
2a_{\varepsilon,1}-i\varepsilon k
=-i\varepsilon(2S+k),
}
\tag{22}
\]

while every other term involves only lower Baxter coefficients and known transfer/coefficient jets. The \(w^2\) equation is
\(a_{\varepsilon,1}^2-i\varepsilon a_{\varepsilon,1}=-\varepsilon^2S(S+1)\), consistent with (17).

Holomorphic transfer convergence and (17) imply jointly
\(\varepsilon S\Longrightarrow |W_T|/2>0\). Induction in (22) therefore proves convergence of every fixed finite vector of Baxter coefficients to the Taylor coefficients of (19). In particular,

\[
\boxed{
\text{Every fixed highest-weight Baxter jet converges to the selected
Lax quasimomentum germ.}
}
\tag{23}
\]

This is an unconditional consequence of the exact finite difference equation and the finite-chain transfer limit. It improves the earlier conditional WKB statement, but it is weaker than compact-open convergence of \(p_\varepsilon\).

## Sectorial WKB compactness

There is an actual exterior zero-free estimate for the polynomial solution, obtained without first bounding its roots. Fix a cone

\[
\mathcal D=\{z=x+iy:y>Y,\ |x|<\kappa y\}.
\]

The finite characteristic roots are

\[
r_{\pm,\varepsilon}(z)
=\frac{\mathfrak t_\varepsilon(z)\pm\sqrt{\Delta_\varepsilon(1/z)}}
{2c_{+,\varepsilon}(z)},
\]

with the sign selected so that
\(r_{-,\varepsilon}=1-i\varepsilon\sqrt{S(S+1)}/z+O(z^{-2})\).
On events where \(\varepsilon\sqrt{S(S+1)}\) stays in a fixed positive compact interval and the transfer functions have a fixed analytic bound near \(w=0\), choose \(Y\) large enough that

\[
\boxed{
|r_{\pm,\varepsilon}|\geq m>0,\qquad
\left|\frac{r_{-,\varepsilon}}{r_{+,\varepsilon}}\right|
\leq1-\frac ay,\qquad
|r_{-,\varepsilon}'(z)|\leq\frac B{y^2}.
}
\tag{24}
\]

The constants are uniform in small \(\varepsilon\) on that event. They follow from the convergent analytic expansion at \(w=0\); in particular the leading real part is
\(\operatorname{Re}(-is/z)=-sy/|z|^2<0\). Such events have arbitrarily high probability by (17)–(18).

For the actual Baxter polynomial put

\[
R_\varepsilon(z)=\frac{q_\varepsilon(z+i\varepsilon)}{q_\varepsilon(z)}.
\]

The exact centered Baxter equation gives its backward map

\[
R_\varepsilon(z-i\varepsilon)
=F_z(R_\varepsilon(z)),
\qquad
F_z(w)=\frac{c_{-,\varepsilon}(z)}
{\mathfrak t_\varepsilon(z)-c_{+,\varepsilon}(z)w}.
\]

It obeys the exact identity

\[
\boxed{
F_z(r_-+e)-r_-
=\frac{r_-e}{r_+-e}.
}
\tag{25}
\]

Choose \(K\geq\max(1,8B/a)\), and make \(\varepsilon\) small enough that
\(\varepsilon\leq Y/2\) and \(K\varepsilon/m\leq a/4\). Equations (24)–(25) show that the disks

\[
|R_\varepsilon(z)-r_{-,\varepsilon}(z)|\leq\frac{K\varepsilon}{y}
\tag{26}
\]

propagate downward by one step. Indeed the factor in (25) is at most \(1-a/(2y)\), while changing the disk center from \(z\) to \(z-i\varepsilon\) costs at most \(4B\varepsilon/y^2\). The chosen \(K\) absorbs this movement.

The seed at vertical infinity is supplied by the actual polynomial degree, with no uniform root bound:

\[
R_\varepsilon(z)=1-\frac{i\varepsilon S}{z}+O_\varepsilon(z^{-2}),
\]

\[
r_{-,\varepsilon}(z)
=1-\frac{i\varepsilon\sqrt{S(S+1)}}z+O_\varepsilon(z^{-2}),
\qquad
0\leq\sqrt{S(S+1)}-S<\frac12.
\tag{27}
\]

For each fixed vertical ray, start above the finitely many roots of \(q_\varepsilon\), high enough that (26) holds. At every downward step the denominator in (25) remains nonzero. The Baxter equation then proves that the next polynomial value is nonzero as well. Induction reaches any prescribed point of \(\mathcal D\) and proves

\[
\boxed{
q_\varepsilon(z)\ne0\quad(z\in\mathcal D),
\qquad
|R_\varepsilon(z)-r_{-,\varepsilon}(z)|
\leq K\varepsilon/y.
}
\tag{28}
\]

The logarithmic derivative follows without assuming that a difference quotient already approximates a derivative. On a narrower cone, Cauchy estimates give

\[
\bigl(\Log R_\varepsilon-\Log r_{-,\varepsilon}\bigr)'
=O(\varepsilon/y^2).
\]

With \(f_\varepsilon=q_\varepsilon'/q_\varepsilon\), exact differentiation and rationality give

\[
(\Log R_\varepsilon)'(z)
=f_\varepsilon(z+i\varepsilon)-f_\varepsilon(z),
\qquad
f_\varepsilon(z+in\varepsilon)\to0.
\]

Therefore

\[
f_\varepsilon(z)
=-\sum_{n\geq0}(\Log R_\varepsilon)'(z+in\varepsilon).
\]

The error series is summable. Comparing the remaining series with its vertical integral yields

\[
\boxed{
p_\varepsilon(z)
=\Log r_{-,\varepsilon}(z)+O(\varepsilon/y)
}
\tag{29}
\]

on that narrower cone. The logarithm is the branch tending to zero at vertical infinity.

After coupling the analytic transfer convergence, \(\varepsilon\sqrt{S(S+1)}\to|W_T|/2>0\) almost surely. For almost every coupled sample and every fixed angular cone, a finite random \(Y\) makes (24)–(29) valid for all sufficiently small \(\varepsilon\). Thus the actual Baxter logarithmic derivative converges locally uniformly to the selected Lax quasimomentum on exterior upper-half-plane sectors. Equivalently, the bounds hold on deterministic cones with arbitrarily high probability after choosing \(Y\) large enough.

This supplies genuine sectorial WKB compactness. It does not give a common full disk at \(w=0\), because a fixed sector stays away from tangential approaches to the real spectral axis.

## Remaining root and gap-pair question

Finite-jet convergence does not exclude Baxter poles approaching the inverted origin with vanishing residues. Real-polynomial symmetry is insufficient for a Herglotz bound because XXX Bethe roots include complex strings. The known thermodynamic tail \(T/R^2\) is not an exact finite-cell root bound, and counting rigged string sizes alone does not control deviations and centers of the actual polynomial roots.

Equations (28)–(29) now provide the zero-free and logarithmic-derivative bounds on each fixed nonreal exterior sector. An escaping sequence of roots is consequently restricted to approaches tangent to the real spectral axis on those high-probability events. A bound covering that remaining region, followed by controlled continuation through the interior branch structure, is still needed for a complete giant-root measure.

Likewise, the common intensity and bounded smooth-statistic differences in (8)–(12) do not prove that a periodic zero and an antiperiodic zero lie exponentially close to each trace zero. Such a pairing would require control of small critical values or inverse derivatives of the analytic trace, followed by a Rouché argument. The single-point negative-moment estimate (3) controls logarithmic potentials, but it does not yet supply that zero-by-zero estimate.

The results identify the periodic bulk measure, its fluctuation law, the correct discriminant factor of two, and an actual selected sectorial Baxter limit. A full giant-root measure or Floquet-gap pairing remains a separate step, as does every physical-time application.
