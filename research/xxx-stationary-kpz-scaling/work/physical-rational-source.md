# Physical rational source

Date: 2026-11-15. Status: endpoint identification derived from an adopted published finite-temperature master equation, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ profile is not evaluated here.

Taking [Sakai, arXiv:cond-mat/0703319v4, Theorem 1 and equation (3.17)](https://arxiv.org/html/cond-mat/0703319v4) as the exact finite-temperature input, the normally convergent compact rational series is the physical XXX longitudinal source at every fixed real time and positive lattice separation. The proof extends the determinant-alternant bound before taking either endpoint limit. It uses neither an exchange with a finite-Trotter expansion nor a hypothetical equality of all time jets.

The independent ingredients are the [uniform auxiliary control](high-temperature-auxiliary-control.md), the physical high-temperature branch and annular contour argument recorded in [the thermal branch note](thermal-annulus-branch.md), and the [rational coefficient bound](rational-series-convergence.md). The finite-temperature identity itself remains an adopted external theorem; this note does not reprove its quantum inverse-scattering construction.

## Exact fixed-time statement

Let $Q_n^{\rm rat}(\kappa;m,t)$ be the compact-contour coefficients defined in [the convergence note](rational-series-convergence.md), and put

\[
\mathcal Q_\kappa^{\rm rat}(m,t)
=\sum_{n=0}^{\infty}Q_n^{\rm rat}(\kappa;m,t),
\qquad
q_2^{\rm rat}(m,t)=
\left.\partial_\kappa^2\mathcal Q_\kappa^{\rm rat}(m,t)\right|_{\kappa=1}.
\tag{1}
\]

The sum and derivative are already well-defined by normal convergence. With the exact Hamiltonian, trace and time convention of the input,

\[
\boxed{
4C(m,t)=2\big[q_2^{\rm rat}(m+1,t)-2q_2^{\rm rat}(m,t)
+q_2^{\rm rat}(m-1,t)\big]-1,
\qquad m\geq1,
}
\tag{2}
\]

for every fixed real $t$. The thermodynamic limit defining $C$ precedes all long-time statements. No limit $t\to\infty$ is taken in the proof below.

The additive constant and the counting convention in (2) are those in Sakai's source identity. In particular, this is not a claim that the entire generating function equals an independently defined two-time full-counting-statistics law.

## Physical regularization

Use the massless approach to the isotropic point,

\[
\eta=-i\gamma,\qquad \Delta=\cos\gamma,
\qquad 0<\gamma<\gamma_0,
\tag{3}
\]

with generic $\gamma$ and sufficiently small fixed $\gamma_0$. Keep one fixed physical field $h_*>0$ while sending the inverse temperature $\beta=1/T$ to zero. This fits the printed regime of the rigorous high-temperature quantum-transfer-matrix result [Göhmann–Goomanee–Kozlowski–Suzuki, arXiv:1811.12020v2, Theorems 5.4 and 6.1](https://arxiv.org/html/1811.12020v2). No extension of that result outside its stated massless regime, and no uniform field-zero theorem, is required.

At $J=1/4$, the Hamiltonian governing longitudinal dynamics is

\[
H_\gamma=\sum_x\big(S_x^xS_{x+1}^x+S_x^yS_{x+1}^y
+\cos\gamma\,S_x^zS_{x+1}^z\big).
\tag{4}
\]

Sakai's scalar bond shift has no effect on either normalized Gibbs expectations or Heisenberg evolution. The Zeeman term $-h_*\sum_xS_x^z$ commutes with every longitudinal spin and with $H_\gamma$, so it does not change its time evolution. The finite-temperature state includes this field; its high-temperature limit $\beta\downarrow0$ is nevertheless the full product trace, not a fixed-magnetization sector.

The order used below is

\[
\text{thermodynamic limit at fixed }(\beta,\gamma) ;
\quad \beta\downarrow0\text{ at fixed }\gamma ;
\quad \gamma\downarrow0\ ;
\tag{5}
\]

with $m,t$ fixed throughout. The physical high-temperature threshold may depend on $\gamma$. The sequential limit (5) does not require a uniform threshold for identifying the physical branch.

## Finite-temperature compact coefficient

Write

\[
s_\eta(u)=\frac{\sinh(\eta u)}{\eta},
\qquad c_\eta=s_\eta(1),
\qquad
E_\eta(w)=\frac{c_\eta^2}{2s_\eta(w)s_\eta(w-1)},
\qquad
h_\eta(w)=\frac{s_\eta(w)}{s_\eta(w-1)}.
\tag{6}
\]

These have continuous limits at $\eta=0$. Scale both spectral variables of the auxiliary function by $\eta$ and set

\[
g_{\beta,\eta}(w,q)=\eta G_{\beta,\eta}(\eta w,\eta q),
\qquad
p_{\beta,\eta}(w)=\frac1{1+\mathfrak a_{\beta,\eta}(\eta w)}.
\tag{7}
\]

The auxiliary-control result supplies constants independent of sufficiently small $\beta$ and $|\eta|$ such that, on $|w|=c=1/4$ and $|q|\leq R_0=1/8$,

\[
|p_{\beta,\eta}(w)|\leq C,
\qquad
\sup|g_{\beta,\eta}(w,q)|\leq C,
\tag{8}
\]

with $g_{\beta,\eta}$ holomorphic in $q$ on this disk. Moreover,

\[
p_{\beta,\eta}\longrightarrow\frac12,
\qquad
g_{\beta,\eta}\longrightarrow g_{0,\eta}
\quad(\beta\downarrow0)
\tag{9}
\]

uniformly there, and

\[
g_{0,\eta}(w,q)=\eta\left[
-\coth\big(\eta(w-q)\big)
+\frac12\coth\big(\eta(w-q-1)\big)
+\frac12\coth\big(\eta(w-q+1)\big)
\right]
\longrightarrow\frac1{(w-q)((w-q)^2-1)}
\tag{10}
\]

as $\eta\to0$. The field contribution in $\log\mathfrak a$ is $-\beta h_*$ and vanishes in (9).

The same result, with the physical branch identification, excludes zeros of $1+\mathfrak a$ in the annulus between the compact circle and the canonical strip. The physical $G$ has no first-variable singularity there. Its possible source pole lies inside the small source disk. Hence the canonical contour in Sakai's formula can be contracted coefficientwise to $|w|=c$.

For the massless path, the original contour has ends at real spectral infinity. The auxiliary equation gives $G(\lambda,\eta q)=O(e^{-2|\operatorname{Re}\lambda|})$ there at fixed $\eta$. As one spectral variable tends to an end, its first-determinant row is $O(e^{-|\operatorname{Re}\lambda|})$, and every other row acquires the same factor from one denominator. Thus that determinant contributes $O(e^{-n|\operatorname{Re}\lambda|})$. The preceding rational-hyperbolic product contributes the inverse exponential, while the second determinant still contributes the decay of its $G$ row. The complete coefficient is $O(e^{-2|\operatorname{Re}\lambda|})$. Sequential contour compactification therefore has no contribution from the ends. No estimate of a simultaneous infinite-order limit is used in this contour step.

After scaling, the finite-temperature coefficient is obtained from the rational one by these replacements:

* Every linear difference $u$ in a hyperbolic ratio becomes $s_\eta(u)$.
* The kernel $\mathfrak t(u,v)$ becomes $c_\eta/[s_\eta(u-v)s_\eta(u-v+1)]$.
* The function $g(w-q)$ becomes $g_{\beta,\eta}(w,q)$.
* Each factor $1/2$ in the row measure becomes $p_{\beta,\eta}(w)$.
* The phase uses $E_\eta$ and $h_\eta$ from (6).

The spectral differentials and the two scaled determinants cancel their powers of $\eta$ exactly. In particular there is no vanishing or diverging overall normalization left over in the isotropic limit.

## The source alternant survives finite temperature

The key point is explicit in Sakai's equation (4.24): a shifted source column contains $G(\omega,\zeta-\eta)$ times a scalar product depending on that column, and no additional row-dependent deformation of $G$. Thus for sources

\[
z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),
\qquad q=(a,b),\qquad n=\ell+r,
\]

the same algebra as at infinite temperature gives

\[
\begin{aligned}
P_\eta(w,z)\det R_{\beta,\eta,\kappa}(w,z)
={}&\kappa^r(-1)^{\ell r}
\frac{
\prod_{j,i}s_\eta(w_j-a_i-1)
\prod_{j,k}s_\eta(w_j-b_k)
}{
\prod_{i,i'}s_\eta(a_i-a_{i'}-1)
\prod_{k,k'}s_\eta(b_k-b_{k'}-1)
\prod_{i,k}s_\eta(b_k-a_i)^2
}\\
&\hspace{15mm}\times\det[g_{\beta,\eta}(w_j,q_k)].
\end{aligned}
\tag{11}
\]

The first two products in the numerator have $j=1,\ldots,n$ and run respectively over the $\ell$ and $r$ source families. Equation (11) retains the complete finite-temperature spin source. The occupation factors depend only on the $w$ variables and do not affect its source alternation.

The determinant in (11) is divisible holomorphically by the ordinary Vandermonde $\Delta(a,b)$. This uses only the source analyticity in (8), not the explicit infinite-temperature kernel. Expanding the first determinant by row choices likewise retains its factor $\Delta(a)\Delta(b)$. On a fixed compact difference set,

\[
\frac{s_\eta(u)}u
\]

and its reciprocal are uniformly bounded for sufficiently small $|\eta|$, including $u=0$ by continuation. Hence replacing mixed denominators $b-a$ by $s_\eta(b-a)$ changes the estimates by at most $C^{n^2}$; it does not change their small-source-radius degree.

The integrated mixed-source collision cancellation also survives. The fused energy and momentum factors at $u,u+1$ have no pole at $u=0$, while the normalized determinant alternant is holomorphic there. Consequently source circles of two fixed radii can be chosen independently of integration order, exactly as in [the source-contour proof](rational-source-contour.md).

## Uniform summation before the endpoint

Choose the source radii $|a|=\varepsilon$, $|b|=\varepsilon/2$ with one fixed sufficiently small $\varepsilon$. Let $Q_n^{\beta,\eta}$ denote the compact finite-temperature coefficient. The proof of the rational convergence theorem applies to (11) using (8). It gives

\[
\boxed{
|Q_n^{\beta,\eta}(\kappa;m,t)|
\leq
\left(\frac32\right)^m
\frac{n^n}{(n!)^2}
\left[C_1e^{C_2|t|/\varepsilon}
\left(\frac{C_1}{\varepsilon}\right)^m\right]^n
\left(C_0\varepsilon^{1/4}\right)^{n^2}.
}
\tag{12}
\]

The constants are uniform for sufficiently small $\beta$, sufficiently small $|\eta|$, $|\kappa-1|\leq1/2$, and all $n$. The row weights (8) cost only $C^n$. Divided differences for the second determinant use its uniform analytic bound; the first-determinant row products cost at most $C^{n^2}$. After both alternants and the contour lengths are included, the remaining source power is still

\[
\varepsilon^{\ell^2+r^2-\ell r},
\qquad
\ell^2+r^2-\ell r\geq\frac{n^2}{4}.
\tag{13}
\]

The phase estimate is uniform because (6) has simple source poles with bounded residues for small $|\eta|$. This accounts for every factor in (12).

Fix $\varepsilon$ so that $C_0\varepsilon^{1/4}<1$. The majorant is summable uniformly on compact time sets and on a counting neighborhood. Dominated convergence and Cauchy's formula therefore justify both endpoint passages and the second counting derivative:

\[
\lim_{\gamma\downarrow0}\lim_{\beta\downarrow0}
\left.\partial_\kappa^2\sum_{n\geq0}Q_n^{\beta,-i\gamma}(\kappa;m,t)
\right|_{\kappa=1}
=q_2^{\rm rat}(m,t).
\tag{14}
\]

At each fixed generic $\gamma$, the inner limit is taken within the physical high-temperature branch. Its threshold may depend on $\gamma$; the uniform coefficient majorant applies once that threshold and the auxiliary-control threshold are both met. The outer limit can be taken along generic $\gamma\downarrow0$, which is enough for the continuous isotropic limit.

This is the step that the endpoint coefficient bound alone did not provide. The majorant is established before $\beta\downarrow0$, with the actual finite-temperature occupation and source kernel retained. Thus no integration-order mass can escape at that endpoint.

## Passing the physical correlation to the endpoint

Write $F_{\beta,\gamma}(m,t)$ for the Pauli correlation in the infinite-volume Gibbs state of $H_\gamma-h_*S^z_{\rm tot}$, and $m_{\beta,\gamma}=\omega_{\beta,\gamma,h_*}(\sigma^z_0)$. Sakai's adopted finite-temperature identity gives

\[
F_{\beta,\gamma}(m,t)
=2\Delta_m\left.\partial_\kappa^2
\sum_{n\geq0}Q_n^{\beta,-i\gamma}(\kappa;m,t)\right|_{\kappa=1}
+2m_{\beta,\gamma}-1.
\tag{15}
\]

At fixed $\gamma,m,t$, high-temperature local Gibbs continuity gives

\[
F_{\beta,\gamma}(m,t)\longrightarrow
\tau\big(\sigma^z_0\alpha_t^\gamma(\sigma^z_m)\big),
\qquad m_{\beta,\gamma}\longrightarrow0.
\tag{16}
\]

There is a short uniform proof of the required local-state continuity. On a periodic chain of length $L$, let $\rho_{\beta,L}$ be the Gibbs density of $K_L=H_{\gamma,L}-h_*S^z_{\rm tot}$ and let $\tau_L$ denote the normalized trace state. Jensen's inequality gives

\[
D(\rho_{\beta,L}\Vert\tau_L)
=-\beta\rho_{\beta,L}(K_L)-\log\tau_L(e^{-\beta K_L})
\leq\beta[\tau_L(K_L)-\rho_{\beta,L}(K_L)]
\leq2\beta\|K_L\|\leq C\beta L.
\tag{17}
\]

Partition the ring into $k=\lfloor L/\ell\rfloor$ disjoint blocks of length $\ell$ and one remainder. Translation invariance makes the $k$ block restrictions identical; entropy subadditivity and nonnegativity of the remainder's relative entropy imply

\[
kD(\rho_{\beta,L}^{[1,\ell]}\Vert\tau_\ell)
\leq D(\rho_{\beta,L}\Vert\tau_L).
\]

After taking the thermodynamic limit, Pinsker's inequality therefore gives

\[
\|\rho_{\beta}^{[1,\ell]}-\tau_\ell\|_1
\leq C\sqrt{\beta\ell}.
\tag{18}
\]

The constant is uniform for small $\gamma$ and the fixed field. Approximate the evolved spin product by a fixed-interval observable using a uniform finite-range locality bound, apply (18), and finally remove that local approximation. Its error is bounded in every state. This proves (16) with the thermodynamic limit first and requires no additional cluster-expansion theorem.

Next, $\alpha_t^\gamma(\sigma^z_m)\to\alpha_t(\sigma^z_m)$ in norm for fixed $m,t$ as $\gamma\downarrow0$. To verify this without exchanging a volume and time limit, use a common finite interval and a uniform locality bound for $\cos\gamma$ near one. On the interval, the interaction difference is

\[
(\cos\gamma-1)\sum_xS_x^zS_{x+1}^z,
\]

and finite-dimensional Duhamel gives convergence. Then enlarge the interval to remove the common locality error. Traciality changes the order in (16) to the one in the input. Combining (14)–(16) proves (2).

## Contact and remaining profile problem

Set

\[
r^{\rm rat}(m,t)=q_2^{\rm rat}(m,t)-\frac{m(m-1)}4.
\]

For $m\geq1$, equation (2) is $4C(m,t)=2\Delta_m r^{\rm rat}(m,t)$. Reflection and the exact susceptibility sum rule then give, for every Schwartz function and every $\ell>0$,

\[
\boxed{
4\sum_xC(x,t)\varphi(x/\ell)
=\varphi(0)+2\sum_{m\geq1}\Delta_m r^{\rm rat}(m,t)
\big[\varphi(m/\ell)+\varphi(-m/\ell)-2\varphi(0)\big].
}
\tag{19}
\]

The spatial series converges at each fixed time because its coefficients are now identified with the physical correlations and inherit their locality tails. This does not exchange the spatial sum with the raw multiple-integral series, and it does not assume positivity or convergence of spatial moments.

The endpoint identity closes the physical-source gap for this direct route, relative to the adopted finite-temperature master equation and the linked auxiliary/branch results. It does not evaluate (19) at $\ell=at^{2/3}$. That remaining task is the collective long-time asymptotic of a normally convergent, source-preserving microscopic series, including its growing integration order and the pole trains described in [the rational pole-train note](rational-pole-train.md). No Prähofer–Spohn kernel, fixed scale $a$, or competing profile follows from the endpoint identification alone.
