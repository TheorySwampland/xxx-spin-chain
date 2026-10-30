# Charge-locality rate and a logarithmic Abel bound

Date: 2026-10-29. Status: analytical quantitative extension of [conserved-charge dressing](conserved-charge-dressing.md), not independently reviewed. No numerical computation was performed. The Hamiltonian and tracial ensemble remain fixed as in the original input.

## Result

The selected higher-spin transfer charges have an explicit polynomial locality scale. Combining that scale with a separation cutoff gives a quantitative zero-momentum bound:

\[
\boxed{
\widetilde G(z)\geq
\frac{1}{98304\log 2}\log\frac1z,
\qquad 0<z\leq e^{-256}.
}
\tag{1}
\]

The constants and threshold are deliberately conservative. They are not asymptotic coefficients. This is a logarithmic lower bound only; it does not establish the predicted $z^{-1/3}$ divergence, a dynamical exponent, or the stationary KPZ profile.

The proof controls the previously iterated charge-size limit by choosing the largest shifted auxiliary spin at most $z^{-1/12}$. It uses exact finite-Jacobi bounds and tracial cluster factorization, with no assumed transport exponent.

## Exact resistance estimate

Let $a=s+1/2\geq1$, $N=2a-1$, and let $M=M_{aa}(0)$ be the positive singlet Jacobi matrix in the conserved-charge note. Set

\[
g_j=\frac{\sqrt{2j+1}}{j(j+1)},\qquad
\mu_j=g_j^2=\frac1{j^2}-\frac1{(j+1)^2}.
\]

Writing $x_j=g_jf_j$, its ground-state transform is

\[
\langle x,Mx\rangle
=c_0|f_1|^2+
\sum_{j=1}^{N-1}c_j|f_{j+1}-f_j|^2,
\]

\[
c_0=a^2-\frac14,\qquad
c_j=\beta_jg_jg_{j+1}
=\frac{4a^2-(j+1)^2}{4(j+1)}.
\tag{2}
\]

Define the resistance to site $j$ by

\[
R_j=\sum_{k=0}^{j-1}c_k^{-1}.
\]

Cauchy–Schwarz along the path from the pinned boundary gives
$|f_j|^2\leq R_j\langle x,Mx\rangle$. The weighted resistance sum telescopes exactly:

\[
\begin{aligned}
\sum_{j=1}^N\mu_jR_j
&=\frac1{c_0}\left(1-\frac1{(N+1)^2}\right)\\
&\quad+\sum_{k=1}^{N-1}\frac1{c_k}
\left(\frac1{(k+1)^2}-\frac1{(N+1)^2}\right)\\
&=\frac1{a^2}+\frac1{a^2}\sum_{k=1}^{N-1}\frac1{k+1}
=\frac{H_N}{a^2},
\end{aligned}
\]

where $H_N=\sum_{j=1}^N1/j$. Therefore

\[
\boxed{\lambda_{\min}(M)\geq\frac{a^2}{H_{2a-1}}.}
\tag{3}
\]

The elementary inequality $H_{2a-1}\leq a$ follows by induction from
$H_1=1$ and $1/(N+1)\leq1/2$. Thus $\lambda_{\min}(M)\geq a$.

On the chosen spectral ray $\lambda=a$, the density transfer is
$\mathbb T_a=I-M/(4a^4)$. The previous upper bound $M\leq2a^4I$ and (3) give

\[
\boxed{
\frac12I\leq\mathbb T_a\leq(1-\gamma_a)I,
\qquad
\gamma_a:=\frac1{4a^2H_{2a-1}}\geq\frac1{4a^3}.
}
\tag{4}
\]

This is a uniform polynomial lower bound on the gap of the relevant density transfer. No assertion about an unrestricted four-auxiliary transfer gap is needed.

## Extension to every real rapidity

The same finite Jacobi matrix also gives a strict upper spectral edge, allowing the density construction at every real rapidity. Conjugate $M$ by the alternating-sign diagonal matrix, so that its off-diagonal entries become $+\beta_j$, and test the positive vector $u_j=\sqrt{2j+1}$. Direct substitution gives

\[
\frac{(M_+u)_j}{u_j}
=\frac{j(j+1)}2\big[4a^2-1-j(j+1)\big].
\]

The lower boundary term vanishes through its factor $j-1$, and the upper one through $4a^2-(j+1)^2$. The positive-matrix row bound therefore proves

\[
\boxed{
\lambda_{\max}(M)
\leq\frac{(4a^2-1)^2}{8}
=2a^4-a^2+\frac18<2a^4.
}
\tag{4a}
\]

For the normalized density transfer at arbitrary real $\lambda$,

\[
\mathbb T_{a,\lambda}=I-
\frac{M}{(\lambda^2+a^2)^2},
\]

combine (3) and (4a). With $D=(\lambda^2+a^2)^2$, its absolute spectral gap obeys

\[
\boxed{
1-\|\mathbb T_{a,\lambda}\|
\geq
\min\left\{
\frac{a^2}{D H_{2a-1}},
\frac{2D-2a^4+a^2-1/8}{D}
\right\}>0.
}
\tag{4b}
\]

Thus every finite $a$ and real $\lambda$ has exponentially decaying HS density tails. For $|\lambda|\leq Ka$ with fixed $K$, the gap has the uniform lower bound

\[
\frac{7}{8(1+K^2)^2a^2H_{2a-1}}.
\tag{4c}
\]

Indeed the first entry in (4b) is at least $[(1+K^2)^2a^2H_{2a-1}]^{-1}$, and the second is at least $(7/8)[(1+K^2)^2a^2]^{-1}$.

The general range-density prefactor is also explicit:

\[
\|q_r[X_{a-1/2}(\lambda)]\|_2^2
=\frac{4(a^2-1/4)^2}{3(\lambda^2+a^2)^4}
\langle e_1,\mathbb T_{a,\lambda}^{r-2}e_1\rangle.
\tag{4d}
\]

Its absolute value is bounded by the same prefactor times $\|\mathbb T_{a,\lambda}\|^{r-2}$. The expression itself is a density norm and hence nonnegative; the proof does not require every eigenvalue of $\mathbb T_{a,\lambda}$ to be positive. Coefficientwise conservation and polynomial commutator bounds then give admissible conserved Hilbert-space vectors as in the original charge construction.

This extends the admissible rapidity family for static optimization. It proves a gap only in the density-norm singlet block, which is all the local density series needs; it does not establish the separate unrestricted four-auxiliary spectral claim discussed in the source. The logarithmic bound below continues to use only the selected ray $\lambda=a$.

## Range-resolved density bound

For $Q_a=aX_{a-1/2}(a)$, let $q_{a,r}$ be its canonically anchored range-$r$ density, and set $p_r=\|q_{a,r}\|_2^2$. The exact MPO density series gives

\[
p_r=
\frac{(a^2-\frac14)^2}{12a^6}
\langle e_1,\mathbb T_a^{r-2}e_1\rangle,
\qquad r\geq2.
\tag{5}
\]

The endpoint normalization and singlet transfer are those derived from the local auxiliary matrices in [Ilievski–Medenjak–Prosen, arXiv:1506.05049v2](https://arxiv.org/html/1506.05049v2). Applying (4),

\[
\boxed{
\|q_{a,r}\|_2
\leq\frac1{\sqrt{12}\,a}
(1-\gamma_a)^{(r-2)/2}
\leq\frac1{\sqrt{12}\,a}
e^{-\gamma_a(r-2)/2}.
}
\tag{6}
\]

In particular the density amplitude prefactor is uniform in $a$. Summing (5) reproduces
$\sum_rp_r=(a^2-\frac14)/(4a^2)\leq1/4$.

Useful range moments, obtained from geometric-series bounds, are

\[
\sum_{r\geq2}r^kp_r
\leq\frac{k!}{2}(4a^2H_{2a-1})^k
\qquad(k\geq1),
\]

\[
\boxed{
\sum_{r\geq2}r^k\|q_{a,r}\|_2
\leq
\frac{k!}{\sqrt3\,a}
(8a^2H_{2a-1})^{k+1}
\leq
\frac{8^{k+1}k!}{\sqrt3}a^{3k+2}
}
\tag{7}
\]

for integers $k\geq0$. Splitting the exponential decay between a cutoff and the summation gives

\[
\boxed{
\sum_{r>R}r^k\|q_{a,r}\|_2
\leq
\frac{k!}{\sqrt3\,a}
(16a^2H_{2a-1})^{k+1}
e^{-(R-2)/(16a^2H_{2a-1})}.
}
\tag{8}
\]

The range decomposition has nonidentity endpoints and is already anchored. Reflection followed by reanchoring preserves each range subspace and its HS norm. Hence reflection-odd projection preserves all these bounds. These are HS estimates; operator-norm summability of the density is not assumed.

## Quantitative sparse sum

Use the reflection-odd sparse charge

\[
Q^{(n)}=
P_{\rm odd}\sum_{m=0}^{n-1}Q_{2^m},
\qquad A=2^{n-1}.
\]

Its overlap and susceptibility satisfy the exact bounds from the conserved-charge note:

\[
A_n:=\frac{\tau(JMQ^{(n)})}{L}\geq\frac n{16},
\qquad
C_n:=\frac{\|Q^{(n)}\|_2^2}{L}\leq\frac{5n}{4}.
\tag{9}
\]

Let $q_r$ denote its anchored range densities and $b_r=\|q_r\|_2$. The triangle inequality and (8), summed over the dyadic auxiliary sizes, give the explicit tail estimate

\[
\boxed{
\sum_{r>R}(1+r)b_r
\leq512A^5
e^{-(R-2)/(16A^3)}.
}
\tag{10}
\]

For example, the separate coefficients before rounding are
$64/(3\sqrt3)$ for the zeroth moment and
$8192/(31\sqrt3)$ for the first. The round constant 512 dominates their sum for $A\geq1$.

The canonical current is linear in the anchored vector:

\[
\kappa_0=i[Tq-\tau_1T^\dagger q],
\qquad T^\dagger T=I/2.
\]

Its density-range tails satisfy the same kind of bounds, with a one-site shift and fixed factors only. Its full momentum-fiber norm obeys
$\|\kappa(k)\|^2\leq2\|q\|^2$, uniformly in $k$.

## A finite-range product estimate

The following estimates make the charge-size choice uniform in frequency. Let $q_{\leq R}=\sum_{r\leq R}q_r$ and
$\kappa_{\leq R}=i[Tq_{\leq R}-\tau_1T^\dagger q_{\leq R}]$.
The truncated density is not claimed to be conserved.

Choose a separation profile

\[
f_r=
\begin{cases}
1,&|r|\leq L_0,\\
e^{-z(|r|-L_0)},&|r|>L_0,
\end{cases}
\qquad L_0=6R,
\tag{11}
\]

and write $g_r=f_{r+1}-f_r$. Assume $z\leq1/4$ and $zL_0\leq1$.
The actual trial is the product with the full conserved density,

\[
B_f(q)=\sum_{x,r}f_r\,\frac{\{S_{x+r}^z,q_x\}}2.
\tag{12}
\]

All products with an HS-quasilocal density are defined by their Hilbert and graph limits at fixed $z,f$. This preserves the exact continuity equation.

For a local centered density $a$ of support length $\ell$,
$\|a\|_0\leq\sqrt{2\ell-1}\|a\|_2$.
There are at most $13R$ contact separations in (11), each with support at most $7R+1$. The spin operator norm is $1/2$. Thus the contact part of $B_f(q_{\leq R})$ has squared susceptibility norm at most
$(2535/4)R^3 C_R$, where $C_R=\|q_{\leq R}\|_2^2\leq C_n$.

Outside that contact region, the scalar cluster and the distant spin are uniquely separated. Product-trace factorization makes different such pairs orthogonal, giving squared norm
$(C_R/4)\sum_{\rm far}f_r^2\leq C_R/(4z)$.
A triangle inequality therefore gives the convenient bound

\[
\boxed{
\|B_f(q_{\leq R})\|_0^2
\leq2^{11}R^3C_R+\frac{C_R}{z}.
}
\tag{13}
\]

The exact commutator of the full trial can be written, using backward-current conventions for both densities, as

\[
\delta B_f(q)=\mathcal G_f(q,\kappa),
\]

\[
\mathcal G_f(q,\kappa)
=\sum_{x,r}g_r
\left[
\frac{\{j_{x+r},q_x\}}2
-\frac{\{S_{x+r+1}^z,\kappa_x\}}2
\right].
\tag{14}
\]

For the auxiliary finite-range pair $(q_{\leq R},\kappa_{\leq R})$, every nonzero $g_r$ lies in the separated-cluster region. Its first term has squared norm
$(C_R/8)\sum g_r^2$.
The second is bounded by $(C_R/2)\sum g_r^2$, using
$\sup_k\|\kappa_{\leq R}(k)\|^2\leq2C_R$.
Their cross term vanishes by scalar/vector cluster orthogonality and
$\tau(j_xS_y^z)=0$.
Since $\sum g_r^2=2\tanh(z/2)\leq z$,

\[
\boxed{
\|\mathcal G_f(q_{\leq R},\kappa_{\leq R})\|_0^2
\leq\frac58 C_Rz.
}
\tag{15}
\]

Equation (15) is a bound on the truncated expression in the exact gradient formula, not a claim that $\delta B_f(q_{\leq R})$ equals that expression. The omitted conservation residual is never discarded.

## Controlled density-tail error

Set

\[
E_R=\sum_{r>R}(1+r)b_r.
\]

For the profile (11),

\[
\sum_r f_r\leq\frac5z,\qquad
\sum_r f_r\sqrt{|r|}\leq12z^{-3/2},
\]

\[
\sum_r|g_r|=2,\qquad
\sum_r|g_r|\sqrt{|r|+3}\leq C z^{-1/2}
\]

with a fixed numerical constant. Combining these sums with the local support estimate used above gives the conservative bounds

\[
\boxed{
\|B_f(q)-B_f(q_{\leq R})\|_0
\leq20z^{-3/2}E_R,
}
\]

\[
\boxed{
\|\mathcal G_f(q,\kappa)
-\mathcal G_f(q_{\leq R},\kappa_{\leq R})\|_0
\leq20z^{-1/2}E_R.
}
\tag{16}
\]

The second estimate uses the linear canonical current and its one-site range shift. It does not differentiate a truncated conserved charge.

The contact overlap is controlled independently. The scalar triangle witness in the conserved-charge note has squared norm $d/48$ for support diameter $d$. Multiplying its coefficients by $0\leq f_r\leq1$ cannot increase that bound. Because $f=1$ throughout the contact support of $q_{\leq R}$,

\[
\boxed{
\left|(J,B_f(q))_0-A_n\right|
\leq\frac{E_R}{\sqrt{48}}.
}
\tag{17}
\]

Thus tail errors are controlled in the overlap, the trial norm, and the full commutator norm.

## Explicit choice of parameters

For $0<z<1$, take

\[
n=1+\left\lfloor\log_2(z^{-1/12})\right\rfloor,
\qquad
A=2^{n-1}\leq z^{-1/12},
\]

\[
\boxed{
R=\left\lceil
16A^3\log\left(\frac{512A^5}{z^4}\right)
\right\rceil+2.
}
\tag{18}
\]

Equation (10) gives $E_R\leq z^4$. Equations (13), (15), and (16), with $C_R\leq C_n$, imply

\[
\|B_f(q)\|_0^2
\leq2^{12}R^3C_n+\frac{2C_n}{z}+1024z^5,
\]

\[
\|\mathcal LB_f(q)\|_0^2
\leq\frac54C_nz+1024z^7.
\]

Therefore

\[
z^2\|B_f(q)\|_0^2+\|\mathcal LB_f(q)\|_0^2
\leq
C_nz\left(\frac{13}{4}+4096zR^3\right)+2048z^7.
\tag{19}
\]

If $zR^3\leq2^{-12}$, then $zL_0\leq1$ as required. For sufficiently small $z$, (9), (17), and (19) yield the explicit simpler estimates

\[
(J,B_f(q))_0\geq\frac n{32},
\qquad
z^2\|B_f(q)\|_0^2+\|\mathcal LB_f(q)\|_0^2
\leq8nz.
\tag{20}
\]

All conditions in (20) hold on the stated domain $z\leq e^{-256}$. To see this without a numerical threshold search, put $L=\log(1/z)\geq256$. Equation (18) implies

\[
R\leq256z^{-1/4}L.
\]

Hence

\[
zR^3\leq2^{24}e^{-L/4}L^3.
\]

The right side decreases for $L>12$; at $L=256$ it is at most
$2^{48}e^{-64}<2^{-12}$.
Also $2048z^6\leq1$ and the overlap error in (17) is smaller than $n/32$ on this domain.

Finally, the exact resolvent variational inequality gives

\[
\widetilde G(z)
\geq
\frac{z|(J,B_f(q))_0|^2}
{z^2\|B_f(q)\|_0^2+\|\mathcal LB_f(q)\|_0^2}
\geq\frac{n}{8192}.
\]

Since $n\geq\log(1/z)/(12\log2)$, this proves (1).

## Scope and next target

The logarithm comes from retaining a number of separated auxiliary-spin scales proportional to $\log(1/z)$ while controlling their locality errors. It is a lower bound on the exact zero-momentum Abel response. It is not a claim that the true response is logarithmic.

The estimate can be inserted into the exact second-moment identities and the finite-momentum comparisons maintained elsewhere in the unit. Those consequences remain lower bounds; they do not determine the stationary two-point profile.

Improving the exponent would require a denser or more efficient charge family, sharper joint separation estimates, or a momentum-dependent construction. The present derivation supplies a fully quantitative first step, including explicit gap, density amplitude, range-moment, and trial-error bounds.

