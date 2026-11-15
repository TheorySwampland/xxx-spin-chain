# Rational source contour

Date: 2026-11-15. Status: an all-order contour result for the explicit high-temperature master-equation coefficients, not independently reviewed. No dynamical simulation or numerical quadrature was performed. Physical identification of the full endpoint series and the stationary KPZ profile remain separate questions.

The starting object is the coefficientwise rational expression in [the high-temperature determinant route](high-temperature-determinant-route.md), obtained from [Sakai, arXiv:cond-mat/0703319v4, equations (4.20)–(4.25)](https://arxiv.org/html/cond-mat/0703319v4). Its physical source is the second twist derivative followed by a centered spatial difference, as extracted in [the determinant source note](rational-determinant-source.md).

## Result

The mixed source poles are generally genuine pointwise poles. Nevertheless, their contour-crossing residues vanish after integration over the fused variable. This holds at every integration order, before taking the twist derivative, and permits two fixed source radii independent of that order. The canonical thermal contours can also be compactified at positive anisotropy before taking the rational limit, using periodicity rather than a limit at imaginary infinity.

These statements concern the explicit limiting coefficients. They do not by themselves justify replacing the inherited finite-Trotter physical source by the independently summed endpoint series.

## Source factorization

Fix numbers

\[
0<\epsilon_0<c<\frac12.
\tag{1}
\]

All $w$ variables will lie on $|w|=c$. Split the $n=L+K$ source variables into

\[
z=(a_1,\ldots,a_L,1+b_1,\ldots,1+b_K),
\qquad
q=(a_1,\ldots,a_L,b_1,\ldots,b_K),
\]

with $|a_i|,|b_j|<\epsilon_0$. Put

\[
\Delta(q)=\prod_{i<j}(q_j-q_i),\qquad
\mathcal A_n(w;q)=\frac{\det[g(w_j-q_k)]_{j,k=1}^n}{\Delta(q)},
\qquad
g(u)=\frac1{u(u^2-1)}.
\tag{2}
\]

The quotient $\mathcal A_n$ extends holomorphically to the entire source polydisk, including repeated $q$ variables. Indeed, every column is holomorphic there and the determinant is alternating in its column arguments, so each Vandermonde factor divides it holomorphically. The conditions in (1) keep $q=w_j,w_j\pm1$ outside this polydisk.

Define the Cauchy–Vandermonde factor

\[
\mathcal S_{L,K}(a,b)
=\frac{\Delta(a)\Delta(b)}{\prod_{i=1}^{L}\prod_{j=1}^{K}(a_i-b_j)},
\tag{3}
\]

and

\[
\mathcal N(w;a,b)
=\prod_{j=1}^{n}\prod_{i=1}^{L}(w_j-a_i-1)
\prod_{j=1}^{n}\prod_{k=1}^{K}(w_j-b_k),
\]

\[
\mathcal D(a,b)
=\prod_{i,i'=1}^{L}(a_i-a_{i'}-1)
\prod_{j,j'=1}^{K}(b_j-b_{j'}-1).
\tag{4}
\]

Let $P(w,z)=\prod_{j,k}(w_j-z_k-1)/(z_j-z_k-1)$ denote the rational product in the master equation. Its second determinant satisfies the exact factorization

\[
\boxed{
P(w,z)\det R_\kappa(w,z)
=\kappa^K\frac{\mathcal N(w;a,b)}{\mathcal D(a,b)}
\mathcal A_n(w;q)\mathcal S_{L,K}(a,b).
}
\tag{5}
\]

To verify (5), extract the explicit factor $-\kappa$ and its product from every shifted column of $R_\kappa$. The factors $w_j-b_k-2$ then cancel. The two ordered mixed source factors combine to $-(b_k-a_i)^{-2}$. Within the shifted family,

\[
\prod_{j,j'}\frac{b_j-b_{j'}+1}{(b_j-b_{j'}-1)^2}
=\frac{(-1)^K}{\prod_{j,j'}(b_j-b_{j'}-1)}.
\]

Its sign cancels the $K$ signs extracted from $R_\kappa$. Finally,

\[
\det[g(w_j-q_k)]
=\Delta(a)\Delta(b)\prod_{i,j}(b_j-a_i)\,\mathcal A_n(w;q)
\]

removes one mixed denominator per pair. The remaining signs convert those denominators to (3).

Every factor in the full coefficient other than $\mathcal S_{L,K}$ and the explicit time/space factors is holomorphic in the source polydisk. In particular, $M_\kappa$ has no source-collision denominator. Its possible $w$ denominators stay separated because $2c<1$ and $\epsilon_0<c$. The factors in $\mathcal D$ stay separated because $2\epsilon_0<1$.

## Collision residue

Consider one collision $b_1=a_1=u$, with the other sources distinct initially. The residue of (3), viewed in the variable $b_1$, is

\[
\operatorname*{Res}_{b_1=a_1}\mathcal S_{L,K}(a,b)
=(-1)^K\mathcal S_{L-1,K-1}(a_2,\ldots,a_L;b_2,\ldots,b_K).
\tag{6}
\]

Most importantly, it has no dependence on the fused variable $u$. For each remaining $a_i$, its factor $a_i-u$ in $\Delta(a)$ cancels the denominator $a_i-b_1$. For each remaining $b_j$, its factor $b_j-u$ cancels $a_1-b_j$, contributing one sign. The pole $a_1-b_1$ supplies the final sign. This proves (6); the holomorphic extension in (2) also covers simultaneous collisions after this residue is taken.

The dynamical source factor in the master equation is

\[
\prod_j\frac{b_{m,t}(w_j)}{b_{m,t}(z_j)},
\qquad
b_{m,t}(z)=\exp\!\left[-\frac{it}{2z(z-1)}\right]
\left(\frac{z}{z-1}\right)^m.
\tag{7}
\]

At the collision, the two original source positions are $u$ and $u+1$. Their product telescopes:

\[
\boxed{
b_{m,t}(u)b_{m,t}(u+1)
=\exp\!\left[-\frac{it}{u^2-1}\right]
\left(\frac{u+1}{u-1}\right)^m.
}
\tag{8}
\]

Both this expression and its reciprocal are holomorphic for $|u|<\epsilon_0$. The essential singularities at the source point zero have canceled. All remaining factors in the collision residue are likewise holomorphic in $u$ throughout that disk: (6) removed its interactions with all remaining Cauchy poles, and (2), (4), and $M_\kappa$ have no other source singularity there.

It follows that the full collision residue has the form

\[
\mathcal S_{L-1,K-1}(a',b')\,\mathcal H(u;a',b',w;\kappa,m,t),
\]

where $\mathcal H$ is holomorphic in $u$ for $|u|<\epsilon_0$. Therefore

\[
\boxed{
\oint_{|u|=\rho}\frac{du}{2\pi i}
\operatorname*{Res}_{b_1=a_1=u}
\{\text{full master-equation coefficient integrand}\}=0,
\qquad 0<\rho<\epsilon_0.
}
\tag{9}
\]

This is an integrated-residue cancellation, not pointwise removal of the pole. It holds for arbitrary finite $n$, every twist in a neighborhood avoiding zero, every integer $m$, and every finite real $t$. It also holds after either twist derivative, the centered spatial difference, or subtraction of the $t=0$ coefficient, since these operations preserve the holomorphy just used.

## Fixed contour theorem

Begin with distinct positive source radii, all below $\epsilon_0$, so no mixed poles lie on the integration cycles. Move one source circle at a time. Moving it across an opposite-family circle contributes precisely a collision residue of the form (9), whose fused-variable integral is zero. Same-family collisions have no poles. Repeating this argument gives equality of all such iterated source integrals, independently of the ordering of the radii.

Consequently every finite-order coefficient can be evaluated with the common prescription

\[
|a_i|=\epsilon,\qquad |b_j|=\epsilon/2,
\qquad 0<\epsilon<\epsilon_0,
\tag{10}
\]

for every $L,K,n$. No source radius must shrink as $n$ grows. Equal opposite-family radii should still not be inserted pointwise into the integrand, since the poles remain on that product cycle. Their values can instead be defined by the common contour-deformation limit established above.

The theorem establishes independence among the admissible cycles for the explicit limiting coefficients. It is not an assertion that the original finite-Trotter source has already been replaced by their infinite sum. The [series convergence analysis](rational-series-convergence.md) uses (10) to address that distinct all-order summability question.

## Compact thermal contour

There is a way to obtain the compact $w$ contour without estimating simultaneous large-imaginary-rapidity tails. Work first at positive $\eta$, at infinite temperature, with the explicit trigonometric kernel from the companion note,

\[
G(\lambda,\zeta)
=-\coth(\lambda-\zeta)
+\frac12\coth(\lambda-\zeta-\eta)
+\frac12\coth(\lambda-\zeta+\eta).
\tag{11}
\]

The full coefficient integrand is periodic under $\lambda\mapsto\lambda+i\pi$. Individual factors need not be: the sign $(-1)^n$ from the first determinant cancels the same sign from the product preceding the two determinants. Interpret the canonical contour as the boundary of the narrow strip $|\operatorname{Re}\lambda|<c\eta$ on that periodic cylinder. Put the unshifted source coordinates in $|\zeta|<\epsilon_0\eta$ and the shifted ones in $|\zeta-\eta|<\epsilon_0\eta$.

For each integration variable, with the others anywhere in this strip, the poles $\lambda_i-\lambda_j=\pm\eta$ lie outside because their real separation is less than $2c\eta<\eta$. The source poles inside are confined near zero. Their translates by $\pm\eta$, and the second dynamical singularity at $\eta$, are outside. The periodic residue theorem therefore deforms the canonical boundary to the circle

\[
|\lambda|=c\eta.
\tag{12}
\]

The deformation can be made sequentially for every variable, since each new circle remains within the same strip. The horizontal sides of a rectangular presentation cancel by periodicity; no unbounded rational-contour estimate is assumed. Essential singularities at zero are enclosed throughout and cause no obstruction to this contour homology.

After (12), substitute $\lambda=\eta w$ and take the rational limit on compact contours. For every fixed coefficient, its integrand tends uniformly to the rational one away from its prescribed source cycles. This argument establishes coefficientwise compactification. Uniformity of the subsequent infinite sum is a separate bound.

The collision argument also has a trigonometric version: replace Vandermonde differences by $\sinh$ differences in the same small disk. With $J=1/4$, the two source energies satisfy

\[
e_\eta(u)+e_\eta(u+\eta)
=\frac{\sinh^2\eta\cosh\eta}{\sinh(u-\eta)\sinh(u+\eta)},
\qquad
e_\eta(u)=\frac{\sinh^2\eta}{2\sinh u\sinh(u-\eta)}.
\tag{13}
\]

The momentum ratio similarly telescopes to $\sinh(u+\eta)/\sinh(u-\eta)$. Thus its fused source is holomorphic near zero before taking the isotropic limit as well.

## Uniform norm of the mixed factor

The factor isolated in (3) admits an additional bound that is uniform in the integration order. This does not bound the other determinant factors.

Take $|a|=R$, $|b|=r$ with $0<r<R<1$, and use normalized angular measures on each circle. Write $q=r/R$ and

\[
\mathcal I_{L,K}
=\frac1{L!K!}\int|\mathcal S_{L,K}(a,b)|^2\,d\theta^L d\phi^K.
\]

For $L\geq K$, put $p=L-K$. The Cauchy–Vandermonde determinant has $K$ Cauchy columns and $p$ polynomial columns $1,a,\ldots,a^{p-1}$. After normalizing the polynomial columns, they are orthogonal to the negative Fourier modes of $1/(a-b)$. The latter kernel has singular values $R^{-1}q^j$, $j\geq0$. Andréief's finite-dimensional determinant identity and the elementary symmetric polynomial of these squared singular values give

\[
\boxed{
\mathcal I_{L,K}
=R^{p(p-1)-2K}
\frac{q^{K(K-1)}}{\prod_{j=1}^{K}(1-q^{2j})},
\qquad L\geq K.
}
\tag{14}
\]

For $K\geq L$, put $p=K-L$. Use polynomial columns in $b$ instead. Subtracting their projection from the Cauchy columns removes the first $p$ Fourier modes, so the remaining singular values are $R^{-1}q^{p+j}$. Therefore

\[
\boxed{
\mathcal I_{L,K}
=r^{p(p-1)}R^{-2L}
\frac{q^{L(L-1)+2pL}}{\prod_{j=1}^{L}(1-q^{2j})},
\qquad K\geq L.
}
\tag{15}
\]

For completeness, the symmetric-polynomial identity used here follows by choosing increasing nonnegative integers $j_1<\cdots<j_k$, then writing $j_s=(s-1)+d_1+\cdots+d_s$ with $d_s\geq0$:

\[
\sum_{0\leq j_1<\cdots<j_k}q^{2\sum j_s}
=\frac{q^{k(k-1)}}{\prod_{s=1}^k(1-q^{2s})}.
\]

Since the denominator product has a strictly positive limit, (14)–(15) imply constants $c_0,C_0,C_1>0$, depending only on the two radii, such that

\[
\mathcal I_{L,K}\leq C_0\exp[-c_0(L+K)^2+C_1(L+K)].
\tag{16}
\]

Thus the mixed-source geometry itself allows fixed contours and strong order suppression. The analytic quotient $\mathcal A_n$ and the first determinant still depend on all variables and may grow with $n$. A complete convergence proof must retain those factors; the Cauchy estimate alone does not determine the long-time profile.
