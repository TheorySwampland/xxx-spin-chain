# Critical-chain uniqueness estimate

Date: 2026-10-30. Status: analytic endpoint bounds and a precise gap in a uniqueness route. This note does not prove or disprove uniqueness of the critical Ishimori chain, or convergence of finite chains to the selected flow. No numerical computation was performed.

## Result

The stationary critical chain lies outside the admissible class used by [Angelopoulos–Killip–Visan (AKV), Sections 4–5](https://arxiv.org/html/1807.08801). This is stronger than the failure of one moment estimate: their required weighted spacetime norm is almost surely infinite under critical independent-spin marginals.

There is nevertheless a useful improvement over a maximum-in-time Jacobian bound. Put

\[
a_j(t)=e^{h_j(t)}=\frac{2}{1+n_j(t)\cdot n_{j+1}(t)},
\qquad
A_N(T)=\int_{-T}^{T}\max_{|j|\leq N}a_j(t)\,dt.
\tag{1}
\]

For the stationary solution constructed in [the auxiliary-index note](sequential-ishimori-flow.md), and for any other stationary path law satisfying the assumptions below,

\[
\boxed{
A_N(T)\leq C_{\omega,T,\varepsilon}\,
N[\log(2+N)]^{2+\varepsilon}
\quad\text{almost surely, for every }\varepsilon>0.
}
\tag{2}
\]

Moreover, \(A_N(T)/(N\log(2+N))\) is bounded in probability, uniformly in \(N\). On the other hand,

\[
\boxed{
\frac{A_N(T)}{N^\sigma}\longrightarrow\infty
\quad\text{almost surely for every }\sigma<1,\ T>0.
}
\tag{3}
\]

Thus the available spacetime estimate is close to linear in the size of the index window, while the sublinear hypothesis in the cited proof is impossible at the critical stationary law. Neither assertion decides uniqueness.

## Assumption

Assume the paths are measurable, the spins at each fixed time are independent and uniform on \(S^2\), and for every fixed \(T<\infty\),

\[
\mathbb P\left(\sup_{|t|\leq T}a_j(t)>R\right)
\leq C_T R^{-1/2},\qquad R\geq1,
\tag{4}
\]

uniformly in \(j\). The selected chain has these properties by stationarity and its local energy-flux estimate. In particular, each \(a_j\) has an almost surely finite supremum on compact time intervals. No temporal independence or mixing is assumed here.

At each fixed time, the variables

\[
U_j=\frac{1+n_j\cdot n_{j+1}}2
\]

are independent uniform variables on \([0,1]\), even though adjacent bonds share a spin. Indeed, conditional on spins through \(n_j\), the next uniform spin makes \(U_j\) uniform independently of that past. Iteration handles every finite interval of bonds. Consequently,

\[
\mathbb P(a_j>R)=R^{-1},\qquad R\geq1.
\tag{5}
\]

Only the marginal upper bound in (5) is needed for (2); independence is used for the lower and exclusion results.

## Exclusion of the AKV class

AKV Definition 5.3 requires, for some \(p>q>1\),

\[
\int_{-T}^{T}\sum_j
\langle j\rangle^{-q}
(1+n_j(t)\cdot n_{j+1}(t))^{-p}\,dt<\infty.
\tag{6}
\]

Fix \(p>q>1\) and one time. For positive \(j\), the independent events

\[
a_j>\langle j\rangle^{q/p}
\]

have probabilities \(\langle j\rangle^{-q/p}\), whose sum diverges. The second Borel–Cantelli lemma gives infinitely many terms \(\langle j\rangle^{-q}a_j^p>1\). Hence

\[
\sum_j\langle j\rangle^{-q}a_j(t)^p=\infty
\quad\text{almost surely at every fixed time}.
\tag{7}
\]

Fubini now implies that, almost surely, the sum is infinite at almost every time in any nontrivial compact interval. Thus (6) is infinite. Taking a countable intersection over rational \(p>q>1\) also excludes the existence of any real pair satisfying (6): finiteness for a real pair would imply finiteness for a rational pair obtained by slightly decreasing \(p\) and increasing \(q\).

The same argument applies to AKV Definition 4.1 for the focusing Ablowitz–Ladik variable, since its Hasimoto relation is

\[
1+|\alpha_j|^2=a_j.
\tag{8}
\]

This does not contradict their theorem, which assumes positive inverse temperature. It also does not show that a different admissible class cannot give critical uniqueness.

## Spacetime maximum

Write \(d_N=2N+1\) and \(M_N(t)=\max_{|j|\leq N}a_j(t)\). From (5), the union bound gives

\[
\mathbb P(M_N(t)>r)\leq\min\{1,d_N/r\}.
\]

Therefore, for \(K\geq d_N\),

\[
\mathbb E\int_{-T}^{T}\min\{M_N(t),K\}\,dt
\leq2T d_N\left[1+\log\frac K{d_N}\right].
\tag{9}
\]

The excursion bound (4) separately gives

\[
\mathbb P\left(\sup_{|t|\leq T}M_N(t)>K\right)
\leq C_Td_NK^{-1/2}.
\tag{10}
\]

For an almost sure estimate, take \(N_m=2^m\) and \(K_m=N_m^2m^{2+\eta}\), with \(\eta>0\). The probabilities in (10) are summable in \(m\). Equation (9) is \(O_T(N_mm)\); Markov's inequality consequently yields

\[
\mathbb P\left(
\int_{-T}^{T}\min\{M_{N_m}(t),K_m\}\,dt
>N_mm^{2+\varepsilon}
\right)
\leq C_Tm^{-1-\varepsilon},
\tag{11}
\]

which is also summable. Borel–Cantelli removes both exceptional events for all sufficiently large \(m\). Monotonicity in \(N\), and a random constant covering the finitely many remaining windows, prove (2). Countable intersections first give the assertion for integer \(T\) and positive rational \(\varepsilon\), which imply the stated version.

For the bound in probability, take \(K=N^2r^2\), \(r\geq2\), in (9)–(10). After adjusting constants for small \(N\),

\[
\sup_{N\geq1}
\mathbb P\left(A_N(T)>rN\log(2+N)\right)
\leq C_T\frac{1+\log r}{r}.
\tag{12}
\]

The right side tends to zero as \(r\to\infty\). The analogous single-bond estimate, obtained by capping at \(K=x^2\), is

\[
\mathbb P\left(\int_{-T}^{T}a_j(t)\,dt>x\right)
\leq C_T\frac{1+\log x}{x},\qquad x\geq2.
\tag{13}
\]

To prove (3), fix \(\sigma<1\), \(c>0\), and a time. For sufficiently large \(N\), independence and (5) imply

\[
\mathbb P(M_N\leq cN^\sigma)
\leq\exp[-c^{-1}(2N+1)N^{-\sigma}].
\tag{14}
\]

These probabilities are summable. Taking a countable intersection over positive integer \(c\) gives \(M_N(t)/N^\sigma\to\infty\) almost surely at that time. Fubini supplies this assertion for almost every time on almost every path. Fatou's lemma then proves (3). The cases \(\sigma\leq0\) follow immediately from any fixed \(0<\sigma'<1\).

## Exact missing comparison estimate

The endpoint issue can be stated without committing to a particular proof of uniqueness. For two nonsingular spin solutions, write \(d_j=|n_j-\widetilde n_j|\leq2\). The inversion identity

\[
\left|\frac u{|u|^2}-\frac v{|v|^2}\right|
=\frac{|u-v|}{|u||v|}
\]

applied to \(u=n_j+n_{j+1}\), \(v=\widetilde n_j+\widetilde n_{j+1}\), yields a local Lipschitz comparison

\[
d_j(t)\leq\int_s^t L_j(r)
\bigl(d_{j-1}(r)+d_j(r)+d_{j+1}(r)\bigr)\,dr
\tag{15}
\]

when the initial sequences agree at time \(s\). One may take

\[
L_j=C_\xi\bigl(a_{j-1}+a_j+
\widetilde a_{j-1}+\widetilde a_j\bigr).
\]

Here \(C_\xi\) incorporates the time convention in the auxiliary-index equation. Define

\[
\mathcal A_N(s,T)=
\int_s^{s+T}\max_{|j|\leq N}L_j(r)\,dr.
\]

Iterating (15) exactly \(N\) times bounds every index in the resulting nearest-neighbor paths by \(N\). The ordered time integral and the at most \(3^N\) paths give

\[
\sup_{s\leq t\leq s+T}d_0(t)
\leq2\,\frac{[3\mathcal A_N(s,T)]^N}{N!}.
\tag{16}
\]

Thus \(\liminf_N\mathcal A_N(s,T)/N<1/(3e)\) is sufficient to prove equality at the origin on that interval. The same estimate at every translated origin and restarting time would establish uniqueness. For example, a suitable short-time condition would be

\[
\lim_{T\downarrow0}\liminf_{N\to\infty}
\frac{\mathcal A_N(s,T)}N=0.
\tag{17}
\]

The bounds (2) and (12) do not prove (17). AKV's sublinear bound would prove it, but (3) rules out that particular sufficient hypothesis at the critical stationary law. A geometric cancellation reducing the coefficient in (15), or a different uniqueness argument, remains possible.

## Temporal-uniformity caution

A generic linear bound on an integrated maximum, with no small-time control of its coefficient, is insufficient. The following deterministic example only concerns that inference; it is neither stationary nor an Ishimori solution.

For \(j\geq0\), set

\[
x_j(t)=
\begin{cases}
e^{-2^{-j}/t},&t>0,\\
0,&t\leq0,
\end{cases}
\qquad
b_j(t)=
\begin{cases}
2^{-j}t^{-2}e^{-2^{-j-1}/t},&t>0,\\
0,&t\leq0.
\end{cases}
\tag{18}
\]

Every coordinate and coefficient is smooth at zero, every coefficient is bounded on compact time intervals, and \(0\leq x_j\leq1\). Nevertheless,

\[
x_j'=b_jx_{j+1}
\tag{19}
\]

has both the displayed nonzero solution and the zero solution from zero initial data. Although

\[
\int_0^Tb_j(t)\,dt=2e^{-2^{-j-1}/T}\leq2,
\]

the relevant maximum satisfies

\[
\int_0^T\max_{0\leq j\leq N}b_j(t)\,dt
=\frac N2+O_T(1)
\quad\text{for every fixed }T>0.
\tag{20}
\]

For verification, consecutive coefficients cross at \(\tau_j=2^{-j-2}/\log2\). On each complete interval \([\tau_j,\tau_{j-1}]\), the maximum is \(b_j\), and its integral is exactly \(1/2\). The two incomplete end intervals give the bounded remainder in (20). The coefficient \(1/2\) persists for arbitrarily small \(T\), because activity at increasingly distant indices concentrates increasingly close to zero. This example is consistent with (16) and demonstrates why a proposed endpoint estimate must address short-time spatial uniformity.

## Remaining task

The selected critical stationary flow has stronger control than the crude maximum-in-time estimate suggests, but these estimates do not identify it as the unique solution determined by the same-cut spin sequence. They also do not identify every finite-volume subsequential limit with that flow. A new cancellation, a proof of a condition such as (17), or a direct factor or finite-volume argument is still required.
