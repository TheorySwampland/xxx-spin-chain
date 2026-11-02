# A cubic-scale weak contact between spatial area and spin

Date: 2026-11-01. Status: exact iid current contacts and an analytic scaled weak limit, not independently reviewed. No numerical computation was performed.

The Ward area source has an explicit nonzero weak Ishimori coupling to a spin packet. At the cubic time scale its limit is $2\sqrt3\int f g'$. The finite-lattice formula retains the omitted anchor bond and the different endpoint conventions on the two halves. Its linear spin component contains an anchor dipole, whose scaled norm diverges when $f(0)\ne0$ even though its smooth packet pairings have a finite limit.

A distinct translation-covariant bilocal source removes that dipole. Its weak contact is an exact central-difference pairing at every $N$, and its linear spin component has a strong scaled limit. The full derivative still contains the actual Yangian current remainder; no generator-domain or temporal regularization assertion follows from this contact calculation alone.

## The adjacent current contact

Use unit clocks and the current convention

\[
G_k=\frac{n_{k-1}\times n_k}{1+n_{k-1}\cdot n_k},
\qquad An_j=G_{j+1}-G_j,
\]

\[
Z_N(g)=\sqrt{\frac3N}\sum_jg_jn_j,
\qquad g_j=g(j/N),
\qquad
\langle F,H\rangle=\frac13\mathbb E[F\cdot H].
\tag{1}
\]

For $i<j$, fresh-spin centering and rotational invariance give

\[
\boxed{
\mathbb E[(n_i\times n_j)\cdot G_k]
=\mathbf1_{\{i=k-1,\ j=k\}},
\qquad
\mathbb E[(n_{k-1}\times n_k)^\alpha G_k^\beta]
=\frac{\delta_{\alpha\beta}}3.
}
\tag{2}
\]

For the only surviving pair, put $x=n_{k-1}\cdot n_k$, which is uniform on $[-1,1]$. The scalar integrand is

\[
\frac{|n_{k-1}\times n_k|^2}{1+x}=1-x,
\]

whose expectation is one. The contact is integrable even though $G_k\notin L^2$. If the pair does not match the bond, at least one of its spins can be averaged out independently. All current factors belong to $L^p$ for $p<2$, which justifies that centering.

There is an exact cutoff version. Since $|G_k|^2=(1-x)/(1+x)$, restricting to $|G_k|\leq R$ gives

\[
\boxed{
\mathbb E[(n_{k-1}\times n_k)\cdot G_k\,
\mathbf1_{\{|G_k|\leq R\}}]
=\frac{R^4}{(1+R^2)^2}.
}
\tag{2a}
\]

All the weak current pairings below acquire this same multiplicative factor under that auxiliary cutoff. The omitted contact is $O(R^{-2})$. The cutoff is an observable approximation and is not identified with a new spin generator.

Summation by parts in the actual continuity equation gives

\[
AZ_N(g)=\sqrt{\frac3N}\sum_k(g_{k-1}-g_k)G_k.
\tag{3}
\]

The sign in (3) fixes all subsequent coupling signs.

## Exact Ward area coupling and the anchor

The [Ward source](critical-frame-ward.md) is

\[
\mathcal A_N(f)=-\frac6N\sum_jf_j b_j\times n_j,
\qquad
b_j=\begin{cases}
\displaystyle\sum_{l=0}^{j-1}n_l,&j\geq0,\\
\displaystyle-\sum_{l=j+1}^{-1}n_l,&j<0.
\end{cases}
\tag{4}
\]

Its ordered-pair expansion is

\[
\mathcal A_N(f)=-\frac6N\left[
\sum_{0\leq i<j}f_j n_i\times n_j
+\sum_{i<j<0}f_i n_i\times n_j\right].
\tag{5}
\]

There is no cross-anchor pair $i<0\leq j$. Define its adjacent-pair coefficient

\[
\ell_k(f)=\begin{cases}
f_k,&k\geq1,\\
0,&k=0,\\
f_{k-1},&k\leq-1.
\end{cases}
\tag{6}
\]

Equations (2)–(3) prove the exact finite-$N$ identity

\[
\boxed{
\langle\mathcal A_N(f),AZ_N(g)\rangle
=\frac{2\sqrt3}{N^{3/2}}
\sum_k\ell_k(f)(g_k-g_{k-1}).
}
\tag{7}
\]

For real Schwartz profiles, its cubic-scale limit is

\[
\boxed{
\lim_{N\to\infty}N^{3/2}
\langle\mathcal A_N(f),AZ_N(g)\rangle
=2\sqrt3\int_{\mathbb R}f(x)g'(x)\,dx.
}
\tag{8}
\]

Indeed the positive half in (7) tends to $\int_0^\infty fg'$ and the negative half to $\int_{-\infty}^0fg'$. The omitted bond and the one-site shift of $f$ have total error $O_{f,g}(N^{-1})$ in the sum. The limiting pairing is antisymmetric in $f,g$ and vanishes for equal real profiles. It is generally nonzero for distinct profiles.

For completeness, the exact anchor terms can also be displayed after summation by parts:

\[
\begin{aligned}
\sum_k\ell_k(f)(g_k-g_{k-1})
={}&\sum_{j\geq1}(f_j-f_{j+1})g_j
+\sum_{j\leq-2}(f_{j-1}-f_j)g_j\\
&+f_{-2}g_{-1}-f_1g_0.
\end{aligned}
\tag{9}
\]

The last two terms should not be omitted separately. Their order-one leading parts cancel as $N\to\infty$.

At every fixed $N$, both packets and the area source with Schwartz profiles are bounded functions of the configuration: the relevant absolute sums are finite. Their local derivatives converge in $L^p$, $1<p<2$, by absolute summability of the coefficients and the uniform current $L^p$ norm. Consequently (7) is a well-defined weak pairing and equals

\[
\left.\frac{d}{dt}
\langle\mathcal A_N(f),G_A(t)Z_N(g)\rangle\right|_{t=0}.
\tag{10}
\]

In particular, (8) is the limit of the derivatives at zero of the actual correlations with time $t=\tau N^{3/2}$. It does not interchange a derivative with an unknown limiting correlation, and it does not assert that $AZ_N(g)$ belongs to $L^2$.

## The Yangian linear term and its anchor dipole

For a finite-support antisymmetric array $K_{ij}=-K_{ji}$, write

\[
Y[K]=\sum_{i<j}K_{ij}n_i\times n_j,
\qquad c_k=K_{k-1,k},\qquad d_k=c_k-c_{k+1}.
\]

The exact [Yangian identity](invariant-spin-projection.md) is

\[
AY[K]=\sum_kd_kn_k+R_K,
\]

\[
R_K=\sum_k\sum_{l\notin\{k-1,k\}}
(K_{k-1,l}-K_{k,l})G_k\times n_l.
\tag{11}
\]

Its remainder has no weak linear spin contact:

\[
\boxed{\mathbb E[R_K\cdot n_j]=0\quad\text{for every }j.}
\tag{12}
\]

If $j=l$, the displayed dot product vanishes pointwise. If $j\ne l$, average the fresh spin $n_l$ first. The corresponding componentwise statement follows as well by rotation covariance. Thus the explicit linear term in (11) accounts for all spin pairings. This does not make the remainder zero: the three-site residual detector in the Yangian note retains its nonzero contact.

For the Ward kernel in (5), $c_k=\ell_k(f)$ and

\[
A\mathcal A_N(f)=S_N^{\rm W}(f)+\mathcal R_N^{\rm W}(f),
\qquad
S_N^{\rm W}(f)=-\frac6N\sum_j[\ell_j(f)-\ell_{j+1}(f)]n_j,
\tag{13}
\]

with $\mathcal R_N^{\rm W}$ weakly orthogonal to every spin. Explicitly,

\[
\begin{aligned}
S_N^{\rm W}(f)=\frac6N\bigg[
&\sum_{j\geq1}(f_{j+1}-f_j)n_j
+\sum_{j\leq-2}(f_j-f_{j-1})n_j\\
&+f_1n_0-f_{-2}n_{-1}\bigg].
\end{aligned}
\tag{14}
\]

The last line is the anchor dipole. Since the spins are iid,

\[
\|S_N^{\rm W}(f)\|_2^2
=\frac{12}{N^2}\sum_j[\ell_j(f)-\ell_{j+1}(f)]^2.
\]

For a smooth Schwartz profile with $f(0)\ne0$,

\[
\boxed{
\|N^{3/2}S_N^{\rm W}(f)\|_2^2
=24f(0)^2N+O_f(1).
}
\tag{15}
\]

Thus the finite weak limit (8) is not a strong generator estimate. Even its explicit linear spin term has a growing scaled norm. Here $S_N^{\rm W}$ is the linear term in the actual $L^p$ identity (13), not an asserted Hilbert projection of an unregularized derivative outside $L^2$.

## A translation-covariant bilocal source

Choose a real even $\psi\in C_c^\infty(\mathbb R)$ with $\psi(0)=1$. For $i<j$, set

\[
K_{ij}^{f,\psi}=\frac{f_i+f_j}{2}
\psi\!\left(\frac{j-i}{N}\right),
\qquad K_{ji}^{f,\psi}=-K_{ij}^{f,\psi},
\]

\[
\boxed{
\mathcal Y_N^\psi(f)=-\frac6N Y[K^{f,\psi}].
}
\tag{16}
\]

This source has no selected spatial anchor and transforms covariantly under translation:

\[
T^k\mathcal Y_N^\psi(f)
=\mathcal Y_N^\psi(f(\cdot-k/N)).
\tag{17}
\]

Its adjacent coefficient and central difference are

\[
c_k=\frac{\psi(1/N)}2(f_{k-1}+f_k),
\qquad
(D_Nf)_j=\frac N2(f_{j+1}-f_{j-1}).
\tag{18}
\]

Using the same contact (2) gives

\[
\boxed{
N^{3/2}\langle\mathcal Y_N^\psi(f),AZ_N(g)\rangle
=2\sqrt3\,\psi(1/N)\,
\frac1N\sum_jf_j(D_Ng)_j.
}
\tag{19}
\]

This is exactly antisymmetric in $f,g$ at every $N$, since $D_N$ is skew-adjoint for the sampled counting inner product. Its limit is again $2\sqrt3\int fg'$.

The Yangian decomposition now reads $A\mathcal Y_N^\psi(f)=S_N^\psi(f)+\mathcal R_N^\psi(f)$, and its entire linear spin term satisfies the exact identity

\[
\boxed{
N^{3/2}S_N^\psi(f)
=2\sqrt3\,\psi(1/N)Z_N(D_Nf).
}
\tag{20}
\]

In particular,

\[
\|N^{3/2}S_N^\psi(f)-2\sqrt3 Z_N(f')\|_2
=O_{f,\psi}(N^{-2}).
\tag{21}
\]

The centered difference has second-order error and evenness gives $\psi(1/N)=1+O(N^{-2})$. The full remainder $\mathcal R_N^\psi$ retains (11) and (12); equation (21) controls only the linear spin term. Removing the anchor does not remove the actual singular current remainder.

Distinct ordered spin pairs are orthogonal, and $\mathbb E|n_i\times n_j|^2=2/3$. Therefore the static norm is exactly

\[
\|\mathcal Y_N^\psi(f)\|_2^2
=\frac8{N^2}\sum_{i<j}|K_{ij}^{f,\psi}|^2,
\tag{22}
\]

and is bounded uniformly in $N$ for every Schwartz $f$. With $K_f^\psi(x,y)=\tfrac12(f(x)+f(y))\psi(y-x)$ on $x<y$, its Brownian limit is the second-chaos source

\[
\mathcal Y^\psi(f)
=-2\int_{x<y}K_f^\psi(x,y)\,dW(x)\times dW(y),
\qquad
\|\mathcal Y^\psi(f)\|_2^2
=8\int_{x<y}|K_f^\psi(x,y)|^2\,dx\,dy.
\tag{23}
\]

It follows by approximating the square-integrable ordered kernel with finite step kernels, using pair orthogonality for the approximation error, and applying the joint spin-sum central limit theorem to each finite step kernel. This is a different area observable from $\mathcal A(f)$, with the same cubic-scale spin contact.

More generally, for a square-integrable ordered kernel with a regular one-sided diagonal trace $c(x)$, the normalized source $-6N^{-1}\sum_{i<j}K(i/N,j/N)n_i\times n_j$ has weak cubic contact $2\sqrt3\int c(x)g'(x)\,dx$, provided its sampled diagonal converges in the corresponding Riemann pairing. Thus the contact measures the diagonal jump of its antisymmetric extension. A smooth antisymmetric kernel continuous across the diagonal has $c=0$ and gives zero at this scale.

All infinite Schwartz sums above can be obtained from finite-support arrays by absolute convergence in each fixed $L^p$, $p<2$, for the differentiated expressions. The calculations identify an exact weak nonlinear source–spin coupling. A filtered graph-domain estimate and control of the remaining temporal response are separate from that identity.
