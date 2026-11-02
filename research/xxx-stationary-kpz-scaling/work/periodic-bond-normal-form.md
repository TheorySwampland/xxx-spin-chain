# A periodic full-pair normal form for the second-order bond correction

Date: 2026-11-01. Status: analytic local differential normal form on every two-spin sector, not independently reviewed. No numerical computation was performed.

The constructive [rank-one pair normal form](rank-one-bond-normal-form.md) extends to the full two-spin operator space on a compact noncollinear regular region. An exact integer-gap operator replaces the rank-one cubic identity. The resulting second-order correction is a commutator plus an explicit commuting cubic rotation term:

\[
\boxed{
\mathscr L_2=[\mathscr L_0,K_2]+\mathscr R_2,
\qquad
\mathscr R_2=-\frac{5i}{12}u^{-3/2}(R_0^3-R_0).
}
\tag{1}
\]

Here $K_2$ is an explicitly constructed differential operator of order at most three, formally skew-adjoint on compactly supported regular sources, and $[\mathscr L_0,\mathscr R_2]=0$. The resonant term vanishes on pair rank one. The construction does not remove the adjacent-bond terms generated when these gauges are summed over a chain.

## The exact integer-gap operator

Use $K_{a,\pm}=B_a\pm a^{-1}T_a$ from [the exact bond decomposition](second-order-bond-liouvillian.md), and define on the actual two-spin operator Hilbert space

\[
\boxed{
R_a=a\left[\sqrt{K_{a,+}+\frac1{4a^2}}
-\sqrt{K_{a,-}+\frac1{4a^2}}\right].
}
\tag{2}
\]

On a block with physical total spins $J_L,J_R$, its eigenvalue is exactly $J_L-J_R\in\mathbb Z$. Consequently

\[
\boxed{e^{2\pi iR_a}=I,\qquad [B_a,R_a]=0.}
\tag{3}
\]

These identities hold on every two-spin sector and every multiplicity.

On the classical pair set $u=|n+m|^2$, $T=J_n\cdot m+n\cdot J_m$, and

\[
R_0=u^{-1/2}T,\qquad \mathscr L_0=-2iu^{-1/2}R_0.
\tag{4}
\]

On $0<u<4$, an ordered pair determines $u$ and an oriented orthonormal body frame. The operator $R_0$ generates a rotation of that frame about its third body axis, with angle period $2\pi$. Thus $e^{2\pi iR_0}=I$ on smooth functions of the regular pair.

## The second-order integer-gap correction

Put $\varepsilon=a^{-1}$. The same centered functional-calculus expansion used for the bond gives

\[
R_aX_a(f)=X_a(R_0f+\varepsilon^2R_2f)+o_{L^2}(\varepsilon^2)
\tag{5}
\]

for each fixed smooth source supported in $I\Subset(0,4)$. Its explicit coefficient is

\[
\boxed{
R_2=u^{-1/2}T_2+
\mathfrak D_{v\mapsto v^{-1/2}}(B_2)T
+\frac18\left(u^{-5/2}T^3-u^{-3/2}T\right).
}
\tag{6}
\]

The differential derivative $\mathfrak D$ is the finite commutator expression in [equation (14) of the bond calculation](second-order-bond-liouvillian.md#the-explicit-second-order-differential-correction). Explicitly,

\[
\mathfrak D_{v\mapsto v^{-1/2}}(B_2)
=-\frac{B_2}{2u^{3/2}}
+\frac{3[B_2,u]}{8u^{5/2}}
-\frac{5[[B_2,u],u]}{16u^{7/2}}.
\]

The operators $R_2$ and $T_2$ have order at most three. Equation (3) implies the compatibility relation

\[
[u,R_2]+[B_2,R_0]=0.
\tag{7}
\]

For precision, (5) uses a bounded smooth extension of $v\mapsto\sqrt{v+1/(4a^2)}$ below a fixed spectral gap, followed by the [two-spin localization estimate](two-spin-spectral-localization.md). Its actual-to-extended error has size $O(a^{-3})$ at a fixed gap, since (2) costs one factor $a$ and the low-spin source mass is $O(a^{-4})$. The remaining smooth expansion is the ordinary central difference through order $a^{-2}$. Thus (5) concerns the actual integer-gap operator. No support-preservation property of harmonic quantization is assumed.

## Use exact periodicity on a fixed regular source

For every smooth source supported in $I$, the classical orbit $e^{itR_0}f$ remains supported in $I$ and has uniformly bounded fixed Sobolev norms for $0\leq t\leq2\pi$. Duhamel's identity, (5), and the exact quantum period imply

\[
0=i\varepsilon^2\int_0^{2\pi}
e^{i(2\pi-t)R_a}X_a(R_2e^{itR_0}f)\,dt+o(\varepsilon^2).
\]

The leading fixed-time comparison from (5) permits replacement of the quantum propagator inside this integral by the classical one, with an $o(\varepsilon^2)$ total error. The required sources $R_2e^{itR_0}f$ are again a uniformly smooth regular family. Divide by $\varepsilon^2$ and use the strong convergence of harmonic projections on this fixed family. This proves the exact differential identity

\[
\boxed{
\frac1{2\pi}\int_0^{2\pi}
e^{itR_0}R_2e^{-itR_0}\,dt=0.
}
\tag{8}
\]

Only a bounded interval of the auxiliary angle is used. This argument supplies no long-time Hamiltonian comparison.

## Construct the full-pair gauge

Let $D=\partial_u$ at fixed body frame. Product spherical measure is a constant multiple of $du$ times Haar measure on that frame. Normal-order the known local operator $B_2$ as

\[
B_2=\sum_{j=0}^2 b_jD^j,
\tag{9}
\]

where each $b_j$ is a tangential differential operator, of order at most $2-j$, commuting with multiplication by $u$. All coefficients are smooth on $I$. Define

\[
K_{\rm raw}=-\sum_{j=0}^2\frac{b_jD^{j+1}}{j+1},
\qquad K_B=\frac{K_{\rm raw}-K_{\rm raw}^*}{2}.
\tag{10}
\]

Since $[u,D]=-1$ and $B_2^*=B_2$, this is an explicit order-three skew operator with $[u,K_B]=B_2$. Set

\[
Z=R_2-[R_0,K_B].
\tag{11}
\]

Equation (7) gives $[u,Z]=0$, so $Z$ has no radial derivatives after normal ordering. It is a selfadjoint tangential differential operator of order at most three. Its rotation average is zero: (8) gives this for $R_2$, and the rotation average of $[R_0,K_B]$ vanishes by periodicity.

The remaining homological equation has the explicit solution

\[
\boxed{
K_R=\frac{i}{2\pi}\int_0^{2\pi}(t-\pi)
e^{itR_0}Ze^{-itR_0}\,dt.
}
\tag{12}
\]

Integration by parts gives $[R_0,K_R]=Z$, and $[u,K_R]=0$. Conjugation here is by a smooth rotation, so (12) remains a differential operator of order at most three; its coefficients are the stated finite angle integrals. It is formally skew-adjoint. Hence the actual gauge

\[
\boxed{
K_2=K_B+K_R,
\qquad [u,K_2]=B_2,
\qquad [R_0,K_2]=R_2
}
\tag{13}
\]

straightens both commuting variables through order $a^{-2}$. Equations (9)–(12) specify the operator constructively on every pair sector; no invertibility hypothesis for an unspecified homological operator remains.

## The commuting resonant term

On a quantum block put $r=J_L-J_R$ and $Y=(J_L+J_R+1)/2$. The exact relations are

\[
R_a=r,\qquad
B_a=\frac{Y^2}{a^2}+\frac{r^2-1}{4a^2}.
\tag{14}
\]

The centered digamma expansion gives the energy difference

\[
2H_{J_L}-2H_{J_R}
=\frac{2r}{Y}+\frac{r(r^2-1)}{6Y^3}+\cdots.
\]

Expressing $Y/a$ through (14), and retaining the second-order coefficient, yields

\[
\mathscr L_a
=-2iB_a^{-1/2}R_a
-\frac{5i\varepsilon^2}{12}B_a^{-3/2}(R_a^3-R_a)+\cdots.
\tag{15}
\]

The coefficient $5/12$ is the sum of $1/4$ from expanding $(Y/a)^{-1}$ and $1/6$ from the next centered energy-gap term. Formula (15) identifies the regular-source differential coefficient; it is not asserted as a uniform operator-norm expansion over all quantum gaps. The smooth functional calculus underlying (5) and the bond expansion controls its use on each fixed smooth regular source.

Straighten $B_a,R_a$ with (13) in (15). This proves (1), and the displayed resonant operator commutes with $\mathscr L_0$ because it is a function of the commuting $u,R_0$. On pair rank one, $R_0$ has only the three eigenvalues $0,1,-1$, so $R_0^3-R_0=0$, recovering the earlier pure-commutator result.

For the calibrated clock define $K_{\rm clock}=(u/4)D+I/8$. It is skew-adjoint on compactly supported regular sources and satisfies $[\mathscr L_0,K_{\rm clock}]=\mathscr L_0/8$. Thus

\[
\boxed{
\mathscr L_2-\frac18\mathscr L_0
=[\mathscr L_0,K_2-K_{\rm clock}]+\mathscr R_2.
}
\tag{16}
\]

## The remaining adjacent-bond term

The full-pair construction removes the pair-rank restriction at this local differential level. It retains the restrictions to a regular noncollinear patch and to compactly supported smooth sources. Formal skew-adjointness does not by itself construct a global unitary gauge or control its action on a long-chain propagated source.

Writing $\widehat K_{2,b}=K_{2,b}-K_{{\rm clock},b}$, summation gives the exact local algebra

\[
\sum_b\mathscr C_{2,b}
=\left[\sum_b\mathscr L_{0,b},\sum_c\widehat K_{2,c}\right]
+\sum_b\mathscr R_{2,b}
-\sum_{b\sim c}[\mathscr L_{0,b},\widehat K_{2,c}].
\tag{17}
\]

The last sum is over ordered distinct adjacent bonds. In addition, $\mathscr R_{2,b}$ commutes with its own bond generator, but its sum is not thereby shown to commute with the neighboring-bond generator. The [explicit three-site current calculation](rank-one-bond-normal-form.md#an-actual-neighboring-current-calculation) demonstrates nonzero mixed actions in the regular interior. Controlling or removing these adjacent-bond terms is the remaining global normal-form step; it is not settled by the periodic pair construction.
