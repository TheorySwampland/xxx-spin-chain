# Exact mixed-spin kernel from a Racah Jacobi matrix

Date: 2026-10-29. Status: complete finite-dimensional algebraic derivation, not independently reviewed. No numerical calculation was performed.

The closed mixed-auxiliary-spin kernel proposed in [Ilievski, Medenjak and Prosen, equation (S32)](https://arxiv.org/pdf/1506.05049v2) follows from an explicit Racah diagonalization of the singlet matrix. The proof below derives the finite-grid orthogonality and its normalization directly. It does not assume the proposed kernel, an auxiliary large-spin extrapolation, or a parameter-specific orthogonality norm from a table.

This resolves a static finite-matrix identity used by the conserved-charge construction. It does not determine the momentum-dependent physical spin resolvent or the stationary KPZ profile.

## Statement and congruence

Let

\[
a\geq1,\qquad 2a-2\in\mathbb Z_{\geq0},\qquad b\geq a,
\qquad c_a=a^2-\frac14,\quad c_b=b^2-\frac14.
\]

The physical auxiliary spins are \(s=a-1/2\), \(s'=b-1/2\). The proof also allows real \(b\geq a\).

Use the exact matrix \(M_{ab}(\tau)\) in [conserved-charge dressing](conserved-charge-dressing.md), on \(j=1,\ldots,2a-1\):

\[
M_{jj}=\frac{j(j+1)}4
\left[2(a^2+b^2+\tau^2)-j(j+1)\right],
\]

\[
M_{j,j+1}
=-\frac{j(j+1)(j+2)}4
\sqrt{\frac{[4a^2-(j+1)^2][4b^2-(j+1)^2]}
{(2j+1)(2j+3)}}.
\tag{1}
\]

Define

\[
D_{jj}=\sqrt{\frac{j(j+1)}2}.
\]

Then

\[
M_{ab}(\tau)=D(\tau^2I+J_{ab})D,
\]

\[
(J_{ab})_{jj}=a^2+b^2-\frac{j(j+1)}2,
\]

\[
(J_{ab})_{j,j+1}
=-\frac12
\sqrt{\frac{j(j+2)[4a^2-(j+1)^2][4b^2-(j+1)^2]}
{(2j+1)(2j+3)}}.
\tag{2}
\]

Since \(D_{11}=1\), the first diagonal inverse entry is unchanged by this congruence.

The result is

\[
\boxed{
\frac43c_ac_b(M_{ab}(\tau)^{-1})_{11}
=\sum_{\ell=1}^{2a-1}
\frac{\ell(\ell+2(b-a))(2a-\ell)(2b+\ell)}{4ab}
\frac{b-a+\ell}{(b-a+\ell)^2+\tau^2}.
}
\tag{3}
\]

The identity holds for every real \(\tau\), and as a meromorphic identity wherever the inverse exists.

## Finite Racah lattice

Put

\[
N=2a-2,\qquad d=b-a,\qquad c=2d+2=2b-N,
\]

\[
x=0,\ldots,N,\qquad
\lambda_x=x(x+c),\qquad r_x=d+x+1.
\tag{4}
\]

The spectral nodes sought for \(J_{ab}\) are
\(\lambda_x+(d+1)^2=r_x^2\).

For \(0\leq n\leq N\), define the terminating polynomial

\[
P_n(\lambda_x)
=\sum_{m=0}^n
\frac{(-n)_m(n+3)_m(-x)_m(x+c)_m}
{(2)_m(2b+2)_m(-N)_m\,m!}.
\tag{5}
\]

The sum is well-defined because \(m\leq n\leq N\); for \(N=0\), it consists only of its value-one term. These are Racah polynomials with
\((\alpha,\beta,\gamma,\delta)=(1,1,1-2a,2b)\),
but the needed identities will be proved below. This identification agrees with the standard terminating definition in [Koekoek and Swarttouw, Section 1.2](https://arxiv.org/pdf/math/9602214).

Let

\[
Q_x=(x+1)(x+2d+1)(N+1-x)(x+2b+1)(x+d+1)>0,
\]

\[
Z=\sum_{x=0}^NQ_x,\qquad \rho_x=Q_x/Z.
\tag{6}
\]

## Difference operator and orthogonality

On the finite \(x\)-grid, set

\[
p_x=
\frac{(x+2)(x+2b+2)(N-x)(x+c)}
{(2x+c)(2x+c+1)},
\]

\[
q_x=
\frac{x(x+c-2)(N+2-x)(x+2b)}
{(2x+c-1)(2x+c)}.
\tag{7}
\]

Thus \(p_N=q_0=0\), and all interior rates are positive. Define

\[
(\mathscr Df)(x)
=p_x[f(x)-f(x+1)]
+q_x[f(x)-f(x-1)].
\tag{8}
\]

Direct cancellation of adjacent factors in (6)–(7) proves

\[
\rho_xp_x=\rho_{x+1}q_{x+1}.
\]

Hence \(\mathscr D\) is self-adjoint and nonnegative for
\(\langle f,g\rangle_\rho=\sum_x\rho_x\overline{f(x)}g(x)\).

The eigenpolynomial equation can be proved without a summation formula. Define

\[
f_m(x)=(-x)_m(x+c)_m
=(-1)^m\prod_{r=0}^{m-1}
\big[\lambda_x-r(r+c)\big].
\]

Substitution into (8) gives the triangular action

\[
\boxed{
\mathscr Df_m
=m(m+3)f_m
+m(m+1)(m+2b+1)(N-m+1)f_{m-1}.
}
\tag{9}
\]

For an elementary verification, use

\[
\frac{f_m(x+1)}{f_m(x)}
=\frac{x+1}{x+1-m}\frac{x+c+m}{x+c},
\]

\[
\frac{f_m(x-1)}{f_m(x)}
=\frac{x-m}{x}\frac{x+c-1}{x+c+m-1}
\]

in (8), then clear denominators. The resulting polynomial identity extends through the apparent zeros.

If \(u_m(n)\) denotes the coefficient of \(f_m\) in (5), its adjacent ratio is

\[
\frac{u_{m+1}(n)}{u_m(n)}
=\frac{m(m+3)-n(n+3)}
{(m+1)(m+2)(m+2b+2)(m-N)}.
\tag{10}
\]

Combining (9) and (10), the coefficient of each \(f_m\) is exactly
\(n(n+3)u_m(n)\). Therefore

\[
\boxed{\mathscr DP_n=n(n+3)P_n.}
\tag{11}
\]

The eigenvalues \(n(n+3)\), \(0\leq n\leq N\), are distinct. Self-adjointness proves that the \(P_n\) are orthogonal under the positive weights (6). Their degrees in \(\lambda_x\) are \(n\), and the nodes \(\lambda_x\) are distinct, so they form a basis of all functions on the grid.

## Derivation of the Jacobi recurrence

Write \(H_n=\langle P_n,P_n\rangle_\rho\), so \(H_0=1\). Orthogonality implies that multiplication by \(\lambda\) is tridiagonal in the \(P_n\) basis.

The leading coefficient of \(P_n\), as a polynomial in \(\lambda\), is

\[
L_n=\frac{(n+3)_n}{(2)_n(2b+2)_n(-N)_n}.
\]

For \(n<N\),

\[
\frac{L_n}{L_{n+1}}
=-\frac{(n+3)(n+2b+2)(N-n)}
{2(2n+3)}
=-A_n.
\tag{12}
\]

The ratio of its next coefficient to \(L_n\) is

\[
s_n=
-\sum_{r=0}^{n-1}r(r+c)
-\frac{n(n+2b+1)(N-n+1)}2.
\tag{13}
\]

This follows from the \(m=n\) and \(m=n-1\) terms in (5). Thus the diagonal multiplication coefficient, for \(n<N\), is

\[
s_n-s_{n+1}
=N(b+1)-\frac{n(n+3)}2.
\tag{14}
\]

Since \(P_n(0)=1\) for every \(n\), evaluation at the grid point \(\lambda_0=0\) determines the remaining recurrence coefficient. The result is

\[
\lambda P_n
=-A_nP_{n+1}+(A_n+C_n)P_n-C_nP_{n-1},
\tag{15}
\]

\[
A_n=\frac{(n+3)(n+2b+2)(N-n)}{2(2n+3)},
\qquad
C_n=\frac{n(2b-n-1)(n+N+3)}{2(2n+3)}.
\tag{16}
\]

Here \(C_0=A_N=0\). The algebraic identity
\(A_n+C_n=N(b+1)-n(n+3)/2\)
checks the diagonal in (14).

The upper endpoint can also be obtained directly, rather than extrapolated. The polynomial
\(\prod_{x=0}^N(\lambda-\lambda_x)\)
vanishes on the grid. Reducing \(\lambda P_N\) modulo this polynomial makes its diagonal coefficient

\[
s_N+\sum_{x=0}^N\lambda_x
=\frac{N(2b-N-1)}2=C_N.
\]

This proves (15) also at \(n=N\).

Self-adjointness of multiplication by \(\lambda\) gives

\[
\frac{H_{n+1}}{H_n}=\frac{C_{n+1}}{A_n}.
\tag{17}
\]

Consequently the orthonormal polynomials \(p_n=P_n/\sqrt{H_n}\) have off-diagonal multiplication coefficients
\(-\sqrt{A_nC_{n+1}}\).

After adding \((d+1)^2\), their diagonal coefficients are

\[
(d+1)^2+A_n+C_n
=a^2+b^2-\frac{(n+1)(n+2)}2.
\tag{18}
\]

Also

\[
A_nC_{n+1}
=\frac{(n+1)(n+3)
[4a^2-(n+2)^2][4b^2-(n+2)^2]}
{4(2n+3)(2n+5)}.
\tag{19}
\]

Equations (18)–(19), with \(j=n+1\), match exactly the matrix (2).

## Spectral weight and normalization

The square matrix

\[
U_{nx}=\sqrt{\rho_x}\,p_n(\lambda_x)
\]

is orthogonal by the preceding finite-grid construction. Equations (15)–(19) give the explicit diagonalization

\[
\boxed{
J_{ab}=U\,\operatorname{diag}(r_x^2)_{x=0}^N\,U^{\mathsf T}.
}
\tag{20}
\]

Since \(p_0=1\), its first-site spectral weights are exactly \(\rho_x\).

It remains to evaluate \(Z\). Put \(S=a+b\), and use \(r=d+x+1\). Then

\[
Q_x=r(r^2-d^2)(S^2-r^2),\qquad
r=d+1,d+2,\ldots,S-1.
\]

An explicit discrete antiderivative is

\[
\begin{aligned}
F(r)={}&-\frac{r^2(r+1)^2(2r^2+2r-1)}{12}\\
&+\frac{(S^2+d^2)r^2(r+1)^2}{4}
-\frac{d^2S^2r(r+1)}2,
\end{aligned}
\]

for which \(F(r)-F(r-1)=r(r^2-d^2)(S^2-r^2)\). Therefore

\[
\boxed{
Z=F(S-1)-F(d)
=\frac{16}{3}ab\,c_ac_b
=\frac{ab(4a^2-1)(4b^2-1)}3.
}
\tag{21}
\]

This polynomial telescoping remains valid for half-integer or other real starting \(d\), because the lattice step is one.

In terms of \(\ell=x+1\), the normalized spectral weight is

\[
\boxed{
\rho_x=
\frac{3\,\ell(\ell+2d)(2a-\ell)(2b+\ell)(d+\ell)}
{16ab\,c_ac_b}.
}
\tag{22}
\]

Combining (20)–(22) with \(D_{11}=1\) yields

\[
(M_{ab}(\tau)^{-1})_{11}
=\sum_{x=0}^N\frac{\rho_x}{r_x^2+\tau^2}.
\]

Multiplication by \(\frac43c_ac_b\) proves (3).

For \(a=1\), the construction has \(N=0\), \(J_{1b}=(b^2)\), and one unit spectral mass. This case is included directly without extending any terminating polynomial beyond its single term. The case \(a=b\) is nonsingular throughout.

## Consequence for the auxiliary kernel

The diagonalization proves

\[
\operatorname{spec}(J_{ab})
=\{(b-a+\ell)^2:\ell=1,\ldots,2a-1\}.
\tag{23}
\]

In particular \(M_{ab}(\tau)>0\) for real \(\tau\), and the kernel is a positive finite sum of Cauchy kernels. As one elementary consequence,

\[
\kappa_{aa}(0)
=\frac1{4a^2}
\sum_{\ell=1}^{2a-1}\ell(4a^2-\ell^2)
=a^2-\frac14.
\]

This recovers the diagonal identity previously obtained by a direct ground-state transform, now inside the full mixed-spin formula.

There is also an explicit finite-rank off-diagonal structure after Fourier transformation in the **auxiliary spectral difference** \(\tau\). Define

\[
\widehat\kappa_{ab}(\omega)
=\int_{\mathbb R}e^{-i\omega\tau}\kappa_{ab}(\tau)\,d\tau,
\qquad x=|\omega|.
\]

The Fourier transform is

\[
\widehat\kappa_{ab}(\omega)
=\frac{\pi}{4ab}
\sum_{\ell=1}^{2a-1}
\ell(\ell+2d)(2a-\ell)(2b+\ell)e^{-(d+\ell)x}.
\tag{24}
\]

For \(b\geq a\), let

\[
F_a(x)=\sum_{\ell=1}^{2a-1}
\ell(2a-\ell)e^{(a-\ell)x}.
\]

Expanding the coefficient in \(b\) gives

\[
\boxed{
\widehat\kappa_{ab}(\omega)
=\frac{\pi}{a}e^{-bx}
\left[
\left(b-\frac{a^2}{4b}\right)F_a(x)
-F_a'(x)+\frac{F_a''(x)}{4b}
\right].
}
\tag{25}
\]

Thus on the ordered region \(b\geq a\), it is a sum of three separated terms with \(b\)-dependence
\(be^{-bx},e^{-bx},b^{-1}e^{-bx}\).
This is a concrete simplification for analyzing the complete static Gram operator, beyond selecting a sparse auxiliary-spin family.

The Fourier variable in (24)–(25) is not the microscopic spatial momentum or physical frequency. The result establishes the exact auxiliary kernel and its spectral structure. Physical quasilocal charge admissibility and dynamical current estimates still require their own arguments; the stationary KPZ two-point limit remains a separate unresolved problem.
