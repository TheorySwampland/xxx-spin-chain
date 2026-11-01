# The chiral Euler source and a discrete frame limit

Date: 2026-11-01. Status: analytic discrete Euler limit and static generator fluctuation theorem, not independently reviewed. No numerical computation was performed.

The zero-rapidity Bäcklund map of radius $\eta$ transports the unit-radius cut-spin field at Euler speed $\eta^2$. This gives a strong moving-frame comparison, uniform under arbitrary common Ishimori evolution time. Differentiating that result into an Euler theorem for the continuous chiral $B$ flow is still an unresolved interchange of limits.

The missing step has a concrete source structure. After subtracting the expected drift $2$, the Euler-scaled $B$ generator has a Gaussian residual of size $\sqrt{\log N}$ on a packet of length $N$. The residual is asymptotically independent of the physical spin packets. This is a static ultraviolet fluctuation statement, not a correction to a proved transport scale.

## Convention

Use the selected commuting hierarchy of [the phase-flow construction](twist-hierarchy.md), with unit clock:

\[
Bn_j=Q_j-Q_{j+1},
\qquad
Q_j=\frac{n_{j-1}+n_j}{1+n_{j-1}\cdot n_j},
\]

\[
An_j=G_{j+1}-G_j,
\qquad
G_j=\frac{n_{j-1}\times n_j}{1+n_{j-1}\cdot n_j}.
\tag{1}
\]

The stationary measure is the product of uniform unit spheres. Write $G_A(t)$ and $G_B(t)$ for their commuting Koopman groups. Define normalized spin packets by

\[
Z_N(f)=\sqrt{\frac3N}\sum_{j\in\mathbb Z}f(j/N)n_j^z.
\tag{2}
\]

The covariance normalization is $\|Z_N(f)\|_2^2=N^{-1}\sum_j|f(j/N)|^2$. Coordinate generator identities below hold in $L^p$, $1<p<2$; the instantaneous currents are not asserted to lie in $L^2$.

## Discrete radial Euler transport

Let $\mathcal B_\eta$ denote the unit-radius cut-chain action of the zero-rapidity positive-label transformation $\mathcal T_{\eta,0}$. The base map $\mathcal B_1$ is the one-site index shift, and put

\[
\mathcal R_\eta=\mathcal B_\eta\mathcal B_1^{-1}.
\tag{3}
\]

For every fixed $\eta>0$, Schwartz profile $f$, and finite $T$,

\[
\boxed{
\sup_{|t|\leq T}
\|\mathcal B_\eta^{\lfloor Nt\rfloor}Z_N(f)
-Z_N(f(\cdot-\eta^2t))\|_2\longrightarrow0,
}
\tag{4}
\]

\[
\boxed{
\sup_{|t|\leq T}
\|\mathcal R_\eta^{\lfloor Nt\rfloor}Z_N(f)
-Z_N(f(\cdot-(\eta^2-1)t))\|_2\longrightarrow0.
}
\tag{5}
\]

Here is the normalization and sign in the transfer from existing results. The [continuum carrier Euler theorem](continuum-carrier-drift.md) gives physical white-noise speed $v_\eta=4\eta^2/3$. The [coarse-spin reconstruction](continuum-spin-chain-packet.md) identifies $Z_N(f)$ in $L^2$ with the physical white-noise packet of length $v_1N$ and reflected profile $f(-\cdot)$, where $v_1=4/3$. The physical backward-coordinate translation therefore becomes the index-profile shift $f(\cdot-v_\eta t/v_1)$, proving (4). Both transformations are isometries, so the source replacement error is unchanged after any number of iterations. The exact base shift and commutation give (5), including integer rounding. Uniformity for translated profiles follows by a finite-net argument in their compact $L^2$ family.

These are statements about the actual cut-spin Hilbert space. They do not compress a one-spin transition kernel and then iterate that compression.

Since all positive-label maps commute with $G_A(s)$ and with lattice translations, the same frame comparison holds uniformly over every common Ishimori time:

\[
\boxed{
\sup_{s\in\mathbb R}\sup_{|t|\leq T}
\|\mathcal R_\eta^{\lfloor Nt\rfloor}G_A(s)Z_N(f)
-G_A(s)Z_N(f(\cdot-(\eta^2-1)t))\|_2
\longrightarrow0.
}
\tag{6}
\]

Thus $s$ may itself be of order $N^{3/2}$ or larger. The radius $\eta$ is fixed before the Euler limit.

## The continuous-flow limit has the opposite order

The selected chiral group is the radial derivative:

\[
\mathcal R_{1+\epsilon}^{\lfloor t/\epsilon\rfloor}
\longrightarrow G_B(-t)
\quad\text{strongly at every fixed }t.
\tag{7}
\]

At a fixed nonzero $\epsilon$, (5) consequently gives the iterated frame limit

\[
\boxed{
\lim_{\epsilon\downarrow0}\lim_{N\to\infty}
\left\|
\mathcal R_{1+\epsilon}^{\lfloor Nt/\epsilon\rfloor}Z_N(f)
-Z_N(f(\cdot-2t))
\right\|_2=0,
}
\tag{8}
\]

uniformly on bounded $t$ intervals in the successive-limit sense. For the inner limit the exact drift is $(2+\epsilon)t$; the final smooth-profile translation removes that $O(\epsilon)$ difference.

The desired continuous $B$ Euler theorem would instead require

\[
G_B(Nt)Z_N(f)-Z_N(f(\cdot+2t))\longrightarrow0.
\tag{9}
\]

Equation (7) is taken first at each fixed $N$ when forming its left side. Thus (8) does not prove (9). The radial tangent has the same type of bounded regularization as the rapidity tangent, but packet time-discretization errors still require a parameter tending to zero jointly with $N$. The Euler theorem used in (4)–(5) has supplied no rate uniform in that shrinking parameter. A compatible diagonal or a direct positive current estimate remains necessary.

## Exact drift subtraction in the local current

For independent uniform spins $p,q$, let $d=1+p\cdot q$ and set

\[
Q(p,q)=\frac{p+q}{d},
\qquad
R(p,q)=Q(p,q)-p-q.
\tag{10}
\]

Conditional integration gives

\[
\boxed{\mathbb E[R(p,q)\mid p]=\mathbb E[R(p,q)\mid q]=0.}
\tag{11}
\]

For example, with $p$ as the polar axis, $Q\cdot p=1$ identically, while the transverse conditional mean vanishes. This proves $\mathbb E[Q\mid p]=p$ and hence (11).

The residual is not a small Hilbert-space current. Its exact squared vector magnitude is

\[
\boxed{|R|^2=\frac2d-4+2d.}
\tag{12}
\]

Since $d$ is uniform on $[0,2]$, every nonzero component has infinite variance. For $0<\epsilon<2$, retain both conditional cancellations by defining

\[
a_\epsilon=-\frac\epsilon2+\frac{\epsilon^2}{4},
\qquad
R_\epsilon(p,q)=R(p,q)\mathbf1_{\{d\geq\epsilon\}}
-a_\epsilon(p+q).
\tag{13}
\]

Indeed $\mathbb E[R\mathbf1_{d\geq\epsilon}\mid p]=a_\epsilon p$, and similarly at the other endpoint. The scalar component variance is

\[
\boxed{
\sigma_\epsilon^2
=\frac13\left[\log\frac2\epsilon-2+2\epsilon-\frac{\epsilon^2}{2}\right]
-\frac{2a_\epsilon^2}{3}.
}
\tag{14}
\]

The cross term in the centering is fixed by the same conditional identity. In the iid chain the residuals $R_{\epsilon,j}=R_\epsilon(n_{j-1},n_j)$ are orthogonal at every pair of distinct bonds, including adjacent bonds. In the adjacent case condition on their shared spin; disjoint bonds are independent.

Summation by parts in (1) gives

\[
BZ_N(f)=\sqrt{\frac3N}\sum_j
(f((j+1)/N)-f((j-1)/N))n_j^z
+\sqrt{\frac3N}\sum_j
(f(j/N)-f((j-1)/N))R_j^z.
\tag{15}
\]

The first term is $2Z_N(f')/N$ up to a vanishing higher-gradient error. At fixed cutoff, the residual's exact squared norm is

\[
\frac{3\sigma_\epsilon^2}{N}
\sum_j|f(j/N)-f((j-1)/N)|^2
\sim\frac{3\sigma_\epsilon^2}{N^2}\|f'\|_2^2.
\tag{16}
\]

At Euler time $N$, this leaves the divergent cutoff coefficient $3\sigma_\epsilon^2$. Removing the one-spin drift does not put the instantaneous remainder in $L^2$.

## A Gaussian residual on the Euler generator scale

There is a stronger distributional statement. For real $f\in C_c^\infty(\mathbb R)$,

\[
\boxed{
\frac{N BZ_N(f)-2Z_N(f')}{\sqrt{\log N}}
\Longrightarrow \mathcal N(0,\|f'\|_2^2).
}
\tag{17}
\]

For several profiles and Cartesian components the covariance is

\[
\operatorname{Cov}(\mathcal Z^\alpha(f),\mathcal Z^\beta(g))
=\delta_{\alpha\beta}\int f'(u)g'(u)\,du.
\tag{18}
\]

Moreover this limiting field is independent of the Gaussian limits of every fixed finite family of physical spin packets $Z_N^\alpha(g)$. The claim concerns their joint classical stationary distribution, not a temporal noise process.

Here is a direct martingale proof. The currents $R_j$ are martingale differences for the filtration generated by spins up to site $j$, by (11). Use the conditionally centered truncation (13) at

\[
\epsilon_N=(N\log N)^{-1}.
\]

For the $O(N)$ bonds meeting the fixed profile support, the probability that any discarded event occurs is $O(N\epsilon_N)=O((\log N)^{-1})$. The added centering has vanishing contribution under the normalization in (17). Thus the truncated and original sums have the same limiting law.

Their conditional covariance has an explicit uniform leading term:

\[
\boxed{
\mathbb E[R_\epsilon R_\epsilon^{\mathsf T}\mid p]
=\frac12\log(1/\epsilon)(I-pp^{\mathsf T})+O(1),
}
\tag{19}
\]

where the remainder is uniformly bounded in $p$ and small $\epsilon$. To see this, take $p=e_3$. The longitudinal uncentered component is $1-d$, hence has bounded variance. A transverse component has conditional second moment

\[
\frac14\int_\epsilon^2
\frac{(1-d)^2(2-d)}d\,dd
=\frac12\log(1/\epsilon)+O(1).
\]

The centering in (13) changes this by a uniformly bounded term. Rotational covariance proves (19).

After multiplying by $\sqrt{3/(N\log N)}f'(j/N)$, the conditional quadratic variation therefore tends in probability to

\[
\frac3{2N}\sum_j f'(j/N)^2
(I-n_{j-1}n_{j-1}^{\mathsf T})
\longrightarrow \|f'\|_2^2 I_3.
\tag{20}
\]

This is the ordinary weighted law of large numbers for independent spins. The conditional Lindeberg condition also holds. The residual has a uniform $Cr^{-2}$ magnitude tail, and the second-moment contribution between a fixed fraction of $\sqrt{N\log N}$ and its cutoff-sized maximum is $O(1)$ per bond. Dividing the sum by $N\log N$ makes that contribution vanish. Conditional characteristic-function expansion for this martingale array, or the martingale central-limit theorem with (20), gives the Gaussian limit.

For joint physical packets, append their fresh centered spin increments to the same martingale array. Their conditional covariance has the usual deterministic limit. The mixed conditional covariance is bounded by $\mathbb E[|R_\epsilon|\mid p]=O(1)$, uniformly in $p,\epsilon$, and its normalization contains the additional factor $(\log N)^{-1/2}$. It therefore vanishes. This proves joint Gaussianity and the asserted independence.

Finally replace $N[f(j/N)-f((j-1)/N)]$ by $f'(j/N)$ in (15). The error tends to zero in $L^1$ under the normalization of (17), since $\mathbb E|R_j|<\infty$ and the coefficient error is $O(N^{-1})$ on $O(N)$ bonds. The one-spin higher-gradient term also vanishes. This completes (17)–(18).

## Remaining dynamical estimate

The generator fluctuation (17) rules out deriving continuous Euler translation by a small instantaneous residual in the natural packet norm. It does not disprove (9): a large instantaneous component may cancel under time integration. The singular source here is spatially explicit, while its cross-time covariance remains unknown.

The existing time-integrated point-current estimate controls an ordinary local $L^2$ source. It does not control the zero-momentum susceptibility of the drift-subtracted current. A useful next step is an admissible time-regularized residual with a proved $B$-coboundary approximation in that susceptibility space, or an Euler rate for (5) uniform in the shrinking radial displacement. Only such an estimate would justify exchanging the limits in (8) and replacing the chiral part of the exact $A/B$ factorization by translation on the critical frame scale.

No statement about nonzero advection of rotation-invariant observables is made. The bond-energy sector is constrained by a separate twist symmetry, whereas all spin packets and residuals in this note transform in the vector sector.
