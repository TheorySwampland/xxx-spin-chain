# The marked permutation loop and its interference

Date: 2026-10-30. Status: exact finite-volume representation and exact Taylor-coefficient counterexample, not independently reviewed. The only computation is finite integer word counting; no numerical time evolution or transport simulation was performed.

The tracial XXX spin correlation has an exact marked-cycle expansion in the permutation group. The coefficient of each marked loop contains interference between two permutation histories. Deleting that interference produces a positive tagged-permutation law, but it changes the physical correlation. An open five-site example detects the discrepancy in degree twelve.

This gives a concrete obstruction to a positive random-interchange replacement. It does not exclude a different positive representation, and it does not determine the thermodynamic KPZ profile.

## Exact loop formula

It is useful to state the algebra for local dimension $d\geq2$. Let $P_\pi$ permute the tensor factors of $(\mathbb C^d)^{\otimes L}$, with

\[
P_\pi A_xP_\pi^{-1}=A_{\pi(x)},
\qquad P_\pi P_\rho=P_{\pi\rho}.
\tag{1}
\]

Take a real linear combination of transpositions,

\[
H=\frac12\sum_{e\in E}P_{\tau_e},
\qquad
U(t)=e^{-itH}=\sum_{\pi\in S_L}u_\pi(t)P_\pi.
\tag{2}
\]

The coefficients in (2) are defined by the exponential in the abstract group algebra, even when its tensor representation is not faithful. For the spin-half XXX chain the omitted scalar is $-|E|/4$ and has no effect on the correlation. Open or periodic bonds can be used.

Let $A=A^\dagger$ obey $\operatorname{tr}A=0$ and $d^{-1}\operatorname{tr}A^2=1$. Write $c(\sigma)$ for the number of cycles of a permutation, including its fixed points. Product-trace contraction gives

\[
\tau_d(A_aA_bP_\sigma)
=d^{c(\sigma)-L}
\mathbf1\{a,b\text{ belong to the same cycle of }\sigma\}.
\tag{3}
\]

Indeed, every unmarked cycle contributes $d$. If two distinct cycles each contain one insertion, tracelessness makes the contribution zero. If both insertions lie on one cycle, its trace is $\operatorname{tr}A^2=d$; this includes coincident marked sites.

Using $P_\pi^\dagger A_xP_\rho=A_{\pi^{-1}x}P_{\pi^{-1}\rho}$ and cyclicity of the trace therefore gives

\[
\boxed{
F_{xy}^{(d)}(t)
:=\tau_d(U(t)^\dagger A_xU(t)A_y)
=\sum_{\pi,\rho\in S_L}
\overline{u_\pi(t)}u_\rho(t)
d^{c(\pi^{-1}\rho)-L}
\mathbf1\{\pi^{-1}x\sim_{\pi^{-1}\rho}y\}.
}
\tag{4}
\]

For $d=2$ and $A=\sigma^z$, this is precisely $F_{xy}^{(2)}=4C_L(x,y;t)$. The formula retains the physical source, rather than replacing it by an unmarked partition function.

## What the diagonal histories would give

The left-regular representation of the same group-algebra exponential is unitary. Consequently

\[
\sum_\pi|u_\pi(t)|^2=1.
\tag{5}
\]

Keeping only $\pi=\rho$ in (4) gives the positive, doubly stochastic kernel

\[
\boxed{
P_{xy}^{\rm tag}(t)
=\sum_\pi|u_\pi(t)|^2\mathbf1\{\pi(y)=x\}.
}
\tag{6}
\]

This is the tagged-particle marginal of a quantum walk on the permutation group, after measuring the permutation. It is not the classical continuous-time interchange semigroup: its probabilities have zero first derivative at time zero and nonzero quadratic transition terms.

Equation (5) does not make the off-diagonal terms of (4) vanish. Unitarity gives the unmarked convolution identity $\sum_\pi\overline{u_\pi}u_{\pi\sigma}=\delta_{\sigma,e}$. The marked-cycle indicator in (4) generally depends on $\pi$ and cannot be taken outside this sum. Nor does its weighted sum coincide with the ordinary group-algebra trace used in (5).

## An exact five-site discrepancy

Use the open chain $E=\{(0,1),(1,2),(2,3),(3,4)\}$ and the central source $x=y=2$. Let $N_m(\pi)$ count words of length $m$ in these four adjacent transpositions. It is fixed by the finite recurrence

\[
N_0(\pi)=\mathbf1\{\pi=e\},\qquad
N_{m+1}(\pi)=\sum_{j=0}^3N_m(\tau_j\pi).
\tag{7}
\]

Thus $u_\pi(t)=\sum_{m\geq0}(-it/2)^mN_m(\pi)/m!$. For $m+n=12$, define

\[
B_{m,c}
=\sum_{\pi,\rho}
N_m(\pi)N_{12-m}(\rho)
\mathbf1\{c(\pi^{-1}\rho)=c\}
\mathbf1\{\pi^{-1}(2)\sim_{\pi^{-1}\rho}2\}.
\tag{8}
\]

Only $c=5,3,1$ occur. The $c=5$ term is exactly the diagonal law (6). The following compact integer table follows from (7)–(8); the rows for $m=7,\ldots,12$ are the reflection of those for $m=5,\ldots,0$.

| $m$ | $B_{m,3}$ | $B_{m,1}$ |
| --- | ---: | ---: |
| $0$ | $11398888$ | $4663164$ |
| $1$ | $7852884$ | $4663164$ |
| $2$ | $6958128$ | $4663164$ |
| $3$ | $6516880$ | $4663164$ |
| $4$ | $6257816$ | $4663164$ |
| $5$ | $6120692$ | $4663164$ |
| $6$ | $6076392$ | $4663164$ |

Since $i^m(-i)^{12-m}=(-1)^m$, the signed binomial sums are

\[
\sum_{m=0}^{12}(-1)^m\binom{12}{m}B_{m,3}=22176,
\qquad
\sum_{m=0}^{12}(-1)^m\binom{12}{m}B_{m,1}=0.
\tag{9}
\]

Consequently

\[
\boxed{
[t^{12}]\left(F_{22}^{(d)}(t)-P_{22}^{\rm tag}(t)\right)
=\frac{22176}{2^{12}12!d^2}
=\frac1{88473600d^2}.
}
\tag{10}
\]

In particular the spin-half coefficient is $1/353894400$, strictly positive. The recurrence and complete integer table are reproduced by [the exact coefficient script](permutation-source-coefficient.py), using only integers and rational numbers. Run it from the unit directory with `uv run python work/permutation-source-coefficient.py`.

The one-cycle cancellation in (9) has a structural explanation: a five-cycle contains every site, so its marked-cycle condition is automatic, and unitarity cancels that unmarked convolution. Three-cycle-count permutations have a nontrivial marked partition; they include both a three-cycle with two fixed points and two disjoint transpositions with one fixed point. Their surviving contribution is the interference omitted by (6).

Equation (10) rules out the proposed identity for the finite-chain dynamics itself. No conclusion about the sign of the complete $F_{xy}^{(2)}$ follows from this discrepancy. A cancellation special to the infinite-chain limit would require a separate argument; it is not supplied by group-algebra unitarity.

## Exact positivity with unresolved memory

There is an elementary positive representation which keeps the entire many-spin configuration. In the joint $S^z$ basis, define

\[
K_t(\eta,\sigma)=|\langle\eta|U(t)|\sigma\rangle|^2.
\]

It is doubly stochastic and conserves total magnetization. The exact correlation is

\[
C_L(x,y;t)
=2^{-L}\sum_{\eta,\sigma}
s_x(\eta)s_y(\sigma)K_t(\eta,\sigma).
\tag{11}
\]

Positivity of $K_t$ does not imply positivity of this signed spin pairing. Moreover $K_t$ is not a time-homogeneous Markov semigroup. For all configurations its derivative at zero vanishes, while whenever $H_{\eta\sigma}\ne0$,

\[
K_t(\eta,\sigma)=t^2|H_{\eta\sigma}|^2+O(t^3),
\qquad\eta\ne\sigma.
\tag{12}
\]

A finite-state Markov semigroup with zero generator would be constant. Composing the kernels $K_t$ inserts intermediate measurements and removes coherences. This is the same missing memory seen in [the fusion-path reduction](fusion-path-dynamics.md), now stated in the physical configuration basis.

The useful exact object from this route is therefore the marked two-history kernel (4), or an equivalent source-preserving resummation of it. The positive diagonal expression (6) and the one-step positive kernel (11) do not close the physical long-time problem.
