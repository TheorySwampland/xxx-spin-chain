# The positive Potapov kernel and its time-intertwining defect

Date: 2026-10-30. Status: exact kernel identities and comparison with matrix probability constructions, not independently reviewed. No numerical computation was performed.

The [positive spectral ensemble](potapov-spin-ensemble.md) has a genuine matrix-valued Markov growth kernel. Its fresh randomness is exactly the angular part of a rank-one complex Wishart matrix. This yields an explicit conditional Laplace transform and a fractional-linear recursion for the whole Weyl matrix.

The standard matrix beta/gamma and Whittaker constructions cannot simply be substituted for this kernel. Its spectral weights are coupled, the spectrum alone is not a Markov state, and the natural full matrix append kernel does not intertwine periodic Ishimori time. The last failure is an explicit boundary torque, with all norming phases retained. These statements identify requirements for a possible larger intertwining; they do not exclude every matrix-valued queue construction.

## Fractional-linear Weyl update

Let $F_L(z)$ be the matrix inner product and

\[
z=\frac{q-1}{q+1},\qquad
W_L(q)=(I-F_L(z))(I+F_L(z))^{-1}.
\]

Append a fresh uniform projector $U=uu^\dagger$, $\|u\|=1$. Then

\[
F_{L+1}(z)=[I+(z-1)U]F_L(z)
=\left[I-\frac{2U}{q+1}\right]F_L(z).
\]

Set $A_q=(q+1)I-U$. Multiplying the two Cayley expressions on the right by $I+W_L$ gives the exact ordered matrix recursion

\[
\boxed{
W_{L+1}(q)
=[U+A_qW_L(q)]
[A_q+UW_L(q)]^{-1}.
}
\tag{1}
\]

The order of the factors matters. This is a closed Markov update on rational matrix Herglotz functions. It is equivalent to the positive arrowhead update for the poles and rank-one residues, and retains their directions.

The positivity is the Herglotz condition $\operatorname{Re}W(q)\geq0$ for $\operatorname{Re}q>0$. It is not the assertion that $W(q)$ itself is Hermitian positive definite. For example, take three mutually orthogonal spins in the order $n_0=e_1,n_1=e_2,n_2=e_3$. The realization in the ensemble note gives

\[
\operatorname{tr}W(q)
=\frac{3q^2+1}{q^3+\frac32q-\frac i2},
\qquad
\operatorname{tr}W(1)=\frac{20+4i}{13}.
\tag{2}
\]

Thus even at the physical value $q=1$, a full-rank positive-definite matrix workload is not the same state variable as $W(q)$.

## Angular Wishart input and the exact weight transform

Write the existing positive residues as

\[
R_a=\frac{t_a}{2}(I+m_a\cdot\sigma),
\qquad t_a>0,\quad |m_a|=1,
\]

and the fresh projector as $U=(I+r\cdot\sigma)/2$, with $r$ uniform on $S^2$. The secular weights are

\[
\boxed{w_a=u^\dagger R_au=\frac{t_a}{2}(1+m_a\cdot r).}
\tag{3}
\]

For real parameters $\eta_a$, put $b=\tfrac12\sum_a\eta_at_am_a$. Sphere integration gives

\[
\boxed{
\mathbb E_U\exp\!\left[-\sum_a\eta_aw_a\right]
=\exp\!\left[-\frac12\sum_a\eta_at_a\right]
\frac{\sinh|b|}{|b|},
}
\tag{4}
\]

with value one for the last quotient when $b=0$. In particular,

\[
\mathbb Ew_a=\frac{t_a}{2},\qquad
\operatorname{Cov}(w_a,w_b)
=\frac{t_at_b}{12}m_a\cdot m_b.
\tag{5}
\]

Each individual $w_a$ is uniform on $[0,t_a]$. Their joint law is an affine image of one sphere and has dimension at most two; it is not a collection of independent gamma weights or an ordinary Dirichlet vector. For more than two old poles, the resulting conditional root law is supported on a set of dimension at most two inside the fixed-trace interlacing chamber.

There is an exact Gaussian augmentation. Let $Z$ be independent gamma with shape two and unit scale, and let $g=\sqrt Z\,u$. Then $g$ is a standard complex Gaussian vector in $\mathbb C^2$. Consequently, for positive semidefinite $\sum_a\eta_aR_a$,

\[
\boxed{
\mathbb E_{Z,U}\exp\!\left[-Z\sum_a\eta_aw_a\right]
=\det\left(I+\sum_a\eta_aR_a\right)^{-1}.
}
\tag{6}
\]

The random matrix $gg^\dagger$ is rank-one Wishart, and $U=gg^\dagger/\operatorname{tr}(gg^\dagger)$ is its angular part. Formula (6) is a genuine beta/gamma connection at the noise level. Multiplying the secular weights by $Z$, however, changes the arrowhead roots. It is not a replacement rule for the original kernel.

There is also an exact matrix-beta identity involving the complementary projectors. Take independent standard complex Gaussian vectors $g,h\in\mathbb C^2$ and set

\[
H=gg^\dagger+hh^\dagger,
\qquad
U=H^{-1/2}gg^\dagger H^{-1/2}.
\tag{6a}
\]

Almost surely $H>0$. The square Gaussian matrix $[g\ h]$ has a left polar decomposition $H^{1/2}O$. Right-unitary invariance of its law makes $O$ Haar in $\mathrm U(2)$ independently of $H$. Therefore $U=Oe_1e_1^\dagger O^\dagger$ is exactly a uniform rank-one projector independent of the complex Wishart matrix $H$ of shape two. Conversely, if $H$ and $U$ have these independent laws, then

\[
\boxed{
H^{1/2}UH^{1/2},\qquad
H^{1/2}(I-U)H^{1/2}
\text{ are independent rank-one complex Wishart matrices.}
}
\tag{6b}
\]

Thus the fresh projector is precisely the singular complex matrix-beta-I $(1,1)$ boundary law. This is stronger than merely identifying one marginal gamma variable. It retains the complementary subspaces, but both $U$ and $I-U$ remain noninvertible.

For comparison, the matrix Whittaker one-particle kernel in [Arista–Bisi–O'Connell, equation (3.3)](https://arxiv.org/pdf/2203.14868) is

\[
P_a(Z,dY)=\Gamma_d(a)^{-1}
|ZY^{-1}|^a e^{-\operatorname{tr}(ZY^{-1})}\,\mu(dY),
\qquad Y>0,\quad a>\frac{d-1}{2},
\tag{6c}
\]

in the real-symmetric convention, with invariant cone measure $\mu$. Its interacting recursion uses independent full-rank inverse-Wishart innovations. The matrix beta-II kernel in [their matrix Dufresne construction, equation (3.8)](https://arxiv.org/pdf/2112.12558) similarly has density proportional to $|X|^\alpha|I+X|^{-\alpha-\beta}\mu(dX)$ on $X>0$, with $\alpha,\beta>(d-1)/2$.

The inverse operations in these kernels exclude the projector boundary in (6a)–(6b). The complex accretive state in (1) and the coupled secular weights supply further differences. A singular extension retaining the complementary subspaces and the phase state would have to be established, rather than inferred from the beta/gamma identities above.

## The eigenvalue growth is not lumpable

The matrix directions matter even if only the next eigenvalues are requested. An explicit three-spin example demonstrates this.

For three ordered spins, define

\[
u=n_0\cdot n_1,\quad v=n_1\cdot n_2,\quad w=n_0\cdot n_2,
\quad s=u+v+w,\quad \chi=n_0\cdot(n_1\times n_2),
\]

\[
R=n_0+n_1+n_2,
\quad C=n_1\times n_0+n_2\times n_1+n_2\times n_0,
\quad K=u n_2-w n_1+v n_0.
\]

Pauli multiplication gives

\[
(qI+S_2)(qI+S_1)(qI+S_0)
=(q^3+sq-i\chi)I
+(q^2R+iqC+K)\cdot\sigma.
\tag{7}
\]

Hence the old Hermitian characteristic polynomial is

\[
d_3(q)=\det(qI-iA_3)
=q^3+\frac{3+s}{2}q-\frac{i\chi}{2}.
\tag{8}
\]

Appending a fresh uniform spin $r$ gives

\[
\boxed{
d_4(q)=q^4+
\left[3+\frac{s+r\cdot R}{2}\right]q^2
+\frac i2(r\cdot C-\chi)q
+\frac{1+r\cdot K}{2}.
}
\tag{9}
\]

Now take

\[
n_0=e_1,\qquad n_1=e_2,\qquad
n_2^{\pm}=\pm\frac{e_2-e_1}{\sqrt2}.
\tag{10}
\]

Both old states have $s=\chi=0$ and exactly the same spectrum

\[
\operatorname{spec}A_3=
\{-\sqrt{3/2},0,\sqrt{3/2}\}.
\]

But

\[
|C_+|^2=3+2\sqrt2,
\qquad |C_-|^2=3-2\sqrt2.
\]

The random coefficient $c_1=(r\cdot C-\chi)/2$ of $iq$ in (9) therefore has

\[
\boxed{
\operatorname{Var}(c_1\mid n_0,n_1,n_2^\pm)
=\frac{3\pm2\sqrt2}{12}.
}
\tag{11}
\]

It is itself a symmetric polynomial in the new eigenvalues. Thus the two old isospectral states have different next-eigenvalue distributions under the full append kernel. The examples are regular for the map $(n_0,n_1,n_2)\mapsto(s,\chi)$, and the discrepancy persists on nearby isospectral fibers; it is not caused by a zero spectral residue or a repeated eigenvalue.

In particular, replacing the full state by a scalar interlacing array loses information required by the very next transition. A comparison with beta-corners or scalar RSK cannot discard the rank-one directions first.

## Fixed interior parameter and growth clock

The append index $L$ has a simple fixed-parameter asymptotic. Let $z$ be fixed with $|z|<1$, and write $r=|z|$. For a unit spinor $v$ independent of the next projector,

\[
\|(I+(z-1)U)v\|^2
=1-(1-r^2)|u^\dagger v|^2.
\]

The last squared overlap is uniform on $[0,1]$ conditionally on the past. Thus the logarithmic norm increments are independent with the same law, and

\[
\boxed{
\lim_{L\to\infty}\frac1L\log\|F_L(z)\|
=-\chi(r),
\qquad
\chi(r)=\frac12+\frac{r^2\log r}{1-r^2}>0.
}
\tag{12}
\]

At $r=0$ the continuous value is $\chi(0)=1/2$. Applying the fixed-vector law to two basis vectors proves the matrix-norm statement. There is also the exact second-moment estimate

\[
\mathbb E\|F_L(z)\|_{\rm HS}^2
=2\left(\frac{1+r^2}{2}\right)^L.
\tag{13}
\]

Consequently, for every fixed $\operatorname{Re}q>0$,

\[
\boxed{W_L(q)\longrightarrow I\quad\text{almost surely}.}
\tag{14}
\]

Once $\|F_L\|<1/2$, the identity $W_L-I=-2F_L(I+F_L)^{-1}$ also transfers the exponential rate. Analytic boundedness and a countable dense set extend the convergence locally uniformly inside the disk, or equivalently on compact subsets of the right half-plane.

Thus the unrenormalized fixed-$q$ growth coordinate has a deterministic attracting limit. It is not already a nontrivial stationary matrix workload. An interesting boundary or large-label scaling remains possible, but would be an additional limit, with its own clock and observable.

## Exact defect of the natural time intertwining

Let $\mathsf K_L$ be the full append kernel, including all matrix norming data. Through the injective spectral reconstruction it is exactly the operation of keeping $n_0,\ldots,n_{L-1}$ and appending an independent uniform $n_L=r$.

Let $\mathcal A_L$ be the periodic Ishimori generator with coefficient $\kappa$:

\[
\mathcal A_L n_j
=\kappa n_j\times
\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}
\right].
\tag{15}
\]

For $L\geq3$, consider the first-spin observable, expressed either in spin coordinates or by the spectral peeling inverse. In the longer ring its left neighbor is the new spin $r$. By rotational symmetry about $n_0$,

\[
\int_{S^2}\frac{n_0\times r}{1+n_0\cdot r}\,d\omega(r)=0.
\]

This integral is absolutely convergent: the torque has finite first moment. Therefore

\[
\boxed{
\mathsf K_L\mathcal A_{L+1}n_0
-\mathcal A_L\mathsf K_L n_0
=-\kappa\frac{n_0\times n_{L-1}}
{1+n_0\cdot n_{L-1}}.
}
\tag{16}
\]

The right side is nonzero on a set of positive stationary measure. It lies in every $L^p$, $p<2$, so the generator comparison is valid in the same fractional-moment domain used for the spin coordinates.

Equation (16) rules out the natural semigroup intertwining
$\mathsf K_L e^{t\mathcal A_{L+1}}=e^{t\mathcal A_L}\mathsf K_L$ on the actual periodic Hamiltonian clock. No matrix phase was averaged away in this calculation. The failure is the removed old closing bond and the freshly randomized new closing bond.

The eigenvalue growth parameter is also plainly different from Hamiltonian time: appending changes the dimension and interlaces the spectrum, whereas the exact norming flow keeps that spectrum fixed. This distinction alone would not rule out a Markov intertwining between two clocks; the explicit defect (16) supplies the missing operator test.

## Remaining matrix-probability possibility

The positive kernel retains a real advantage: (1), (4), and the arrowhead residue update describe its entire finite-dimensional law without a spectral Jacobian. The angular Wishart identity (6) may be useful in evaluating conditional matrix integrals.

A matrix Burke or Whittaker route to the time-dependent spin profile would nevertheless have to preserve the coupled norming directions, retain the complex phase of the Herglotz function, and compensate the boundary defect (16), perhaps with an enlarged boundary state or a different growth kernel. None of those requirements is supplied by the positivity of the residues alone.

The conserved real pole labels in this note are monodromy spectral parameters. They are not the temporal frequencies in the spin covariance's positive spectral measure. The exact stationary spin integral in the ensemble note still requires its coupled norming-time average before any long-scale profile can be extracted.
