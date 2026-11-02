# Spectral localization of a regular two-spin source

Date: 2026-11-01. Status: analytic product-harmonic localization estimate, not independently reviewed. No numerical computation was performed.

A smooth classical source supported away from the antipodal set need not quantize to an operator with an exact total-spin cutoff. It nevertheless has a quantitative small-total-spin tail. The bound below controls that tail on both the left and the right of the quantized operator, using the exact product-harmonic isometry. It permits an expansion for a smooth bounded bond Hamiltonian to be transferred to the actual harmonic-number Hamiltonian, with an error $O(a^{-3}\log a)$ at each fixed regularity cutoff.

## The source and its exact harmonic identification

Let $s=a-1/2$, $a\geq2$, and let $\mathcal Q_a$ be the product Stratonovich–Weyl isometry from retained spherical harmonics on $S^2\times S^2$ to operators on $V_s\otimes V_s$, with normalized trace. Write

\[
\Pi_a=1_{\ell_1,\ell_2\leq2a-1},\qquad
X_a(f)=\mathcal Q_a\Pi_af,
\qquad
\Lambda_i=-\Delta_{S_i^2},\quad
\|f\|_{H^r}=\|(1+\Lambda_1+\Lambda_2)^{r/2}f\|_2.
\tag{1}
\]

Let $m_i$ denote the coordinate vector of the $i$th unit sphere, and set

\[
u=|m_1+m_2|^2=2+2m_1\cdot m_2,
\qquad
K_a=\frac{(S_1+S_2)^2}{a^2}.
\tag{2}
\]

The spectrum of $K_a$ is $J(J+1)/a^2$, $0\leq J\leq2a-1$, and lies in $[0,4]$. Its left and right multiplication operators transported by $\mathcal Q_a$ are denoted $K_{a,+}$ and $K_{a,-}$ on $\operatorname{Ran}\Pi_a$.

For $0<\delta\leq1$, let $P_{a,\delta}=1_{K_a\leq\delta}$. The main bound is

\[
\boxed{
\|P_{a,\delta}X_a(f)\|_2+
\|X_a(f)P_{a,\delta}\|_2
\leq Ca^{-4}\delta^{-14}\|f\|_{H^4},
\quad
f\in C^\infty,\quad\operatorname{supp}f\subset\{u\geq2\delta\}.
}
\tag{3}
\]

The power $14$ is a deliberately loose explicit derivative cost. All norms in (3) are the actual product-trace or product-sphere norms from (1). The estimate does not assert support preservation by $\Pi_a$ or by $\mathcal Q_a$.

## A selfadjoint extension and its local expansion

Use the full product-sphere Hilbert space and define

\[
\boxed{
\mathcal A_{a,\pm}
=\Pi_aK_{a,\pm}\Pi_a+(I-\Pi_a)u(I-\Pi_a).
}
\tag{4}
\]

These operators are selfadjoint, have spectrum in $[0,4]$, and commute with $\Pi_a$. Their restriction to the retained subspace is exactly the quantum left or right Casimir. The complementary block is part of the definition; a differential approximation is not being used to define a new quantum Hamiltonian.

Put $\varepsilon=a^{-1}$, let $J_i=L_i-R_i$ be the exact rotation generator on the $i$th harmonic factor, and let $M_i=(L_i+R_i)/(2a)$ on its retained harmonics. The exact two-spin identities are

\[
K_{a,\pm}=B_a\pm\varepsilon T_a,
\]

\[
\begin{aligned}
B_a&=2(1-\varepsilon^2/4)+2M_1\cdot M_2
+\frac{\varepsilon^2}{2}J_1\cdot J_2,\\
T_a&=J_1\cdot M_2+M_1\cdot J_2.
\end{aligned}
\tag{5}
\]

On a harmonic edge $\ell-1\leftrightarrow\ell$, the coefficient of $M_i$ relative to coordinate multiplication is exactly

\[
\rho_{a,\ell}=\sqrt{1-\frac{\ell^2}{4a^2}}.
\tag{6}
\]

The top edge has coefficient zero. The Taylor remainder obeys

\[
\left|\rho_{a,\ell}-1+\frac{\ell^2}{8a^2}\right|
\leq C\frac{\ell^4}{a^4}
\quad(0\leq\ell\leq2a).
\]

The leading correction is the local differential operator

\[
M_{2,i}=-\frac1{16}\{\Lambda_i,m_i\}.
\tag{7}
\]

Indeed the two Laplacian eigenvalues adjacent to the edge have sum $2\ell^2$. Define

\[
\begin{aligned}
T&=J_1\cdot m_2+m_1\cdot J_2,\\
B_2&=-\tfrac12+2(M_{2,1}\cdot m_2+m_1\cdot M_{2,2})
+\tfrac12J_1\cdot J_2,\\
T_2&=J_1\cdot M_{2,2}+M_{2,1}\cdot J_2.
\end{aligned}
\tag{8}
\]

Their differential orders are respectively one, two, and three. Equations (5)–(7) yield the full-space estimates, for every fixed nonnegative integer $r$,

\[
\boxed{
\begin{aligned}
\|\mathcal A_{a,\pm}-u\|_{H^{r+1}\to H^r}&\leq C_r\varepsilon,\\
\mathcal A_{a,\pm}
&=u\pm\varepsilon T+\varepsilon^2B_2
\pm\varepsilon^3T_2+\mathcal R_{a,\pm},\\
\|\mathcal R_{a,\pm}\|_{H^{r+4}\to H^r}&\leq C_r\varepsilon^4.
\end{aligned}
}
\tag{9}
\]

Here is why the exact extension does not invalidate these weighted estimates. Every coordinate changes one local harmonic rank by one, and each $J_i$ preserves that rank. On the retained block, $|1-\rho_{a,\ell}|\leq C\ell/a$, and $\varepsilon^2\ell_1\ell_2\leq C\varepsilon(\ell_1+\ell_2)$. These prove the first bound in (9) there. The only additional matrix elements of $\mathcal A_{a,\pm}-u$ cross a cutoff edge, where an input or output rank is at least $2a-2$; their bounded coordinate coefficients obey the same weighted bound.

For the expansion through order three, use the fourth-order edge remainder in (6). On the omitted subspace and the cutoff edges, the difference from the displayed local polynomial also has rank at least $2a-O(1)$. Its term of differential order $j\leq4$, multiplied by $\varepsilon^j$, is bounded by $C\varepsilon^4(1+\ell_1+\ell_2)^4$. The finite rank bandwidth and the equivalence of the adjacent Sobolev weights then prove the last bound in (9). This argument gives estimates between Sobolev spaces; it does not claim operator-norm convergence of $\mathcal A_{a,\pm}$ to multiplication by $u$.

## Fourth-order localization by Duhamel expansion

Choose a fixed $\chi\in C_c^\infty(\mathbb R)$ with $0\leq\chi\leq1$, equal to one on $[0,1]$ and supported below $3/2$ on the positive half-line. Set $\chi_\delta(v)=\chi(v/\delta)$. For either sign in (9), write $\mathcal A=\mathcal A_{a,\pm}$ and $P=\mathcal A-u$.

Duhamel's identity is

\[
e^{it\mathcal A}
=e^{itu}+i\int_0^t e^{i(t-s)\mathcal A}P e^{isu}\,ds.
\tag{10}
\]

Iterate it four times, always retaining the exact unitary as the leftmost factor of the remainder. The four-insertion remainder is bounded on $H^4$ by

\[
C\varepsilon^4(1+|t|)^{14}\|f\|_{H^4}.
\tag{11}
\]

To see the stated exponent directly, multiplication by $e^{isu}$ has $H^j\to H^j$ norm at most $C_j(1+|s|)^j$. Each $P$ loses one Sobolev derivative with norm $C\varepsilon$, by the first line of (9). The four multiplication factors cost at most powers $4+3+2+1=10$ of $1+|t|$, and the four ordered time integrals cost four more. The exact leftmost propagator has norm one. Negative times have the same bound.

In the terms with fewer insertions, substitute the local expansion in (9) and keep total powers $\varepsilon^0,\ldots,\varepsilon^3$. All discarded terms also satisfy (11). This can be checked without using more than four derivatives: use the successive remainders after orders zero, one, two and three, whose losses are one, two, three and four derivatives and whose sizes are the corresponding powers of $\varepsilon$. Thus no product of higher-order local approximants is being estimated on $H^4$.

Every retained coefficient is local. Conjugating a differential operator of order $j$ by $e^{isu}$ gives a polynomial in $s$ of degree at most $j$, with local differential coefficients, because repeated commutation with the multiplication operator $u$ lowers differential order. The ordered time integrals therefore express each retained term as a finite sum

\[
e^{itu}t^q D_qf,
\tag{12}
\]

where $D_q$ is a local differential operator with smooth coefficients. Integrating (12) against the Fourier transform of $\chi_\delta$ replaces $e^{itu}t^q$ by a constant multiple of $\chi_\delta^{(q)}(u)$. Every such term vanishes for $\operatorname{supp}f\subset\{u\geq2\delta\}$, since derivatives of $f$ have the same support and all derivatives of $\chi_\delta$ vanish there. In particular, this cancellation occurs before the harmonic projection is applied.

The remaining Fourier integral satisfies

\[
\int_{\mathbb R}|\widehat\chi_\delta(t)|(1+|t|)^{14}\,dt
\leq C\delta^{-14}.
\]

Combining this with (11) proves

\[
\boxed{
\|\chi_\delta(\mathcal A_{a,\pm})f\|_2
\leq Ca^{-4}\delta^{-14}\|f\|_{H^4},
\quad\operatorname{supp}f\subset\{u\geq2\delta\}.
}
\tag{13}
\]

Finally $\Pi_a$ commutes with the exact extension. On its range, $1_{K_{a,\pm}\leq\delta}$ is dominated in spectral modulus by $\chi_\delta(K_{a,\pm})$. Hence

\[
\|1_{K_{a,\pm}\leq\delta}\Pi_af\|_2
\leq\|\Pi_a\chi_\delta(\mathcal A_{a,\pm})f\|_2
\leq\|\chi_\delta(\mathcal A_{a,\pm})f\|_2.
\]

The product-harmonic isometry identifies the two signs with left and right multiplication by $P_{a,\delta}$. This proves (3) for the actual quantum source $X_a(f)$.

## Transfer from a smooth bond to the actual Hamiltonian

The harmonic-number bond, up to an irrelevant scalar, is the exact spectral function

\[
h_a(v)=2\psi\!\left(a\sqrt{v+\frac1{4a^2}}+\frac12\right)-2\log a,
\qquad
h_a(K_a)=2H_J-2\gamma-2\log a.
\tag{14}
\]

Choose a fixed smooth $\vartheta$ equal to zero for $v\leq1/2$ and one for $v\geq1$, and define a bounded smooth extension

\[
h_{a,\delta}(v)
=\vartheta(v/\delta)h_a(v)
+[1-\vartheta(v/\delta)]h_a(\delta),
\qquad v\geq0,
\tag{15}
\]

extended constantly near negative $v$. It agrees with $h_a$ on $[\delta,4]$. For the usual regular expansion assume

\[
a^{-2}\leq\delta\leq1.
\tag{16}
\]

On this range its derivatives obey the customary gap bounds, for example $\|h_{a,\delta}^{(j)}\|_\infty\leq C_j\delta^{-j}$ for $j\geq1$. The difference $d_{a,\delta}=h_a-h_{a,\delta}$ is supported on quantum spectral values below $\delta$ and satisfies $\|d_{a,\delta}(K_a)\|_\infty\leq C\log(e+a)$.

Let

\[
\mathscr L_aX=-ia[h_a(K_a),X],
\qquad
\mathscr L_{a,\delta}X=-ia[h_{a,\delta}(K_a),X].
\]

Equation (3) gives the full-source estimate

\[
\boxed{
\|(\mathscr L_a-\mathscr L_{a,\delta})X_a(f)\|_2
\leq Ca^{-3}\log(e+a)\,\delta^{-14}\|f\|_{H^4},
\quad\operatorname{supp}f\subset\{u\geq2\delta\}.
}
\tag{17}
\]

Indeed each term of the commutator is bounded by $a\|d_{a,\delta}(K_a)\|_\infty$ times one of the two norms in (3). Thus (17) is $o(a^{-2})$ for fixed $\delta$ and fixed smooth $f$. Along a varying cutoff and source it remains $o(a^{-2})$ under the explicit sufficient condition

\[
\frac{\log(e+a)}{a}\,\delta^{-14}\|f\|_{H^4}\longrightarrow0.
\tag{18}
\]

The classical smooth Hamiltonian obtained from (15) by replacing $h_a$ with $\log v$ has exactly the actual logarithmic Hamiltonian vector field on $f$: the two coefficients agree on a neighborhood of its support. Equation (17) therefore transfers a fixed-cutoff smooth-bond expansion, including its $a^{-2}$ coefficient, to the actual quantum Hamiltonian acting on this source. It does not transfer estimates to arbitrary sources whose evolution enters the antipodal region, or give a propagation estimate for a growing chain. Those applications require control of the actual propagated source and of its cutoff and Sobolev norms.
