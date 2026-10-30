# The residual carrier covariance under boundary iteration

Date: 2026-10-29. Status: exact finite-channel representation and two-iteration Jacobi reduction, not independently reviewed. No numerical computation was performed.

The conserved-spin subtraction from the iterated current primitive leaves a nonzero carrier covariance. Its covariance after one boundary transformation is an explicit difference of two positive tridiagonal inverse entries. In particular it remains of order $a^4$ as $a\to\infty$. The continuum limit of those inverse entries is controlled uniformly: one branch is an explicit Wilson-polynomial operator, and the other is its bounded diagonal perturbation. This establishes a concrete one-dimensional reduction for two probes. It does not give decay in the number of boundary iterations or decide whether the residual carrier is a susceptibility coboundary.

## Convention

Let

\[
a=s+\frac12,\qquad c=s(s+1)=a^2-\frac14,\qquad
\chi=\frac c3,\qquad r_a=1-a^{-2},
\]

and let $\theta=\theta_{s,0}$ be the zero-rapidity boundary transformation. All susceptibility pairings have zero spatial momentum. Define

\[
D=B_a^z-4\chi S^z,
\qquad H_r=(D,\theta^rD)_0.
\tag{1}
\]

The exact boundary-spin identities give

\[
(S^z,B_a^z)_0=\chi,\qquad
\theta(S^z)=S^z,
\qquad
\boxed{H_0=\frac{2c(a^2-1)}9.}
\tag{2}
\]

The statement $\theta(S^z)=S^z$ is in the zero-momentum susceptibility quotient, not a pointwise identity of spin densities. These are the conventions of [the iterated-current construction](iterated-current-gauge.md).

## An endpoint resolvent for every iteration number

For $n$ independent auxiliary spins, write $X_i=S_i^z$ and

\[
V_n=U_n\cdots U_1,
\qquad
U_i=\frac{\frac12+\boldsymbol\sigma\cdot\boldsymbol S_i}{a},
\qquad
\mathcal E_n(X)=\operatorname{tr}_{1/2}
\bigl[V_n^\dagger(I\otimes X)V_n\bigr].
\tag{3}
\]

The common-cut embedding sends $X_i$ to $\theta^{i-1}(B_a^z)$. Its factors commute and have product normalized trace. Extending the cut by $m$ physical sites propagates auxiliary observables by $\mathcal E_n^m$.

For $i<j$, the half-chain tensor decomposition makes the cross-cut correlation vanish when the later carrier is placed at the same cut or to its right. Only the opposite ordering contributes to the spatial susceptibility. Therefore, for $r\geq1$ and $n=r+1$,

\[
\boxed{
(B_a^z,\theta^rB_a^z)_0
=\left\langle X_1,(I-\mathcal E_n)^{-1}X_n\right\rangle,
\qquad
H_r=\left\langle X_1,(I-\mathcal E_n)^{-1}X_n\right\rangle-4\chi^2.
}
\tag{4}
\]

The inverse acts on centered auxiliary matrices. The $m=0$ term has zero endpoint pairing, so including it causes no contact correction. Its existence and absolute summability follow from [composite-carrier absorption](composite-carrier-gap.md). Formula (4) is exact at every fixed $n$; its matrix dimension still grows with $n$.

## Local operator-rank transition

The two-probe case admits a further reduction. On the one-probe operator Hilbert space, define

\[
L_\alpha X=S^\alpha X,\qquad
R_\alpha X=XS^\alpha,\qquad
J=L-R,\qquad K=L+R.
\]

The adjoint Casimir $J^2$ has eigenvalue $j(j+1)$ on operator rank $j=0,\ldots,2s$. Expanding the gate conjugation gives

\[
UXU=E(X)+\sigma^\alpha F_\alpha(X),
\qquad
E|_j=e_jI,\qquad e_j=1-\frac{j(j+1)}{2a^2},
\]

\[
F_\alpha=\frac{2K_\alpha-[J^2,K_\alpha]}{4a^2},
\qquad
G_\alpha:=F_\alpha^\dagger
=\frac{2K_\alpha+[J^2,K_\alpha]}{4a^2}.
\tag{5}
\]

Consequently the two-probe channel is

\[
\boxed{\mathcal E_2=E\otimes E+\sum_\alpha G_\alpha\otimes F_\alpha.}
\tag{6}
\]

The operator $K$ connects only adjacent operator ranks. If its upward reduced matrix element is denoted by $R_j$, the standard spin addition formula gives

\[
\boxed{R_j^2=(j+1)\,[4a^2-(j+1)^2].}
\tag{7}
\]

For example, $K_zI=2S^z$, and (7) gives its squared norm $4\chi$. Equations (5) give the scalar coefficients of these rank transitions:

\[
\begin{array}{c|cc}
&j\to j+1&j\to j-1\\ \hline
F&-j/(2a^2)&(j+1)/(2a^2)\\
G&(j+2)/(2a^2)&(1-j)/(2a^2).
\end{array}
\tag{8}
\]

## The odd vector ladder

The total-rank-one, spin-time-reversal-odd sector is spanned by the coupled local operator ranks

\[
A_j=(j,j+1),\qquad B_j=(j+1,j),
\qquad j=0,\ldots,2s-1.
\]

Choose normalized vectors with

\[
A_0=\frac{S_2^z}{\sqrt\chi},\qquad
B_0=\frac{S_1^z}{\sqrt\chi},
\]

and choose the common phase of $A_j,B_j$ so that the arm transition below is positive. Probe reversal interchanges $A_j$ and $B_j$. The required scalar contractions of $K_1\cdot K_2$ are

\[
t_j=\frac{4a^2-(j+1)^2}{(2j+1)(2j+3)},
\qquad
\langle A_{j+1},K_1\cdot K_2 A_j\rangle
=-\frac{R_jR_{j+1}}{2j+3}.
\tag{9}
\]

They follow from the two saturated Racah symbols

\[
\left\{\begin{matrix}j&j+1&1\\j&j+1&1\end{matrix}\right\}
=\frac{2}{(2j+1)(2j+2)(2j+3)},
\qquad
\left\{\begin{matrix}j&j+1&1\\j+2&j+1&1\end{matrix}\right\}
=\frac1{2j+3}.
\]

Each finite Racah sum has exactly one nonzero summand, so no asymptotic recoupling approximation is involved.

Put

\[
d_j=e_je_{j+1},\qquad
c_j^+=\frac{(j+2)^2t_j}{4a^4},\qquad
c_j^-=\frac{j^2t_j}{4a^4},
\]

\[
p_j=\frac{(j+1)(j+2)R_jR_{j+1}}{4a^4(2j+3)},
\qquad
q_j=\frac{j(j+3)R_jR_{j+1}}{4a^4(2j+3)}.
\tag{10}
\]

The diagonal entries of $\mathcal E_2$ are $d_j$. Its remaining nonzero entries are

\[
\begin{aligned}
A_j\longrightarrow B_j &:c_j^+,&
B_j\longrightarrow A_j &:c_j^-,\\
A_j\longrightarrow A_{j+1} &:p_j,&
A_{j+1}\longrightarrow A_j &:q_j,\\
B_j\longrightarrow B_{j+1} &:q_j,&
B_{j+1}\longrightarrow B_j &:p_j.
\end{aligned}
\tag{11}
\]

Every off-diagonal entry is nonnegative. The endpoints are special: $q_0=c_0^-=0$, $d_0=r_a$, and

\[
c_0^+=\frac{4\chi}{a^4},
\qquad
p_0^2=\frac{8c(a^2-1)}{9a^8}.
\tag{12}
\]

In particular, $B_0$ is a right eigenvector and $A_0$ is a left eigenvector with eigenvalue $r_a$. The direct transition $A_0\to B_0$ contributes exactly $4\chi^2$ to (4). The entire residual $H_1$ comes from paths through the interior ladder $j\geq1$.

## Two scalar Jacobi matrices

Let $T$ be the compression of the ladder to $j=1,\ldots,m$, with $m=2a-2$. The diagonal similarity

\[
D_{A_j}=\sqrt{\frac j{j+2}},\qquad
D_{B_j}=\sqrt{\frac{j+2}{j}}
\tag{13}
\]

makes $D^{-1}TD$ symmetric. Its two arms have identical nearest-neighbor entries $\sqrt{p_jq_j}$, and its rung entry is $\sqrt{c_j^+c_j^-}$. Taking the symmetric and antisymmetric arm combinations reduces it to two scalar Jacobi matrices $J_+$ and $J_-$. Define $M_\pm=a^4(I-J_\pm)$. Their entries are

\[
\boxed{
(M_\pm)_{jj}
=\frac{(j+1)^2[4a^2-j(j+2)]}{4}
\mp\frac{j(j+2)[4a^2-(j+1)^2]}{4(2j+1)(2j+3)},
}
\tag{14}
\]

\[
\boxed{
(M_\pm)_{j,j+1}
=-\frac{(j+1)(j+2)}{4(2j+3)}
\sqrt{j(j+3)[4a^2-(j+1)^2][4a^2-(j+2)^2]}.
}
\tag{15}
\]

Both matrices are positive definite. Indeed, the full odd-vector channel is block triangular with endpoint eigenvalues $r_a,r_a$ and interior block $T$. Complete auxiliary absorption puts its spectrum strictly inside the unit disk. The similarity (13) makes $T$ real symmetric, hence $I-J_\pm$ is positive definite. Their nonpositive off-diagonal entries make their inverses entrywise nonnegative.

Schur complementation at $A_0,B_0$ now gives the exact answer

\[
\boxed{
H_1=\frac{4c^2(a^2-1)}9
\left[(M_+^{-1})_{11}-(M_-^{-1})_{11}\right].
}
\tag{16}
\]

At $a=1$ the interior is empty and $D=0$ in susceptibility, so $H_1=0$. For $a>1$ the finite inverses in (16) can equivalently be evaluated by their continued fractions. This is an exact one-dimensional representation, with dimension $2a-2$, not an iteration in the number $r$ of boundary transformations.

## A nonzero residual of order $a^4$

The difference $M_--M_+$ is a strictly positive diagonal matrix. Therefore

\[
M_+^{-1}-M_-^{-1}
=M_+^{-1}(M_--M_+)M_-^{-1}
\]

has a strictly positive first diagonal entry. Keeping just its first summand and using $(M_\pm^{-1})_{11}\geq1/(M_\pm)_{11}$ gives

\[
(M_+^{-1})_{11}-(M_-^{-1})_{11}
\geq\frac{10(a^2-1)}{(19a^2-14)(21a^2-16)}.
\]

Thus

\[
\boxed{
\frac{40c^2(a^2-1)^2}{9(19a^2-14)(21a^2-16)}
\leq H_1\leq H_0.
}
\tag{17}
\]

The upper bound is simply unitarity of $\theta$ and Cauchy–Schwarz. In particular,

\[
\liminf_{a\to\infty}\frac{H_1}{a^4}\geq\frac{40}{3591},
\qquad
\liminf_{a\to\infty}\frac{H_1}{H_0}\geq\frac{20}{399}.
\tag{18}
\]

The first nontrivial case $s=1$ has one-dimensional $M_\pm$, so the lower bound is exact: $M_+=23/4$, $M_-=25/4$, and $H_1=32/1035$. These are symbolic evaluations of (14)–(16).

## Continuum Jacobi operator

For fixed $j\geq1$, the coefficient limit of $M_\pm/a^2$ is the infinite Jacobi matrix $L_\pm$ with

\[
\boxed{
(L_\pm)_{jj}
=(j+1)^2\mp\frac{j(j+2)}{(2j+1)(2j+3)},
\qquad
(L_\pm)_{j,j+1}
=-\frac{(j+1)(j+2)\sqrt{j(j+3)}}{2j+3}.
}
\tag{19}
\]

These coefficient limits alone would not justify taking the inverse. A uniform lower bound and the relevant limiting realization can both be identified explicitly.

Set $n=j-1$ and introduce the Wilson recurrence coefficients

\[
A_n=\frac{(n+4)(n+2)^2}{2(2n+5)},
\qquad
C_n=\frac{n(n+2)^2}{2(2n+3)}.
\tag{20}
\]

The Jacobi matrix $J_{\rm W}$ with diagonal $A_n+C_n-1/4$ and off-diagonal $-\sqrt{A_nC_{n+1}}$ is the Wilson-polynomial multiplication operator with parameters $(1/2,3/2,3/2,3/2)$. Direct substitution in (19) gives

\[
\boxed{
L_-=2J_{\rm W}+\frac32,
\qquad
L_+=2J_{\rm W}+1+
\operatorname{diag}_{k\geq2}\frac{3}{2(4k^2-1)},
\quad k=j+1.
}
\tag{21}
\]

The standard Wilson orthogonality formula identifies $J_{\rm W}$ with multiplication by $x^2$ on $x\geq0$. For the parameters above its normalized first-vector spectral measure is

\[
\boxed{
\nu(dx)=\frac3{2\pi}
\left|\frac{\Gamma(\frac12+ix)\Gamma(\frac32+ix)^3}
{\Gamma(2ix)}\right|^2dx
=6\pi^2x\left(x^2+\frac14\right)^3
\frac{\sinh(\pi x)}{\cosh^3(\pi x)}\,dx.
}
\tag{22}
\]

Its total mass is one; the unnormalized Wilson integral is $1/3$. The gamma weight and normalization follow from [DLMF, equations 18.25.4–18.25.5](https://dlmf.nist.gov/18.25). The sign chosen for the recurrence off-diagonal only changes alternating polynomial signs.

The exponential decay in $x$ makes polynomials in $x^2$ dense in every graph weight $(1+x^2)^m\nu$. One direct proof extends an orthogonal function evenly to the real line: its Fourier transform is analytic in a strip and all its derivatives at zero vanish. This supplies the finite-sequence operator core and fixes the self-adjoint realization used here. In particular,

\[
\boxed{L_-\geq\frac32I,\qquad L_+\geq I.}
\tag{23}
\]

The minus branch has continuous spectrum $[3/2,\infty)$. The added diagonal in the plus branch tends to zero and is compact, so that branch has essential spectrum $[1,\infty)$ and no spectrum below one. These are spectra of the two-probe spatial channel after scaling; they are not the spectrum of repeated $\theta$ evolution.

## Uniform inversion before taking the limit

The finite matrices retain an exact factorization. On $k=2,\ldots,2a-1$, put

\[
Q_a=\operatorname{diag}\sqrt{1-\frac{k^2}{4a^2}}.
\]

Let $L_\pm^{[a]}$ denote the corresponding finite principal matrix of (19). Equations (14)–(15) give

\[
\boxed{
\frac{M_\pm}{a^2}
=Q_aL_\pm^{[a]}Q_a+(I-Q_a^2).
}
\tag{24}
\]

It follows from (23) that $M_\pm/a^2\geq I$ for every allowed $a>1$. Thus no small eigenvalue is lost through an interchange of limits.

For completeness, the first inverse entry converges by the variational formula

\[
\langle e_1,A^{-1}e_1\rangle
=\sup_v\left(2\operatorname{Re}\langle e_1,v\rangle-\langle v,Av\rangle\right).
\]

Testing fixed finite-support vectors gives the lower limit. For the upper limit, maximizing vectors are uniformly bounded because $A\geq I$; along a weakly convergent subsequence, $Q_av_a$ has the same weak limit. Lower semicontinuity of the closed form of $L_\pm$ and the nonnegative correction in (24) give the opposite inequality. Consequently

\[
\boxed{
\lim_{a\to\infty}\frac{H_1}{a^4}
=\frac49\left[
\langle e_1,L_+^{-1}e_1\rangle
-\langle e_1,L_-^{-1}e_1\rangle
\right].
}
\tag{25}
\]

This is a convergent, exact continuum endpoint resolvent. The minus entry is the explicit one-dimensional integral

\[
\boxed{
\langle e_1,L_-^{-1}e_1\rangle
=\int_0^\infty\frac{\nu(dx)}{2x^2+\frac32}.
}
\tag{26}
\]

Equation (21) also bounds the plus entry by two integrals with the same known measure:

\[
\int_0^\infty\frac{\nu(dx)}{2x^2+\frac{11}{10}}
\leq\langle e_1,L_+^{-1}e_1\rangle
\leq\int_0^\infty\frac{\nu(dx)}{2x^2+1}.
\tag{27}
\]

No numerical evaluation is needed for this identification or for the strictly positive lower bound (18).

## Sequential sphere realization

The same continuum endpoint has an explicit hypergeometric representation. At the normalized label $(\xi,y)=(1,0)$, let $P_i=I-N_iN_i^{\mathsf T}$ and $O_1=2N_1N_1^{\mathsf T}-I$. The sequential-carrier equations are

\[
dN_1=P_1dW-N_1\,du,
\qquad
dN_2=P_2O_1dW+(2P_2N_1-N_2)\,du.
\tag{28}
\]

Their stationary law is the product of two uniform sphere measures. Here $u$ is the spatial stochastic coordinate, not Hamiltonian time. The angle $w=N_1\cdot N_2$ has the self-adjoint generator

\[
L_w=\partial_w\left[(1-w)(1+w)^2\partial_w\right]
\]

in $L^2([-1,1],dw/2)$; see also [the Brownian pair reduction](brownian-pitman-reduction.md). The vector endpoint lies in a different, spin-one sector.

To compute its endpoint pairing, solve $-\mathcal L X=N_2$ with
$X=f(w)N_1+g(w)N_2$. Writing

\[
\mathcal O=(1-w)(1+w)^2\partial_w^2
+(1+w)(1-4w)\partial_w,
\]

Itô's rule gives the exact coupled equation

\[
\begin{aligned}
(\mathcal O-1)f+(1+w)g'+2g&=0,\\
(1+w)f'+(\mathcal O-1-2w)g&=-1.
\end{aligned}
\tag{29}
\]

This system triangularizes. For this calculation only put $v=1+w$ and $E=v\partial_v$, and write

\[
f=(E+2)(h-k),\qquad
g=(E+2)h+Ek.
\]

Substitution in (29) gives

\[
-L_hh=\frac12,
\qquad
(1-L_w)k=\frac12-vh,
\]

\[
L_h=v^2(2-v)\partial_v^2+3v(2-v)\partial_v+(1-v).
\tag{30}
\]

Set $F=vh$ and $x=v/2\in(0,1)$. Let $q=(1-L_w)^{-1}v$. The two required scalar equations become

\[
\boxed{
\left[1-2(1-x)(x\partial_x)^2\right]F=x,
\qquad
\left[1-2\partial_x\bigl(x^2(1-x)\partial_x\bigr)\right]q=2x.
}
\tag{31}
\]

The generator-domain solution has $F(0)=0$, $F(1)=1$, and the natural regular endpoints for $q$. The condition $F(1)=1$ removes the logarithmically divergent vector mode of (29). These scalar equations have unique solutions with the stated endpoint behavior.

The endpoint pairing is

\[
G=\int_0^\infty\mathbb E[N_1^z(0)N_2^z(u)]\,du
=\frac16\int_{-1}^1[f(w)+wg(w)]\,dw.
\]

Integration by parts in (30) gives
$\int_0^2[f+(v-1)g]dv=2-2\int_0^2vk\,dv$.
Self-adjointness of the scalar angle resolvent and $\int_0^2q\,dv=2$ then give $G=\frac13\int_0^2qF\,dv$. Thus the exact continuum value in (25) also equals

\[
\boxed{
\lim_{a\to\infty}\frac{H_1}{a^4}
=\frac23\int_0^1q(x)F(x)\,dx-\frac49.
}
\tag{32}
\]

The equivalence with (25) is obtained by the coupled spherical-harmonic expansion used in (5)–(15). The uniform inverse bound (24) justifies the microscopic limit; the scalar equations do not assume an interchange of an uncontrolled time integral with a diffusion limit.

## Explicit hypergeometric Green function

Both functions in (32) are specified by convergent quadratures. Put

\[
\rho=\frac1{\sqrt2},\qquad
A_\rho=\frac{\Gamma(2\rho+1)}{\Gamma(\rho+1)^2},
\]

\[
\phi_\rho(x)=x^\rho\,{}_2F_1(\rho,\rho;2\rho+1;x),
\qquad
\psi_\rho(x)=x^\rho(1-x)\,{}_2F_1(\rho+1,\rho+1;2;1-x).
\]

Then

\[
\boxed{
F(x)=\frac{\phi_\rho(x)}{A_\rho}
+\frac1{2A_\rho}\int_0^1
\frac{\phi_\rho(\min(x,y))\psi_\rho(\max(x,y))}{1-y}\,dy.
}
\tag{33}
\]

For the other scalar equation put

\[
\eta=\frac{\sqrt3-1}{2},\qquad
C_\eta=\frac{\Gamma(\eta)\Gamma(\eta+2)}{2\Gamma(2\eta+2)},
\]

\[
\phi_\eta(x)=x^\eta\,{}_2F_1(\eta,\eta+2;2\eta+2;x),
\qquad
\psi_\eta(x)=x^\eta\,{}_2F_1(\eta,\eta+2;1;1-x).
\]

The required function is

\[
\boxed{
q(x)=2C_\eta\int_0^1
\phi_\eta(\min(x,y))\psi_\eta(\max(x,y))\,y\,dy.
}
\tag{34}
\]

These formulas follow by direct substitution into the two homogeneous equations. For $F$, the Sturm form has weight $[x(1-x)]^{-1}$ and leading coefficient $2x$; its constant Wronskian is $2A_\rho$. For $q$, the leading coefficient is $2x^2(1-x)$, and the Wronskian is $C_\eta^{-1}$. This fixes the Green coefficients without an unspecified normalization. The endpoint powers satisfy $0<\rho<1$ and $0<\eta<1$, which make the displayed integrals convergent. In particular, (32)–(34) determine the continuum residual by explicit scalar hypergeometric quadrature.

## What remains for the iteration spectrum

Equations (4) and (16) retain the full residual carrier rather than replacing it by its physical one-spin compression. They prove that the residual covariance is not zero after one iteration, even in the large-$a$ limit. They do not rule out summable decay as $r\to\infty$.

For a bounded susceptibility coboundary $D=(I-\theta)Y$, the $\theta$-spectral measure $\mu_D$ must satisfy

\[
\int_{\mathbb T}\frac{\mu_D(d\zeta)}{|1-\zeta|^2}<\infty.
\tag{35}
\]

Conversely this condition constructs such a $Y$ by the unitary spectral theorem. The finite two-probe reduction does not settle (19). A solution requires either a reduction of the growing-probe endpoint resolvents in (4), or control of their generating function near its unit-circle singularity. The geometric local coefficient of the boundary transformation does not supply that control because the interior ladder explicitly carries higher auxiliary ranks.
