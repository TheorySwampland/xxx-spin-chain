# A homogeneous source reversal with growing carrier and column number

Date: 2026-11-01. Status: exact all-carrier contact, complete two-column counting comparison, and quantitative early-column asymptotic; not independently reviewed. No numerical computation was performed.

For $N$ equal zero-rapidity spin-$s$ carriers, the first antisymmetric channel return is explicit:

\[
\boxed{
d_{a,N}:=\|P_-\mathcal E_{a,N}K^z\|_2^2
=\frac{1-t_a^N-N(1-t_a)b_a^{N-1}}8,
}
\tag{1}
\]

where $a=s+1/2$, $K=\sum_iS_i$, $P_-$ is antisymmetrization under carrier reversal, $b_a=-1/3+1/(3a^2)$, and $t_a=1-4/(3a^2)+1/(3a^4)$. This determines the complete two-column counting difference, not only its curvature. A source estimate from the adopted later attempt also gives a two-sided growing-column law: when $N=o(a^2)$ and $qN/a^2\to0$, the actual reversed-return norm satisfies

\[
\boxed{\|P_-\mathcal E_{a,N}^{q}K^z\|_2^2
=q^2d_{a,N}[1+O(qN/a^2)]\qquad(N\geq2).}
\tag{2}
\]

The fundamental case $a=1$ admits a separate exact answer for every $N,q$, including the subsequent decrease of the return. These results retain the coherent multiplicity effect from [the two-carrier calculation](two-carrier-source-coherence.md); they do not assume independent contacts or scalar dephasing.

## Homogeneous column and emitted spin

Use the normalized product trace on $N$ auxiliary spin-$s$ factors. Put $c=a^2-1/4$, $\chi_a=c/3$, and

\[
U_i=\frac{1/2+\sigma\cdot S_i}{a},\qquad
V_N=U_N\cdots U_1,
\qquad
\mathcal E_{a,N}(X)
=\operatorname{tr}_{1/2}[V_N^*(I\otimes X)V_N].
\tag{3}
\]

Let $\Pi$ reverse the auxiliary order. Every local gate is Hermitian, so

\[
\mathcal E_{a,N}^*=\Pi\mathcal E_{a,N}\Pi,
\qquad \Pi K=K,
\qquad P_-=(I-\Pi)/2.
\tag{4}
\]

The emitted physical Pauli spin is

\[
\mathcal R_N^\alpha
=\operatorname{tr}_{1/2}[V_N^*(\sigma^\alpha\otimes I)V_N]
=2(I-\mathcal E_{a,N})K^\alpha,
\tag{5}
\]

where the last equality is exact total-spin conservation.

Define the single-carrier vector matrix and vector source by

\[
(M_i)^{\alpha\beta}
=\left(1-\frac{2c}{a^2}\right)\delta_{\alpha\beta}
+\frac{\{S_i^\alpha,S_i^\beta\}}{a^2},
\qquad v_i^\alpha=\frac{2S_i^\alpha}{a^2}.
\tag{6}
\]

The finite Pauli expansion gives the exact matrix-product source

\[
\boxed{
\mathcal R_N=\sum_{j=1}^{N}M_1\cdots M_{j-1}v_j.
}
\tag{7}
\]

Each $M_i$ has local auxiliary ranks zero and two, while $v_i$ has rank one. Also

\[
\operatorname{tr}_s M_i=b_aI_3,
\qquad \|v_i^\alpha\|_2^2=1-t_a=\frac{4\chi_a}{a^4}.
\tag{8}
\]

The complete paired vector contraction has factor $t_a$; equivalently physical Pauli norm preservation subtracts the source norm in (8). Summing the orthogonal marked-site terms in (7) gives the established exact norm

\[
\boxed{\|\mathcal R_N^\alpha\|_2^2=1-t_a^N.}
\tag{9}
\]

One may also read (9) from [the physical source calculation](current-weight-source-lift.md#composite-physical-channel). It is an exact full-source identity, not a norm of its one-spin projection.

## Exact reversed-source overlap

Reversal changes (7) into

\[
\Pi\mathcal R_N=\sum_{j=1}^{N}M_N\cdots M_{j+1}v_j.
\]

In the overlap with the original source, terms with different marked sites vanish: one factor then has local rank one at a site where the other has only ranks zero and two. When the marked site agrees, the two unmarked matrix products occupy disjoint prefix and suffix sets. Every such factor averages independently to $b_aI_3$. The marked vector contributes the norm in (8). Therefore

\[
\boxed{
\langle\Pi\mathcal R_N^\alpha,\mathcal R_N^\alpha\rangle
=N(1-t_a)b_a^{N-1}.
}
\tag{10}
\]

This calculation keeps the signed reversal contraction rather than replacing it by the source norm. From (5), $P_-\mathcal E_{a,N}K=-P_-\mathcal R_N/2$. Combining (9)–(10) proves (1). For $N=2$ it reduces to the previously evaluated coefficient $c^2(4c-1)/(9a^8)$.

For $N\geq2$, this coefficient is uniformly comparable to the total emission probability. If $a>1$, then

\[
\frac{t_a}{|b_a|}=3-a^{-2}\geq2,
\]

\[
\frac{N(1-t_a)|b_a|^{N-1}}{1-t_a^N}
\leq\left(\frac{|b_a|}{t_a}\right)^{N-1}\leq\frac12.
\]

The fundamental value $a=1$ is checked directly from (1). Hence

\[
\boxed{
\frac{1-t_a^N}{16}\leq d_{a,N}
\leq\frac{3(1-t_a^N)}{16},\qquad N\geq2.
}
\tag{11}
\]

Since $a^{-2}\leq1-t_a\leq4/(3a^2)$, this implies

\[
d_{a,N}\asymp\min\{N/a^2,1\}
\quad(N\geq2),
\tag{12}
\]

with absolute constants. There is no antisymmetric sector when $N=1$, and $d_{a,1}=0$ exactly.

## Normality of the column coefficients

The complete two-column counting law requires one further integrable identity. Expand

\[
V_N=I\otimes A_0+\sum_\alpha\sigma^\alpha\otimes A_\alpha.
\tag{13}
\]

Each of the four auxiliary coefficient matrices is normal. This follows from a finite crossing calculation and the same-twist RTT relation, as follows.

Introduce the unnormalized fundamental monodromy

\[
L_j(u)=\frac12+iu+\sigma\cdot S_j,
\qquad T(u)=L_N(u)\cdots L_1(u),
\qquad t_g(u)=\operatorname{tr}_{1/2}[gT(u)].
\]

For $g=I$ or one Pauli matrix, the rational physical $R$ matrix commutes with $g\otimes g$. The RLL relation therefore gives $[t_g(u),t_g(v)]=0$ for complex $u,v$; it is a polynomial identity. Fundamental crossing is directly

\[
\sigma^yL_j(u+i)^{t_p}\sigma^y=-L_j(u)^*
\qquad(u\in\mathbb R).
\tag{14}
\]

Coefficients at different auxiliary sites commute, so physical transposition reverses their product. Taking the physical trace and using $(\sigma^y g^*\sigma^y)^t=g$ for $g=I$, and $-g$ for a Pauli matrix, gives

\[
\boxed{
t_I(u)^*=(-1)^Nt_I(u+i),\qquad
t_{\sigma^\alpha}(u)^*=(-1)^{N+1}t_{\sigma^\alpha}(u+i).
}
\tag{15}
\]

Commutation of the corresponding same-twist transfer family implies normality. At $u=0$, the matrices in (13) are these transfers divided by the real scalar $a^N$, so

\[
\boxed{[A_\mu,A_\mu^*]=0\qquad(\mu=0,x,y,z).}
\tag{16}
\]

This does not say that different Pauli coefficients commute, or that their completely positive channel is normal. The two-carrier channel is already an explicit counterexample to that latter inference.

## Complete two-column counting comparison

Let $g_\eta=e^{2i\eta K^z}$. The auxiliary retention operator for the physical $z$ component is

\[
\mathcal B_z
=\operatorname{tr}_{1/2}[V_N^*\sigma^zV_N\sigma^z]
=I-2(A_x^*A_x+A_y^*A_y).
\tag{17}
\]

At homogeneous zero rapidity, $\Pi A_\mu\Pi=A_\mu^*$. By (16), $\Pi\mathcal B_z=\mathcal B_z$. The exact endpoint-twist identity, followed by expanding $e^{i\eta\sigma^z}$, gives

\[
\boxed{
\mathcal E_{a,N}(g_\eta^*)
=g_\eta^*\left[
\cos^2\eta\,I+\sin^2\eta\,\mathcal B_z
+i\sin\eta\cos\eta\,\mathcal R_N^z
\right].
}
\tag{18}
\]

The first two terms are reversal even, so their full contribution disappears under $P_-$. Left multiplication by $g_\eta^*$ is unitary and commutes with reversal. Hence

\[
\boxed{
\|P_-\mathcal E_{a,N}(g_\eta^*)\|_2^2
=d_{a,N}\sin^2(2\eta).
}
\tag{19}
\]

As in [the two-carrier reflection identity](two-carrier-source-coherence.md#reflection-identity-for-the-complete-counting-field), compare two same-orientation columns with a reversed first column and fixed second column. Their complete echoes are

\[
\chi_{\rm same}=\langle g_\eta^*,\mathcal E_{a,N}^2g_\eta^*\rangle,
\qquad
\chi_{\rm opp}=\langle g_\eta^*,\mathcal E_{a,N}^*\mathcal E_{a,N}g_\eta^*\rangle.
\]

Equations (4) and (19) yield, for every $N$,

\[
\boxed{
\chi_{\rm same}(\eta)-\chi_{\rm opp}(\eta)
=d_{a,N}[\cos(4\eta)-1].
}
\tag{20}
\]

Thus the exact transferred-charge laws differ by

\[
\boxed{
\mathsf P_{\rm same}-\mathsf P_{\rm opp}
=\frac{d_{a,N}}2(\delta_4+\delta_{-4}-2\delta_0).
}
\tag{21}
\]

This is a convex-order increase, with curvature difference $16d_{a,N}$ and source-Casimir difference $12d_{a,N}$. It extends the complete finite-field comparison to arbitrarily many homogeneous carriers. The normality calculation is what excludes an additional reversal-odd retention term in (18); source-curvature information alone would not establish (20).

The coefficient has explicit simultaneous limits:

\[
\boxed{
d_{a,N}
=\frac{N}{6a^2}\left[1-\left(-\frac13\right)^{N-1}\right]
+O(N^2/a^4)
\quad\text{when }N=o(a^2),
}
\tag{22}
\]

\[
\boxed{
N/a^2\to u\in(0,\infty)
\quad\Longrightarrow\quad
d_{a,N}\to\frac{1-e^{-4u/3}}8,
}
\tag{23}
\]

as $a\to\infty$. If $N/a^2\to\infty$, the limit is $1/8$. In particular the coherent contact does not vanish uniformly in carrier number even though it is $O(a^{-2})$ at each fixed $N$.

## A two-sided growing-column estimate

For $q\geq1$ define the actual return

\[
d_{a,N}(q)=\|P_-\mathcal E_{a,N}^{q}K^z\|_2^2.
\tag{24}
\]

Use as an adopted input [the later Pauli-weight estimate, equation (3)](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/pauli-weight-absorption.md): in the present notation,

\[
\boxed{
\|(\mathcal E_{a,N}-I)\mathcal R_N^z\|_2
\leq C N^{3/2}a^{-3}.
}
\tag{25}
\]

Its constant is absolute, and it has no restriction $N\leq a$. This is the stronger collective-spin filtration estimate from that authoritative prior attempt, rather than the older $N^{5/2}a^{-3}$ local-rank bound. Its proof is not repeated here.

Telescoping (5) gives

\[
P_-\mathcal E_{a,N}^{q}K^z
=-\frac12\sum_{r=0}^{q-1}P_-\mathcal E_{a,N}^{r}\mathcal R_N^z.
\]

Subtract $qP_-\mathcal E_{a,N}K^z=-qP_-\mathcal R_N^z/2$. Channel contractivity and one more telescoping sum give

\[
\left\|P_-\mathcal E_{a,N}^{q}K^z
-qP_-\mathcal E_{a,N}K^z\right\|_2
\leq\frac{q(q-1)}4
\|(\mathcal E_{a,N}-I)\mathcal R_N^z\|_2.
\]

Therefore

\[
\boxed{
\left|\sqrt{d_{a,N}(q)}-q\sqrt{d_{a,N}}\right|
\leq Cq(q-1)N^{3/2}a^{-3}.
}
\tag{26}
\]

This bounds the error on both sides and controls the actual coherent vector before its squared norm. Combining (11)–(12) with (26) proves (2) whenever $N\geq2$, $N=o(a^2)$, and $qN/a^2\to0$. In particular if also $N\to\infty$,

\[
\boxed{
d_{a,N}(q)\sim\frac{q^2N}{6a^2}.
}
\tag{27}
\]

Thus the early return is coherently quadratic in column number, not a sum of independent first-column contributions. The estimate allows $q\to\infty$, but does not extend through the scale $q\asymp a^2/N$ merely by repeating its leading term.

There are simple global caps. Channel contractivity gives $d_{a,N}(q)\leq N\chi_a$. The same/reflected $2q$-column comparison has Casimir difference $12d_{a,N}(q)$; the reflected Casimir is nonnegative and the two-measurement variance of $2q$ physical Pauli spins is at most $8q$. Hence

\[
\boxed{0\leq d_{a,N}(q)\leq\min\{N\chi_a,q/2\}.}
\tag{28}
\]

These caps do not identify the later return profile.

## Exact fundamental profile at every column number

At $a=1$, all local gates are swaps. The auxiliary channel is exactly the shift-register channel, and

\[
\mathcal E_{1,N}^{q}K^z
=\sum_{j=1}^{(N-q)_+}S_j^z.
\tag{29}
\]

Reversal changes the retained prefix into the corresponding suffix. Their overlap cancels, while the remaining independent spins have variance $1/4$. Consequently

\[
\boxed{
d_{1,N}(q)=
\begin{cases}
\min(q,N-q)/8,&0\leq q\leq N,\\
0,&q\geq N.
\end{cases}
}
\tag{30}
\]

This is a genuine growing-$N$, growing-$q$ answer. The return first increases linearly, reaches order $N$, and then vanishes after full absorption. Its first-column value alone would not reveal that profile.

The complete source is equally explicit:

\[
\mathcal E_{1,N}^{q}(g_\eta^*)
=(\cos\eta)^{\min(q,N)}
\exp\left(-2i\eta\sum_{j=1}^{(N-q)_+}S_j^z\right),
\]

\[
\boxed{
\chi_{\rm same}^{(2q)}(\eta)
=(\cos\eta)^{2\min(2q,N)},\qquad
\chi_{\rm opp}^{(q,q)}(\eta)
=(\cos\eta)^{2\min(q,N)}.
}
\tag{31}
\]

The same-orientation counting law is the reflected-half law plus an independent centered sum of $2[\min(2q,N)-\min(q,N)]$ Rademacher variables. Thus convex ordering also holds at every $q$ in this fundamental case. Its curvature difference gives (30) directly.

## Scope

The exact overlap (10), all-$N$ counting law (20), and two-sided estimate (26) quantify a retained multiplicity effect. Their proof uses the complete emitted source, fundamental crossing and RLL, and an explicitly adopted sharper source estimate. It does not replace the matrix-valued source evolution by scalar rank populations.

For large $a$ the regime $qN/a^2\ll1$ is controlled, and the fundamental case is solved at all $q$. The general homogeneous return at $q\asymp a^2N$, relevant to the spatial reconstruction scale, is not evaluated by these formulas. Nor can the homogeneous two-column comparison be inserted into an arbitrary mixed-orientation Hamiltonian network as a sum of independent convex spreads. Controlling those later coherent returns and relating them to the fundamental/calibrated scalar comparison remain open.
