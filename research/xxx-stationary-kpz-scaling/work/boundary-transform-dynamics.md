# Dynamics of the boundary-spin transform

Date: 2026-10-29. Status: analytic finite-train identity and tracial infinite-volume consequence, not independently reviewed. No numerical computation was performed.

The output-spin transformation associated with a fixed auxiliary spin and rapidity preserves the XXX Hamiltonian up to an exact spatial difference:

\[
\boxed{
\theta_{s,\lambda}(h_x)
=h_x+\frac{q_{x+1}-q_x}{2a},
\qquad a=s+\frac12.
}
\tag{1}
\]

Here $h_x=\boldsymbol S_x\cdot\boldsymbol S_{x+1}$ and $q_x$ is the unprojected canonical density of $aX_s(\lambda)$. Its boundary-spin representation is $q_x=(a/D)\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1}$, with $D=a^2+\lambda^2$.

In the full tracial chain, (1) implies exact intertwining with physical time evolution:

\[
\boxed{\alpha_t\circ\theta_{s,\lambda}
=\theta_{s,\lambda}\circ\alpha_t.}
\tag{2}
\]

On a half-chain starting at $\ell$, the transformed dynamics instead has the bounded boundary perturbation $-q_\ell/(2a)$. Neither conclusion requires the transformation to be onto or to possess an inverse.

## Common finite train

Use one auxiliary spin-$s$ matrix algebra, with generators $S_{\rm aux}^\alpha$, and set

\[
U_x=\frac{z+\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}}{\sqrt D},
\qquad z=\frac12+i\lambda,
\qquad W_{\ell,R}=U_\ell U_{\ell+1}\cdots U_R.
\tag{3}
\]

Each $U_x$ is unitary. The [boundary-spin algebra](boundary-spin-algebra.md) proves bounded $L^2$ convergence of the auxiliary-spin train to $\boldsymbol B_x$, with exponentially decaying tracial tails at fixed $(s,\lambda)$.

For a local physical observable $A$ supported to the right of $\ell$, the conjugates $W_{\ell,R}^\dagger A W_{\ell,R}$ converge in tracial $L^2$ to a physical operator $\theta(A)\otimes I_{\rm aux}$. Factors strictly to the left of the support cancel, so this definition is independent of the chosen left endpoint. For one physical spin the limit is

\[
\theta(\boldsymbol S_x)=\widetilde{\boldsymbol S}_x
=\mathscr U_x^\dagger\boldsymbol S_x\mathscr U_x,
\qquad
\mathscr U_x=
\frac{z+\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1}}{\sqrt D}.
\tag{4}
\]

All observables in a fixed finite collection use the same finite train. Uniform boundedness therefore permits multiplication through the $L^2$ limit. Consequently $\theta$ is a unital trace-preserving $*$-homomorphism on the local algebra and extends to a normal trace-preserving embedding of the tracial von Neumann algebra. In particular it acts as an isometry on tracial $L^2$. The output spins at different sites commute because their finite-train predecessors do.

The same argument shows

\[
[B_\ell^\alpha,\theta(A)]=0
\quad\text{if }A\text{ is supported in }[\ell,\infty).
\tag{5}
\]

The input auxiliary spin and input physical observable commute before the common conjugation; their limits retain this commutator. The structural analysis of the image, relative commutant, and full-chain inverse is given in [the boundary-spin transform](boundary-spin-transform.md). The dynamical argument below uses only the embedding properties stated here.

## Exact finite-volume Sutherland identity

Put $K_x=\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}$. Pauli commutation and the auxiliary spin algebra give

\[
[h_x,K_x+K_{x+1}]=0,
\qquad
[h_x,K_xK_{x+1}]=\frac12(K_x-K_{x+1}).
\]

The factor $1/2$ is fixed by $h_x=P_{x,x+1}/2-I/4$. Substituting (3) gives

\[
\boxed{
[h_x,U_xU_{x+1}]
=\frac{U_x-U_{x+1}}{2\sqrt D}.
}
\tag{6}
\]

Define $H_{[\ell,R]}=\sum_{x=\ell}^{R-1}h_x$. In the commutator with the entire train, terms missing an interior $U_x$ cancel pairwise. Thus

\[
[H_{[\ell,R]},W_{\ell,R}]
=\frac{W_{\ell,R-1}-W_{\ell+1,R}}{2\sqrt D}.
\tag{7}
\]

Multiplication by $W_{\ell,R}^\dagger$ on the left yields

\[
W_{\ell,R}^\dagger H_{[\ell,R]}W_{\ell,R}-H_{[\ell,R]}
=\frac{U_R^\dagger-W_{\ell+1,R}^\dagger U_\ell^\dagger W_{\ell+1,R}}{2\sqrt D}.
\]

The scalar terms in $U_x^\dagger$ cancel exactly, so the final identity is manifestly Hermitian:

\[
\boxed{
W_{\ell,R}^\dagger H_{[\ell,R]}W_{\ell,R}-H_{[\ell,R]}
=\frac{
\boldsymbol\sigma_R\cdot\boldsymbol S_{\rm aux}
-W_{\ell+1,R}^\dagger
(\boldsymbol\sigma_\ell\cdot\boldsymbol S_{\rm aux})
W_{\ell+1,R}}
{2D}.
}
\tag{8}
\]

Since $\|\boldsymbol\sigma\cdot\boldsymbol S_{\rm aux}\|=s+1$,

\[
\left\|W^\dagger H_{[\ell,R]}W-H_{[\ell,R]}\right\|
\leq\frac{s+1}{D}.
\tag{9}
\]

Equation (8) is a finite-dimensional operator identity, with no thermodynamic or time limit.

## Embedding the two endpoints

Keep a physical interval $[\ell,R]$ fixed and apply the tail embedding at $R+1$ to its auxiliary factor. The right endpoint of (8) becomes $\boldsymbol\sigma_R\cdot\boldsymbol B_{R+1}$. The left endpoint becomes $\boldsymbol\sigma_\ell\cdot\boldsymbol B_{\ell+1}$ by the spatial recursion of the boundary spin. The common train on the left becomes the output-spin transformation of the interval Hamiltonian. Therefore

\[
\boxed{
\theta(H_{[\ell,R]})
=H_{[\ell,R]}+\frac{q_R-q_\ell}{2a}.
}
\tag{10}
\]

Taking $R=\ell+2$ and subtracting the adjacent interval identity, or directly taking a single bond, proves (1). In particular the transformed interaction is again the original interaction plus the divergence of a bounded HS-quasilocal density. Its boundary correction has norm bounded by (9).

## Generator domain and the full-chain limit

Let $\delta=i[H,\cdot]$ denote the closed tracial $L^2$ generator of the original full-chain dynamics. A local observable $A$ supported on $[u,v]$ has an output $\theta(A)$ supported in the right half-chain $[u,\infty)$. It has exponentially decaying $L^2$ tails at fixed $(s,\lambda)$: express its finite common train through a finite polynomial in the tail boundary-spin generators, use their bounded exponential $L^2$ approximation, and pass through the finite product.

More explicitly, conditional expectations onto $[u,R]$ give a decomposition into finite-support increments $A_R$ with $\|A_R\|_2\leq C_Ae^{-\gamma R}$ after shifting the origin. Commuting an increment with the nearest-neighbor Hamiltonian costs at most $C(R-u+1)\|A_R\|_2$. The resulting series is summable. Thus $\theta(A)$ belongs to the generator domain and its commutator is the $L^2$ limit of finite Hamiltonian commutators.

For $L\leq u-1$ and $R>v+1$, the input local commutator already equals $\delta A$. Apply $\theta$ and use (10):

\[
\theta(\delta A)
=i\left[H_{[L,R]}+\frac{q_R-q_L}{2a},\theta(A)\right].
\tag{11}
\]

Choose $L=u-1$. The left boundary commutator vanishes exactly. Indeed $q_{u-1}=(a/D)\boldsymbol\sigma_{u-1}\cdot\boldsymbol B_u$; the physical spin at $u-1$ lies outside the output's support and $\boldsymbol B_u$ commutes with the output by (5). At the right boundary, approximate $\theta(A)$ by a bounded observable supported strictly before $R$. It commutes with $q_R$, and the remaining commutator tends to zero in $L^2$ by the exponential tail and the uniform bound $\|q_R\|\leq a(s+1)/D$.

Taking $R\to\infty$ in (11) proves

\[
\boxed{\delta\theta(A)=\theta\delta(A)}
\tag{12}
\]

on the local core. Because $\theta$ is a bounded $L^2$ isometry and $\delta$ is closed, graph approximation extends (12) to the full generator domain. The resolvent identity then gives commutation with the unitary group, proving (2). This uses neither surjectivity nor a physical-unitary implementation of $\theta$.

## Half-chain boundary perturbation

For the open half-chain beginning at $\ell$, write $\delta_+=i[H_+,\cdot]$. The right endpoint in (10) again disappears in local commutators, but the left endpoint remains. Therefore

\[
\boxed{
\theta\delta_+(A)
=\left(\delta_+-\frac{i}{2a}[q_\ell,\cdot]\right)\theta(A).
}
\tag{13}
\]

The perturbed generator is that of the half-chain Hamiltonian $H_+-q_\ell/(2a)$. The perturbation is a bounded observable with

\[
\left\|\frac{q_\ell}{2a}\right\|
\leq\frac{s+1}{2D}.
\tag{14}
\]

It is a boundary term in the HS locality sense supplied by the construction, even though it lies in the tracial von Neumann closure rather than necessarily in the norm-quasilocal algebra. The embedding intertwines the associated unitary $L^2$ dynamics. Its boundary-spin commutant is fixed under the perturbed half-chain generator; deriving the physical boundary-spin equation itself is treated separately.

## Exact height-current identity

Let $\boldsymbol j_x=\boldsymbol S_x\times\boldsymbol S_{x+1}$ be the physical spin current, with $\delta\boldsymbol S_x=\boldsymbol j_{x-1}-\boldsymbol j_x$. The spatial exchange law is

\[
\theta(\boldsymbol S_x)-\boldsymbol S_x
=\boldsymbol B_{x+1}-\boldsymbol B_x.
\]

Apply $\delta$ and use (2). Subtracting the two continuity equations shows that

\[
\boldsymbol F_x:=\delta\boldsymbol B_x
-\boldsymbol j_{x-1}+\theta(\boldsymbol j_{x-1})
\]

is independent of $x$. It is also translation covariant. The Bernoulli shift of the tracial spin chain has only scalar invariant $L^2$ vectors: approximate an invariant centered vector by a local one and translate the latter beyond its support; product-trace factorization makes the translated inner product vanish, whereas shift invariance preserves the original vector's squared norm. Thus $\boldsymbol F_x$ is scalar. Its zero trace, or its vector transformation under SU(2), forces that scalar to vanish. Therefore

\[
\boxed{
\delta\boldsymbol B_x
=\boldsymbol j_{x-1}-\theta(\boldsymbol j_{x-1}).
}
\tag{15}
\]

The boundary spin is an exact spatial potential for the difference between physical and output spin densities, and its time derivative is the corresponding current difference. This identity uses fixed auxiliary parameters and the full microscopic evolution. It is compatible with [the local boundary-Hamiltonian equation](boundary-spin-time-law.md), but supplies no autonomous equation for $\boldsymbol B$ alone.

## Spectral-parameter charge flow

The same finite train identifies a spectral-parameter generator. Differentiate $U_x$ with respect to real $\lambda$, including the normalization $D^{-1/2}$. Directly,

\[
U_x^\dagger\partial_\lambda U_x
=\frac{i}{D}\left(\frac12+\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}\right).
\]

Thus the Hermitian finite-train generator is

\[
\boxed{
G_{\ell,R}:=-iW_{\ell,R}^\dagger\partial_\lambda W_{\ell,R}
=\frac{R-\ell+1}{2D}I
+\sum_{x=\ell}^{R}g_{x,R},
}
\tag{16}
\]

\[
g_{x,R}
=W_{x+1,R}^\dagger
\frac{\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}}{D}
W_{x+1,R}.
\]

For $\theta_R(A)=W_{\ell,R}^\dagger A W_{\ell,R}$, finite-dimensional differentiation gives

\[
\boxed{\partial_\lambda\theta_R(A)
=-i[G_{\ell,R},\theta_R(A)].}
\tag{17}
\]

The scalar in (16) drops out. Each $g_{x,R}$ has operator norm at most $(s+1)/D$, and the auxiliary-decoupling estimate gives

\[
g_{x,R}\longrightarrow\frac{q_x}{a}\otimes I_{\rm aux}
\]

exponentially in $R-x$ in $L^2$.

These convergences are uniform on each compact real $\lambda$ interval at fixed $s$. Indeed the density transfer has the form $T(\lambda)=I-M_{aa}(0)/(a^2+\lambda^2)^2$, where $M_{aa}(0)>0$ and its finite-dimensional row bounds give $M_{aa}(0)<2a^4I$. Its spectral radius is therefore uniformly below one on a compact interval. The endpoint coefficients and the finite polynomial expressions for $\theta_R(A)$ are uniformly bounded there.

This controls the derivative limit without differentiating an error estimate. Take $\ell=u$ for an input supported on $[u,v]$. Replacing $\theta_R(A)$ by $\theta(A)$ in (17) costs at most $O(R)$ times an exponentially small $L^2$ error. For the terms with $x\leq R/2$, replace $g_{x,R}$ by $q_x/a$ using the exponential auxiliary-decoupling estimate; their total error is $O(Re^{-\gamma R/2})$. For $x>R/2$, both $g_{x,R}$ and $q_x$ commute with a physical approximation of $\theta(A)$ supported before $x$; the latter's exponentially decaying tail makes the remaining commutator sum exponentially small. The same tail estimate makes $\sum_{x\geq u}[q_x,\theta(A)]$ absolutely convergent in $L^2$.

Consequently the finite derivatives converge locally uniformly in $\lambda$. The limit is $L^2$ continuously differentiable and obeys

\[
\boxed{
\partial_\lambda\theta_{s,\lambda}(A)
=-i[X_s(\lambda),\theta_{s,\lambda}(A)]
=-\frac{i}{a}[Q_{a,\lambda},\theta_{s,\lambda}(A)].
}
\tag{18}
\]

The total charges in (18) denote the convergent commutator sums, not bounded extensive operators. Terms with $x<u$ commute with $\theta(A)$ exactly: $q_x$ couples the physical spin at $x$ to $B_{x+1}$, which commutes with every output observable to its right. Hence the half-line sum obtained in the proof equals the formal full-chain charge derivation.

The limiting normalization is also fixed: for each local $A$, $\theta_{s,\lambda}(A)\to A$ in operator norm as $|\lambda|\to\infty$. In (4), $\|\frac12+\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1}\|=a$, so $\mathscr U_x=i\operatorname{sgn}(\lambda)I+O_s(|\lambda|^{-1})$ uniformly in the tail embedding; a fixed finite product gives the claim. Equation (18) is therefore a precise infinitesimal transfer-charge-flow relation with an identity normalization at infinite rapidity. It does not assert operator-norm differentiability, a bounded global charge operator, or equality to conjugation by a specified finite periodic transfer matrix.

## Correlation consequence and limitation

Trace preservation and (2) imply, for arbitrary bounded local $A,B$,

\[
\boxed{
\tau\bigl(\alpha_t(\theta(A))\,\theta(B)\bigr)
=\tau\bigl(\alpha_t(A)B\bigr).
}
\tag{19}
\]

In particular the output-spin two-point function is exactly the original physical-spin two-point function at every time and separation. This gives a concrete spatial transformation commuting with the XXX dynamics in the full tracial chain.

It does not by itself determine the physical-input/output mixed correlation $\tau(\alpha_t(\theta(A))B)$: only the simultaneously transformed pair in (19) has been identified. A static compression of $\theta$ to the one-spin sector does not justify replacing the entire transformed time-dependent observable by that compression. The infinitesimal relation (18) supplies a controlled charge-flow connection, while the half-chain image still has a nontrivial boundary-spin commutant and no inverse has been assumed here. These distinctions remain necessary when using the transform to study the stationary scaling profile.
