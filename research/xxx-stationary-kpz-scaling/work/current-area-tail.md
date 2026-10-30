# The signed current tail and its two-carrier value

Date: 2026-10-30. Status: exact continuum current-sector calculation and controlled two-carrier microscopic limit, not independently reviewed. No numerical calculation was performed.

The signed offsite current tail has an explicit two-carrier coefficient:

\[
\boxed{
\tau_2=\frac{\zeta(3,1/\sqrt2)-\sqrt2}{12}.
}
\tag{1}
\]

Here $\zeta(s,b)$ is the Hurwitz zeta function. This is the coefficient of $a^{-2}$ in the exact microscopic two-iteration spatial tail. Its derivation uses the even vector-current sector, whose continuum Jacobi matrix is a Wilson-polynomial operator with parameters $(0,1,1,2)$. It is distinct from the odd endpoint-carrier sector treated in [the residual-carrier calculation](residual-carrier-channel.md).

For more carriers, reversal rotates the area detector into the output frame. That identity retains cancellations absent from the norm bound $|\tau_n|\leq n/3$. The three-carrier source has an exact rank-three module over the full three-dimensional Gram domain; it does not reduce to the two-carrier angle equation. No conclusion about bounded versus linear growth in $n$ is claimed here.

## Source and reversal

Use the normalized sequential diffusion from [the current-source note](sequential-carrier-source.md), with independent uniform carrier orientations at a common cut. Put

\[
O_i=2N_iN_i^{\mathsf T}-I,
\qquad
M_i=O_1\cdots O_{i-1}N_i,
\qquad
Z_n=\sum_{i<j}M_i\times M_j.
\]

The $M_i$ also have product uniform law. Let $L_n$ be the spatial diffusion generator and let $\Pi$ reverse the original carrier order. Define

\[
\boxed{
\tau_n=-\left\langle\Pi Z_n^\alpha,(-L_n)^{-1}Z_n^\alpha\right\rangle,
}
\tag{2}
\]

whenever the zero-frequency resolvent pairing is represented by that inverse; it may equivalently be read as its Abel limit. The proven source bound is uniform for the Abel resolvent and gives $|\tau_n|\leq n/3$ whenever the limit exists.

Write $Q_n=O_n\cdots O_1$. Then there is the exact detector identity

\[
\boxed{\Pi Z_n=-Q_nZ_n.}
\tag{3}
\]

One direct derivation uses the polynomial spinor product

\[
\mathsf M_n(z)=(z+N_n\cdot\sigma)\cdots(z+N_1\cdot\sigma).
\]

Its expansion in the input frame is

\[
\mathsf M_n(0)^{-1}\mathsf M_n(z)
=I+zK\cdot\sigma
+z^2\left[\frac{|K|^2-n}{2}I-iZ_n\cdot\sigma\right]+O(z^3),
\qquad K=\sum_iM_i.
\tag{4}
\]

Indeed the left side is exactly $(I+zM_n\cdot\sigma)\cdots(I+zM_1\cdot\sigma)$. Reversal sends $\mathsf M_n(z)$ to its adjoint for real $z$, while conjugation by $\mathsf M_n(0)$ rotates vectors by $Q_n$. Comparing the second coefficients proves (3). In the independent input-frame coordinates one also has $Q_n=O_{M_1}\cdots O_{M_n}$.

Consequently

\[
\boxed{
\tau_n=\left\langle (Q_nZ_n)^\alpha,(-L_n)^{-1}Z_n^\alpha\right\rangle,
}
\tag{5}
\]

At $n=2$, $Z_2=-N_1\times N_2$ and $Q_2Z_2=Z_2$, so the pairing is positive. For larger $n$, the random rotation in (5) is essential and positivity does not follow from the ordinary source norm.

## Equal-time cancellation for every carrier number

The reversal produces an exact exponential cancellation at zero spatial time:

\[
\boxed{
-\langle\Pi Z_n^\alpha,Z_n^\alpha\rangle
=\langle(Q_nZ_n)^\alpha,Z_n^\alpha\rangle
=\frac{n(n-1)}9\left(-\frac13\right)^{n-2}.
}
\tag{5a}
\]

To prove this, expand both area sources into pairs in the independent $M_i$ coordinates. Every $O_{M_i}$ is even under $M_i\mapsto-M_i$, so the two pair insertions must have identical index sets; all other terms vanish by parity. Each unmarked reflection then averages to $-I/3$. For the remaining pair, $O_{M_i}O_{M_j}$ fixes $M_i\times M_j$, whose component variance is $2/9$. Summing the $n(n-1)/2$ pairs gives (5a).

If $\tau_n(\eta)$ denotes the Abel resolvent in (2), then strong resolvent convergence at large $\eta$ also gives

\[
\lim_{\eta\to\infty}\eta\tau_n(\eta)
=\frac{n(n-1)}9\left(-\frac13\right)^{n-2}.
\tag{5b}
\]

Thus an eventual large zero-frequency coefficient cannot be inferred from the equal-time overlap. It would have to arise from later spatial evolution, where the parity argument alone no longer evaluates the source–detector pairing.

## Two-carrier current operator

Let $J=N_1\times N_2$ and $w=N_1\cdot N_2$. The current-source sector is $f(w)J$. Its generator is exactly

\[
L_2[f(w)J]
=J\left[(1-w)(1+w)^2f''
+(1+w)(1-5w)f'-(2+3w)f\right].
\tag{6}
\]

The component inner product is integration against $(1-w^2)dw/6$. In particular $\|J^\alpha\|_2^2=2/9$.

The equivalent normalized harmonic basis has index $j=1,2,\ldots$. In this basis $-L_2$ is the Jacobi matrix $\mathcal J$ with

\[
\boxed{
\mathcal J_{jj}=j(j+1),\qquad
\mathcal J_{j,j+1}
=-\frac{[j(j+2)]^{3/2}}{\sqrt{(2j+1)(2j+3)}}.
}
\tag{7}
\]

The first basis vector is $J^\alpha/\sqrt{2/9}$. Thus

\[
\boxed{\tau_2=\frac29\langle e_1,\mathcal J^{-1}e_1\rangle.}
\tag{8}
\]

## Wilson spectral measure

Set $n=j-1$. Define

\[
A_n=\frac{(n+3)(n+1)^2}{2(2n+3)},
\qquad
C_n=\frac{n(n+2)^2}{2(2n+3)}.
\tag{9}
\]

The matrix with diagonal $A_n+C_n$ and off-diagonal $-\sqrt{A_nC_{n+1}}$ is the Wilson multiplication operator $J_{\rm W}$ with parameters $(0,1,1,2)$. Direct substitution gives

\[
\boxed{\mathcal J=2J_{\rm W}+I.}
\tag{10}
\]

The parameter zero is the continuous limit from a positive first Wilson parameter. The normalized first-vector spectral measure is

\[
\boxed{
\nu_J(dx)=\frac3{4\pi}
\left|\frac{\Gamma(ix)\Gamma(1+ix)^2\Gamma(2+ix)}{\Gamma(2ix)}\right|^2dx
=3\pi^2x^3(1+x^2)
\frac{\cosh(\pi x)}{\sinh^3(\pi x)}\,dx,
\quad x\geq0.
}
\tag{11}
\]

The unnormalized Wilson integral is $2/3$, giving the displayed probability normalization. Its apparent singularity at $x=0$ is removable. The standard weight and normalization are [DLMF, equations 18.25.4–18.25.5](https://dlmf.nist.gov/18.25); the zero-parameter limit follows by dominated convergence at the origin and at infinity.

The exponential decay of (11) fixes the polynomial spectral realization and its finite-sequence core. Therefore $\mathcal J$ has continuous spectrum $[1,\infty)$ and

\[
\boxed{
\tau_2=\frac29\int_0^\infty\frac{\nu_J(dx)}{1+2x^2}.
}
\tag{12}
\]

This agrees with the threshold one obtained directly from the current-sector differential operator. There is no normalizable eigenvector at that threshold.

## Evaluation of the integral

Let

\[
b=\frac1{\sqrt2},\qquad
n_B(x)=\frac1{e^{2\pi x}-1},\qquad
F(x)=\frac{x^3(1+x^2)}{1+2x^2}
=\frac{x^3}{2}+\frac x4-\frac18\frac{x}{x^2+b^2}.
\]

Since $(\operatorname{csch}^2\pi x)'=-2\pi\cosh(\pi x)/\sinh^3(\pi x)$, two integrations by parts in (12) yield

\[
\tau_2=\frac23\int_0^\infty F''(x)n_B(x)\,dx.
\tag{13}
\]

Every boundary term vanishes: $F(x)=O(x^3)$ at the origin and the thermal factors decay exponentially at infinity. Put

\[
I(b)=\int_0^\infty\frac{x\,n_B(x)}{x^2+b^2}\,dx
=\frac12\left[\log b-\frac1{2b}-\psi(b)\right].
\tag{14}
\]

The last identity is [the differentiated Binet formula, DLMF 5.9.15](https://dlmf.nist.gov/5.9.E15). Using $\int_0^\infty xn_B(x)dx=1/24$ and
$\partial_x^2[x/(x^2+b^2)]=-\partial_b^2[x/(x^2+b^2)]$ gives

\[
\tau_2=\frac1{12}+\frac{I''(b)}{12}
=-\frac{b^{-3}+\psi''(b)}{24},\qquad b=1/\sqrt2.
\]

Finally $\psi''(b)=-2\zeta(3,b)$ proves (1). This is a closed expression, not a numerical quadrature or a fitted constant.

## Relation to the microscopic tail

At finite auxiliary size $a$, the [exact two-iteration calculation](iterated-current-gauge.md#two-iterations-have-an-infinite-but-controlled-tail) gives

\[
\sum_{x\geq2}C_2(x)
=\frac{2c^2}{9a^4}\bigl((M_a^{(1)})^{-1}\bigr)_{11},
\qquad c=a^2-\frac14.
\tag{15}
\]

Its scaled Jacobi matrix $M_a^{(1)}/a^2$ converges coefficientwise on each fixed harmonic rank to (7). The scalar-density Hardy bound, together with the smaller absolute off-diagonal entries in the current sector, gives

\[
M_a^{(1)}/a^2\geq\frac14 I.
\tag{16}
\]

The comparison of least eigenvalues is valid because both matrices are symmetric irreducible Stieltjes matrices: their least eigenvectors can be chosen positive. The [Hardy estimate](biased-charge-kernel.md) is uniform in $a$.

Convergence on the finite-sequence core and the uniform bound (16) therefore imply convergence of the inverse first entry. Consequently

\[
\boxed{
\lim_{a\to\infty}a^2\sum_{x\geq2}C_2(x)
=\tau_2
=\frac{\zeta(3,1/\sqrt2)-\sqrt2}{12}.
}
\tag{17}
\]

This completes the finite-to-continuum identification for two iterations without assuming a continuum approximation uniform in a growing iteration number.

## Three-carrier module

The first longer cascade retains three invariant coordinates. Write

\[
a=N_1\cdot N_2,\quad b=N_2\cdot N_3,\quad c=N_1\cdot N_3,
\]

\[
A=N_1\times N_2,\qquad B=N_1\times N_3,\qquad C=N_2\times N_3.
\]

In this subsection $a,b,c$ are angle coordinates, unrelated to the auxiliary-size notation in (15)–(17). Expanding the input-frame area gives

\[
\boxed{
Z_3=-(1+2b+2c)A+(1+2a)B-C,
}
\]

\[
\boxed{
\Pi Z_3=A-(1+2b)B+(1+2a+2c)C.
}
\tag{18}
\]

The even vector sector is the module
$f(a,b,c)A+g(a,b,c)B+h(a,b,c)C$.
The action on its three generators is

\[
\boxed{
\begin{aligned}
L_3A&=-(2+3a)A,\\
L_3B&=(2+6a)A+(-2-2b-6ab+3c)B+2bC,\\
L_3C&=2A+2B-(2+2a+3b+4ab-2c)C.
\end{aligned}
}
\tag{19}
\]

These follow from the exact carrier drifts and cross brackets in the source note. For a general module element, the derivatives of $f,g,h$ also contribute through the full Gram diffusion and its brackets with $A,B,C$; equation (19) alone is not a closed $3\times3$ matrix evolution.

The stationary invariant-coordinate domain is

\[
\Delta=1+2abc-a^2-b^2-c^2\geq0,
\qquad |a|,|b|,|c|\leq1,
\]

with probability density $da\,db\,dc/(4\pi\sqrt\Delta)$. In particular, the nonadjacent current $B$ generates both other current vectors and coefficients involving all three angles. The pair Wilson reduction does not extend by discarding either adjacent angle.

## Remaining growth question

There is an exact recursion that isolates the last-carrier contribution. Let $\alpha=-1/3$, put $Y_n=Q_nZ_n$ and $K_s=\sum_{i\leq s}M_i$, and use the regularized pairing

\[
\tau_n(\eta)=\langle Y_n^\gamma,(\eta-L_n)^{-1}Z_n^\gamma\rangle,
\qquad\eta>0.
\]

Independence of the input-frame carriers gives

\[
Z_n=Z_{n-1}+K_{n-1}\times M_n,
\qquad
\mathbb E[Y_n\mid M_1,\ldots,M_{n-1}]=\alpha Y_{n-1}.
\]

The sequential generator preserves every prefix algebra. Thus its resolvent on $Z_{n-1}$ is the $(n-1)$-carrier resolvent, and

\[
\boxed{
\tau_n(\eta)=\alpha\tau_{n-1}(\eta)+a_n(\eta),
\qquad
a_n(\eta)=
\left\langle Y_n^\gamma,
(\eta-L_n)^{-1}(K_{n-1}\times M_n)^\gamma\right\rangle.
}
\tag{20}
\]

Equivalently, $\tau_n(\eta)=\sum_{j=2}^n\alpha^{n-j}a_j(\eta)$. A uniform bound on these last-carrier innovation pairings would prove a uniform signed-tail bound. No such estimate is established here. The same identity passes to zero frequency whenever the relevant limits exist.

The last carrier's unit norm does not by itself supply that estimate. Although the innovation can be expressed through first derivatives of $M_n$, the adjoint divergence also differentiates the stationary measure; its $2K$ term exactly cancels the apparent last-carrier source. Thus replacing the accumulated coefficient $K$ by $M_n$ in the inverse-energy estimate is not valid.

The exact value (1) provides the first nonzero signed tail coefficient and a normalization for any proposed general-$n$ reduction. The detector rotation (3) identifies a possible source of cancellation beyond the inverse-energy bound. Neither the three-carrier module nor the pair calculation establishes a bound uniform in $n$, linear growth, or the asymptotic of a Fejér-weighted sum of the $\tau_n$. Those require control of the full growing-carrier source–detector pairing in (2), including its reversal.

The [source-norm sharpness calculation](source-norm-sharpness.md) shows that the ordinary source inverse-energy norm squared is itself of order $n$: its variance is of order $n^2$, while its Dirichlet energy is at most of order $n^3$. Thus a bounded signed tail, if true, must use the reversed-detector cancellation. Improving the source Cauchy–Schwarz estimate alone cannot produce that conclusion. Equation (5a) demonstrates such cancellation at equal spatial time; controlling its full time integral remains the specific open step.
