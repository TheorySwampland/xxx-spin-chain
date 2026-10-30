# The sequential carrier diffusion and its current source

Date: 2026-10-29. Status: exact continuum diffusion identities and source estimate, not independently reviewed. No numerical calculation was performed.

The same-label sequential carrier diffusion has a current source with a much smaller inverse-energy norm than its ordinary variance suggests. In the normalization $\xi=1$, $y=0$, let $L_n$ be its spatial generator and let $Z_n$ be the vector source defined below. Then, for each component,

\[
\boxed{
\left|\left\langle \Pi Z_n^\alpha,
(\eta-i\omega-L_n)^{-1}Z_n^\alpha\right\rangle\right|
\leq\frac n3,
\qquad \eta>0,\quad \omega\in\mathbb R.
}
\tag{1}
\]

Here $\Pi$ reverses carrier order, and the inner product uses product uniform sphere measure. The source variance itself is $n(n-1)/9$. The estimate does not require an $n$-uniform spectral gap; such a gap for the full Hermitian part is in fact impossible.

The integration-by-parts mechanism behind (1) led to the stronger [exact finite-channel source bound](current-source-dirichlet.md). That microscopic result avoids a growing-$n$ continuum-limit issue and is the appropriate input for quantitative physical-current estimates. The present note preserves the diffusion geometry, the source identification, and the distinction between scalar, endpoint-vector, and current-source sectors.

## Sequential stochastic equation

Put

\[
P_i=I-N_iN_i^{\mathsf T},\qquad
O_i=2N_iN_i^{\mathsf T}-I,
\qquad N_i\in S^2.
\]

The input noise is $W_0=W$. The $i$th carrier and its output satisfy

\[
dN_i=P_i\,dW_{i-1}-N_i\,du,
\qquad
dW_i=dW_{i-1}-2\,dN_i.
\tag{2}
\]

Each equation has its ordinary Itô interpretation in the filtration of its own input. At a common spatial cut, the sequential carrier law is the product of uniform sphere measures, by the Burke factorization in [the noise-transform construction](orientation-noise-transform.md).

Relative to the original input and the enlarged joint filtration, the equivalent Stratonovich form is

\[
dN_i=P_iO_{i-1}\cdots O_1\circ dW,
\qquad dW_i=O_i\circ dW_{i-1}.
\tag{3}
\]

Define vector fields on $(S^2)^n$ by

\[
X_\alpha
=\sum_{i=1}^n
\bigl(P_iO_{i-1}\cdots O_1e_\alpha\bigr)\cdot\nabla_i,
\qquad
\boxed{L_n=\frac12\sum_{\alpha=1}^3X_\alpha^2.}
\tag{4}
\]

Empty products are identities. The Itô drift of $N_i$ is

\[
\boxed{
L_nN_i=-N_i+2P_i\sum_{j<i}O_{i-1}\cdots O_{j+1}N_j.
}
\tag{5}
\]

The diagonal noise covariance is $P_i$. For $i<j$, the off-diagonal covariance is exactly

\[
\boxed{
\frac{d[N_i,N_j^{\mathsf T}]}{du}
=-P_iO_{i+1}\cdots O_{j-1}P_j.
}
\tag{6}
\]

These formulas retain the intermediate carriers. A nonadjacent endpoint pair therefore does not have the same closed generator as a sequential pair of length two.

## Adjoint and energy

The adjoint in product uniform measure is the reversed cascade:

\[
\boxed{L_n^*=\Pi L_n\Pi.}
\tag{7}
\]

It has the same second-order covariance (6), with drift

\[
L_n^*N_i=-N_i+2P_i\sum_{j>i}O_{i+1}\cdots O_{j-1}N_j.
\tag{8}
\]

This can be derived from the finite-channel relation $\mathcal E_n^*=\Pi\mathcal E_n\Pi$, or directly by integration by parts in the product sphere law. The symmetric and antisymmetric parts follow by averaging and subtracting (5) and (8). In particular, the full process is not reversible.

Stationarity gives the exact Dirichlet form

\[
\boxed{
\mathcal E_n(f)
:=-\operatorname{Re}\langle f,L_nf\rangle
=\frac12\sum_\alpha\|X_\alpha f\|_2^2.
}
\tag{9}
\]

The fields themselves are not divergence free. Formula (9) follows by integrating $L_n|f|^2$, rather than by discarding their divergences.

## Input-frame coordinate and area source

Introduce input-frame orientations and their partial sums,

\[
M_i=O_1\cdots O_{i-1}N_i,
\qquad K_i=\sum_{j\leq i}M_j,
\qquad K=K_n.
\tag{10}
\]

This triangular sequence of rotations preserves product uniform measure. The $M_i$ are therefore independent uniform orientations at a common cut. A direct Stratonovich differentiation gives

\[
\boxed{
X_\alpha M_i
=\left[
(1+2K_{i-1}\cdot M_i)I
-M_iM_i^{\mathsf T}
-2K_{i-1}M_i^{\mathsf T}
\right]e_\alpha.
}
\tag{11}
\]

Define the oriented vector area

\[
\boxed{Z_n=\sum_{1\leq i<j\leq n}M_i\times M_j.}
\tag{12}
\]

For $R_zv=v\times z$, summing (11) yields

\[
\boxed{
X_\alpha K
=\left[|K|^2I-KK^{\mathsf T}-R_{Z_n}\right]e_\alpha.
}
\tag{13}
\]

Thus the total $K$ alone is not closed: its equation contains the area. Higher area equations lead to higher coefficients of the polynomial hierarchy described below.

The vector $Z_n$ is the giant limit of the actual microscopic current source. In the notation of [the composite source calculation](iterated-current-gauge.md#exact-source-strength), the physical-spin affine source is

\[
R_n=\frac2a K+O(a^{-2})
\]

for fixed $n$, in fixed normalized-trace moments. Vary the common dimensionless rapidity $r=\lambda/a$. Its rotation derivative at zero is $\partial_rO_i=-2R_{N_i}$, while the affine one-carrier source has zero derivative there. Conjugating this derivative into the input frame gives

\[
\left.\partial_rK\right|_{r=0}=-2\sum_{i<j}M_i\times M_j=-2Z_n.
\]

Since the microscopic current source is $Q_n=-\frac14\partial_\lambda R_n$, one obtains

\[
\boxed{a^2Q_n\longrightarrow Z_n\qquad\text{at each fixed }n.}
\tag{14}
\]

For two carriers, $M_1=N_1$, $M_2=O_1N_2$, and $Z_2=-N_1\times N_2$, agreeing with the exact source $Q_2=-(S_1\times S_2)/a^4$.

Independence of the $M_i$ makes distinct pair terms in (12) orthogonal. Hence

\[
\boxed{\|Z_n^\alpha\|_2^2=\frac{n(n-1)}9.}
\tag{15}
\]

No uniform growing-$n$ passage is claimed in (14); the microscopic source estimate linked at the beginning eliminates that need.

## Divergence representation and inverse-energy bound

The sphere divergence of $P_i v\cdot\nabla_i$, with $v$ independent of $N_i$, is $-2N_i\cdot v$. Applying this to (4) gives

\[
\boxed{\operatorname{div}X_\alpha=-2K^\alpha.}
\tag{16}
\]

The antisymmetric part of (13) is

\[
\boxed{
X_\alpha K^\beta-X_\beta K^\alpha
=2\epsilon_{\alpha\beta\gamma}Z_n^\gamma.
}
\tag{17}
\]

For a cyclic triple $(\alpha,\beta,\gamma)$, integrate (17) by parts. The two products arising from (16) cancel, leaving

\[
\boxed{
2\langle Z_n^\gamma,f\rangle
=\langle K^\alpha,X_\beta f\rangle
-\langle K^\beta,X_\alpha f\rangle.
}
\tag{18}
\]

Because $\|K^\alpha\|_2^2=\|K^\beta\|_2^2=n/3$, Cauchy–Schwarz and (9) imply

\[
\boxed{
|\langle Z_n^\gamma,f\rangle|^2
\leq\frac n3\mathcal E_n(f).
}
\tag{19}
\]

Thus the source inverse-energy norm squared is at most $n/3$, despite its order-$n^2$ ordinary variance. Reversal preserves the symmetric Dirichlet form by (7), so the same estimate holds for $\Pi Z_n^\gamma$.

For $u=(\eta-i\omega-L_n)^{-1}Z_n^\gamma$, take the real part of its resolvent equation:

\[
\eta\|u\|_2^2+\mathcal E_n(u)
=\operatorname{Re}\langle u,Z_n^\gamma\rangle
\leq\sqrt{n/3}\,\mathcal E_n(u)^{1/2}.
\]

Hence $\mathcal E_n(u)\leq n/3$. Applying (19) to the reversed detector proves (1), uniformly in the spatial frequency $\omega$. This is a signed source–detector resolvent estimate; an absolute time-integral estimate is neither needed nor established.

## Polynomial Lax representation

Let $\sigma$ denote the Pauli matrices and introduce

\[
L_i(z)=zI+N_i\cdot\sigma,
\qquad
M_n(z)=L_n(z)\cdots L_1(z).
\tag{20}
\]

For every $z\ne0$, the single-factor Stratonovich identity is

\[
dL_i(z)
=\frac{L_i(z)\,\sigma\cdot dW_{i-1}
-\sigma\cdot dW_i\,L_i(z)}{2z}.
\]

It follows from $dW_i=O_i\circ dW_{i-1}$ and $dN_i=P_i\circ dW_{i-1}$; the Pauli cross-product terms cancel exactly. Multiplying the factors telescopes all internal noises:

\[
\boxed{
dM_n(z)=\frac{M_n(z)\,\sigma\cdot dW
-\sigma\cdot dW_n\,M_n(z)}{2z},
\qquad
\det M_n(z)=(z^2-1)^n.
}
\tag{21}
\]

The apparent singularity at $z=0$ is removable because conjugation by $M_n(0)$ sends $\sigma\cdot v$ to $\sigma\cdot Q_nv$, with $Q_n=O_n\cdots O_1$ and $dW_n=Q_n\circ dW$.

The input-frame total and its output-frame counterpart are the two logarithmic derivatives:

\[
M_n(0)^{-1}M_n'(0)=K\cdot\sigma,
\qquad
M_n'(0)M_n(0)^{-1}=U\cdot\sigma.
\tag{22}
\]

For the unframed total $C=\sum_iN_i$, expansion at large $z$, or telescoping (2), gives

\[
\boxed{dC=\frac12(I-Q_n)\circ dW,\qquad L_nC=-U.}
\tag{23}
\]

This is a finite polynomial hierarchy on the repeated-root orbit $\det M_n=(z^2-1)^n$. It does not by itself reduce that hierarchy to one scalar coordinate.

For example, the full Hermitian-part gap cannot stay bounded below as $n$ grows. Product uniform measure gives $\mathbb E Q_n=(-1/3)^nI$ and $\|C^z\|_2^2=n/3$. Equations (9) and (23) therefore imply

\[
\boxed{
\frac{-\operatorname{Re}\langle C^z,L_nC^z\rangle}{\|C^z\|_2^2}
=\frac{3}{4n}\left[1-(-1/3)^n\right].
}
\tag{24}
\]

This upper bound on a full-sector coercivity constant is compatible with the much stronger source-specific estimate (19).

## Two different vector sectors for a pair

For two carriers put $w=N_1\cdot N_2$. Its reversible scalar generator is

\[
L_w=(1-w)(1+w)^2\partial_w^2
+(1-2w-3w^2)\partial_w.
\tag{25}
\]

The invariant law is $dw/2$. The exact scalar gap $1/2$ is derived in [the Brownian reduction](brownian-pitman-reduction.md). That scalar result does not automatically control endpoint-vector or current-source insertions.

The odd endpoint-vector sector has the closed module

\[
F=f(w)N_1+g(w)N_2.
\]

With

\[
\mathcal D=(1-w)(1+w)^2\partial_w^2
+(1-3w-4w^2)\partial_w,
\]

its exact action is

\[
\boxed{
\begin{aligned}
L_2F={}&N_1\left[(\mathcal D-1)f+
\bigl((1+w)\partial_w+2\bigr)g\right]\\
&+N_2\left[(1+w)f'+(\mathcal D-1-2w)g\right].
\end{aligned}
}
\tag{26}
\]

In particular, the formal vector $(N_1+N_2)/(1+w)$ obeys

\[
L_2\frac{N_1+N_2}{1+w}
=2N_1-\frac{N_1+N_2}{1+w}.
\]

Its norm diverges logarithmically at $w=-1$, so this identity is not an admissible $L^2$ Poisson solution.

The even current-source vector $J=N_1\times N_2$ has a different closed sector:

\[
\boxed{
L_2[f(w)J]
=J\left[
(1-w)(1+w)^2f''+(1+w)(1-5w)f'-(2+3w)f
\right].
}
\tag{27}
\]

It is reversible, with component weight $(1-w^2)dw/6$. The function $h(w)=(1+w)^{-1}$ is a positive threshold solution: its scalar operator in (27) sends $h$ to $-h$. Put

\[
x=\operatorname{arcosh}\sqrt{\frac2{1+w}},\qquad f=hg.
\]

The transformed operator is

\[
\frac12\left[\partial_x^2+3(\coth x-\tanh x)\partial_x\right]-1,
\tag{28}
\]

with reversible measure proportional to $\tanh^3x\,dx$. Its unshifted Dirichlet form is nonnegative, and the measure has infinite mass at infinity. Constant-tail Weyl sequences therefore show that the spectral bottom of $-L_2$ in this current-source sector is exactly one, with no eigenvector at that threshold. This differs from the scalar-angle threshold and retains the actual antisymmetric vector insertion.

## Failure of a scalar endpoint reduction

At $z=1$, every factor in (20) is rank one. The product $M_n(1)$ records the two endpoint spinors and the product of adjacent spinor overlaps. Nevertheless, it is not a closed Markov coordinate in the enlarged sequential state space.

Already for $n=3$, take

\[
N_1=N_3=e_z,\qquad
N_2=(s\cos\phi,s\sin\phi,w),\qquad s^2=1-w^2.
\]

For every $\phi$,

\[
M_3(1)=4(1+w)P_z,
\qquad P_z=(I+\sigma^z)/2.
\]

But (6) gives

\[
L_3(N_1^xN_3^x)=1-2s^2\cos^2\phi
\]

at these configurations. Thus identical endpoint matrix values have different endpoint quadratic covariation. The hidden rotation $M_n(0)$ cannot be discarded.

Even the scalar overlap amplitude fails pointwise closure at $n=4$. Configurations $(e_z,N,N,e_z)$ and $(e_z,e_z,N,e_z)$, with $N\cdot e_z=w$, have the same $M_4(1)=8(1+w)P_z$. For

\[
A=\prod_{i=1}^{n-1}\frac{1+N_i\cdot N_{i+1}}2,
\]

equation (21) gives the Stratonovich noise coefficient of $\log A$ as $N_1-Q_n^{\mathsf T}N_n$. Its squared norm is zero in the first configuration and $4(1-w^2)$ in the second. A stationary Markov projection would require an additional intertwining theorem; it does not follow from the rank-one value alone.

The usable reduction is therefore the source divergence identity (18), rather than a scalar closure of all sequential carriers. Its finite-channel counterpart supplies the quantitative estimate directly.
