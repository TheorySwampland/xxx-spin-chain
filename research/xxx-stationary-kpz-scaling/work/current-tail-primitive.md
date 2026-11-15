# Exact current tail primitive and the neighboring source

Date: 2026-11-15. Status: exact finite-cutoff identity and actual three-spin resolvent bound, not independently reviewed. No numerical computation was performed.

The two-Legendre source defect has an explicit primitive under its own bond dynamics. The primitive has squared norm $1/[2(M+1)]$, even though the uncut current tail is not square integrable. In the actual open three-spin flow this gives an endpoint contribution bounded by $CzM^{-1/2}$ and identifies the remaining term as an explicit neighboring-bond current source. This avoids an angular derivative of the full detector, but does not yet bound that neighboring source.

## A small primitive of the actual current tail

Let $a=1+n\cdot m$, $w=a-1$, $v=(n-m)/2$, and let $\mathcal A_{12}$ be the isolated first-bond generator. Then

\[
\mathcal A_{12}a=0,\qquad
\mathcal A_{12}v=g_{12}=\frac{n\times m}{a}.
\tag{1}
\]

Use $g_M$ from [the exact current projection](harmonic-current-projection.md), and put

\[
v_M(a)=(-1)^M P_M^{(1,0)}(a-1),
\qquad
B_M(n,m)=v_M(a)\frac{n-m}{2}.
\tag{2}
\]

The Jacobi convention is fixed by the identity

\[
P_M(w)-P_{M+1}(w)=(1-w)P_M^{(1,0)}(w).
\tag{3}
\]

The [telescoping current formula](current-axial-projection.md#exact-tail-of-the-finite-spin-current) gives $g-g_M=v_M(a)g$. Therefore

\[
\boxed{\mathcal A_{12}B_M=g_{12}-g_{M,12}.}
\tag{4}
\]

This is an identity for the uncut integrable current, with no antipodal exclusion. The primitive itself is a bounded polynomial for each fixed $M$.

Its exact norm follows from $|v|^2=(1-w)/2$ and the uniform law $dw/2$:

\[
\|B_M\|_{2,\mathrm{vector}}^2
=\frac14\int_{-1}^{1}(1-w)[P_M^{(1,0)}(w)]^2\,dw.
\]

The elementary Legendre kernel identity gives $P_M^{(1,0)}=(M+1)^{-1}\sum_{\ell=0}^M(2\ell+1)P_\ell$. Multiply (3) by this polynomial and integrate. The $P_{M+1}$ term vanishes, and only the degree-$M$ coefficient remains, proving $\int_{-1}^1(1-w)[P_M^{(1,0)}]^2=2/(M+1)$ directly. Thus

\[
\boxed{
\|B_M\|_{2,\mathrm{vector}}^2=\frac1{2(M+1)},
\qquad
\|B_M^\alpha\|_2^2=\frac1{6(M+1)}.
}
\tag{5}
\]

For $M\geq1$, (3) and Legendre orthogonality also give

\[
\boxed{\langle B_M^\alpha,n^\alpha\rangle=0.}
\tag{6}
\]

Indeed the vector pairing is $(-1)^M\int(P_M-P_{M+1})\,dw/4=0$.

## Retain the neighboring-bond derivative

For the actual open chain put $\mathcal A=\mathcal A_{12}+\mathcal A_{23}$, $b=1+m\cdot p$, and $\tau=n\cdot(m\times p)$. Since

\[
\mathcal A_{23}a=\frac\tau b,
\qquad
\mathcal A_{23}v=-\frac12g_{23},
\]

the complete derivative of the same primitive is

\[
\boxed{
\mathcal A B_M=(g_{12}-g_{M,12})+R_M,
\qquad
R_M=v_M'(a)\frac\tau b\frac{n-m}{2}
-\frac12v_M(a)g_{23}.
}
\tag{7}
\]

Both terms of $R_M$ are integrable for each $M$: the coefficients are polynomials and $|\tau/b|\leq|g_{23}|\in L^p$, $p<2$. The derivative $v_M'$ is not discarded or replaced by a bounded constant independent of $M$.

Define the actual normalized symmetric and antisymmetric resolvents by

\[
S_z=z^2(z^2-\mathcal A^2)^{-1},\qquad
K_z=z\mathcal A(z^2-\mathcal A^2)^{-1},\qquad z>0.
\tag{8}
\]

The spectral theorem gives

\[
K_zn^\alpha\in D(\mathcal A),\qquad
\mathcal A K_zn^\alpha=-z(I-S_z)n^\alpha.
\tag{9}
\]

Also $K_zn$ is bounded pointwise by one because it is half the difference of two normalized Abel averages of a unit vector. Thus all pairings below with the $L^1$ currents are ordinary integrals.

Integration by parts in the stationary flow, followed by (6), now proves

\[
\boxed{
\begin{aligned}
D_M(z)&:=\langle g_{12}^\alpha-g_{M,12}^\alpha,K_zn^\alpha\rangle\\
&=-z\langle B_M^\alpha,S_zn^\alpha\rangle
-\langle R_M^\alpha,K_zn^\alpha\rangle,
\qquad M\geq1.
\end{aligned}
}
\tag{10}
\]

The first term has the actual bound

\[
\boxed{
\left|D_M(z)+\langle R_M^\alpha,K_zn^\alpha\rangle\right|
\leq\frac{z}{3\sqrt{2(M+1)}}.
}
\tag{11}
\]

Here $\|S_zn^\alpha\|_2\leq\|n^\alpha\|_2=1/\sqrt3$ and (5) were used. Equation (10) concerns the same two Legendre moments of the actual axial coefficient as the earlier source-defect formula; it is not a modified detector or a separately chosen flow.

To justify integration by parts without declaring the bare spin or current an $L^2$ generator vector, first restrict to the invariant region $E=ab\geq\epsilon$. On that region the finite-chain vector field is smooth and bounded, and both derivatives in (7) are bounded. The restriction commutes with the flow. Let $\epsilon\downarrow0$: the current pairings converge by their $L^1$ majorants and bounded $K_zn$, while the right side of (9) converges in $L^2$. This proves the displayed weak identity for the actual uncut flow.

## An exact positive contact for the full current

The same argument with $\mathcal A n^\alpha=g_{12}^\alpha$ gives

\[
\boxed{
\langle g_{12}^\alpha,K_zn^\alpha\rangle
=z\left[\frac13-\langle n^\alpha,S_zn^\alpha\rangle\right],
\qquad
0\leq\langle g_{12}^\alpha,K_zn^\alpha\rangle\leq\frac z3.
}
\tag{12}
\]

If $\mathbb E_pK_zn=\gamma_z(w)(n\times m)$, this fixes an actual weighted radial moment:

\[
\boxed{0\leq\int_{-1}^1(1-w)\gamma_z(w)\,dw\leq2z.}
\tag{13}
\]

It is a constraint on the complete conditional coefficient, including every invariant region and resonance. It does not give signs or decay for its individual high Legendre moments.

The known finite current norm additionally gives the joint cutoff-frequency bound

\[
\boxed{
|D_M(z)|
\leq\frac z3
+\sqrt{\frac13\left(2H_M+\frac1{M+1}-1\right)}
\,\|K_zn^\alpha\|_2.
}
\tag{14}
\]

This would make a quantitative temporal estimate another possible route to the signed source defect. No global rate for the last norm is inserted here.

## Remaining source

The primitive (2) is small in the ordinary stationary norm, and its own-bond derivative is exactly the entire omitted harmonic current. The neighboring contribution (7) is the unresolved part of this approach. Its first term contains a derivative of the Jacobi polynomial and a genuine neighboring current. Neither static orthogonality of $B_M$ to the bare spin nor the positive full-current contact controls its pairing with the propagated detector. Thus (11) isolates a concrete current source to estimate while preserving the actual full three-spin dynamics.
