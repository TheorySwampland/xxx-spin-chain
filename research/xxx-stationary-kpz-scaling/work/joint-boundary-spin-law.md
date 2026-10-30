# A joint spatial law for the boundary-spin family

Date: 2026-10-29. Status: analytic large-spin construction from the exact boundary recursion, not independently reviewed outside this exploration. No numerical computation was performed.

The boundary spins at finitely many auxiliary spins and rapidities have a joint classical spatial limit. They solve spherical stochastic differential equations driven by the same three-dimensional Brownian motion. A finite-tail argument controls cross-label quantum commutators, and synchronous contraction fixes the joint stationary law uniquely. Its two-label relative-angle density reproduces the continuum limit of the exact mixed-spin charge kernel.

The stochastic parameter below runs toward decreasing physical position. It is not Hamiltonian time. No physical-time closure, identification with a block-magnetization field, or KPZ profile follows from this spatial result.

## Statement

Fix a finite label set \(i=1,\ldots,m\), and let

\[
a_i(\delta)=s_i(\delta)+\frac12,\qquad
\delta a_i(\delta)\longrightarrow\xi_i>0,\qquad
\delta\lambda_i(\delta)\longrightarrow y_i\in\mathbb R.
\tag{1}
\]

The auxiliary spins remain in \(\tfrac12\mathbb Z_{\geq0}\). For example, the \(a_i\) can be rounded to their allowed half-integer lattice. Write

\[
n_{i,x}^\alpha=\frac{B_{s_i,\lambda_i;x}^\alpha}{a_i},
\qquad D_i=\xi_i^2+y_i^2,
\qquad P_n=I-nn^{\mathsf T},\qquad R_n v=v\times n.
\tag{2}
\]

The \(B\)'s are the bounded half-chain variables constructed in [the boundary-spin algebra note](boundary-spin-algebra.md). Their components have operator norm at most one.

Let \((\boldsymbol N_1(u),\ldots,\boldsymbol N_m(u))\), \(u\in\mathbb R\), be the stationary solution on \((S^2)^m\) of the common-noise Itô equation

\[
\boxed{
d\boldsymbol N_i
=\frac{\xi_iP_{N_i}+y_iR_{N_i}}{D_i}\,d\boldsymbol W
-\frac{\boldsymbol N_i}{D_i}\,du,
\qquad
dW^\alpha dW^\beta=\delta_{\alpha\beta}\,du.
}
\tag{3}
\]

This equation has exactly one stationary probability law for the complete finite label family. For every fixed noncommutative polynomial \(Q\) in finitely many labeled components and positions,

\[
\boxed{
\tau\!\left[
Q\left(\boldsymbol n_{i,\lfloor-u_r/\delta^2\rfloor}\right)
\right]
\longrightarrow
\mathbb E\!\left[
Q\left(\boldsymbol N_i(u_r)\right)
\right].
}
\tag{4}
\]

All variables on the right commute. In particular, for every compact interval of scaled positions,

\[
\boxed{
\sup_{u,v\in[-L,L]}
\big\|[n_{i,\lfloor-u/\delta^2\rfloor}^{\alpha},
n_{j,\lfloor-v/\delta^2\rfloor}^{\beta}]\big\|_{2,\tau}
\longrightarrow0.
}
\tag{5}
\]

The orientation in (4) is intentional: the exact recursion adds a fresh physical spin on the left. The one-label process is reversible, while the joint family is generally not reversible, as the mixed spatial covariance below demonstrates.

## Exact local increment

For one label put \(a=s+1/2\), \(c=s(s+1)=a^2-1/4\), and \(\mathcal D=a^2+\lambda^2\). At a fresh physical site, use

\[
U=\frac{\frac12+i\lambda+\boldsymbol\sigma\cdot\boldsymbol B}{\sqrt{\mathcal D}},
\qquad \boldsymbol B'=U^\dagger\boldsymbol B U.
\]

The fresh Pauli matrices commute with every old boundary variable. Pauli multiplication and the exact spin algebra give

\[
\boxed{
B'^\beta
=\left(1-\frac1{\mathcal D}\right)B^\beta
+\frac1{\mathcal D}\sum_\alpha\sigma^\alpha
\left[
c\delta_{\alpha\beta}
-\frac12\{B^\alpha,B^\beta\}
+\lambda\epsilon_{\beta\alpha\gamma}B^\gamma
\right].
}
\tag{6}
\]

The sign of the last term follows from the unitary convention above. It is \(+\lambda\,\boldsymbol\sigma\times\boldsymbol B\).

For exact scaled parameters \(\xi_\delta=\delta a\), \(y_\delta=\delta\lambda\), \(D_\delta=\xi_\delta^2+y_\delta^2\), equation (6) becomes

\[
n'^\beta=q\,n^\beta+\delta\sum_\alpha\sigma^\alpha H^{\beta\alpha}(n),
\qquad q=1-\frac{\delta^2}{D_\delta},
\tag{7}
\]

\[
\boxed{
H^{\beta\alpha}(n)
=\frac{\xi_\delta}{D_\delta}
\left(\delta_{\alpha\beta}-\frac12\{n^\alpha,n^\beta\}\right)
+\frac{y_\delta}{D_\delta}\epsilon_{\beta\alpha\gamma}n^\gamma
-\frac{\delta^2}{4\xi_\delta D_\delta}\delta_{\alpha\beta}.
}
\tag{8}
\]

This is an exact polynomial recursion. The final term is the finite-spin Casimir correction. The coefficients and their polynomial derivatives are uniformly bounded when the scaled labels stay in a compact subset of \(\{\xi>0\}\).

The fresh physical trace satisfies

\[
\operatorname{tr}_{1/2}\sigma^\alpha=0,
\qquad
\operatorname{tr}_{1/2}(\sigma^\alpha\sigma^\beta)
=\delta_{\alpha\beta}.
\tag{9}
\]

Consequently the common fresh site supplies the same three noise channels for every label. In the commuting limit, (8) is the coefficient \((\xi P_n+yR_n)/D\) in (3).

## Finite common tail

Start with independent auxiliary matrix algebras \(\operatorname{End}(V_{s_i})\), all in normalized trace. Their normalized spin generators \(n_i(0)=S_i/a_i\) commute between different labels. Add a sequence of maximally mixed physical qubits, applying (7) to every label at each step with the same new Pauli matrices.

For a fixed label this construction is exactly its finite unitary train. Different labels are not conjugated by a common unitary, and their updated variables need not commute. They are nevertheless well-defined operators on the same physical-qubit and auxiliary tensor product. Each label separately retains

\[
[n_i^\alpha(r),n_i^\beta(r)]
=\frac{i}{a_i}\epsilon_{\alpha\beta\gamma}n_i^\gamma(r),
\qquad
\sum_\alpha n_i^\alpha(r)^2
=1-\frac1{4a_i^2}.
\tag{10}
\]

The auxiliary matrices must be retained at this stage. Taking their conditional expectation before the limit would replace the orientation by its average and would destroy the unit-sphere relation.

## Cross-label commutator estimate

Fix distinct labels \(i,j\), and define

\[
C^{\beta\gamma}=[n_i^\beta,n_j^\gamma],
\qquad
E_{ij}=\sum_{\beta,\gamma}\|C^{\beta\gamma}\|_2^2.
\]

In (7), abbreviate \(H_i^{\beta\alpha}=H_i^{\beta\alpha}(n_i)\). Since the fresh Pauli site commutes with the old algebra, its updated commutator has the exact decomposition

\[
C'^{\beta\gamma}
=A^{\beta\gamma}
+\sum_\ell\sigma^\ell
\left(\delta K_\ell^{\beta\gamma}
+i\delta^2L_\ell^{\beta\gamma}\right),
\tag{11}
\]

\[
\begin{aligned}
A^{\beta\gamma}
&=q_iq_jC^{\beta\gamma}
+\delta^2\sum_\alpha[H_i^{\beta\alpha},H_j^{\gamma\alpha}],\\
K_\ell^{\beta\gamma}
&=q_i[n_i^\beta,H_j^{\gamma\ell}]
+q_j[H_i^{\beta\ell},n_j^\gamma],\\
L_\ell^{\beta\gamma}
&=\sum_{\alpha,\kappa}\epsilon_{\alpha\kappa\ell}
\{H_i^{\beta\alpha},H_j^{\gamma\kappa}\}.
\end{aligned}
\tag{12}
\]

Commutators with a degree-two polynomial expand into sums of the elementary \(C^{\beta\gamma}\), multiplied on either side by uniformly bounded operators. Thus, with a label-dependent constant \(C_0\),

\[
\sum_{\beta,\gamma}\left\|
\sum_\alpha[H_i^{\beta\alpha},H_j^{\gamma\alpha}]
\right\|_2^2
+\sum_{\ell,\beta,\gamma}\|K_\ell^{\beta\gamma}\|_2^2
\leq C_0 E_{ij},
\qquad
\sum_{\ell,\beta,\gamma}\|L_\ell^{\beta\gamma}\|_2^2\leq C_0.
\tag{13}
\]

Pauli orthogonality removes the cross term between \(A\) and the sum in (11). The remaining mixed term is bounded by
\(2\delta^3\|K\|_2\|L\|_2\leq\delta^2\|K\|_2^2+\delta^4\|L\|_2^2\). Therefore

\[
\boxed{
E_{ij}(r+1)\leq(1+C_1\delta^2)E_{ij}(r)+C_1\delta^4.
}
\tag{14}
\]

Since \(E_{ij}(0)=0\), discrete Gronwall gives

\[
\boxed{
\sup_{r\leq T/\delta^2}E_{ij}(r)\leq C_T\delta^2.
}
\tag{15}
\]

Same-label commutators already have this order by (10). To compare different times, freeze the earlier operator \(F\). Its commutator with the later process updates as

\[
[n_i'^\beta,F]
=q_i[n_i^\beta,F]
+\delta\sum_\alpha\sigma^\alpha[H_i^{\beta\alpha},F].
\]

The squared vector norm is multiplied by at most \(1+C\delta^2\), with no additive source. Starting at the earlier time and using (15) proves

\[
\sup_{r,r'\leq T/\delta^2}
\sum_{\alpha,\beta}
\|[n_i^\alpha(r),n_j^\beta(r')]\|_2^2
\leq C_T\delta^2.
\tag{16}
\]

This estimate controls every fixed family and every order of a joint quantum word. It uses no mixed-spin transfer diagonalization or assumed classicality of the physical noise.

## Finite-time diffusion limit

Here the macroscopic forward parameter is \(u=r\delta^2\). For clarity, denote by \(Q_\delta(p)\) a fixed ordering of a polynomial \(p\) in the component variables. This is only an ordering prescription, not an additional quantization assumption.

Expand a fixed polynomial in the exact increments (7), and trace the fresh site. Terms with one noise increment vanish. Two noise increments contract by (9). Terms with at least three increments have operator norm \(O_p(\delta^3)\). Moving an old component past a fixed-degree coefficient costs \(O_{p,T}(\delta)\) in tracial \(L^2\), by (16) and the Leibniz rule for commutators.

It follows that, uniformly for \(r\leq T/\delta^2\),

\[
\mathbb E_r\!left[Q_\delta(p)(n(r+1))
-Q_\delta(p)(n(r))\right]
=\delta^2Q_\delta(\mathcal Lp)(n(r))
+o_{p,T}(\delta^2)
\tag{17}
\]

in tracial \(L^2\). The remainder is \(O_{p,T}(\delta^3)\) if the scaled parameters in (1) approach their limits at rate \(O(\delta)\). In general it is bounded by \(C_{p,T}\delta^3+C_p\delta^2\eta_\delta\), where \(\eta_\delta\) is the maximum scaled-parameter error.

The limiting generator is

\[
\mathcal Lp
=-\sum_i\frac{n_i}{D_i}\cdot\nabla_i p
+\frac12\sum_{i,j}\sum_{\alpha,\beta}
(V_iV_j^{\mathsf T})_{\alpha\beta}
\partial_{i,\alpha}\partial_{j,\beta}p,
\qquad
V_i=\frac{\xi_iP_{n_i}+y_iR_{n_i}}{D_i}.
\tag{18}
\]

The mixed \(i,j\) derivatives are essential: all labels see the same Pauli increments.

For completeness, the moment compactness and passage from (17) to a diffusion can be obtained without assuming commutative finite-spin trajectories. The components are operator contractions, so all mixed moments along rational times have convergent subsequences. Equation (16) makes every subsequential limiting functional commutative; positivity and (10) represent it by a probability measure on a product of spheres indexed by those rational times.

The time regularity follows directly from (7). Over \(k\) steps, the noise increments form orthogonal tracial martingale differences, and the drift has operator norm at most \(Ck\delta^2\). Hence

\[
\|n_i^\alpha(r+k)-n_i^\alpha(r)\|_2^2
\leq C_Tk\delta^2
\qquad(k\delta^2\leq T).
\tag{19}
\]

One also has

\[
\tau\!\left[(n_i^\alpha(r+k)-n_i^\alpha(r))^4\right]
\leq C_T(k\delta^2)^2.
\tag{20}
\]

An elementary proof of (20) is to write \(A_\ell=n_i^\alpha(r+\ell)-n_i^\alpha(r)\), expand \((A_\ell+\Delta n)^4\), and use cyclicity of trace. The terms with one increment contribute at most \(C\delta^2\tau(A_\ell^2)\), because their centered noise part vanishes and \(\|A_\ell\|\leq2\). The terms with two, three, and four increments are bounded by \(C\delta^2\tau(A_\ell^2)\), \(C\delta^3\|A_\ell\|_2\), and \(C\delta^4\), respectively. Summing and using (19) gives (20).

Thus every limiting classical process has a continuous version. Multiply the summed identity (17) by any fixed polynomial in earlier-time variables. The conditional-expectation property removes its martingale increments. Equation (16) permits all required reorderings, and (19) passes the resulting Riemann sum to an integral. The limit solves the polynomial martingale problem for (18). Polynomial tests determine that martingale problem on the compact sphere product.

The coefficients of (3) are smooth, and

\[
V_iV_i^{\mathsf T}=\frac1{D_i}P_{N_i},
\qquad N_i^{\mathsf T}V_i=0.
\]

Itô's formula preserves \(|N_i|^2=1\). Smooth coefficients on the compact sphere product give pathwise uniqueness and uniqueness in law. Therefore all subsequences have the same limit: the finite-tail process converges in every fixed mixed moment to (3), started from independent uniform orientations. No independence between labels at positive time is claimed.

## Retaining the physical noise

The finite-time convergence also holds jointly with the cumulative physical Pauli field

\[
W_\delta^\alpha(u)
=\delta\sum_{r=1}^{\lfloor u/\delta^2\rfloor}\sigma_r^\alpha.
\tag{20a}
\]

Its limit is the same Brownian motion \(W\) driving every equation in (3), not an additional independent noise. This extension is useful when the boundary recursion is combined with an exact transformation of the physical spin field.

Here are the additional estimates. Each individual component of (20a) is a sum of commuting independent centered signs in trace. Therefore, for every finite \(p\) and \(T\),

\[
\sup_{u\leq T}\|W_\delta^\alpha(u)\|_p\leq C_{p,T},
\qquad
[W_\delta^\alpha(u),W_\delta^\beta(u)]
=2i\delta\epsilon_{\alpha\beta\gamma}W_\delta^\gamma(u).
\tag{20b}
\]

Mixed moments are bounded by tracial Hölder. At one update, with \(W'=W+\delta\sigma\),

\[
[n_i'^\beta,W'^\gamma]
=q_i[n_i^\beta,W^\gamma]
+\delta\sum_\alpha\sigma^\alpha[H_i^{\beta\alpha},W^\gamma]
+2i\delta^2\sum_{\alpha,\ell}
\epsilon_{\alpha\gamma\ell}\sigma^\ell H_i^{\beta\alpha}.
\tag{20c}
\]

The same argument as (11)–(15) bounds the summed squared mixed commutator by \(C_T\delta^2\). Frozen earlier-time variables give the corresponding bound at distinct times. The fourth moments of the increments of (20a) are bounded by \(C(|u-v|+\delta^2)^2\).

The limiting martingale problem can be proved with bounded tests of the form \(p(n)e^{i\theta\cdot W}\). The fresh site commutes with the old \(W\), so

\[
e^{i\theta\cdot(W+\delta\sigma)}
=e^{i\theta\cdot W}e^{i\delta\theta\cdot\sigma}.
\]

The second factor has a uniform operator-norm Taylor expansion. Duhamel's formula bounds a commutator with the first factor by the corresponding commutator with \(\theta\cdot W\), so the preceding estimates justify its reordering. The augmented generator is

\[
\boxed{
\mathcal L_{\mathrm{aug}}
=\mathcal L+\frac12\Delta_w
+\sum_{i,\alpha,\beta}
V_i^{\alpha\beta}(n_i)
\partial_{n_i^\alpha}\partial_{w^\beta}.
}
\tag{20d}
\]

This is precisely the generator of \((N_1,\ldots,N_m,W)\) with the common driver in (3). The same continuous-limit and uniqueness argument applies. Uniform moments in (20b), followed by bounded spectral truncation of each noise component, extend convergence from bounded tests to every fixed mixed noncommutative polynomial in \(N\) and \(W\).

After the endpoint is sent to the remote right, the conclusion remains valid for noise increments on any fixed observation interval. Tail removal first applies to the bounded Fourier tests; the uniform noise moments again give the polynomial version. Thus the stationary boundary orientations and the physical spin fluctuation increments have a joint classical moment limit with the specified common input noise.

## Uniform removal of the auxiliary endpoint

The finite-tail diffusion limit must precede removal of the auxiliary spin. The required uniform tail estimate follows from existing exact one-label bounds.

Let \(M=M_{aa}(0)\) be the diagonal singlet matrix. The Hardy estimate in [the biased-charge note](biased-charge-kernel.md) and the upper edge in [the locality note](charge-locality-rate.md) give

\[
\frac{a^2}{4}I\leq M
\leq\left(2a^4-a^2+\frac18\right)I.
\tag{21}
\]

For every real rapidity,

\[
\mathbb T_{a,\lambda}=I-\frac{M}{(a^2+\lambda^2)^2}.
\]

Both spectral edges in (21) imply

\[
\boxed{
\|\mathbb T_{a,\lambda}\|
\leq1-\frac{a^2}{4(a^2+\lambda^2)^2}.
}
\tag{22}
\]

Indeed the distance of the lower edge of \(\mathbb T\) from \(-1\) is at least \((a^2-1/8)/(a^2+\lambda^2)^2\), which exceeds the claimed gap for \(a\geq1\). Negative transfer eigenvalues cause no problem for this absolute spectral bound.

Let \(Z_{i,R}\) be the normalized untraced spin after a train of \(R\) common physical sites, and \(\Phi_{i,R}\) its auxiliary trace. The exact norm-saturation argument in the embedding note identifies both squared residuals

\[
\sum_\alpha\|Z_{i,R}^\alpha-\Phi_{i,R}^\alpha\|_2^2
=\sum_\alpha\|n_{i,\infty}^\alpha-\Phi_{i,R}^\alpha\|_2^2
\leq\|\mathbb T_{a_i,\lambda_i}\|^R.
\tag{23}
\]

The two residuals are orthogonal in the enlarged physical-plus-auxiliary trace. Consequently

\[
\boxed{
\sum_\alpha\|Z_{i,R}^\alpha-n_{i,\infty}^\alpha\|_2^2
\leq2\|\mathbb T_{a_i,\lambda_i}\|^R.
}
\tag{24}
\]

Here the infinite boundary variable is compared with the train starting at the same physical site. The tail in (23) is the positive omitted density norm. Bounding its spectral representation by \(\|\mathbb T\|^R\) uses the positive weights of \((I-\mathbb T)^{-1}\), and does not require \(\mathbb T\geq0\).

For a finite label family, (22) yields \(\|\mathbb T_i\|\leq1-c\delta^2\) with a common \(c>0\) for all sufficiently small \(\delta\). A buffer of \(R\geq T/\delta^2\) sites therefore makes the vector error in (24) at most \(\sqrt2e^{-cT/2}\).

Choose one common right endpoint farther than this buffer from every retained spatial point. A telescoping product estimate, using the operator contraction bounds, makes the error in any fixed joint word at most \(C_Qe^{-cT/2}\). Likewise, (16) and (24) give

\[
\limsup_{\delta\downarrow0}
\sup_{u,v\in[-L,L]}
\|[n_i^\alpha(u),n_j^\beta(v)]\|_2
\leq C e^{-cT/2}.
\]

Letting \(T\to\infty\) proves (5). Taking the finite-time diffusion limit first and then sending its initial endpoint to the remote right proves (4), once its stationary law is identified below.

## Synchronous contraction and stationary law

The following contraction is useful because it avoids any need to prove a separate hypoellipticity or ergodicity theorem for every finite label family.

Take two solutions \(N,\widetilde N\) with the same label \((\xi,y)\), driven by the same Brownian motion. Put

\[
u=1-N\cdot\widetilde N,\qquad
c=\frac{\xi^2}{(\xi^2+y^2)^2}.
\]

The one-dimensional generator acting on functions of \(u\) is

\[
\mathcal L_u f
=-cu^2f'(u)+cu^2(2-u)f''(u).
\tag{25}
\]

For \(0<p<1\),

\[
\mathcal L_u u^p
=cp\,u^p[2(p-1)-pu]
\leq-2cp(1-p)u^p.
\tag{26}
\]

The estimate extends through \(u=0\) by stopping at \(u=\varepsilon\) and then taking \(\varepsilon\downarrow0\); coincident solutions stay coincident by pathwise uniqueness. At \(p=1/2\),

\[
\boxed{
\mathbb E|N(t)-\widetilde N(t)|
\leq e^{-ct/2}|N(0)-\widetilde N(0)|.
}
\tag{27}
\]

Couple two complete label families with the same \(W\) and sum (27). For the product distance \(d(\boldsymbol n,\widetilde{\boldsymbol n})=\sum_i|n_i-\widetilde n_i|\), the Markov semigroup contracts Wasserstein distance:

\[
\boxed{
W_1(\mu P_t,\nu P_t)
\leq e^{-\kappa t}W_1(\mu,\nu),
\qquad
\kappa=\min_i\frac{\xi_i^2}{2D_i^2}>0.
}
\tag{28}
\]

The diffusion is Feller on a compact space, so it has an invariant probability measure. Equation (28) makes that measure unique and gives convergence from every starting law. In particular, the independent auxiliary sphere law in the finite-tail limit converges to the unique invariant law required in (4).

The stationary solution can also be constructed from the input noise itself. On a two-sided Brownian path, start any deterministic orientations at time \(-T\). Comparing two such starts at their later starting time and applying (28) makes the values at any fixed observation time Cauchy in \(L^1\) as \(T\to\infty\). The resulting stationary orientations are measurable functions of the input noise in their past, independently of the chosen remote initial orientations. This agrees with the half-chain direction of the microscopic construction.

Each individual generator is \(\Delta_{S^2}/(2D_i)\); hence its invariant marginal is uniform. Taking \(\xi=y=1\) recovers the generator \(\Delta_{S^2}/4\) in [the one-label spatial law](boundary-spin-spatial-law.md).

Repeated identical labels are equal almost surely in the stationary limit by (27). The invariant laws for different finite label sets are consistent under marginalization, because the SDE for a retained label does not use any discarded orientation. This supplies consistent finite-dimensional laws in the auxiliary label as well as in position. No regularity in a continuous label parameter is asserted here.

## Two-label angle law

For two labels set

\[
z=N_i\cdot N_j,\qquad
A=\xi_i\xi_j,\qquad
B=\xi_i^2+\xi_j^2+(y_i-y_j)^2.
\tag{29}
\]

Itô's formula gives a closed scalar diffusion with drift and quadratic variation

\[
\boxed{
\mathcal Lz=\frac{A(1+z^2)-Bz}{D_iD_j},
\qquad
\frac{d\langle z\rangle}{du}
=\frac{(1-z^2)(B-2Az)}{D_iD_j}.
}
\tag{30}
\]

For example, the cross drift uses
\(\operatorname{tr}(P_iP_j)=1+z^2\),
\(\operatorname{tr}(R_i^{\mathsf T}R_j)=2z\),
and the vanishing trace of a symmetric matrix times a skew matrix. The variance follows by squaring
\(V_i^{\mathsf T}N_j+V_j^{\mathsf T}N_i\).

Distinct labels obey \(B>2A\). The zero-flux stationary equation has the normalized solution

\[
\boxed{
\rho_{ij}(z)
=\frac{B^2-4A^2}{2(B-2Az)^2},
\qquad -1<z<1.
}
\tag{31}
\]

Indeed, if \(b\) and \(v\) are the drift and variance in (30), direct differentiation gives \((v\rho)'=2b\rho\), and integration over \([-1,1]\) fixes the displayed normalization. The inward endpoint drift and the positive interior variance make this the stationary angle law; it also follows from uniqueness of the two-label stationary process. For identical labels the stationary law is instead \(z=1\).

Its mean is

\[
\boxed{
\mathbb E z
=\frac{B}{2A}
-\frac{B^2-4A^2}{8A^2}
\log\frac{B+2A}{B-2A}.
}
\tag{32}
\]

Global rotation covariance makes the joint stationary law rotationally invariant. Thus

\[
\mathbb E[N_i^\alpha N_j^\beta]
=\frac{\delta_{\alpha\beta}}3\mathbb E z.
\]

The parameters admit a useful geometric description. If \(d\) is the hyperbolic distance between \(y_i+i\xi_i\) and \(y_j+i\xi_j\) in the upper half-plane, then

\[
\cosh d=\frac{B}{2A},\qquad
\rho_{ij}(z)=\frac{\sinh^2d}{2(\cosh d-z)^2}.
\tag{33}
\]

This is only a reparameterization of the explicit density. The stochastic spatial rates still depend on \(D_iD_j\).

## Match to the exact mixed-spin kernel

The exact density identity and Pauli orthogonality relate the boundary-spin overlap to the kernel in [the mixed-spin note](mixed-spin-kernel.md):

\[
\tau(\boldsymbol B_{a,\lambda}\cdot\boldsymbol B_{b,\mu})
=\kappa_{ab}(\lambda-\mu).
\tag{34}
\]

For \(a\leq b\), its exact finite sum can be written with \(r=b-a+\ell\) as

\[
\kappa_{ab}(\tau)
=\frac1{4ab}
\sum_{r=b-a+1}^{a+b-1}
\frac{r[r^2-(b-a)^2][(a+b)^2-r^2]}{r^2+\tau^2},
\tag{35}
\]

where the lattice spacing is one. Under \(\delta a\to\xi\), \(\delta b\to\eta\), \(\delta\tau\to t\), the normalized overlap converges to

\[
\lim\frac{\kappa_{ab}(\tau)}{ab}
=\frac1{4\xi^2\eta^2}
\int_{|\eta-\xi|}^{\eta+\xi}
\frac{r[r^2-(\eta-\xi)^2][(\eta+\xi)^2-r^2]}{r^2+t^2}\,dr.
\tag{36}
\]

Let \(A=\xi\eta\), \(B=\xi^2+\eta^2+t^2\), and substitute \(w=r^2+t^2\). The integral becomes

\[
\frac1{8A^2}
\int_{B-2A}^{B+2A}
\frac{[w-(B-2A)][B+2A-w]}w\,dw
=\frac B{2A}
-\frac{B^2-4A^2}{8A^2}
\log\frac{B+2A}{B-2A}.
\tag{37}
\]

This is exactly (32). At coincident labels it tends to one, consistent with \(\kappa_{aa}(0)=a^2-1/4\). The kernel agreement is an independent static check of the noise coefficient, shared-noise structure, and normalization; the proof of the full joint law comes from the finite-tail argument above.

## Mixed spatial covariance

There is also a simple exact covariance at distinct physical sites. For \(x\leq y\), trace the physical interval \([x,y-1]\) in the finite-segment representation of label \(i\). The rank-one auxiliary channel has eigenvalue \(1-(a_i^2+\lambda_i^2)^{-1}\). Equation (34) therefore gives

\[
\boxed{
\tau(n_{i,x}^\alpha n_{j,y}^\beta)
=\frac{\delta_{\alpha\beta}}{3a_i a_j}
\kappa_{a_i a_j}(\lambda_i-\lambda_j)
\left(1-\frac1{a_i^2+\lambda_i^2}\right)^{y-x}.
}
\tag{38}
\]

For \(x\geq y\), exchange the labels and use the corresponding rank-one factor for \(j\). This identity does not require the two boundary algebras to commute.

Let \(m_{ij}\) denote (32), with \(m_{ii}=1\). In the scaled orientation of (4),

\[
\boxed{
\mathbb E[N_i^\alpha(u)N_j^\beta(v)]
=\frac{\delta_{\alpha\beta}}3m_{ij}
\begin{cases}
e^{-(u-v)/D_i},&u\geq v,\\
e^{-(v-u)/D_j},&u\leq v.
\end{cases}
}
\tag{39}
\]

The same formula follows from (3), because the conditional mean of \(N_i(t)\), given the complete earlier state, decays as \(e^{-t/D_i}\).

For distinct labels with \(D_i\ne D_j\), the positive overlap \(m_{ij}\) makes the two rates in (39) different. Detailed balance for the complete orientation process would equate the two cross-correlations, so this gives an explicit failure of joint reversibility. Reversing the physical spatial direction consequently changes the joint stationary generator, even though every individual orientation is reversible spherical Brownian motion.

## Scope

The constructed limit identifies the joint equilibrium orientations underlying any finite collection of giant auxiliary-spin densities, including their cross-label commutativity and all fixed spatial mixed moments. The finite-label stationary law is specified by a unique common-noise diffusion, and its pair angle law is explicit.

The physical spin field, its current, and Hamiltonian-time evolution remain separate observables. A spatial stochastic law for boundary orientations does not supply their physical-time equation or the stationary KPZ scaling function.
