# Reconstruction from a sequential carrier chain

Date: 2026-10-29. Status: analytic projective-contraction and factor reconstruction result, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Fix a positive carrier size \(\xi\), let \(T=\mathcal T_{\xi,0}\), and choose the spatial cut zero, using translation covariance. The sequential carriers

\[
n_k=N_{\xi,0}(T^kW),\qquad k\in\mathbb Z,
\tag{1}
\]

are independent uniform sphere variables. Every other positive-label carrier at that cut can be reconstructed from the one-sided sequence \((n_k)_{k\geq0}\), with an explicit exponential finite-chain error.

For a probe \(z=v+i\eta\), \(\eta>0\), \(z\ne i\xi\), put

\[
h_z=\log\frac{|z+i\xi|}{|z-i\xi|}>0,
\qquad
\rho_p(z)=\frac{\sinh((1-p)h_z)}{(1-p)\sinh h_z},
\quad0<p<2,
\tag{2}
\]

with \(\rho_1=h_z/\sinh h_z\). Then \(0<\rho_p<1\). A reconstruction using only the first \(L\) sequential carriers has error

\[
\boxed{
\mathbb E|N_z-N_z^{(L)}|^p\leq2^p\rho_p(z)^L,
\qquad
\|N_z-N_z^{(L)}\|_2\leq2\rho_1(z)^{L/2}.
}
\tag{3}
\]

The bound is uniform on compact positive-label sets, with the coincident probe handled exactly by \(N_{i\xi}=n_0\).

The two-sided chain sigma-field is invariant under all positive-label noise transformations and their inverses. Consequently the closed regularized rapidity flow restricts to an autonomous stationary flow on the product sphere chain. Retaining these chains at every spatial cut recovers the entire physical Gaussian noise, through the already established two-carrier path reconstruction.

Completeness of the chain at one cut for the entire input-past sigma-field is not proved. Equation (3) proves completeness for the positive-carrier cut observables directly; it does not silently interchange an infinite join and an intersection of noise filtrations.

## Independent sequential coordinate

The [Burke factorization](orientation-noise-transform.md) says that \(n_0\) is independent of the past of the output \(TW\). Applying the same statement successively shows that

\[
n_0,\ldots,n_{L-1}
\]

are independent uniform directions and are jointly independent of every carrier constructed from \(T^LW\) at the same cut. Invariance under \(T\) extends the product law to every finite set of integer indices in (1).

For a probe label \(z\), write

\[
M_k=N_z(T^kW).
\]

The stationary projective line has Bloch vector \(-M_k\), following the convention of [the stochastic spin Lax cocycle](stochastic-spin-lax.md). The exact Darboux relation gives

\[
\boxed{
L_{M_{k+1}}=G_k(z)L_{M_k},
\qquad
G_k(z)=zI+i\xi n_k\cdot\sigma.
}
\tag{4}
\]

At \(z\ne i\xi\), the matrix is invertible, so the original line is recovered by applying \(G_k(z)^{-1}\) to the next line. The terminal carrier \(M_L\) is independent of the first \(L\) matrices.

## Isotropic inverse-matrix contraction

Normalize the inverse matrix by a scalar of positive modulus:

\[
A_k(z)=|\det G_k(z)|^{1/2}G_k(z)^{-1}.
\]

Its determinant has modulus one. Its two singular values are \(e^{h_z/2}\) and \(e^{-h_z/2}\), and their eigendirections are isotropic because \(n_k\) is uniform.

For any fixed unit spinor \(v\),

\[
\|A_kv\|^2
\overset{\rm law}=e^{h_z}t+e^{-h_z}(1-t),
\qquad t\sim\operatorname{Uniform}[0,1].
\tag{5}
\]

For two unit representatives \(v,w\), the projective chordal distance obeys

\[
d_{m ch}(A_kv,A_kw)
=\frac{d_{m ch}(v,w)}{\|A_kv\|\|A_kw\|}.
\]

Cauchy–Schwarz and (5) therefore give, for \(0<p<2\),

\[
\begin{aligned}
\mathbb E\,d_{m ch}(A_kv,A_kw)^p
&\leq d_{m ch}(v,w)^p
\int_0^1[e^{h_z}t+e^{-h_z}(1-t)]^{-p}dt\\
&=\rho_p(z)d_{m ch}(v,w)^p.
\end{aligned}
\tag{6}
\]

The integral evaluates to (2). It is strictly below one because
\(\sinh(ah)/a<\sinh h\) for \(0<a<1\), with the continuous limit at \(a=0\); use \(a=|1-p|\). The critical values \(p=0,2\) have contraction factor one, so they are not included in (6).

The same estimate holds conditionally when the two initial lines are random but independent of the current isotropic matrix. This is exactly the conditioning available when the inverse reconstruction is applied from index \(L-1\) down to zero.

## Finite-chain reconstruction

Choose one fixed deterministic terminal line \(L_*\). Define

\[
L_{N_z^{(L)}}
=G_0(z)^{-1}G_1(z)^{-1}\cdots G_{L-1}(z)^{-1}L_*.
\tag{7}
\]

The actual probe line has the same expression with terminal line \(L_{M_L}\). Apply (6) successively. The terminal distance is at most one in chordal convention, or two for Bloch vectors. This proves the first bound in (3). Since sphere distance is at most two,

\[
\mathbb E|N_z-N_z^{(L)}|^2
\leq2^{2-p}\mathbb E|N_z-N_z^{(L)}|^p
\leq4\rho_p(z)^L.
\]

Taking \(p=1\) gives the second bound in (3). Thus \(N_z\) is measurable from the one-sided sequential chain, without an assumed inverse-scattering theorem or a holomorphic stationary Weyl function.

On a compact subset of the upper half-plane, \(h_z\) has a positive lower bound. Near the coincident point \(i\xi\), \(h_z\to\infty\) and \(\rho_p\to0\). The formula is used away from that point and the exact equality \(N_{i\xi}=n_0\) is used at it. Therefore there is a common \(\rho_*<1\) for every compact positive probe set.

For a Lipschitz function \(F\) of finitely many positive probe carriers, the same construction gives an explicit finite-chain approximation \(F^{(L)}\), and

\[
\|F-F^{(L)}\|_2\leq C_F\rho_*^{L/2}.
\tag{8}
\]

Let \(\mathcal C_L=\sigma(n_0,\ldots,n_{L-1})\). Since conditional expectation is the best \(L^2\) approximation,

\[
\boxed{
\|F-\mathbb E[F\mid\mathcal C_L]\|_2
\leq C_F\rho_*^{L/2}.
}
\tag{9}
\]

This is a quantitative projection estimate on the full finite-label carrier cut algebra.

## Invariance of the chain factor

Let \(\mathcal C=\sigma(n_k:k\in\mathbb Z)\). The total-vector identity in the two-carrier refactorization gives, for any positive probe label \((\eta,v)\),

\[
\eta N_z(W)+\xi N_{\xi,0}(\mathcal T_zW)
=\eta N_z(TW)+\xi N_{\xi,0}(W).
\]

After shifting the input by \(T^k\),

\[
\boxed{
n_k(\mathcal T_zW)
=n_k(W)+\frac\eta\xi
\big[N_z(T^{k+1}W)-N_z(T^kW)\big].
}
\tag{10}
\]

Each probe on the right is measurable from the corresponding one-sided chain tail by (7). Thus every positive-label transformation preserves \(\mathcal C\).

The inverse also preserves it. At the chosen cut, reversal of the spatial noise gives

\[
n_k(\mathcal RW)=n_{-k-1}(W),
\]

by the inverse-carrier identity, while
\(\mathcal T_{\eta,v}^{-1}=\mathcal R\mathcal T_{\eta,-v}\mathcal R\).
Hence both a transformation and its inverse restrict to measure-preserving automorphisms of the product chain law.

In particular the centered rapidity steps preserve \(L^2(\mathcal C)\). Their strong Koopman limit therefore preserves that closed subspace in both time directions. This proves autonomy of the sequential chain factor under the regularized flow; no claim that it is already the whole noise sigma-field is needed.

For orientation, differentiating (10) at the coincident label gives its local equation. With
\(f(a,b)=a\times b/(1+a\cdot b)\),

\[
\boxed{
\mathsf A_\xi n_k
=\frac1\xi\big[f(n_k,n_{k+1})-f(n_{k-1},n_k)\big]
=\frac1\xi n_k\times
\left[\frac{n_{k-1}}{1+n_{k-1}\cdot n_k}
+\frac{n_{k+1}}{1+n_k\cdot n_{k+1}}\right].
}
\tag{11}
\]

The derivative exists in \(L^p\), \(p<2\), by the exact stationary tangent. The inherited Koopman flow supplies a stationary measurable global realization of this logarithmic spin-chain equation. Equation (11) alone is not being used to assert pathwise uniqueness for an arbitrary infinite singular spin chain.

## Completeness after retaining the spatial coordinate

Repeat the construction at every rational spatial cut \(u\), and let

\[
\mathcal C_{\rm field}
=\sigma(n_k(u):k\in\mathbb Z,\ u\in\mathbb Q).
\]

Every positive-label carrier at every rational cut belongs to this sigma-field by (7). Its continuous spatial version then supplies the whole path. Select two distinct positive labels. Their paths reconstruct the physical noise by [the two-carrier Itô identity](orientation-noise-reconstruction.md),

\[
dW=G^{-1}\sum_{i=1}^2V_i^{\mathsf T}dN_i,
\qquad G=\sum_{i=1}^2\frac{P_{N_i}}{D_i}.
\]

The noncollinearity and localization needed for this identity are proved in the linked note. The stochastic integral has a measurable version obtained from path increments, so every rational-endpoint noise increment is measurable from \(\mathcal C_{\rm field}\). Conversely every carrier field is a measurable function of the original noise. Therefore

\[
\boxed{\mathcal C_{\rm field}=\sigma(\hbox{the physical white noise})
\quad\text{modulo null sets}.}
\tag{12}
\]

Thus the collection of chain fields is a complete coordinate representation for the regularized dynamics. At each individual spatial cut its chain law is product uniform, and its time evolution is the local chain equation (11); spatial correlations between different cuts are inherited from the common noise.

## Remaining same-cut question

For a single cut, finite Burke factorizations have the form

\[
\mathcal F^{W}_{\rm past}
=\sigma(n_0,\ldots,n_{L-1})
\vee\mathcal F^{T^LW}_{\rm past}.
\]

They do not by themselves justify exchanging the infinite join with a decreasing intersection of noise sigma-fields. The reconstruction above proves the desired finite-chain projection bound for all positive-carrier cut functions, but not for an arbitrary physical packet supported in the input past.

A precise remaining target is

\[
\|W(f)-\mathbb E[W(f)\mid\mathcal C_L]\|_2\longrightarrow0
\]

for all past-supported packets, or an explicit surviving residual. No such statement is asserted here. The complete all-spatial-cut representation (12) and the autonomous chain factor are sufficient for the reductions recorded above without assuming this stronger one-cut completeness.
