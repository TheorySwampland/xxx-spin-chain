# Rational source separated jet

Date: 2026-11-15. Status: an exact finite-jet calculation for the compact rational candidate, not independently reviewed. Only exact symbolic residue manipulation was used; no simulation or numerical quadrature was performed.

The compact rational generating candidate passes its first separated-spin time test. With the conventions of [the direct determinant route](high-temperature-determinant-route.md), put

\[
\widetilde q_2(m,t)=\left.\partial_\kappa^2\mathscr Q^{\rm rat}_\kappa(m,t)\right|_{\kappa=1},
\qquad
\widetilde F_m(t)=2\Delta_m\widetilde q_2(m,t)-1.
\]

Then

\[
\boxed{
[t^2]\widetilde q_2(1,t)=[t^2]\widetilde q_2(2,t)=0,
\qquad
[t^2]\widetilde F_1(t)=\frac14.
}
\tag{1}
\]

The last coefficient equals the actual XXX result \(F(1,t)=t^2/4+O(t^4)\). The [first source jet](rational-source-first-jet.md) supplied only \([t^2]\widetilde q_2(0,t)=1/8\); all three spatial source arguments are now present for the centered difference at separation one. A three-variable sector is necessary: its contribution \(+1/8\) cancels the two-variable contribution \(-1/8\) at \(m=1\). Thus the new check tests both the spatial source and a higher determinant order.

Equation (1) alone does not identify the generating functions or prove all microscopic time jets. The parallel [physical endpoint theorem](physical-rational-source.md) identifies the spin source by a different argument, using uniform thermal bounds and the adopted published representation. This direct residue calculation supplies an independent first separated coefficient; the collective large-time profile remains unresolved.

## One-family radius bound

The mixed-source factorization permits a sharper time-jet cutoff than shrinking every source radius together. Write \(L\) sources as \(a_i\) near zero and \(K\) sources as \(1+b_j\) near one. For fixed outer \(a\) contours, shrink all \(b\) contours, retaining \(|b_j|<|a_i|\). Both determinants contribute a shifted-family Vandermonde, so the full holomorphic numerator contains \(\Delta(b)^2\). Its degree is \(K(K-1)\). Every shifted spatial factor contributes a zero of order \(m\):

\[
h(1+b)^{-m}=\left(\frac b{1+b}\right)^m,
\qquad h(z)=\frac z{z-1}.
\]

At time order \(k\), the source-energy poles can lower the total shifted degree by at most \(k\). The \(K\) contour differentials supply the remaining degree \(K\). All mixed denominators are holomorphic in the shrinking \(b\) disks, because the \(a\) contours remain fixed. Radius invariance therefore proves

\[
\boxed{
K(m+K)>k
\quad\Longrightarrow\quad
[t^k]\mathscr Q^{\rm rat}_{\kappa;L,K}(m,t)=0.
}
\tag{2}
\]

The identity holds before the counting derivative. By [integrated collision cancellation](rational-source-contour.md), one may instead place the \(a\) contours inside the \(b\) contours and shrink only them. The same argument gives the companion condition

\[
\boxed{
L(L-m)>k
\quad\Longrightarrow\quad
[t^k]\mathscr Q^{\rm rat}_{\kappa;L,K}(m,t)=0.
}
\tag{3}
\]

These conditions supplement, rather than replace, the common-radius condition

\[
L^2+K^2-LK-m(L-K)\leq k.
\tag{4}
\]

In particular, (2)–(3) imply the improved common cutoff

\[
n=L+K\leq\sqrt{m^2+4k}.
\]

For integer \(m\geq0\), the sharper integer statement is \(K\leq r_*\), \(L\leq m+r_*\), and \(n\leq m+2r_*\), where \(r_*=\lfloor(\sqrt{m^2+4k}-m)/2\rfloor\). Condition (4) may further remove sectors inside these bounds.

For \(m=1,k=2\), the only possible nonstatic sectors are \((L,K)=(1,0),(0,1),(2,0),(1,1),(2,1)\). For \(m=2,k=2\), every shifted sector vanishes by (2), and (3) leaves only the pure sectors \(L=1,2\). This proves completeness of the finite calculation below without estimating an infinite remainder. Normal convergence in [the series note](rational-series-convergence.md) justifies reading the resulting coefficient from the full candidate.

## Source coefficient table

The [companion residue calculation](rational-source-separated-jet-calculation.md) evaluates the one- and two-variable contributions. The entries below are the second counting derivatives of the quadratic-time coefficient, including the sector multiplicity and \(1/[2^n(n!)^2]\):

| Spatial argument | One variable | Two variables, pure | Two variables, mixed | Three variables | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(m=0\) | \(1/2\) | \(0\) | \(-3/8\) | \(0\) | \(1/8\) |
| \(m=1\) | \(0\) | \(-1/8\) | \(0\) | \(1/8\) | \(0\) |
| \(m=2\) | \(0\) | \(0\) | \(0\) | \(0\) | \(0\) |

The first row is the earlier zero-separation calculation. The last column at \(m=1\) includes the \((2,1)\) sector derived next. The \(n=0\) term is time independent. Equations (2)–(4) eliminate all entries beyond the table.

## Three-variable contribution at separation one

Use sources \((a_1,a_2,1+b)\), with \(|b|<|a_i|\), and thermal variables \(w_1,w_2,w_3\). Define

\[
g(w)=\frac1{w(w^2-1)},
\quad
\mathcal G(w)=\det[g(w_j),g'(w_j),g''(w_j)]_{j=1}^3,
\]

\[
B_\kappa(w)
=\left.\frac{\det M_\kappa(w;a_1,a_2,1+b)}{a_2-a_1}\right|_{a_1=a_2=b=0}.
\tag{5}
\]

The quotient extends holomorphically to the source diagonal. In the notation of the contour factorization,

\[
\mathcal A_3(w;0,0,0)=-\frac12\mathcal G(w),
\qquad
\frac{\mathcal N(w;0,0)}{\mathcal D(0,0)}
=-\prod_{j=1}^3w_j(w_j-1)^2.
\tag{6}
\]

The total degree in (4) equals two, precisely the chosen time order. Only the leading homogeneous source terms survive. Their universal source residue is

\[
\begin{aligned}
&\oint\frac{da_1\,da_2\,db}{(2\pi i)^3}
\frac{(a_2-a_1)^2}{(a_1-b)(a_2-b)}
\frac b{a_1a_2}
\frac14\left(-\frac1{a_1}-\frac1{a_2}+\frac1b\right)^2\\
&\hspace{35mm}=-\frac12.
\end{aligned}
\tag{7}
\]

Indeed the inner \(b\) residue only sees \(1/(4b^2)\) from the squared energy. The remaining \(a\) residue is the coefficient of \((a_1a_2)^{-1}\) in \((a_2-a_1)^2/(4a_1^2a_2^2)\), which is \(-1/2\). The quadratic exponential coefficient supplies another factor \(-1/2\).

There are three placements of the shifted source. Their explicit prefactor is

\[
\frac{3\kappa^{1-3+1}}{2^3(3!)^2}=\frac{\kappa^{-1}}{96}.
\]

Including (6), (7), and the thermal spatial factor \(\prod_jh(w_j)\) therefore gives

\[
[t^2]\mathscr Q^{(3)}_\kappa(1,t)
=\frac{\kappa^{-1}}{768}
\oint\prod_{j=1}^3\frac{dw_j}{2\pi i}\,
\mathcal G(w)\det\mathcal C_\kappa(w),
\tag{8}
\]

where \(\det\mathcal C_\kappa=\prod_jw_j^2(w_j-1)B_\kappa\). For a row with coordinate \(w=w_j\), put

\[
D_j^- =\prod_{l=1}^3(w_j-w_l-1),
\qquad
D_j^+ =\prod_{l=1}^3(w_j-w_l+1).
\]

The three columns of that row are

\[
\begin{aligned}
\mathcal C_{j1}&=
\frac{w(w-1)^2(w-2)}{D_j^-}
+\kappa\frac{w^2(w-1)(w+1)}{D_j^+},\\
\mathcal C_{j2}&=
\frac{(w-1)(w-2)(2w-1)}{D_j^-}
+\kappa\frac{w(w-1)(2w+1)}{D_j^+},\\
\mathcal C_{j3}&=
\frac{w^2(w-1)^2}{D_j^-}
+\kappa\frac{w^2(w+1)^2}{D_j^+}.
\end{aligned}
\tag{9}
\]

This matrix is holomorphic throughout the thermal product disk, since \(2c<1\). At the joint origin the lowest column degrees are one, zero and two. Since \(D_j^-(0)=-1\) and \(D_j^+(0)=1\), the degree-three part of its determinant is

\[
\det[2w_j,2,(\kappa-1)w_j^2]
=-4(\kappa-1)\Delta(w).
\tag{10}
\]

The only singular terms of \(g,g',g''\) at zero are respectively \(-w^{-1},w^{-2},-2w^{-3}\). For any holomorphic alternating function \(A(w_1,w_2,w_3)\), it follows that

\[
\oint\prod_j\frac{dw_j}{2\pi i}\,
\mathcal G(w)A(w)
=12[w_1^0w_2^1w_3^2]A(w).
\tag{11}
\]

Terms of higher degree in (9) cannot contribute. Equations (10)–(11) make the integral in (8) equal \(-48(\kappa-1)\), proving

\[
\boxed{
[t^2]\mathscr Q^{(3)}_\kappa(1,t)
=\frac{\kappa^{-1}-1}{16},
\qquad
[t^2]\left.\partial_\kappa^2\mathscr Q^{(3)}_\kappa(1,t)\right|_1
=\frac18.
}
\tag{12}
\]

At \(m=2\), the same sector vanishes already by (2), without any subleading confluent calculation.

## Microscopic comparison and limitation

With the fixed Hamiltonian and \(j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z\),

\[
\delta S_x^z=j_{x-1}-j_x,
\qquad
\tau(j_xj_y)=\frac18\mathbf1_{x=y}.
\]

Skew-adjointness of \(\delta\) gives \(\partial_t^2F(1,0)=1/2\), hence \([t^2]F(1,t)=1/4\). The candidate now yields independently

\[
[t^2]\widetilde F_1
=2\left(0-2\cdot0+\frac18\right)=\frac14.
\]

The cancellation is exact at the physical coupling and time normalization. It is a single separated-spin coefficient, not an all-order source identity by this method. Further microscopic targets, including the exact fourth-order spatial stencil, are recorded in [the microscopic propagation note](microscopic-propagation-jet.md). Physical identification for arbitrary fixed real time is supplied separately by the linked endpoint theorem; these finite coefficients do not evaluate its hydrodynamic asymptotic.
