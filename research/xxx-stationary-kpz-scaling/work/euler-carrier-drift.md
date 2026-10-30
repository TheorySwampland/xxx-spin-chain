# Euler drift of the boundary transformation

Date: 2026-10-29. Status: exact tracial Hilbert-space limit from the established residual range closure, not independently reviewed. No numerical calculation was performed.

Fix an auxiliary size $a=s+1/2$, and let $\Theta=\theta_{s,0}$. Define

\[
\chi_a=\frac{a^2-\frac14}{3},\qquad v_a=4\chi_a,
\qquad
W_N(f)=\frac1{\sqrt N}\sum_{x\in\mathbb Z}f(x/N)S_x^z.
\]

For every Schwartz test $f$ and every finite $T$,

\[
\boxed{
\lim_{N\to\infty}\sup_{|t|\leq T}
\left\|\Theta^{\lfloor Nt\rfloor}W_N(f)
-W_N\!\left(f(\,\cdot-v_at)\right)\right\|_{2,\tau}=0.
}
\tag{1}
\]

This is a strong $L^2$ Euler statement for the discrete auxiliary evolution, at fixed $a$. It does not concern a narrow support window for individual transformed operators. In particular, it is compatible with the [operator-locality obstruction](moving-current-gauge.md).

The proof uses the established fact that the residual current

\[
D_a=B_a^z-v_aS^z
\]

lies in the closure of $\operatorname{Ran}(I-\Theta)$ in zero-momentum susceptibility. A bounded exact corrector does not exist; approximate correctors suffice on the Euler scale. No rate uniform in $a$ is asserted.

## Fiber convention and continuity input

Use the anchored Pauli-word Fourier fibers from [the current-gauge construction](current-gauge-bound.md#translation-fiber), with spatial translation $\tau_m$ acting as multiplication by $e^{ikm}$. Write $q(k)=S^z(k)$, so $q(k)$ is independent of $k$ in the anchored identification and $\|q(k)\|=1/2$.

The transformation commutes with translations and induces a unitary $\Theta(k)$ in every fiber. Its exact spin exchange relation is

\[
\Theta(S_x^z)-S_x^z=B_{a,x+1}^z-B_{a,x}^z,
\]

and consequently

\[
\boxed{(\Theta(k)-I)q(k)=(e^{ik}-1)B_a(k).}
\tag{2}
\]

At fixed $a$, $B_a$ and the transform $\Theta A$ of every local density $A$ have exponential physical Hilbert–Schmidt tails. Their exact conditional-expectation range increments acquire only polynomial factors when passed to any momentum fiber. Hence their fiber vectors are continuous at $k=0$, with uniform convergence of the range expansion near zero.

Only continuity of $B_a(k)$, $A(k)$, and $\Theta(k)A(k)$ for a fixed local $A$ is needed below. The proof does not require operator-norm differentiability or norm continuity of the full family $\Theta(k)$.

The [residual spectrum theorem](residual-carrier-spectrum.md#the-invariant-projection-and-range-closure) proves

\[
\boxed{
D_a(0)=B_a(0)-v_aq(0)
\in\overline{\operatorname{Ran}(I-\Theta(0))}.
}
\tag{3}
\]

Because $I-\Theta(0)$ is bounded and local densities are dense in susceptibility, for every $\varepsilon>0$ there is a local density $A$ such that

\[
\|D_a(0)-(I-\Theta(0))A(0)\|\leq\varepsilon.
\tag{4}
\]

It can be chosen Hermitian and in the same spin-one component. Define the continuous fiber remainder

\[
R_A(k)=B_a(k)-v_aq(k)-(I-\Theta(k))A(k).
\tag{5}
\]

Then $\|R_A(0)\|\leq\varepsilon$ and $\|R_A(k)\|\leq\varepsilon+o_A(1)$ as $k\to0$.

## The approximate-corrector estimate

Put $U=\Theta(k)$, $\lambda=e^{iv_ak}$, and $d(k)=e^{ik}-1$. Equation (2) gives

\[
(U-\lambda)q
=d(k)\big[(I-U)A+R_A(k)\big]+c_a(k)q,
\]

\[
c_a(k)=1+v_a(e^{ik}-1)-e^{iv_ak},
\qquad |c_a(k)|\leq C_a k^2
\quad\text{near }0.
\tag{6}
\]

For a positive integer $m$, telescope

\[
U^mq-\lambda^mq
=\sum_{r=0}^{m-1}\lambda^{m-1-r}U^r(U-\lambda)q.
\]

The approximate-coboundary term satisfies the exact identity

\[
\begin{aligned}
&\sum_{r=0}^{m-1}\lambda^{m-1-r}U^r(I-U)A\\
&\quad=\lambda^{m-1}A-U^mA
 +(1-\lambda)\sum_{r=1}^{m-1}\lambda^{m-1-r}U^rA.
\end{aligned}
\tag{7}
\]

Unitary norms therefore give

\[
\boxed{
\begin{aligned}
\|U^mq-\lambda^mq\|
\leq{}&|d(k)|\left[
m\|R_A(k)\|+
\bigl(2+m|1-\lambda|\bigr)\|A(k)\|
\right]\\
&+m|c_a(k)|\|q\|.
\end{aligned}
}
\tag{8}
\]

The same norm bound holds for negative $m$ after replacing $m$ on the right by $|m|$. Indeed, the errors for $m$ and $-m$ have equal norms by multiplying with the appropriate unitary powers and scalar phases.

Take $k=p/N$ and $|m|\leq TN$. For every finite $P$,

\[
\limsup_{N\to\infty}
\sup_{\substack{|p|\leq P\\|m|\leq TN}}
\left\|\Theta(p/N)^mq-
e^{iv_apm/N}q\right\|
\leq TP\varepsilon.
\]

The corrector $A$ is fixed before taking $N\to\infty$. Sending $\varepsilon\to0$ proves the uniform fiber statement

\[
\boxed{
\lim_{N\to\infty}
\sup_{\substack{|p|\leq P\\|m|\leq TN}}
\left\|\Theta(p/N)^mq-
e^{iv_apm/N}q\right\|=0.
}
\tag{9}
\]

This argument uses no rate of convergence in the mean-ergodic theorem. A different approximate corrector may be chosen for each desired final error, after which its finite norm is absorbed by the factor $N^{-1}$ in (8).

## Passage to physical spin packets

Let

\[
\widehat f_N(k)=\frac1{\sqrt N}
\sum_xf(x/N)e^{ikx},\qquad -\pi\leq k\leq\pi.
\]

The packet has fiber vector $\widehat f_N(k)q$. Its total squared norm is

\[
\|W_N(f)\|_{2,\tau}^2
=\frac1{4N}\sum_x|f(x/N)|^2
\longrightarrow\frac14\int_{\mathbb R}|f(u)|^2\,du.
\tag{10}
\]

The Fourier weights concentrate uniformly on $k=O(N^{-1})$. One elementary bound sufficient here is

\[
\boxed{
\int_{|k|>P/N}|\widehat f_N(k)|^2\frac{dk}{2\pi}
\leq\frac{C}{P^2}\|f'\|_{L^2}^2.
}
\tag{11}
\]

To check (11), use $|k|\leq(\pi/2)|e^{ik}-1|$ on $[-\pi,\pi]$, discrete Parseval, and

\[
\frac1N\sum_x|f((x+1)/N)-f(x/N)|^2
\leq\frac1{N^2}\int|f'(u)|^2\,du.
\]

For each integer $m$, choose $\ell_m=\operatorname{round}(v_am)$. Equation (9) also holds with the phase $e^{ik\ell_m}$, since the additional phase error on $k=p/N$ is at most $|p|/(2N)$. On $|k|\leq P/N$, use (9); on its complement, use the unitary bound $\|\Theta(k)^mq-e^{ik\ell_m}q\|\leq1$ and (11). First let $N\to\infty$, then $P\to\infty$. This proves

\[
\boxed{
\lim_{N\to\infty}\sup_{|m|\leq TN}
\|\Theta^mW_N(f)-\tau_{\ell_m}W_N(f)\|_{2,\tau}=0.
}
\tag{12}
\]

Integer translation gives exactly

\[
\tau_{\ell_m}W_N(f)
=W_N\!\left(f(\,\cdot-\ell_m/N)\right).
\]

For $m=\lfloor Nt\rfloor$, $\ell_m/N\to v_at$ uniformly on bounded $t$ intervals. Smoothness of $f$ and the tracial packet norm then give (1). At $a=1$, $v_a=1$ and $\Theta=\tau_1$, so the statement reduces to exact lattice translation plus the rounding of $Nt$.

## Euler two-point phase and spatial sign

The same fiber limit identifies the physical spin correlation of the discrete flow. Let

\[
p_{N,t}(j)=4\tau\!\left(\Theta^{\lfloor Nt\rfloor}(S_0^z)S_j^z\right).
\]

Then its Fourier transform at momentum $p/N$ converges to $e^{iv_apt}$, uniformly on compact $(p,t)$ sets. The absolute value of that Fourier transform is at most one. Fourier testing therefore gives

\[
\boxed{
\sum_jp_{N,t}(j)\varphi(j/N)
\longrightarrow\varphi(v_at),
\qquad\varphi\in\mathcal S(\mathbb R).
}
\tag{13}
\]

The convergence is uniform for bounded $t$ intervals. This is a statement about a possibly signed correlation distribution; nonnegativity is not assumed.

With the alternate convention

\[
C_a(x,m)=\tau(\Theta^m(S_x^z)S_0^z),
\]

the profile is reflected, and its Euler location is $x/N=-v_at$. The positive packet translation in (1) and negative location in this convention describe the same exact lattice shift.

## Uniformity under physical time evolution

The original Hamiltonian dynamics $\alpha_s$ commutes with $\Theta$ and with translations, and is a tracial $L^2$ isometry. Consequently the error in (12) is unchanged after applying any physical time:

\[
\begin{aligned}
&\|\Theta^m\alpha_s(W_N(f))-
\tau_{\ell_m}\alpha_s(W_N(f))\|_{2,\tau}\\
&\qquad=\|\Theta^mW_N(f)-\tau_{\ell_m}W_N(f)\|_{2,\tau}.
\end{aligned}
\tag{14}
\]

Thus (1), with both packets evolved by $\alpha_s$, holds uniformly over all $s\in\mathbb R$, including arbitrary $N$-dependent physical times. This transports a spatial reconstruction once established; it does not provide a Hamiltonian-time hydrodynamic limit by itself.

## Scope

The theorem fixes the auxiliary Euler speed and proves strong packet transport from the exact current and residual range closure. It does not claim pointwise operator translation, a rate uniform in auxiliary size, a diffusive width about the Euler ray, or a physical-time KPZ profile. The complementary [cut-carrier reconstruction](cut-carrier-reconstruction.md) uses the variance of the accumulated carrier current to compare that current with a coarse physical spin block.
