# The parity selected current resolvent and logarithmic source threshold

Date: 2026-11-15. Status: exact parity reduction and angular source estimate, not independently reviewed. No numerical computation was performed.

The exact quantum–classical initial source difference is even under simultaneous spin inversion. Consequently it tests only the odd-in-time, even-in-spin part of a classical spin resolvent. A loss of angular regularity in the full resolvent, particularly in its invariant orbit average, need not obstruct this pairing. More specifically, only the projection onto the explicit current harmonic sectors enters.

At angular Sobolev order one, a logarithmic refinement also gives a sharp source threshold: the critical initial error converges on a diagonal admitted by reversed-prefix reconstruction exactly when the logarithmic exponent is greater than one. This identifies a weaker detector target than an unrestricted $H^{1+\epsilon}$ bound. Neither the requisite detector estimate nor propagation of the source under two different generators is established here.

## Exact spin inversion reduction

On the iid classical spin Hilbert space let $\mathsf I$ be the unitary involution induced by $n_j\mapsto-n_j$ at every site. For the selected Ishimori group,

\[
\mathsf I G_A(t)\mathsf I=G_A(-t),
\qquad \mathsf I A\mathsf I=-A.
\tag{1}
\]

This is the time-reversal identity already used in [the frame Ward calculation](critical-frame-ward.md). It includes invariance of the generator domain under $\mathsf I$. Write $P_\pm=(I\pm\mathsf I)/2$ for the two spin parities.

A spin packet $Z_N(f)$ is odd. Each bond current

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}
\]

is even. Its finite harmonic truncations, and the distributional source error in [the negative Sobolev comparison](negative-sobolev-source-comparison.md), have the same even parity.

For $z>0$, define bounded operators

\[
q_z=\frac{z^2}{z^2-A^2},
\qquad K_z=\frac{zA}{z^2-A^2},
\qquad Q_z=z(z-A)^{-1}=q_z+K_z.
\tag{2}
\]

Here $\|q_z\|\leq1$ and $\|K_z\|\leq1/2$ by the skew-adjoint spectral theorem. The first operator preserves spin parity, and the second reverses it. Therefore

\[
\boxed{
P_+Q_zZ_N(f)=K_zZ_N(f)
=\frac z2\int_0^\infty e^{-zt}
[G_A(t)-G_A(-t)]Z_N(f)\,dt.
}
\tag{3}
\]

The integral is an ordinary Hilbert-space Bochner integral; the spin packet need not belong to $D(A)$. In particular, for every even Hilbert-space source $E$,

\[
\boxed{\langle E,Q_zZ_N(f)\rangle
=\langle E,K_zZ_N(f)\rangle.}
\tag{4}
\]

For a distributional $E$, (4) first holds after finite angular truncation and extends whenever the stated source–detector dual norm is finite. The parity projections are contractions in all angular norms below, since they commute with the product spherical Laplacian.

The invariant projection $P_{\ker A}$ commutes with $\mathsf I$, so $P_{\ker A}Z_N$ is odd and contributes nothing to (4). The same is true of the entire symmetric-time term $q_zZ_N$, whether or not it is invariant. This observation does not imply angular regularity of $K_zZ_N$: it only identifies the part whose regularity actually matters.

Equivalently, order the Hilbert space as odd plus even and write

\[
A=\begin{pmatrix}0&-D^*\\D&0\end{pmatrix}.
\tag{5}
\]

The closed operator $D$ is the restriction of $A$ from its odd domain to the even sector. Then the spin resolvent has odd part $z^2(z^2+D^*D)^{-1}Z_N$ and even part $zD(z^2+D^*D)^{-1}Z_N$. Both expressions are bounded spectral operators even when $Z_N\notin D(D)$. An estimate on arbitrary angular components of the first part cannot be substituted for a result about the second.

## Only current harmonics are tested

Fix one Cartesian component. Put $M=2a-1$ and use the exact expansion from [the harmonic current identity](harmonic-current-projection.md):

\[
g_{\ell,j}^z=
\frac{(-1)^{\ell+1}(2\ell+1)}{\ell(\ell+1)}
(n_j\times n_{j+1})^zP_\ell'(n_j\cdot n_{j+1}),
\]

\[
v_\ell=\|g_{\ell,j}^z\|_2^2
=\frac{2\ell+1}{3\ell(\ell+1)},
\qquad e_{\ell,j}=v_\ell^{-1/2}g_{\ell,j}^z.
\tag{6}
\]

The vectors $e_{\ell,j}$ are orthonormal over all $\ell\geq1$ and bonds $j$. Distinct local ranks are orthogonal. Distinct bonds, including adjacent ones, have an endpoint with a nonzero harmonic rank on only one of the two factors. Every $e_{\ell,j}$ is even under $\mathsf I$.

Let $P_{\mathrm{cur}}$ project onto their closed span. For the product angular operator $\Lambda=\sum_j(-\Delta_j)$,

\[
\Lambda e_{\ell,j}=\lambda_\ell e_{\ell,j},
\qquad \lambda_\ell=2\ell(\ell+1).
\tag{7}
\]

Thus $P_{\mathrm{cur}}$ commutes with $\Lambda$. No commutation with $A$ is asserted.

The initial calibrated source error is exactly

\[
E_{a,N}(f)
=-\sqrt{\frac3N}\sum_jd_{N,j}
\sum_{\ell>M}\sqrt{v_\ell}\,e_{\ell,j},
\qquad d_{N,j}=f(j/N)-f((j+1)/N).
\tag{8}
\]

In every justified pairing, only $P_{\mathrm{cur}}P_+Y$ can contribute to $\langle E_{a,N},Y\rangle$. A sufficient detector norm may therefore be restricted to this explicit subspace. It need not control every angular sector of a nonlinear evolved observable.

## Logarithmic order one norm

For real $\beta$, set

\[
w_\beta(\lambda)
=(1+\lambda)[\log(e+\sqrt\lambda)]^{2\beta},
\qquad
\|Y\|_{1,\beta}^2
=\|w_\beta(\Lambda)^{1/2}Y\|_2^2.
\tag{9}
\]

Use $w_\beta^{-1}$ to define the dual norm $\|E\|_{-1,-\beta}$. The current-restricted seminorm is

\[
\|Y\|_{\mathrm{cur};1,\beta}^2
=\sum_{j,\ell}w_\beta(\lambda_\ell)
|\langle e_{\ell,j},Y\rangle|^2
=\|P_{\mathrm{cur}}Y\|_{1,\beta}^2.
\tag{10}
\]

It is bounded above by the full norm when the latter is finite, but can be finite when the latter is not. Equations (6)–(8) give the exact dual error formula

\[
\boxed{
\|E_{a,N}(f)\|_{-1,-\beta}^2
=\frac1N\sum_j|d_{N,j}|^2\,T_\beta(M),
}
\tag{11}
\]

\[
T_\beta(M)=
\sum_{\ell>M}\frac{2\ell+1}{\ell(\ell+1)}
\frac1{(1+2\ell(\ell+1))
[\log(e+\sqrt{2\ell(\ell+1)})]^{2\beta}}.
\tag{12}
\]

For every fixed real $\beta$,

\[
\boxed{
T_\beta(M)\sim\frac12M^{-2}(\log M)^{-2\beta}.
}
\tag{13}
\]

Indeed its summand is $\ell^{-3}(\log\ell)^{-2\beta}(1+o(1))$. An integral comparison and the substitution $\ell=My$, with a power majorant for the slowly varying logarithm, give (13). No harmonic cancellation is used: the error is a positive orthogonal tail.

Since $N^{-1}\sum_j|d_{N,j}|^2\leq N^{-2}\|f'\|_2^2$, the critical initial source obeys

\[
\boxed{
\|N^{3/2}E_{a,N}(f)\|_{-1,-\beta}
\leq C_\beta\frac{\sqrt N}{a[\log(e+a)]^\beta}\|f'\|_2.
}
\tag{14}
\]

For a fixed nonzero Schwartz profile and $a,N\to\infty$, (11)–(13) give the corresponding asymptotic with its nonzero coefficient. Thus the scale on the right is sharp for this norm.

## Compatibility with the prefix window

The sufficient reversed-prefix condition is

\[
R_N:=\frac{N}{a_N^2\log^2(e+a_NN)}\longrightarrow\infty,
\qquad a_N\longrightarrow\infty.
\tag{15}
\]

If $\beta>1$, choose any $q$ with $1<q<\beta$ and round $a_N=\sqrt N/(\log N)^q$ to an allowed auxiliary size. Then (15) holds and

\[
\frac{\sqrt N}{a_N(\log a_N)^\beta}
\asymp(\log N)^{q-\beta}\longrightarrow0.
\tag{16}
\]

Conversely, if $\beta\leq1$, (15) implies

\[
\frac{\sqrt N}{a_N[\log(e+a_N)]^\beta}
=\sqrt{R_N}\,
\frac{\log(e+a_NN)}{[\log(e+a_N)]^\beta}
\longrightarrow\infty.
\tag{17}
\]

Together with the nonzero asymptotic following (14), this proves the exact threshold for this source certificate:

\[
\boxed{
\text{Critical initial error can vanish in this log-refined norm on (15)}
\quad\Longleftrightarrow\quad\beta>1.
}
\tag{18}
\]

The statement assumes a fixed nonzero Schwartz packet. It is about an angular norm of the initial source, not about a temporal generator domain or the original microscopic second moment.

## The remaining detector target

At critical frequency $z_N=zN^{-3/2}$, equations (4), (8), and weighted Cauchy–Schwarz give the precise sufficient pairing estimate

\[
\boxed{
|\langle N^{3/2}E_{a,N}(f),Q_{z_N}Z_N(g)\rangle|
\leq\|N^{3/2}E_{a,N}(f)\|_{-1,-\beta}
\|K_{z_N}Z_N(g)\|_{\mathrm{cur};1,\beta}.
}
\tag{19}
\]

It is first an identity and inequality with finite angular truncation. A finite right side makes the distributional pairing well defined and permits removal of the truncation. Thus a uniform current-restricted detector estimate at one fixed $\beta>1$ would close this particular initial-error pairing on a compatible path. A quantified growth estimate could also suffice with a strict margin in (16).

The full resolvent's invariant or symmetric-time cusp is absent from (19). Conversely, neither time antisymmetrization nor the Hilbert bound $\|K_z\|\leq1/2$ proves the angular seminorm bound. Even proving (19) tends to zero would not alone compare the two propagators: the source error formula is currently known on linear packets, whereas a general resolvent identity also involves evolved nonlinear sources and the quantum product. These two gaps remain distinct.

The [actual three-spin calculation](three-spin-resolvent-cusp.md) illustrates the distinction: its generic resolvent fails every $H^{1+\epsilon}$ bound, but its longitudinal time-odd part is bounded by $Cz\sqrt E$ near an antipodal pair. The [full vector reconstruction](three-spin-floquet-resolvent.md) gives the same order away from Floquet resonance, with the exact phase-sensitive denominator and impulse retained. These are amplitude bounds on a finite interacting model. They do not establish the angular seminorm in (19), especially after integrating resonant configurations and projecting onto current harmonics.

The practical change is to test angular regularity only after both exact projections, $P_{\mathrm{cur}}P_+$. A generic regularity obstruction for $Q_zZ_N$ must survive those projections before it can exclude this source-specific resolvent route.

The subsequent [axial projection identity](current-axial-projection.md) makes this test more direct: condition on a bond, keep its scalar axial coefficient $\gamma(w)$, and pair the entire current tail through two neighboring Legendre coefficients. The [actual three-spin conditional bound](three-spin-full-current-projection.md) removes the generic leading inverse-logarithmic cusp from the complete even projection, but does not yet estimate those coefficients or their derivatives.
