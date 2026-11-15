# Rational determinant source

Date: 2026-11-15. Status: exact finite-dimensional algebra for the direct longitudinal-correlation integral, not independently reviewed. No dynamical simulation or numerical quadrature was performed. The fixed microscopic KPZ statement remains unresolved.

The [high-temperature determinant route](high-temperature-determinant-route.md) identifies an additional direct microscopic starting point in [Sakai, arXiv:cond-mat/0703319v4, equations (3.17), (4.23)–(4.25)](https://arxiv.org/html/cond-mat/0703319v4). This note extracts its spin source at every integration order. The rational determinant has one generic zero at the untwisted value, even at arbitrarily large order. Consequently the second counting derivative does not produce the free-fermion finite-order truncation. It can instead be written explicitly with bordered determinants, or as a sum of rooted spanning trees with one marked edge and spanning forests with two roots.

The identities below concern individual finite-dimensional rational expressions. They supply neither a uniform bound on the full integral series nor permission to exchange the XXX, infinite-temperature, Trotter and long-time limits. Those distinctions matter at precisely the endpoint relevant to the input.

## Microscopic normalization

Sakai's Hamiltonian at anisotropy one is $J\sum_j(\boldsymbol\sigma_j\cdot\boldsymbol\sigma_{j+1}-1)$. Set $J=1/4$. It then equals the input Hamiltonian minus $L/4$, and its Heisenberg time is the input time without further rescaling. A longitudinal Pauli correlation equals $4C(m,t)$.

The paper's generating function obeys, for positive integer separation $m$,

\[
4C(m,t)=2\Delta_m\left.\partial_\kappa^2\mathcal Q_\kappa(m,t)\right|_{\kappa=1}-1,
\qquad
\Delta_mF=F(m+1)-2F(m)+F(m-1),
\tag{1}
\]

after the zero-magnetization infinite-temperature specialization, when that specialization of the generating representation is justified. The correlation itself has the full product trace and the thermodynamic-first order stipulated in the input. Equation (1) is a generating-function relation; it does not turn the counting field into a physical magnetic-field regulator.

## Rational matrix

Let $n\geq1$ and take distinct complex variables $w_1,\ldots,w_n$ and $z_1,\ldots,z_n$ away from the denominators below. Define

\[
A_j=\prod_{\ell=1}^n\frac{w_j-z_\ell-1}{w_j-w_\ell-1},
\qquad
B_j=\prod_{\ell=1}^n\frac{w_j-z_\ell+1}{w_j-w_\ell+1},
\]

\[
M_\kappa(j,k)
=\frac{A_j}{(w_j-z_k)(w_j-z_k-1)}
+\frac{\kappa B_j}{(w_j-z_k)(w_j-z_k+1)}.
\tag{2}
\]

This is the scaled XXX limit of the source determinant in the cited representation. In particular, it is a different object from a finite-string approximation to the thermodynamic Bethe spectral sum. The latter has a separate zero-field normalization problem already recorded in [the integrable route](integrable-route.md).

Set

\[
v_k=\frac{\prod_{\ell=1}^n(z_k-w_\ell)}{\prod_{\ell\ne k}(z_k-z_\ell)},
\qquad
v=(v_1,\ldots,v_n)^{\mathsf T}.
\tag{3}
\]

Then the exact source identity is

\[
\boxed{M_\kappa v=(1-\kappa)\mathbf1.}
\tag{4}
\]

To prove it, use the partial fraction expansion

\[
R(u):=\frac{\prod_\ell(u-w_\ell)}{\prod_\ell(u-z_\ell)}
=1+\sum_k\frac{v_k}{u-z_k}.
\tag{5}
\]

Since $R(w_j)=0$,

\[
\sum_k\frac{v_k}{(w_j-z_k)(w_j-z_k-1)}=R(w_j-1),
\]

\[
\sum_k\frac{v_k}{(w_j-z_k)(w_j-z_k+1)}=-R(w_j+1).
\tag{6}
\]

The two products $A_jR(w_j-1)$ and $B_jR(w_j+1)$ are one. Equations (2) and (6) give (4), with the sign fixed without any asymptotic convention.

## Exact bordered determinant

On a chart with $v_n\ne0$, let

\[
H_\kappa=\det\big[M_\kappa(:,1),\ldots,M_\kappa(:,n-1),\mathbf1\big].
\tag{7}
\]

For $n=1$, this is the determinant of the one-by-one matrix with entry one. Replacing the last column of $M_\kappa$ by $M_\kappa v$ gives

\[
\boxed{\det M_\kappa=\frac{1-\kappa}{v_n}H_\kappa.}
\tag{8}
\]

An arbitrary nonzero $v_k$ gives the analogous column replacement. Apparent singularities introduced by dividing by $v_n$ must be canceled using (8), or treated by another chart; they are not additional contour poles of the original determinant.

Write $N=\partial_\kappa M_\kappa$, so $N(j,k)=B_j/[(w_j-z_k)(w_j-z_k+1)]$. Then

\[
H'_1=\sum_{a=1}^{n-1}
\det\big[M_1(:,1),\ldots,N(:,a),\ldots,M_1(:,n-1),\mathbf1\big].
\tag{9}
\]

Thus a first derivative of a bordered determinant needs at most $n-1$ explicit column replacements. No derivative of a singular eigenvector or of a thermal transfer eigenvalue is involved.

## The zero is generically simple at every order

The factor in (8) cannot be upgraded to $(1-\kappa)^n$. In fact it is generically a simple factor for every $n$.

For a proof, take real ordered $w_j$ with all neighboring gaps greater than two, and set

\[
z_j=w_j+c,\qquad 0<c<1.
\tag{10}
\]

At these points $A_j$, $B_j$ and $v_j$ are strictly positive. For $j\ne k$, the factors $(w_j-z_k)(w_j-z_k\pm1)$ are positive, so $M_1(j,k)>0$. The matrix

\[
K=M_1\operatorname{diag}(v)
\tag{11}
\]

therefore has strictly positive off-diagonal entries and, by (4), zero row sums. It is an irreducible finite-state continuous-time generator. The elementary maximum principle gives a one-dimensional right kernel, and its left kernel has a strictly positive vector $\pi$. In particular $M_1$ has rank $n-1$, with right kernel $v$ and left kernel $\pi$.

Differentiating (4) yields $Nv=-\mathbf1$, hence

\[
\pi^{\mathsf T}Nv=-\pi^{\mathsf T}\mathbf1\ne0.
\tag{12}
\]

Since a rank-$n-1$ matrix has a nonzero adjugate proportional to $v\pi^{\mathsf T}$, (12) implies

\[
\left.\partial_\kappa\det M_\kappa\right|_{\kappa=1}\ne0.
\tag{13}
\]

This proves nonvanishing at one open family of points. The derivative is rational in $w,z$, so its identically zero locus is a proper algebraic set. The generic simple-zero assertion follows at every finite $n$.

The positive generator (11) is only a device for proving an algebraic rank statement. The physical integration variables lie on complex contours. No stochastic representation of the quantum correlation follows from (11).

## Spin Hessian at every order

Fix a sector of the integration contour. Let $r$ of its $z$ variables surround the shifted point one, and let $\ell=n-r$ surround zero. The second determinant in Sakai's expression has one explicit factor $\kappa$ in each of the former $r$ columns, and no counting-field dependence in its other columns. Consequently

\[
\det\mathcal R_\kappa=\kappa^r\det\mathcal R_1.
\tag{14}
\]

The remaining explicit twist prefactor is $\kappa^{m-n}$. Combining (8) and (14) gives the exact derivative

\[
\boxed{
\left.\partial_\kappa^2
\big[\kappa^{m-n}\det M_\kappa\det\mathcal R_\kappa\big]
\right|_{\kappa=1}
=-\frac{2\det\mathcal R_1}{v_n}
\big[(m-\ell)H_1+H'_1\big].
}
\tag{15}
\]

The coefficient of $m$ is generically nonzero by (13). Therefore the second derivative has no pointwise algebraic cutoff at $n=2$ or at any larger fixed order. This statement does not assert that every contour-integrated term is nonzero: integration, summation over contour sectors, and cancellations between different orders remain to be analyzed.

It is possible to remove the lattice difference in (1) as well. Define

\[
h(w)=\frac{w}{w-1},\qquad
W=\prod_j\frac{h(w_j)}{h(z_j)},
\qquad
E=\frac12\sum_j\left[\frac1{z_j(z_j-1)}-\frac1{w_j(w_j-1)}\right].
\tag{16}
\]

The dynamical factor of the rational integrand is $e^{itE}W^m$. Put $d(W)=W+W^{-1}-2$. Applying the centered difference to the factor in (15) yields

\[
\begin{aligned}
&\Delta_m\left\{W^m\big[(m-\ell)H_1+H'_1\big]\right\}\\
&\qquad=W^m\left\{
d(W)\big[(m-\ell)H_1+H'_1\big]
+(W-W^{-1})H_1
\right\}.
\end{aligned}
\tag{17}
\]

Multiplication by $-4\det\mathcal R_1/v_n$, by $e^{itE}$ and by the unchanged rational product and contour measure gives the full nonzero-order spin-source integrand. Equations (15)–(17) retain both marked contour families. Deleting the shifted family would change the dynamical correlation.

The zeroth-order term is $\mathcal Q^{(0)}_\kappa=\kappa^m$ and must be kept with the constant in (1). A convenient alternative is to subtract the exact $t=0$ generating function before applying the source operation. Then this term cancels and, for $m\geq1$,

\[
4C(m,t)=2\Delta_m\left.\partial_\kappa^2
\big[\mathcal Q_\kappa(m,t)-\mathcal Q_\kappa(m,0)\big]
\right|_{\kappa=1}.
\tag{18}
\]

At zero field and infinite temperature, $\mathcal Q_\kappa(m,0)=((1+\kappa)/2)^m$. In the source integrand, time subtraction replaces $e^{itE}$ by $e^{itE}-1$. The coincident-site contact must still be supplied by the microscopic correlation identity or conservation; (18) is stated only at positive separation.

## Rooted forest form

The source determinant has an alternative expansion which identifies the graph structure retained by the spin Hessian. It is again finite-dimensional algebra, valid for complex variables and complex edge weights.

Write $V=\operatorname{diag}(v)$, $\lambda=1-\kappa$ and

\[
L_\kappa=\lambda I-M_\kappa V,
\qquad
a_{jk}(\kappa)=M_\kappa(j,k)v_k\quad(j\ne k).
\tag{19}
\]

Equation (4) says that $L_\kappa$ has zero row sums. Its off-diagonal entry is $-a_{jk}$, and its diagonal entry is $\sum_{k\ne j}a_{jk}$. Thus it is a directed row Laplacian, without an assumed sign condition.

Let $\mathcal F_r$ be the directed spanning forests on $\{1,\ldots,n\}$ with exactly $r$ roots, each nonroot having one outgoing edge and every path ending at a root. Define

\[
F_r(\kappa)=\sum_{F\in\mathcal F_r}\prod_{(j\to k)\in F}a_{jk}(\kappa).
\tag{20}
\]

For $r=n$, the only forest is empty and $F_n=1$. The finite matrix identity is

\[
\det(\lambda I+L_\kappa)=\sum_{r=1}^n\lambda^rF_r(\kappa).
\tag{21}
\]

One elementary proof writes $L_\kappa=\sum_{j\ne k}a_{jk}e_j(e_j-e_k)^{\mathsf T}$ and expands the determinant by rank-one terms. Selecting an edge set with two outgoing edges at one vertex repeats an $e_j$ column, so its determinant vanishes. Selecting a directed cycle makes the corresponding $e_j-e_k$ columns dependent, and also gives zero. The remaining sets are exactly the forests in (20). A topological ordering makes their incidence minor triangular with diagonal one; their coefficient is therefore the product of their edge weights. The unused vertices supply the power $\lambda^r$. This proves (21) without positivity or a probabilistic interpretation.

Substituting $-L_\kappa$ in (21) and using $M_\kappa V=\lambda I-L_\kappa$ gives

\[
\boxed{
\det M_\kappa
=\frac1{\prod_jv_j}
\sum_{r=1}^n(-1)^{n-r}(1-\kappa)^rF_r(\kappa).
}
\tag{22}
\]

Near $\kappa=1$, only $r=1,2$ contribute through second order. Combining with the explicit counting factors from (14),

\[
\boxed{
\left.\partial_\kappa^2
\big[\kappa^{m-n}\det M_\kappa\det\mathcal R_\kappa\big]
\right|_{\kappa=1}
=\frac{2(-1)^n\det\mathcal R_1}{\prod_jv_j}
\big[(m-\ell)F_1(1)+F'_1(1)+F_2(1)\big].
}
\tag{23}
\]

For $n=1$, set $F_2=0$. The derivative of the tree weight is itself explicit. With $b_{jk}=N(j,k)v_k$,

\[
F'_1(1)=\sum_{T\in\mathcal F_1}\sum_{e\in T}
b_e\prod_{e'\in T\setminus\{e\}}a_{e'}(1).
\tag{24}
\]

Thus the source selects an unmarked rooted tree, a rooted tree with one marked edge, and a forest with two roots, at every particle order $n$. All vertices remain present. The root count and the number of integrated particles are different quantities.

The same centered-difference calculation as in (17) applies to (23), replacing its bracket by

\[
d(W)\big[(m-\ell)F_1+F'_1+F_2\big]
+(W-W^{-1})F_1.
\tag{25}
\]

This provides a direct graph expression for the complete microscopic spin mark in each rational integral. As with the bordered formula, apparent poles from $\prod v_j$ must be interpreted through the original determinant identity and canceled before choosing a contour prescription.

The edge weights contain $A_j,B_j$, which depend on all integration variables, and the remaining determinant $\mathcal R_1$ still couples those variables. Equations (22)–(25) are consequently not an independent-edge gas or a factorized cluster expansion. The representation identifies the connected graph structure available for resummation; it does not already perform that resummation.

## Remaining resummation

The direct route now has a specific marked rational determinant object, equivalently the rooted-forest source (23)–(25), whose counting derivative and spatial difference can be evaluated without leaving a singular source operation implicit. Its unknown part is dynamical resummation over unbounded $n$, together with the prescribed nested or regulated contours, in the window $m=O(t^{2/3})$.

The generic simple-zero theorem explains why the free-fermion shortcut does not apply. It does not bound the number of relevant orders, supply an integrable Fredholm determinant, establish a trace-norm limit, or identify a Prähofer–Spohn kernel. In particular, evaluating finitely many fixed orders cannot be promoted to the microscopic profile without a remainder estimate. The useful next calculation is a source-preserving reorganization of (15)–(17) with control uniform in $n$ and in the escaping rapidity sector identified in the companion note.

The subsequent [compact-contour convergence theorem](rational-series-convergence.md) supplies an all-order remainder estimate and a finite cutoff for each time jet. Its proof uses the full determinant alternants and the [mixed-source contour cancellation](rational-source-contour.md), rather than a bound on the tree factor alone. The [physical endpoint theorem](physical-rational-source.md) extends that control before the temperature and anisotropy limits and identifies the actual spin source, relative to the adopted master equation. Its collective long-time asymptotic remains unresolved.
