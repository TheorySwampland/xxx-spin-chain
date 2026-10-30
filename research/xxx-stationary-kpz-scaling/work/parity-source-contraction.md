# A parity gain for the auxiliary source

Date: 2026-10-29. Status: exact finite-dimensional channel and operator-state argument, not independently reviewed. No numerical calculation was performed.

For a physical interval $I$ of $L$ sites, let $\Gamma_{r,c,I}(P)$ be the auxiliary source obtained by applying $r$ independent zero-rapidity spin-$(c-1/2)$ carrier rows to $P$ and tracing every physical site in $I$. All traces and Hilbert–Schmidt norms are normalized.

If $P$ is centered and even under spin time reversal, then

\[
\boxed{
\|\Gamma_{r,c,I}(P)\|_2^2
\leq C L^5\frac{r^2}{c^4}\|P\|_2^2.
}
\tag{1}
\]

The constant is absolute. The bound holds for all $r,c,L$; when its right side exceeds $\|P\|_2^2$, ordinary channel contraction is stronger. In particular, the argument does not require $r\leq c$. This is the regime needed when $c\asymp r^{3/4}$.

The extra factor $r/c^2$ over the generic source bound is obtained from a parity-resolved probability recursion in the exact unitary dilation. No stochastic approximation to the physical spin chain is made.

## A one-site transfer bound on low auxiliary rank

For one auxiliary spin $s=c-1/2$, write

\[
U=\frac{\frac12+\boldsymbol\sigma\cdot\boldsymbol S}{c},
\qquad N^\alpha=S^\alpha/c,
\]

\[
\mathcal T_\beta(X)
=\operatorname{tr}_{1/2}[U(\sigma^\beta\otimes X)U].
\]

Pauli multiplication and the spin commutator give the exact identity

\[
\boxed{
\mathcal T_\beta(X)
=\frac1c\left[
\frac32N^\beta X+\frac12XN^\beta
+i\sum_{i,j}\epsilon_{i\beta j}N^i[X,S^j]
\right].
}
\tag{2}
\]

For example, $\mathcal T_\beta(I)=2S^\beta/c^2$.
If the auxiliary tensor ranks of $X$ are at most $J$, the adjoint-spin Casimir gives

\[
\sum_j\|[S^j,X]\|_2^2
\leq J(J+1)\|X\|_2^2.
\]

Since $\|N^i\|\leq1$, equation (2) implies

\[
\boxed{
\|\mathcal T_\beta(X)\|_2
\leq\frac{C(J+1)}c\|X\|_2.
}
\tag{3}
\]

The same assertion holds with arbitrary spectator factors. The Casimir acts only on the stated auxiliary spin, and left multiplication by $N^i$ retains its operator bound.

The local block from physical identity to a Pauli component is the Hilbert–Schmidt adjoint of the corresponding $\mathcal T_\beta$ block. Such a block changes auxiliary rank by at most one. Duality therefore gives the same estimate with $J+2$ in place of $J+1$. Combining the three physical Pauli components changes only the absolute constant.

During a single train through $L$ physical sites, the initial auxiliary operator is $I$. Each local conjugation increases its auxiliary rank by at most two, so all intermediate ranks are at most $2L$. Physical parity projections do not increase this auxiliary rank.

## One-row parity and absorption bound

On the physical Hermitian operator space, time-reversal parity is $(-1)^w$ on a Pauli word of weight $w$. Let $\mathsf P_{\rm ev}$ and $\mathsf P_{\rm od}$ be its orthogonal projections. Let $\mathscr V_L$ denote one-row conjugation with the auxiliary identity as its initial operator; it is an isometry into physical operator space tensored with auxiliary operator space.

The local blocks changing physical parity are exactly the physical identity–Pauli blocks bounded in (3). Replace each local conjugation by its block-diagonal compression with respect to physical parity. Every such compression is a contraction. Telescoping the $L$ local maps, using the auxiliary-rank bound $2L$, gives

\[
\boxed{
\|\mathsf P_{\rm od}\mathscr V_L\mathsf P_{\rm ev}\|
+\|\mathsf P_{\rm ev}\mathscr V_L\mathsf P_{\rm od}\|
\leq C L^2/c.
}
\tag{4}
\]

Auxiliary factors are retained on the output side of these norms. Thus (4) bounds a physical-parity change irrespective of which auxiliary record accompanies it.

The exact [original-site survival identity](moving-current-gauge.md#exact-survival-of-the-original-site), followed by an orthogonal left-anchor decomposition, supplies the generic one-row source bound

\[
\boxed{
\|\Gamma_{1,c,I}(P)\|_2
\leq C\sqrt L\,c^{-1}\|P\|_2,
\qquad \tau(P)=0.
}
\tag{5}
\]

To obtain a better bound for centered even $P$, decompose it into its orthogonal right-anchor pieces $P=\sum_jP_j$. A piece with right endpoint $j$ has the expansion

\[
P_j=\sum_\alpha P_{j,\alpha}\otimes\sigma_j^\alpha.
\]

Every $P_{j,\alpha}$ is odd under physical time reversal, hence traceless. The last physical Pauli is the outer transfer in the source convention. Apply (5) to its coefficient, then (3) to that outer transfer, whose input auxiliary rank is at most $2L$. This gives

\[
\|\Gamma_{1,c,I}(P_j)\|_2
\leq C L^{3/2}c^{-2}\|P_j\|_2.
\]

There are at most $L$ orthogonal anchor pieces. Cauchy–Schwarz therefore proves

\[
\boxed{
\|\Gamma_{1,c,I}(P)\|_2
\leq C L^2c^{-2}\|P\|_2,
\qquad P\text{ centered and even}.
}
\tag{6}
\]

Equations (4)–(6) give three one-row squared-amplitude bounds:

\[
\begin{aligned}
\text{even}\longrightarrow\text{odd}:&\quad CL^4/c^2,\\
\text{centered odd}\longrightarrow\text{physical identity}:&\quad CL/c^2,\\
\text{centered even}\longrightarrow\text{physical identity}:&\quad CL^4/c^4.
\end{aligned}
\tag{7}
\]

For a useful two-site check, direct substitution into (2) gives

\[
\boxed{
\Gamma_{1,c,[0,1]}(\sigma_0^\alpha\sigma_1^\beta)
=\frac{3\{S^\alpha,S^\beta\}
-2s(s+1)\delta_{\alpha\beta}I}{c^4}.
}
\tag{8}
\]

This source is purely auxiliary rank two. Both its scalar and antisymmetric contractions vanish, and its norm is $O(c^{-2})$. The recursion below is needed to retain this gain through a number of rows larger than $c$.

## The exact operator-state recursion

Choose orthonormal Hermitian bases of physical and auxiliary operator spaces, each adapted to time-reversal parity. Conjugation by the train maps Hermitian operators to Hermitian operators, so its coefficient matrix in these bases is real. It also intertwines the product of physical and auxiliary parity: every local gate is invariant under simultaneous physical and auxiliary spin time reversal.

Complexifying these real Hilbert spaces gives an ordinary isometry and a completely positive reduced operator-state channel. If $F_\nu$ is the auxiliary basis and

\[
\mathscr V_LP=\sum_\nu K_\nu P\otimes F_\nu,
\]

the reduced operator-state update is

\[
\rho\longmapsto\sum_\nu K_\nu\rho K_\nu^*.
\tag{9}
\]

This density matrix describes squared operator coefficients. It is not the physical quantum state. Independent fresh auxiliary rows make (9) exact at every iteration.

Each $K_\nu$ changes physical parity according to the parity of $F_\nu$. Starting from a centered even operator, the reduced operator-state therefore remains block diagonal between physical even and odd sectors.

The physical identity is absorbing:

\[
\mathscr V_LI=I\otimes I.
\tag{10}
\]

One potential coherence remains inside the even sector, between identity and centered even operators. It does not affect the population estimates. Only the auxiliary-identity Kraus map acts nontrivially on physical identity, and that map is the ordinary physical channel $\Phi_I$. It preserves physical trace and parity. Consequently

\[
\mathsf P_0K_I\mathsf P_{\rm ev,0}=0,
\qquad
\mathsf P_{\rm od}K_I\mathsf P_0=0,
\qquad
K_\nu\mathsf P_0=0\quad(\nu\ne I),
\tag{11}
\]

where $\mathsf P_0$ projects onto the identity and $\mathsf P_{\rm ev,0}$ onto centered even operators. Thus identity–centered-even coherence contributes to neither the odd population nor the identity population in the next step.

Normalize the initial centered even input to norm one. Let $p_{\rm od}(r)$ and $p_0(r)$ be the odd and identity populations after $r$ rows. Equations (7), (9), and (11) give

\[
\boxed{
\begin{aligned}
p_{\rm od}(r+1)&\leq p_{\rm od}(r)+CL^4/c^2,\\
p_0(r+1)&\leq p_0(r)
+(CL/c^2)p_{\rm od}(r)+CL^4/c^4.
\end{aligned}
}
\tag{12}
\]

Both initial populations vanish. Therefore

\[
p_{\rm od}(r)\leq CL^4r/c^2,
\qquad
p_0(r)\leq CL^5r^2/c^4.
\tag{13}
\]

The physical-identity population is exactly the squared norm of the complete auxiliary source, divided by the initial squared norm. This proves (1). The recursion retains all coherences within the centered parity blocks and discards none that could contribute to the estimated populations.

## Odd target and signed spatial tail

The canonical fixed-carrier residual in [the fixed-carrier current bound](fixed-carrier-current-bound.md) is time-reversal odd. After its one-site Pauli term is removed, its exact-span pieces $A_L$ have odd Pauli weight at least three. At either endpoint,

\[
A_L=\sum_\alpha P_\alpha\otimes\sigma^\alpha,
\]

where each coefficient $P_\alpha$ is centered and even. Applying (1) to these coefficients gives the improved one-site lift bound

\[
\|F_{A_L}\|_2^2
\leq C L^5\frac{r^2}{c^4}\|A_L\|_2^2.
\]

The exact phase-dependent Stinespring subtraction used in the fixed-carrier note then gives

\[
\boxed{
|\langle Q_{A_L},X\rangle|^2
\leq C L^5\frac{r^2}{c^4}\|A_L\|_2^2
\operatorname{Re}\langle X,(I-z\mathcal E_r)X\rangle,
\qquad |z|=1.
}
\tag{14}
\]

The reversed detector has the same estimate. Therefore the entire remote signed Fourier tail for a pair of exact spans $L,M$ is bounded by

\[
C(LM)^{5/2}\frac{r^2}{c^4}
\|A_L\|_2\|A_M\|_2.
\tag{15}
\]

The exact-span norms decay exponentially at each fixed target carrier $b$. Summing (15) costs only a finite constant $C_b$. The finite-contact common-$\pi$ contraction from the fixed-carrier note is unchanged. The resulting estimate is

\[
\boxed{
|(D_b,\theta_c^rD_b)_0|
\leq C_b\left[2^{-r}+\frac{r^2}{c^4}
+e^{-\gamma_b\sqrt c}\right].
}
\tag{16}
\]

Consequently the averaged residual has squared norm
$O_b(n^{-1}+n^2c^{-4}+e^{-\gamma_b\sqrt c})$.
Choose the allowed bath size $c=\lceil n^{3/4}\rceil$. The rectangle primitive has squared norm $O(n^2c^4)=O(n^5)$, while the averaged residual has squared norm $O_b(n^{-1})$. The discrete-time telescoping argument therefore gives

\[
\boxed{
\left\|\sum_{r<m}\theta_b^rD_b\right\|_0^2
\leq C_bm^{5/3}.
}
\tag{17}
\]

The fixed-carrier note records the complete gauge and momentum consequences. The constants remain fixed-$b$ constants; this parity argument does not by itself provide their growth as $b\to\infty$.
