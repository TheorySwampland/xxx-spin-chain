# A quantitative growing-time comparison with the classical index chain

Date: 2026-11-01. Status: analytic finite-network semiclassical bound and a very slow hydrodynamic comparison window, not independently reviewed. No numerical computation was performed.

The local quantum cut chain can now be compared with the selected Ishimori chain while both the packet length and observation time grow. A sufficient, very conservative regime is

\[
\boxed{N\longrightarrow\infty,\qquad
N^{15}=o(\log\log\log a).}
\tag{1}
\]

In this regime their normalized spin-packet covariances agree at times $t=TN^{3/2}$, uniformly for $T$ in any fixed compact interval. The argument combines the uniform rapidity discretization with a finite auxiliary refactorization network and an explicit polynomial comparison for each fused vertex. It does not identify the resulting long-time classical profile, and it does not compare the fundamental physical Hamiltonian with the calibrated charge.

The iterated logarithm in (1) is a sufficient scale from deliberately coarse polynomial substitution estimates. It is not a physical crossover prediction or a sharp semiclassical time scale.

## Quantum and classical source

Use the [local quantum cut-chain realization](cut-rapidity-chain.md), with independent spin-$s$ factors, $a=s+1/2$, normalized spins $n_j=S_j/a$, and the accelerated group

\[
V_a(t)=\exp\!\left[-it\operatorname{ad}
\left(2a\sum_jH_{J_{j,j+1}}\right)\right].
\]

Its normalized packet is

\[
Z_{a,N}(f)=\frac1{\sqrt{\eta_aN}}
\sum_j f(j/N)n_j^z,
\qquad \eta_a=\frac{1-1/(4a^2)}3.
\tag{2}
\]

The selected classical unit-label Ishimori group is denoted $V_\infty(t)$, and $Z_{\infty,N}(f)=\sqrt{3/N}\sum_jf(j/N)n_j^z$ in its independent uniform sphere state. For every pair of Schwartz functions $f,g$ and every finite $T_0$ the conclusion is

\[
\boxed{
\sup_{|T|\leq T_0}
\left|
\tau\!\left[Z_{a,N}(f)^*V_a(TN^{3/2})Z_{a,N}(g)\right]
-\mathbb E\!\left[
\overline{Z_{\infty,N}(f)}V_\infty(TN^{3/2})Z_{\infty,N}(g)
\right]\right|\longrightarrow0
}
\tag{3}
\]

along every sequence satisfying (1). This is comparison of two actual spin sources, rather than comparison of counting spectra or generator norms.

## Exact rational action of one quantum vertex

Work on two independent spin-$s$ factors and write $n=S_1/a$, $m=S_2/a$,

\[
A=(n+m)^2,\qquad C=n\times m,\qquad
\mathcal M(X)=\frac12(AX+XA).
\]

The spectrum of $A$ lies in $[0,4]$. Let $R_{aa}$ have the convention of [the pair matrix law](stationary-pair-matrix-law.md), and set

\[
F_{a,h}=R_{aa}(-ah)R_{aa}(0)^\dagger,
\qquad 0<|h|\leq1.
\]

The following is an exact finite-matrix identity:

\[
\boxed{
F_{a,h}nF_{a,h}^\dagger
=n+(h^2+\mathcal M)^{-1}
\left[h^2(m-n)+2hC\right].
}
\tag{4}
\]

The second transformed spin is $n+m$ minus (4). The opposite vertex orientation replaces $h$ by $-h$.

To prove (4), split $S_1=(L+D)/2$, where $L=S_1+S_2$ and $D=S_1-S_2$. The total-spin-diagonal part $L$ is invariant, while $D$ connects only adjacent total-spin sectors. On the block from $J$ to $J+1$, put $r=J+1$. The vertex phase ratio is

\[
\frac{r-iah}{r+iah}
=\frac{r^2-a^2h^2-2iarh}{r^2+a^2h^2}.
\]

On that same block, $\mathcal M$ has eigenvalue $r^2/a^2$. Moreover $[A,n-m]=4iC/a$. Substitution proves (4) on both adjacent blocks, while both sides agree on the diagonal block. This also shows why replacing $\mathcal M$ by left multiplication by $A$ before taking the classical limit would be incorrect.

The inverse in (4) has the completely explicit representation

\[
\boxed{(h^2+\mathcal M)^{-1}Y
=\int_0^\infty e^{-h^2t}e^{-tA/2}Y e^{-tA/2}\,dt.}
\tag{5}
\]

In commuting unit-sphere variables, the identical expression gives the classical checked refactorization map

\[
n'=\frac{|n+m|^2n+h^2m+2h(n\times m)}{|n+m|^2+h^2},
\qquad m'=n+m-n'.
\tag{6}
\]

This is the near-identity orientation of the [two-sphere exchange](orientation-refactorization.md), with rapidity difference fixed by the convention in (4). Its sign is not an independently chosen classical clock.

## Polynomial approximation with an explicit cost

For a noncommutative polynomial let its coefficient norm mean the sum of the absolute values of its coefficients in ordered coordinate monomials. There is an absolute constant $C$ such that each coordinate in (4), and its classical counterpart in (6), is approximated by the same coordinate polynomial $Q_{h,\varepsilon}$ with

\[
\boxed{
\|F_{a,h}n^\alpha F_{a,h}^\dagger-Q_{h,\varepsilon}(n,m)\|_{\mathrm{op}}
\leq\varepsilon,
\qquad
\sup_{S^2\times S^2}|n'^\alpha-Q_{h,\varepsilon}(n,m)|\leq\varepsilon,
}
\tag{7}
\]

\[
\boxed{
\deg Q_{h,\varepsilon},\quad
\log\bigl(1+\|Q_{h,\varepsilon}\|_{\mathrm{coef}}\bigr)
\leq C h^{-2}\log\frac{C}{\varepsilon h^2},
\qquad0<\varepsilon\leq\frac12.
}
\tag{8}
\]

The bounds are uniform in $a$. Here is a direct construction. The source $Y=h^2(m-n)+2hC$ in (5) has norm and coefficient norm at most six. Truncate its integral at

\[
L=h^{-2}\log\frac{24}{\varepsilon h^2}.
\]

The omitted tail has norm at most $\varepsilon/4$. On $0\leq t\leq L$, approximate each $e^{-tA/2}$ by its Taylor polynomial of degree $K$, choosing

\[
K\leq C\left[L+\log\frac{C(L+1)}\varepsilon\right]
\]

large enough that the operator error is at most $\varepsilon/[C(L+1)]$. This follows from the exponential Taylor remainder and Stirling's elementary factorial bound; for example a sufficiently large fixed multiple of $L+\log[C(L+1)/\varepsilon]$ suffices. Integrating the resulting polynomial gives (7). Its degree is at most $4K+2$. Since $A$ has coefficient norm at most twelve, the two exponential polynomial coefficient norms are bounded by $e^{6L}$ each. The final coefficient norm is at most $1+6Le^{12L}$, proving (8). The identical estimates hold on the commuting sphere product. No convergence theorem for operator symbols is being assumed.

## Product-spin trace comparison

Let $P$ be a polynomial of total degree at most $d$ in any finite number of normalized spin factors. Write $\langle P\rangle_a$ for their product normalized trace and $\langle P\rangle_\infty$ for its commuting evaluation on independent uniform spheres. Then

\[
\boxed{\left|\langle P\rangle_a-\langle P\rangle_\infty\right|
\leq\frac{C d^2}{a}\,\|P\|_{\mathrm{coef}}.}
\tag{9}
\]

For one ordered monomial, symmetrizing the coordinates at a single site costs at most $Cd^2/a$, using $[n^\alpha,n^\beta]=i\epsilon_{\alpha\beta\gamma}n^\gamma/a$ and $\|n^\alpha\|\leq1$. A symmetric even tensor of degree $d$ is fixed by rotational invariance up to its scalar coefficient, which is determined by

\[
\frac1{2a}\sum_{r=-a+1/2}^{a-1/2}(r/a)^d,
\qquad
\mathbb E(n_z^d)=\frac1{d+1}.
\]

The first expression is the midpoint Riemann sum on $[-1,1]$ with spacing $1/a$; its error is at most $C/a$, because the total variation of $x^d$ is at most two. The relative symmetric-tensor coefficient therefore differs by at most $C(d+1)/a$. Each classical tensor component has modulus at most one. Odd symmetric tensors vanish. For several sites the trace and sphere expectation both factorize; telescope their product and sum the sitewise errors, using $\sum_jd_j^2\leq d^2$. Finally sum the monomials with their absolute coefficients. The estimate remains true when its right side exceeds the trivial bound.

## A finite circuit comparison

Consider a circuit of $G$ adjacent vertices with parameters $\pm h$. Its quantum conjugation and classical pullback act isometrically in operator norm and supremum norm, respectively. Begin with a coordinate polynomial of degree $d_0$ and coefficient norm $A_0\geq1$. To obtain final approximation error at most $\varepsilon$, allocate error $\varepsilon/G$ at each gate.

If the current polynomial has degree $d$ and coefficient norm $A$, approximate each transformed coordinate to accuracy

\[
\varepsilon_{\mathrm{gate}}=\frac{\varepsilon}{eGAd}.
\]

Telescoping each monomial shows a substitution error at most $\varepsilon/G$: the exact transformed coordinates have norm at most one and their approximants have norm at most $1+\varepsilon_{\mathrm{gate}}$. The same statement holds classically. Equation (8) then bounds the new degree and the logarithm of the new coefficient norm.

Choose

\[
D_0\geq\max\left(2,d_0,\log A_0,
\log\frac{CG}{\varepsilon h^2}\right),
\qquad D_{r+1}=C h^{-2}D_r^2.
\tag{10}
\]

Increasing the absolute constant once ensures that after $r$ gates both the degree and logarithmic coefficient norm are at most $D_r$. In particular,

\[
\boxed{D_G\leq(C h^{-2}D_0)^{2^G}.}
\tag{11}
\]

The same final polynomial approximates the quantum and classical circuit outputs with their respective norm errors at most $\varepsilon$. Pair with a second coordinate polynomial of degree one and coefficient norm $A_1$, whose product-state $L^2$ norm is bounded by $B_1$. Equations (7)–(11) yield

\[
\boxed{
|\text{quantum covariance}-\text{classical covariance}|
\leq2B_1\varepsilon+
\frac{C A_1e^{D_G}(D_G+1)^2}{a}.
}
\tag{12}
\]

If necessary enlarge $D_0$ to include $\log(CA_1/\varepsilon)$. The sufficient explicit condition

\[
\boxed{a\geq\exp(5D_G)}
\tag{13}
\]

makes the second term at most $C\varepsilon$. Every quantity in this threshold is fixed before choosing $a$. No diagonal extraction without a stated parameter bound is used.

## Apply the finite refactorization network

The [finite rapidity network](finite-rapidity-network.md) represents the covariance of centered words

\[
U_{a,h}=\theta_{a,ah}\theta_{a,0}^{-1}
\]

exactly by a product-spin trace and adjacent fused vertices. If both packet profiles have support in $|j|\leq M$, a word of length $m$ uses

\[
\boxed{L=2m+2M+1\quad\hbox{spin factors},\qquad
G=m(m+2M+1)\quad\hbox{vertices}.}
\tag{14}
\]

It sorts the extraction word $h^m0^{m+2M+1}$ into $0^{m+2M+1}h^m$. Each sorted or unsorted marked spin is a coordinate of an independent factor. The classical refactorization network has the same gate order. These are finite exact source identities; no remote spatial boundary or assumed carrier-mixing rate enters this step.

For compactly supported smooth profiles and packet length $N$, take $M=O(N)$. Before susceptibility normalization the packet coefficient norms satisfy $A_0,A_1\leq C_{f,g}\sqrt N$, while the second packet has uniformly bounded product-state $L^2$ norm. The differing susceptibilities in (2) add only an $O(a^{-2})$ covariance correction: $\eta_a^{-1}=3+O(a^{-2})$, and the unnormalized packet covariances are uniformly bounded by Cauchy–Schwarz.

The [uniform rapidity discretization](uniform-rapidity-discretization.md) uses the endpoint tangent exponent $1/5$ together with packet summation by parts. Its actual packet estimate is

\[
\|V_a(t)Z_{a,N}-U_{a,h}^{\lfloor t/h\rfloor}Z_{a,N}\|_1
\leq C_fN^{-1/2}\left(t h^{1/5}+\sqrt{th}+h\right).
\]

It permits the explicit choice

\[
h=N^{-6},\qquad m(T)=\lfloor TN^{15/2}\rfloor,
\tag{15}
\]

at $t=TN^{3/2}$. The three $L^1$ error powers are respectively $N^{-1/2+3/2-6/5}=N^{-1/5}$, $N^{-1/2+(3/2-6)/2}=N^{-11/4}$, and $N^{-13/2}$. Uniform packet $L^4$ bounds give $\|E\|_2\leq C\|E\|_1^{1/3}$, so both quantum and classical time-discretization covariance errors are at most $C N^{-1/15}$, uniformly for $0\leq T\leq T_0$. This uses the improved packet bound, not the coordinate-only $L^{4/3}$ estimate. With $m_{\max}=\lceil T_0N^{15/2}\rceil$, equations (14)–(15) give $G\leq C_{T_0,f,g}N^{15}$ for all sufficiently large $N$. Set $\varepsilon=N^{-1}$ in (10). Then $D_0=O(\log N)$, and (11)–(13) give the sufficient threshold

\[
\boxed{
a\geq
\exp\left\{5\left(CN^{12}\log N\right)^{2^{C_{T_0,f,g}N^{15}}}\right\}.
}
\tag{16}
\]

The constants are independent of $a,N,T$. Taking three logarithms shows that (1) implies (16) eventually for every fixed pair of compact profiles and every fixed $T_0$. Equations (12), (15), and (16) now prove (3) for such profiles. Negative $T$ follows by the inverse word and the same estimates, or by unitarity and interchange of the two packet arguments.

Finally approximate Schwartz profiles in $L^2$ by compactly supported smooth profiles. The exact static product-state packet norm and time isometry make the approximation error uniform in $a,N,T$. For each fixed cutoff (1) still implies its threshold. Sending the cutoff to infinity after the large-$N$ limit proves (3) for every Schwartz pair.

For example, $N=(\log\log\log a)^{1/16}$ satisfies (1). The comparison then reaches index times of order $(\log\log\log a)^{3/32}$. These expressions only describe one sufficient mathematical window.

## Scope of the growing window

This closes the specified static-word condition in the rapidity discretization note on an explicit, very slow diagonal. By the uniform covariance bound, the same comparison transfers to Laplace averages in the scaled variable $T$, with the large-$|T|$ tail handled before taking the parameter limit. It does not require convergence of the unbounded microscopic second spatial moment.

Two distinct gaps remain for the original problem. First, even the classical covariance at index time $TN^{3/2}$ has no proved Prähofer–Spohn asymptotic. Second, (3) compares the accelerated quantum charge chain with its classical limit and does not estimate the physical difference flow $H-K_a$. A subsequent [spatial-channel argument](spatial-channel-comparison.md) now supplies the growing-$a$ physical-to-cut packet reconstruction in a window compatible with (1). Together they yield an explicit calibrated-charge matching diagonal, with the physical length and clock conversions retained. This removes the additional source-transfer gap but must not be substituted for the missing fundamental Hamiltonian comparison.
