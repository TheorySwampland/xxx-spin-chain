# A finite-spin relative rotation for the residual carrier source

Date: 2026-11-01. Status: finite-dimensional interpolation estimate and exact quantum-source consequence, not independently reviewed. No numerical computation was performed.

For a fixed target carrier $b$, the actual residual $D_b=B_b-4\chi_bS_0$ obeys a large-carrier relative-rotation estimate of order $c^{-1}$ in operator norm. Commutativity transports this estimate through any finite word of old carrier transformations with cost proportional to the sum of their sizes. Replacing its large carrier by the carrier at the end of a block costs only $\sqrt L/c$ in tracial Hilbert norm.

The rotation coefficient is an explicitly ordered quantum polynomial. It is not a classical half-turn identity, and no multiplicity sector of the finite-spin transformation is discarded. These estimates apply to this bounded fixed-target source; they do not assert a stronger norm estimate for the whole finite-block physical channel.

## The quantum vector coefficient

For a spin-$(c-1/2)$ triple $C$, define

\[
\mathsf O_c^{\alpha\beta}(C)
=\left(-1+\frac1{2c^2}\right)\delta_{\alpha\beta}I
+\frac{\{C^\alpha,C^\beta\}}{c^2}.
\tag{1}
\]

All actions below use the fixed left ordering
$[\mathsf O_c(C)F]^\alpha=\sum_\beta\mathsf O_c^{\alpha\beta}(C)F^\beta$.
The components of $C$ need not commute with the source $F$. The coefficient satisfies

\[
\tau\mathsf O_c^{\alpha\beta}(C)
=\left(-\frac13+\frac1{3c^2}\right)\delta_{\alpha\beta},
\tag{2}
\]

using $\tau(C^\alpha C^\beta)=(c^2-1/4)\delta_{\alpha\beta}/3$.

If $C,\widetilde C$ are two spin-$(c-1/2)$ triples, with no commutation assumption between them, expansion of the anticommutators and the component operator bounds give

\[
\|\mathsf O_c(C)-\mathsf O_c(\widetilde C)\|_p
\leq\frac Cc\|C-\widetilde C\|_p,
\qquad p=2,\infty.
\tag{3}
\]

Any fixed equivalent norm on the finitely many vector or matrix components may be used. All constants in (2)–(3) are independent of the physical algebra carrying the triples.

## A fixed-target fused estimate

Let $A$ be spin $t=b-1/2$ and $C$ spin $s=c-1/2$ in commuting tensor factors. Assume $c\geq2b$. At zero rapidity the exact fused intertwiner is

\[
R_{b,c}(0)=\sum_{F=s-t}^{s+t}(-1)^{s+t-F}P_F,
\qquad R_{b,c}(0)^*=R_{b,c}(0)^{-1}=R_{b,c}(0).
\]

Then

\[
\boxed{
\left\|R_{b,c}(0)A^\alpha R_{b,c}(0)
-\sum_\beta\mathsf O_c^{\alpha\beta}(C)A^\beta\right\|_\infty
\leq\frac{C_b}{c}.
}
\tag{4}
\]

Here $b$ is fixed and the constant may depend on it. The estimate also holds with arbitrary spectator factors.

A finite-polynomial argument proves (4). Set $X=A\cdot C/c$. Its coupled-spin eigenvalues, indexed by $v=-t,-t+1,\ldots,t$, are

\[
x_v=v+\frac{v^2-t(t+1)}{2c}.
\tag{5}
\]

Their gaps are bounded below for $c\geq2b$. The interpolation polynomial $p_c$ of degree at most $2t$, with $p_c(x_v)=(-1)^{t-v}$, therefore has coefficients differing by $O_b(c^{-1})$ from the fixed polynomial $p_\infty$ interpolating the same signs at the nodes $v$. Since $\|X\|$ is bounded by a constant depending only on $b$,

\[
\|R_{b,c}(0)-p_\infty(X)\|_\infty\leq C_b/c.
\tag{6}
\]

For a commuting unit vector $n$, $p_\infty(A\cdot n)$ is, up to a scalar phase, the target rotation through $\pi$. Its conjugation of $A$ is exactly $(2nn^{\mathsf T}-I)A$. This finite-degree polynomial identity can be evaluated at $n=C/c$ with a controlled error: each reordering uses $[n^\alpha,n^\beta]=i\epsilon_{\alpha\beta\gamma}n^\gamma/c$, while $n^2=1-1/(4c^2)$. After reordering, a polynomial that vanishes on the commuting unit sphere is divisible by $n^2-1$ in each target matrix entry. Thus its ordered value is $O_b(c^{-1})$. Symmetrizing the quadratic coefficient and including the scalar correction in (1) changes the error by at most that order. Combining this observation with (6) proves (4). All degrees and coefficients are fixed by $b$, so no growing tensor-rank truncation occurs.

## Sequential ordering and the actual same-input carrier

The [exact two-carrier embedding](two-carrier-gauge-algebra.md) supplies a commuting sequential pair at a cut:

\[
A=B_{b,0},\qquad C=\theta_b(B_{c,0}).
\]

In those coordinates the opposite order is

\[
A'=\theta_c(B_{b,0})=RAR,
\qquad C'=B_{c,0}=RCR.
\]

These equalities mean the corresponding embedded finite-matrix identities. Fused total-spin conservation gives

\[
A'+C'=A+C,
\qquad \|C'-C\|_\infty\leq Cb.
\tag{7}
\]

Apply (4), then replace $C$ by $C'$ using (3). The result is the actual same-input estimate

\[
\boxed{
\|\theta_c(B_{b,0})-\mathsf O_c(B_{c,0})B_{b,0}\|_\infty
\leq C_b/c.
}
\tag{8}
\]

The original carriers in (8) need not commute. Their order is exactly the left ordering specified after (1); the sequential construction above justifies it.

For the physical spin there is an exact one-site identity,

\[
\boxed{
\theta_c(S_0)^\alpha
=\sum_\beta\mathsf O_c^{\alpha\beta}(B_{c,1})S_0^\beta
+B_{c,1}^\alpha/c^2.
}
\tag{9}
\]

It follows by Pauli multiplication in the local unitary $(1/2+\sigma_0\cdot B_{c,1})/c$. Here the future carrier commutes with $S_0$. The exact spin exchange gives $B_{c,1}-B_{c,0}=\theta_cS_0-S_0$, whose operator norm is bounded by an absolute constant. Equations (3) and (9) therefore permit replacement of $B_{c,1}$ by $B_{c,0}$ at cost $C/c$.

With $\chi_b=(b^2-1/4)/3$, put

\[
D_b=B_{b,0}-4\chi_bS_0.
\]

Equations (8)–(9) prove the fixed-target relative estimate

\[
\boxed{\|\theta_cD_b-\mathsf O_c(B_{c,0})D_b\|_\infty
\leq C_b/c.}
\tag{10}
\]

This is an operator statement before passing to the zero-momentum susceptibility quotient.

## Transport through every finite averaging word

Let

\[
\mathcal M_r=(I+\theta_r)/2,
\qquad H=\mathcal M_{r_{k-1}}\cdots\mathcal M_{r_0}D_b,
\qquad A_k=1+\sum_{i<k}r_i.
\]

The same exact total-spin conservation used in (7) gives

\[
\theta_r B_{c,0}-B_{c,0}
=\theta_cB_{r,0}-B_{r,0},
\qquad
\|\theta_r B_{c,0}-B_{c,0}\|_\infty\leq Cr.
\tag{11}
\]

Expand the product of averages as a convex sum of words. Commutation moves $\theta_c$ past each word in (10). The word is an operator-norm isometry, and telescoping (11) bounds the displacement of its large carrier by $C\sum r_i$. Equation (3) then gives

\[
\boxed{
\|\theta_cH-\mathsf O_c(B_{c,0})H\|_\infty
\leq C_bA_k/c,
\qquad \|H\|_\infty\leq C_b.
}
\tag{12}
\]

There is no derivative of a growing word and no exponential constant in its length. Apart from $c\geq2b$ in the initial fused estimate, the proof imposes no size ordering on the old labels; the displayed bound is simply ineffective when their sum is too large compared with $c$.

## Moving the large carrier to the end of a block

The exact single-carrier covariance is

\[
\tau(B_{c,0}\cdot B_{c,D})
=(c^2-1/4)(1-c^{-2})^D.
\]

Consequently

\[
\boxed{
\|B_{c,0}-B_{c,D}\|_2^2
=2(c^2-1/4)[1-(1-c^{-2})^D]\leq2D.
}
\tag{13}
\]

Multiplication by the bounded source in (12) and the ordered polynomial estimate (3) now imply

\[
\boxed{
\|\theta_cH-\mathsf O_c(B_{c,D})H\|_2
\leq\frac{C_b(A_k+\sqrt D)}c,
\qquad D\geq1.
}
\tag{14}
\]

No independence between $H$ and either carrier was used. If $F$ is a local approximation with $\|H-F\|_2\leq\delta$, the uniformly bounded coefficient matrix (1) and tracial isometry give the corresponding bound

\[
\|\theta_cF-\mathsf O_c(B_{c,D})F\|_2
\leq C\delta+\frac{C_b(A_k+\sqrt D)}c.
\tag{15}
\]

For completeness, the block-spin detector has the compatible estimate

\[
\boxed{
\left\|\sum_{j=0}^{L-1}\theta_cS_j
-\mathsf O_c(B_{c,L})\sum_{j=0}^{L-1}S_j\right\|_2
\leq CL/c.
}
\tag{16}
\]

Use (9). The terms $[\mathsf O_c(B_{c,j+1})-\mathsf O_c(B_{c,L})]S_j$ have zero conditional trace over the fresh site $j$ and are orthogonal reverse-martingale differences. Equations (3) and (13) bound their summed squared norm by $C\sum_{j<L}(L-j-1)/c^2\leq CL^2/c^2$. The remaining drift $c^{-2}\sum_{j<L}B_{c,j+1}$ has norm at most $CL/c$. This proves (16) with every operator in its original order.

Equations (14)–(16) supply the source and detector scales needed for grouping overlapping spatial translates. They replace the full-channel $L/\sqrt c$ estimate only for the stated transported residual source. The [complete quantum contraction](quantum-current-contraction.md) retains the remote geometric tail and supplies quantitative word localization, giving a uniform Fourier-covariance estimate with leading error $C_bL/c$. It does not by itself improve the fixed-probe primitive power or prove the selected difference-current Poisson bound.
