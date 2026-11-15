# Returning current memory in the comoving carrier map

Date: 2026-11-15. Status: exact current-sector conditional-expectation calculation, not independently reviewed. No numerical computation was performed.

For the fixed probe $b=2$ and its spin drift $v_b=5$, the comoving map sends the physical current completely out of the right-half-chain conditional expectation after one step. A nonzero part returns after two steps. This remains true within the total-spin rank-one, time-reversal-even current sector. It rules out iterating the one-step conditional compression to obtain the comoving current response, even if the retained algebra is the entire right half-chain. It does not rule out an enlarged channel retaining the returning memory.

## One step leaves no right-half component

Write $\theta=\theta_{2,0}$, $T=\tau_1$, and

\[
\Psi=T^{-5}\theta,\qquad
j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,
\qquad \|j_x\|_2^2=\frac18.
\tag{1}
\]

The parameter $2$ denotes auxiliary spin $3/2$. The [single-row current source](iterated-current-gauge.md#composite-auxiliary-channel-and-its-source) vanishes exactly: $Q_1=0$. In operator terms this says

\[
\boxed{E_{[2,\infty)}\theta(j_0)=0.}
\tag{2}
\]

Indeed the unitary train for $\theta(j_0)$ contains the two physical sites $0,1$ and the embedded auxiliary factor at the cut after site $1$. Tracing those physical sites leaves precisely the source $Q_1$ in that factor. The other transformed tail is the identity. One can also see the zero without evaluating the source: tracing the two physical sites leaves a total-spin rank-one, time-reversal-even operator on a single irreducible spin-$3/2$ factor, while that factor's rank-one space is spanned by its time-reversal-odd spin vector.

Let $P=E_{[0,\infty)}$, viewed as an orthogonal projection on the physical tracial Hilbert space. Translation of (2), followed by a further conditional expectation, gives

\[
\boxed{P\Psi j_0=T^{-5}E_{[5,\infty)}\theta j_0=0.}
\tag{3}
\]

Thus (3) is stronger than a vanishing overlap with the current detector. It says the entire right-half component is zero after that step.

## A positive two-step return

The [exact two-row current tail](iterated-current-gauge.md#two-iterations-have-an-infinite-but-controlled-tail) gives, at a general probe parameter $b>1$,

\[
C_2(x):=\langle j_x,\theta_{b,0}^{\,2}j_0\rangle_2
=\frac{2(b^2-\tfrac14)^2}{9b^8}
\left(\mathcal E_2^{x-2}\right)_{11},
\qquad x\geq2.
\tag{4}
\]

Here $\mathcal E_2$ is the two-carrier channel in its sign-gauged rank-one, time-reversal-even basis. Its entries are nonnegative, and

\[
(\mathcal E_2)_{11}=(1-b^{-2})^2.
\tag{5}
\]

At $b=2$, the constant prefactor in (4) is $25/2048$ and the entry in (5) is $9/16$. Keeping just the path that remains at the first basis vector therefore proves

\[
\boxed{
\langle j_0,\Psi^2j_0\rangle_2
=C_2(10)
\geq\frac{25}{2048}\left(\frac9{16}\right)^8>0.
}
\tag{6}
\]

Commutation of $T$ and $\theta$ gives the equality with $C_2(10)$. No numerical evaluation of the finite channel is needed.

Let $P_I$ be conditional expectation onto the two physical sites $I=[0,1]$. Both $\Psi$ and $P_I$ preserve total-spin rank and time-reversal parity. The corresponding rank-one even subspace on those two sites is spanned by $j_0$. Equations (3) and (6) consequently give the exact identities

\[
\boxed{
P_I\Psi j_0=0,\qquad
P_I\Psi^2j_0=8C_2(10)j_0\ne0.
}
\tag{7}
\]

The same zero first step and nonzero second-step current overlap hold for every finite right interval containing sites $0,1$.

## Failure of conditional Markov iteration

For the uncentered map $\theta$, right-half causality permits the exact finite-window compression identity used in [the retained channel construction](retained-carrier-channel.md). The inverse translation in $\Psi$ changes that geometry.

For either the right-half projection $P$ or any of the finite right-window projections just described, the proposed iteration

\[
P\Psi^nP=(P\Psi P)^n
\tag{8}
\]

already fails at $n=2$ on the actual physical-current source. Its right side annihilates $j_0$ by (3), whereas its left side has the positive overlap (6). Thus neither source rank one nor even time-reversal parity closes the projected current dynamics.

The lost component is identifiable. Set $Q=I-P$. Since $Pj_0=j_0$ and $P\Psi j_0=0$,

\[
\boxed{
P\Psi Q\Psi j_0=P\Psi^2j_0\ne0.
}
\tag{9}
\]

This is an actual return through the discarded subspace, not a failure of a bound caused only by a large carrier dimension. The entire tracial Hilbert-space vector $\Psi j_0$ lies in that discarded subspace at the first step.

## The actual difference source also has a return defect

The same scalar-compression defect persists for the actual difference current $J_a=j_{D_a,0}=j_0-j_{K_a,0}$ when $a$ is large. This follows without placing $J_a$ in the right-half algebra. The [exact static current norm](mixed-current-source-gram.md#exact-corrected-current-covariance) is
\[
e_a^2:=\|j_{K_a,0}\|_2^2
=\frac{t_a}{4a^4\gamma_a^2},\qquad
t_a=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right),
\]
so $e_a\to0$. Put $s=\|j_0\|_2=1/\sqrt8$, $d_a=2se_a+e_a^2$, and
\[
m_r(a)=\langle J_a,\Psi^rJ_a\rangle_2,
\qquad
c_*=\frac{25}{2048}\left(\frac9{16}\right)^8.
\]
Unitarity gives $|m_r(a)-\langle j_0,\Psi^rj_0\rangle_2|\leq d_a$ for every $r$. All these covariances are real because their two arguments are Hermitian. Therefore, when $e_a<s$,
\[
\boxed{
m_2(a)-\frac{m_1(a)^2}{m_0(a)}
\geq c_*-d_a-\frac{d_a^2}{(s-e_a)^2}>0
\quad\text{for every sufficiently large }a.
}
\tag{9a}
\]
If compression to the one-dimensional current span could be iterated, its two-step covariance would instead be $m_1(a)^2/m_0(a)$. Thus the fixed comoving probe has a nonzero return defect for the actual difference source as well. This is a scalar-compression statement; the stronger right-half identity (9) was proved for $j_0$, and is not silently transferred to $J_a$.

## Exact retained-memory expression

The return term can be kept through the ordinary block resolvent of the unitary $U=\Psi$. On $P\mathcal H\oplus Q\mathcal H$, define

\[
K=PUP,\qquad L=PUQ,\qquad M=QUP,\qquad N=QUQ.
\]

For $|z|<1$, all inverses below exist and the Schur formula gives

\[
\boxed{
P(I-zU)^{-1}P
=\left[I_P-zK-z^2L(I_Q-zN)^{-1}M\right]^{-1}.
}
\tag{10}
\]

The first memory coefficient is $LM=P\Psi Q\Psi P$, whose current matrix element is the nonzero quantity (6). Thus replacing the bracket in (10) by $I_P-zK$ deletes an explicitly nonzero contribution. Keeping the full term retains every multiplicity and every later return; no contraction estimate for it is supplied here.

A staircase representation with extra carrier or physical factors remains possible. It would need to realize or bound the memory operator in (10), rather than reset the discarded algebra to a fresh product trace. The present calculation does not establish that every possible realization requires growing dimension. It excludes the specific conditional-compression reset and supplies an exact positive test that any proposed current-sector closure must reproduce.

The calculation concerns ordinary tracial point response under the comoving map. The requested spatially summed comoving Poisson bound remains a stronger unresolved target.

## Exact initial momentum delay

The [analytic anchor symbol](discrete-current-map.md#an-analytic-momentum-symbol) gives a related exact source identity. Write
\[
U_b(k)=\sum_{\ell\geq0}e^{ik\ell}K_\ell,
\qquad
t_b=1-\frac4{3b^2}+\frac1{3b^4}.
\]
The vanishing one-row source in (2) holds for every $b>1$. It implies $K_\ell j_0=0$ for $\ell\geq2$. The [original-site survival identity](moving-current-gauge.md#exact-survival-of-the-original-site), together with unitarity for every real $k$, therefore proves
\[
\boxed{
U_b(k)j_0=q_0+e^{ik}q_1,\qquad
q_0\perp q_1,\qquad
\|q_0\|^2=t_b\|j_0\|^2,\qquad
\|q_1\|^2=(1-t_b)\|j_0\|^2.
}
\tag{11}
\]
Here the vectors belong to the common anchored-pattern fiber; the bare current's norm is $1/8$ there as well. Orthogonality follows by expanding the constant norm $\|U_b(k)j_0\|^2$ in its only nonconstant Fourier coefficient.

Define the bounded self-adjoint momentum-delay operator
\[
V_b(k)=-iU_b(k)^*\partial_kU_b(k).
\]
It is nonnegative. Indeed the nonnegative-power analytic symbol is contractive inside the unit disk, by the maximum principle applied to its scalar matrix elements. Its radial derivative at the unit circle gives $2V_b(k)\geq0$. Differentiating (11) gives the stronger pair of exact source identities
\[
\boxed{
\langle j_0,V_b(k)j_0\rangle
=\|V_b(k)j_0\|^2
=(1-t_b)\|j_0\|^2.
}
\tag{12}
\]
For $b=2$, $1-t_b=5/16$, whereas the centering drift is $5$. The small initial delay is an exact property of the bare current, not a bound on $V_b(k)$ throughout its resolvent orbit.

This distinction matters for spectral averaging. On the comoving symbol $e^{-5ik}U_2(k)$, the delay operator is $V_2(k)-5I$. The available operator bound does not give it a fixed sign, and (12) cannot be applied after repeatedly propagating the current. The positive two-step return in (6) already exhibits the resulting memory.

There is also a short abstract test showing that the bare identities alone cannot supply a response bound. For $z=e^{ik}$, take the direct sum of the two polynomial inner matrices
\[
W_1(z)=\begin{pmatrix}0&z^9\\z&0\end{pmatrix},
\qquad
W_0(z)=\begin{pmatrix}0&z^{10}\\1&0\end{pmatrix},
\]
and the unit source $e=\sqrt d\,e_1\oplus\sqrt{1-d}\,e_1$, with $d=5/16$. Its image has orthogonal degree-zero and degree-one pieces of squared norms $1-d$ and $d$, and its nonnegative momentum-delay operator obeys both identities (12) with $\|e\|=1$. Nevertheless $[z^{-5}(W_1\oplus W_0)]^2=I$, and the source's comoving spectral law has atoms at $1$ and $-1$. This is a test of the proposed low-delay inference, not a model for the XXX carrier symbol or a counterexample to its response conjecture.

The focused continuation therefore obtains (11)–(12), but no new near-unit response exponent. A usable spectral-averaging or first-return argument must control the delay or the memory on the actual retained current orbit. The initial source identity and positive unitary Schur transform do not yet provide that control.
