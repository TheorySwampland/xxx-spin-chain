# Low-rank bounds for the physical carrier channel

Date: 2026-10-29. Status: exact finite-channel estimates, not independently reviewed. No numerical computation was performed.

On auxiliary operators of bounded tensor-operator rank at each probe, the physical identity/vector blocks of a carrier column have a useful small parameter. For $n$ equal zero-rapidity spin-$s$ probes, $b=s+1/2$, the complete column satisfies

\[
\boxed{
\|\mathcal T_n^\alpha(X)\|_2
\leq C\frac{n(K+1)}b\|X\|_2,
\qquad
\|(\mathcal E_n-I)X\|_2
\leq C\frac{n^2(K+1)^2}{b^2}\|X\|_2,
}
\tag{1}
\]

when the input has local auxiliary rank at most $K$ at every probe. The constants do not depend on the number or dimension of spectator factors. In particular the physical one-spin transfer source $R_n^\alpha=\mathcal T_n^\alpha(I)$ obeys

\[
\boxed{
\|(\mathcal E_n-I)R_n^\alpha\|_2
\leq C\frac{n^{5/2}}{b^3}.
}
\tag{2}
\]

This is a local rank estimate, not a primitive-channel or spectral-gap assumption. It gives the additional source suppression needed when a conserved spin component is removed before a physical-current calculation.

## Column and rank convention

Let $S_i^\alpha$ be the generators of probe $i$, with $s=b-1/2$ and $c=s(s+1)=b^2-1/4$. Use normalized trace throughout. At one physical qubit put

\[
U_i=\frac{\frac12+\boldsymbol\sigma\cdot\boldsymbol S_i}{b},
\qquad V=U_n\cdots U_1.
\]

The operators $U_i$ are Hermitian unitaries. Define

\[
\mathcal E_n(X)=\operatorname{tr}_{1/2}[V^\dagger(I\otimes X)V],
\]

\[
\mathcal T_n^\alpha(X)
=\operatorname{tr}_{1/2}[V^\dagger(\sigma^\alpha\otimes X)V].
\tag{3}
\]

The auxiliary operator algebra of probe $i$ decomposes under the adjoint SU(2) action into ranks $j=0,1,\ldots,2s$. Let

\[
\mathscr C_iX=\sum_\alpha[S_i^\alpha,[S_i^\alpha,X]].
\]

Its rank-$j$ eigenvalue is $j(j+1)$. An operator has local rank at most $K$ if it belongs to the tensor product of these rank cutoffs, allowing arbitrary linear combinations and entanglement between the probe factors. Thus

\[
\sum_\alpha\|[S_i^\alpha,X]\|_2^2
\leq K(K+1)\|X\|_2^2.
\tag{4}
\]

All estimates below extend with other factors as spectators.

## One-probe physical blocks

Use the physical Pauli basis to decompose one unitary conjugation:

\[
U_i^\dagger(I\otimes X)U_i
=I\otimes E_i(X)+\sum_\alpha\sigma^\alpha\otimes S_i^{\rm off,\alpha}(X),
\]

\[
U_i^\dagger(\sigma^\beta\otimes X)U_i
=I\otimes T_i^\beta(X)
+\sum_\alpha\sigma^\alpha\otimes D_i^{\alpha\beta}(X).
\tag{5}
\]

Here the symbol $S_i^{\rm off}$ denotes a superoperator block and is distinct from the spin generator. Exact Pauli contraction gives

\[
\boxed{E_i=I-\frac{\mathscr C_i}{2b^2}.}
\tag{6}
\]

The two off-diagonal blocks are

\[
S_i^{\rm off,\alpha}(X)
=\frac1{b^2}\left[\frac12\{S_i^\alpha,X\}
+i\sum_{\beta,\gamma}\epsilon_{\alpha\beta\gamma}S_i^\beta X S_i^\gamma\right],
\]

\[
T_i^\alpha(X)
=\frac1{b^2}\left[\frac12\{S_i^\alpha,X\}
-i\sum_{\beta,\gamma}\epsilon_{\alpha\beta\gamma}S_i^\beta X S_i^\gamma\right].
\tag{7}
\]

The cancellation in the first block is important. Using $\sum_{\beta\gamma}\epsilon_{\alpha\beta\gamma}S_i^\beta S_i^\gamma=iS_i^\alpha$, equations (7) become

\[
S_i^{\rm off,\alpha}(X)
=-\frac1{b^2}\left[\frac12[S_i^\alpha,X]
+i\sum_{\beta\gamma}\epsilon_{\alpha\beta\gamma}S_i^\beta[S_i^\gamma,X]\right],
\]

\[
T_i^\alpha(X)
=\frac1{b^2}\left[2S_i^\alpha X-\frac12[S_i^\alpha,X]
+i\sum_{\beta\gamma}\epsilon_{\alpha\beta\gamma}S_i^\beta[S_i^\gamma,X]\right].
\tag{8}
\]

Since $\|S_i^\alpha\|\leq b$, (4) proves the dimension-independent block estimates

\[
\|(E_i-I)X\|_2\leq\frac{K(K+1)}{2b^2}\|X\|_2,
\]

\[
\|S_i^{\rm off}(X)\|_{2,\mathrm{vec}}
\leq C\frac{K}{b}\|X\|_2,
\qquad
\left\|\sum_\alpha T_i^\alpha(X_\alpha)\right\|_2
\leq C\frac{K+1}{b}\|X\|_{2,\mathrm{vec}}.
\tag{9}
\]

At $K=0$, the first off-diagonal block is exactly zero. The full one-probe conjugation is unitary in the physical-plus-auxiliary Hilbert–Schmidt space, so its identity block and vector-to-vector block are contractions. No separate estimate on the entries of $D_i$ is needed.

## Compose the column without losing the rank cutoff

Enumerate probes in the order in which their conjugations act. At an intermediate step write the physical operator as

\[
I\otimes p_j+\sum_\alpha\sigma^\alpha\otimes v_j^\alpha.
\]

Unitary conjugation preserves the total squared norm
$\|p_j\|_2^2+\|v_j\|_{2,\mathrm{vec}}^2$. Before probe $i$ is visited, its local rank is still at most the original $K$: all earlier gates act on other auxiliary factors, so they commute with that probe's rank projection. The visited probes may have acquired larger ranks, but they are not visited again in this physical column.

For a physical-vector input, $p_0=0$. The recursion

\[
p_j=E_i(p_{j-1})+T_i(v_{j-1})
\]

and (9) give
$\|p_n\|_2\leq Cn(K+1)b^{-1}\|X\|_2$. This proves the first part of (1).

For a physical-identity input, $p_0=X$ and $v_0=0$. The vector recursion is

\[
v_j=S_i^{\rm off}(p_{j-1})+D_i(v_{j-1}).
\]

Using the contraction of $D_i$, (9), and $\|p_{j-1}\|_2\leq\|X\|_2$ gives

\[
\|v_j\|_{2,\mathrm{vec}}
\leq C\frac{jK}{b}\|X\|_2.
\tag{10}
\]

Consequently

\[
\begin{aligned}
\|p_j-p_{j-1}\|_2
&\leq\|(E_i-I)p_{j-1}\|_2+\|T_i(v_{j-1})\|_2\\
&\leq\left[\frac{K(K+1)}{2b^2}
+C\frac{(j-1)K(K+1)}{b^2}\right]\|X\|_2.
\end{aligned}
\]

Summation proves the second inequality in (1), with the slightly stronger factor $K(K+1)$ also possible. The estimates remain valid for arbitrary $n$; when the right side is large they can be replaced by the trivial contraction bounds $\|\mathcal T_n^\alpha X\|_2\leq\|X\|_2$ and $\|(\mathcal E_n-I)X\|_2\leq2\|X\|_2$.

Each local conjugation has at most two spin generators of its probe on either side of the input. Therefore local tensor-operator rank grows by at most two at each probe per physical column. After $r$ columns the local rank is at most $K+2r$. This rank bookkeeping, rather than the total number of Pauli factors in the physical column, is what makes (9) usable.

## The physical transfer source

Set $R_n^\alpha=\mathcal T_n^\alpha(I)$. Since the input has rank zero and each probe is visited once, $R_n^\alpha$ has local rank at most two at every probe. Its norm has the exact affine-transfer expression

\[
\boxed{
\|R_n^\alpha\|_2^2=1-t_b^n,
\qquad
t_b=1-\frac4{3b^2}+\frac1{3b^4}.
}
\tag{11}
\]

For example, one probe sends the physical Pauli vector to an affine form with source $v_i^\alpha=2S_i^\alpha/b^2$ and a three-dimensional matrix $A_i$. Its fresh auxiliary contraction is $\operatorname{tr}_s(A_i^\dagger A_i)=t_bI$. The untraced vector part after $n$ probes has squared norm $t_b^n$; unitarity leaves the complementary identity block (11). This is the same exact source normalization used in the physical-current calculation.

Since $1-t_b\leq4/(3b^2)$,

\[
\|R_n^\alpha\|_2\leq\min\left\{1,\frac{2\sqrt n}{\sqrt3\,b}\right\}.
\]

Apply the second part of (1) with $K=2$. It gives the announced gain

\[
\boxed{
\|(\mathcal E_n-I)R_n^\alpha\|_2
\leq C\frac{n^2}{b^2}\|R_n^\alpha\|_2
\leq C\frac{n^{5/2}}{b^3}.
}
\tag{12}
\]

The trace-adjoint column, obtained by reversing probe order, satisfies the same estimate on this input rank class. No normality of the channel is assumed.

If a spatial phase is present, the triangle inequality also gives

\[
\boxed{
\|(I-e^{ik}\mathcal E_n)R_n^\alpha\|_2
\leq C\frac{n^{5/2}}{b^3}
+\frac{2\sqrt n}{\sqrt3\,b}|1-e^{ik}|.
}
\tag{13}
\]

In particular this is $O_P(n^{5/2}b^{-3})$ uniformly for $|k|\leq P/b^2$ and $n\geq1$.

## Scope

These estimates concern the actual physical identity/vector blocks and the actual one-spin transfer source. They preserve its finite local auxiliary rank and exhibit an extra factor of $b^{-1}$ after applying $\mathcal E_n-I$. They do not invoke a spectral projection, a Markov approximation for Hamiltonian time, or a gap on an unspecified auxiliary sector.

Repeated columns may increase local ranks, so applications beyond one difference must retain that rank growth or use a contraction identity separately. The bounds are intended for source-lift cancellations and finite-range current calculations, where the required number of columns and ranks are explicit.
