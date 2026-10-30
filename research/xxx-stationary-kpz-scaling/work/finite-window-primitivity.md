# Primitivity of the finite physical-window channel

Date: 2026-10-29. Status: exact finite-channel and operator-absorption proof, not independently reviewed. No numerical computation was performed.

The channel obtained by restricting one zero-rapidity boundary-spin transformation to a finite physical interval is primitive. This is a different channel from the composite auxiliary channel used in the current-tail bound. Its primitivity follows by reversing the carrier and environment roles and proving a new, explicit spin-half absorption identity.

Consequently the right-half-chain endomorphism has trivial decreasing tail:

\[
\boxed{\bigcap_{m\geq0}\theta_{a,0}^{m}(\mathcal M_{[0,\infty)})=\mathbb C I.}
\tag{1}
\]

The stronger absorption estimate also proves that the successive independent cut factors generate the full physical half-chain. That conclusion uses an explicit inverse-exchange reconstruction, not just triviality of the decreasing tail.

## The finite-window channel

Let $I$ contain $L$ consecutive physical spin-half sites. Fix a spin-$s$ auxiliary factor, put $a=s+1/2\geq1$, and define

\[
U_x=\frac{\frac12+\boldsymbol\sigma_x\cdot\boldsymbol S}{a},
\qquad W_I=\prod_{x\in I}^{\longrightarrow}U_x.
\]

Each $U_x$ is a Hermitian unitary. The finite physical-window channel is

\[
\boxed{
\Phi_I(A)=\operatorname{tr}_s\left[W_I^\dagger(A\otimes I)W_I\right].
}
\tag{2}
\]

It is unital, trace preserving, and completely positive. The exact cut factorization gives the conditional identity

\[
E_I\theta_{a,0}=\Phi_I E_I
\tag{3}
\]

on the right half-chain, where $E_I$ is conditional expectation onto its initial physical interval $I$. The issue is whether powers of the finite channel converge to normalized trace. That is established below without assuming a Kraus commutant result or borrowing a gap for a different carrier channel.

## Reverse the carrier and environment roles

Treat the same unitary as a coupling of a retained spin-half carrier $T^\alpha=\sigma^\alpha/2$ to a fresh spin-$s$ environment site $S^\alpha$. Direct Pauli multiplication gives

\[
\boxed{
U^\dagger T^\alpha U
=\frac{S^\alpha}{a^2}
+\sum_\beta A^{\alpha\beta}(S)T^\beta,
}
\tag{4}
\]

\[
A^{\alpha\beta}(S)
=\left(-1+\frac1{2a^2}\right)\delta_{\alpha\beta}
+\frac{\{S^\alpha,S^\beta\}}{a^2}.
\]

This update is exactly affine in the retained spin-half generators. Let $c=s(s+1)=a^2-1/4$. SU(2) covariance makes the normalized environment trace of $AA^{\mathsf T}$ a scalar matrix. Unitarity fixes that scalar: the squared norm of the left side of (4) is $1/4$, the first term has squared norm $c/(3a^4)$, and the cross term vanishes under the carrier trace. Therefore

\[
\operatorname{tr}_s\sum_\beta
A^{\alpha\beta}A^{\gamma\beta}
=\delta_{\alpha\gamma}t_a,
\]

\[
\boxed{
t_a=1-\frac4{3a^2}+\frac1{3a^4},
\qquad 0\leq t_a<1,
\qquad t_a\leq1-a^{-2}.
}
\tag{5}
\]

At $a=1$, $U$ is a swap and $t_a=0$.

## Exact single-carrier absorption

Pass the retained spin-half carrier through $R$ independent spin-$s$ environment sites, in normalized product trace. Let $Z_R$ denote the resulting unitary conjugation. Iterating (4) gives

\[
Z_R(T^\alpha)
=B_R^\alpha+\sum_\beta C_R^{\alpha\beta}T^\beta,
\qquad C_R=A_1A_2\cdots A_R.
\tag{6}
\]

The first term is the normalized carrier partial trace and acts only on the environment. The second term has zero carrier partial trace. Tracing successive fresh sites in (5) proves

\[
\operatorname{tr}_{\rm env}\sum_\beta
C_R^{\alpha\beta}C_R^{\gamma\beta}
=\delta_{\alpha\gamma}t_a^R.
\tag{7}
\]

Hence the residual carrier component has squared norm $t_a^R/4$. The physical operators $B_R$ are bounded martingales: the newly added source term in (4) has zero environment mean, and $\|B_R^\alpha\|\leq1/2$ by conditional-expectation contractivity. Their squared norms are

\[
\|B_R^\alpha\|_2^2=\frac14(1-t_a^R).
\]

They converge in $L^2$ to bounded physical operators $B_\infty^\alpha$. The omitted environment tail has squared norm $t_a^R/4$ and is orthogonal to the remaining carrier component. Consequently

\[
\boxed{
\|Z_R(T^\alpha)-B_\infty^\alpha\otimes I\|_2^2
=\frac12t_a^R.
}
\tag{8}
\]

Uniform boundedness permits multiplication through this limit. Thus the $B_\infty$ generators satisfy the exact spin-half algebra and define a trace-preserving $*$-embedding of $M_2$ into the spin-$s$ environment half-chain. This is the reverse-role counterpart of the original boundary embedding, derived here from the affine identity rather than an assumed transfer gap.

For an arbitrary carrier matrix, Pauli expansion gives the complete absorption estimate

\[
\boxed{
\|Z_R(X)-\iota(X)\otimes I\|_2
\leq\sqrt2\,t_a^{R/2}\|X\|_2.
}
\tag{9}
\]

The same estimate holds with arbitrary spectator-valued Pauli coefficients on sites or auxiliary factors preceding the fresh train. Orthogonality of the three component residuals follows from SU(2) covariance, so no spectator-dimension factor occurs.

In particular, for a physical environment observable supported on the first $m$ sites, its finite-prefix conjugation is a spectator-valued carrier matrix with unchanged $L^2$ norm. Applying (9) to the remaining tail gives an error at most $\sqrt2\,t_a^{(R-m)/2}$ times its norm.

## Several retained half-spin carriers

Now retain $L$ spin-half carriers and let each interact with the same sequence of fresh spin-$s$ environment sites. The resulting single-site channel on the retained carriers is exactly (2), up to reversing their order or taking the trace adjoint according to the train convention. Either convention is covered by the same argument, and primitivity is unchanged by these operations.

The finite common train defines a trace-preserving physical embedding of the complete $L$-carrier product algebra. To bound its convergence, divide $R$ environment sites into $L$ equal buffers. Approximate the innermost half-spin carrier on the first buffer, then apply the preceding row and truncate after one additional buffer. The estimate (9) controls every step independently of the spectator size, and all truncations are $L^2$ contractions. Errors add rather than multiply.

For each initial Pauli generator this gives, with an absolute constant,

\[
\|Z_{L,R}(\sigma_i^\alpha)-\iota_L(\sigma_i^\alpha)\|_2
\leq CL\exp\!\left[-\frac{R}{4a^2L}\right].
\tag{10}
\]

For $R\geq2L$, the exponent follows from $t_a\leq e^{-a^{-2}}$ and $\lfloor R/L\rfloor\geq R/(2L)$. Smaller $R$ is covered by the trivial norm bound after enlarging $C$.

Expand a general retained matrix in the orthonormal Pauli-string basis. Its coefficient $\ell^1$ norm is at most $2^L$ times its normalized $L^2$ norm. A string has at most $L$ nonidentity factors, so multiplication and (10) yield

\[
\boxed{
\|Z_{L,R}(X)-\iota_L(X)\otimes I\|_2
\leq CL^2 2^L
e^{-R/(4a^2L)}\|X\|_2.
}
\tag{11}
\]

Take the complete environment trace. The finite train gives $\Phi_I^R(X)$, while the limiting physical embedding gives $\operatorname{tr}_I(X)I$. Combining (11) with channel contractivity proves

\[
\boxed{
\|\Phi_I^R-P_I\|_{2\to2}
\leq\min\left\{1,CL^2 2^L e^{-R/(4a^2L)}\right\},
\qquad P_I(X)=\operatorname{tr}_I(X)I.
}
\tag{12}
\]

Thus the finite physical-window channel has scalar fixed algebra and no other peripheral eigenvalues. The argument proves its own primitivity; it does not infer it from the composite spin-$s$ auxiliary channel.

Summing the contractive envelope also gives, uniformly in real $k$,

\[
\boxed{
\|(I-e^{ik}\Phi_I)^{-1}\|_{\mathbf1^\perp,\,2\to2}
\leq1+4a^2L\bigl[1+\log(CL^2 2^L)\bigr]
\leq C'a^2L^2.
}
\tag{13}
\]

The last inequality uses $L\geq1$ and an enlarged absolute constant. This is an inverse bound, not an assertion that the Hermitian part has the same one-step gap.

## Trivial decreasing half-chain tail

Let $X$ lie in $\bigcap_{n\geq0}\theta_{a,0}^n(\mathcal M_{[0,\infty)})$ and suppose $\tau(X)=0$. For each $n$, write $X=\theta_{a,0}^n(Y_n)$ with $\|Y_n\|_2=\|X\|_2$ and $\tau(Y_n)=0$. For every fixed finite prefix $I$, equations (3) and (12) give

\[
\|E_I X\|_2
=\|\Phi_I^n(E_IY_n)\|_2
\leq CL^2 2^L e^{-n/(4a^2L)}\|X\|_2
\longrightarrow0.
\]

Thus $E_I X=0$ for every finite prefix. Conditional expectations onto increasing prefixes converge to $X$ in $L^2$, so $X=0$. This proves (1).

## Generation by the independent cut factors

Let $\mathcal B_0$ be the spin-$s$ cut algebra at the left endpoint, and put

\[
\mathcal B_j=\theta_{a,0}^{j}(\mathcal B_0),
\qquad
\mathcal C_n=\bigvee_{j=0}^{n-1}\mathcal B_j.
\]

The exact half-chain decomposition iterates to

\[
\mathcal M_{[0,\infty)}
=\mathcal C_n\bar\otimes\theta_{a,0}^{n}(\mathcal M_{[0,\infty)}),
\qquad
\mathcal C_n\cong M_{2s+1}^{\otimes n},
\tag{14}
\]

with product normalized trace. The finite reverse-role absorption proves that the increasing cut algebra exhausts the original half-chain.

Here is the required reconstruction. Let $I$ be its initial interval of $L$ sites, and write $S_x^{(n)}=\theta^n(S_x)$ for the residual physical register. The local inverse exchange reconstructs an original spin and the next boundary spin from the output spin and the preceding boundary spin. Running it across $I$ gives a unitary block with one common spin-$s$ cut factor. Repeating this reconstruction through $n$ transformation levels gives, for every $A\in\mathcal M_I$,

\[
\boxed{
A=T_n\theta^n(A)T_n^\dagger,
\qquad
T_n=W_{n-1}^{\rm out}\cdots W_0^{\rm out},
}
\tag{15}
\]

\[
W_j^{\rm out}
=\prod_{x\in I}^{\longrightarrow}
\frac{\frac12+2\boldsymbol S_x^{(n)}\cdot\boldsymbol B_j}{a}.
\]

The physical register $S^{(n)}_I$ and the $n$ cut factors in (15) commute and have product trace by (14). To check the order, start with one inverse block. At the next level its physical output register is itself obtained by conjugation with the next block. The previous cut factor commutes with that later block. Pushing the previous block through the conjugation therefore puts the newer block on the left. Induction gives exactly the reversed block order displayed in (15).

Thus (15) is the same finite reverse-role unitary train used in (11), with $L$ retained half-spin carriers and $n$ independent spin-$s$ environment factors. Reversing the carrier order or taking the adjoint train changes no absorption bound. Conditional expectation $E_{\mathcal C_n}A$ is precisely the normalized trace over the retained physical register in (15).

The strong absorption estimate controls this finite residual. Indeed the limiting environment-only embedding is annihilated by the complementary projection to carrier-independent operators, and that projection is an $L^2$ contraction. Applying (11), now with $R=n$, yields

\[
\boxed{
\|A-E_{\mathcal C_n}A\|_2
\leq CL^2 2^L e^{-n/(4a^2L)}\|A\|_2,
\qquad A\in\mathcal M_I.
}
\tag{16}
\]

Every fixed local observable is therefore approximated in $L^2$ by the first $n$ cut factors. The local physical algebra is $L^2$ dense, so

\[
\boxed{
\bigvee_{j\geq0}\theta_{a,0}^{j}(\mathcal B_0)
=\mathcal M_{[0,\infty)}.
}
\tag{17}
\]

This gives an explicit trace-preserving recoding of the physical qubit half-chain as the product of its spin-$s$ cut factors. In those coordinates $\theta_{a,0}$ is their one-site shift. This is a statement in the tracial von Neumann algebra; it is not an identification of the two norm-quasilocal $C^*$ algebras.

Physical time evolution and physical lattice translation commute with $\theta_{a,0}$ and therefore become shift-covariant transformations in the cut coordinates. Equation (17) does not make their recoded generators nearest-neighbor or provide a physical-time mixing theorem. Those properties require additional estimates beyond the spatial absorption proved here.

## Full two-sided cut chain

The recoding extends to the complete physical chain. Let

\[
\mathcal M_R=\mathcal M_{[0,\infty)},
\qquad \mathcal M_L=\mathcal M_{(-\infty,-1]},
\qquad \theta=\theta_{a,0},
\qquad \mathcal B_j=\theta^j(\mathcal B_0)
\quad(j\in\mathbb Z).
\]

Negative powers are legitimate because the full-chain transformation is an automorphism. Applying $\theta^{-1}$ to the one-cut decomposition gives

\[
\theta^{-1}(\mathcal M_R)
=\mathcal B_{-1}\bar\otimes\mathcal M_R.
\tag{18}
\]

Thus $\mathcal B_{-1}$ commutes with the full physical right half-chain and is contained in $\mathcal M_L$. Taking commutants inside the full product factor yields

\[
\theta^{-1}(\mathcal M_L)
=\mathcal B_{-1}'\cap\mathcal M_L.
\]

A full finite matrix algebra in a factor gives a tensor decomposition with its relative commutant, as is seen directly by its matrix units. Therefore

\[
\boxed{
\mathcal M_L
=\mathcal B_{-1}\bar\otimes\theta^{-1}(\mathcal M_L).
}
\tag{19}
\]

Let $\mathsf R_c$ be reflection about the bond between $-1$ and zero. Translation covariance and the full-chain inverse identity give $\theta^{-1}=\mathsf R_c\theta\mathsf R_c$ at zero rapidity. Reflecting the right relative-commutant identity and using (19) identifies the left initial cut factor exactly:

\[
\mathsf R_c(\mathcal B_0)=\mathcal B_{-1}.
\tag{20}
\]

Consequently the reflected form of the strong reconstruction (16) proves

\[
\bigvee_{j<0}\mathcal B_j=\mathcal M_L.
\]

Together with (17),

\[
\boxed{
\bigvee_{j\in\mathbb Z}\mathcal B_j=\mathcal M.
}
\tag{21}
\]

Every finite collection of these factors commutes and has the product normalized trace: apply a sufficiently large common power of $\theta$ to move all its indices into the already established nonnegative family. Thus the map sending an abstract spin-$s$ generator at site $j$ to $\theta^j(B_0)$ extends to a trace-preserving isomorphism from the full two-sided spin-$s$ tracial von Neumann chain onto the physical spin-half tracial chain. Under this isomorphism, $\theta$ is the ordinary one-site shift of the cut chain.

This supplies a dense cut-local algebra for comparing exact flows. If a candidate recoded generator is a finite-range bounded interaction and the microscopic derivation agrees with it on that algebra, the usual local commutator estimates give analytic vectors and an essentially self-adjoint local core; equality of the closed generators then follows. Alternatively, equality of integrated flows on the cut generators extends by multiplication, trace isometry, and density. Mere agreement of derivations on an unspecified dense domain is not used as a substitute for either argument.

The two-sided isomorphism still does not assert that the original XXX Hamiltonian becomes a nearest-neighbor spin-$s$ interaction. Its recoded locality and its scaling remain separate dynamical questions.
