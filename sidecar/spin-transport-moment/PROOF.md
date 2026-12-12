# Proof map · 证明对照

The English and Chinese manuscripts share the same numbered results and formulas. Every mathematical input specific to the chain is derived in the article. The file names in the source column refer to earlier unpublished derivations, fixed below for provenance. They are not required to read or build the article.

中英文稿共用定理号和公式号。模型特有的数学输入均在文内推导。下表给出从先前未发表手稿到论文的对应，供核对来源。独立阅读和编译无需这些旧稿。

## Result · 结论

| Article / 正文 | Claim and check / 结论与检查 | Earlier derivation / 先前手稿 |
| --- | --- | --- |
| [§1](tex/introduction.tex), [§2](tex/space.tex) | Full periodic trace first, finite-time exponential tails, fiber at every $k$. The two variances are (2.9). 全迹热力学极限在先，零动量由连续延拓和直接构造取得，$M_1$ 对位置取绝对值。 | `light-cone.md` (6), `scaling.md` (4) |
| [§3](tex/carrier.tex) | Absorption, inverse, domain, one-sided covariance, arbitrary real rapidity and the cut algebra. (3.11), (3.16)–(3.19), (3.24)–(3.31). 固定有限参数下先消去远端，再作换序。 | `one-sided-test.md` (2)–(4), (15)–(16), `rapidity-process.md` (8), `column.md` (1) |
| [§4](tex/tensor.tex) | Lemma 4.1 uses compression of powers (4.4), the scalar block (4.12), support counting (4.18)–(4.21) and (4.24). 只在有界张量阶上迭代，误差按旧自旋尺度的平方和计。 | `low-rank.md` (1)–(11), `rate.md` (5) |
| [§5](tex/cut.tex) | Lemma 5.1 uses variable first lengths, the same reversed source and the same phase in (5.8)–(5.13). 后缀首边可变，前置相同标签串后反序源逐项消去。 | `split-current.md` (2)–(6), (22)–(23), (25)–(29) |
| [§6](tex/transport.tex) | Theorems 1.1 and 1.2. Choose fixed $d,p$ before the scale. (6.12) holds for every sufficiently large real time on a whole momentum window. 宽度与下界的幂损失分别计入 $M_1$，另有二倍时间差的复算。 | `scaling.md` (5)–(11) |
| [§7](tex/frequency.tex) | Theorem 7.1 uses the drift (7.3). The spectral tail estimate (7.5) is stated for $0<w\le1$. 对每个非零小动量求下界，不从几乎处处的分解抽取单点。 | `cayley.md` (1), `scaling.md` (12)–(13) |
| [§8](tex/translation.tex), [§9](tex/packet.tex) | (8.3)–(8.5) control translation and absorption. (9.6)–(9.9) recover the physical momentum weight from finite spherical moments. 先固定整数幂取球面极限，随后缩小辅助半径。 | `comoving.md` (1)–(7), `rapidity-process.md` (3), (5)–(12) |
| [§10](tex/column.tex), [§11](tex/bridge.tex) | Lemma 10.1 and (11.3)–(11.12) use a common expansion unit, a derivative at the fundamental label and six layers. 有序词在最终偏迹前保留，正反快度差商消去同一多项式。 | `column.md` (1)–(7), `bridge.md` (1), (3)–(9) |
| [§12](tex/uniform.tex) | Lemmas 12.1–12.5. The growing list is split at its first nonscalar slot. The separate compactness argument allows constants depending on a fixed list. 长列估计与固定列表的角能量估计有不同的常数量词。 | `first-slot.md` (1)–(6), `finite-list.md` (1)–(5), `variance.md` (4)–(5) |
| [§13](tex/limit.tex) | Theorem 1.3. The quotient (13.1) extends through zero. (13.6) and (13.12) give positive finite constants. 以单个非零快度载体证明 $D_*>0$，再对奇性受控的积分取极限求 $C_1$。 | `limit.md` (3)–(4), (9), `variance.md` (1)–(2) and zero-momentum positivity |
| [§14](tex/spectrum.tex) | Theorem 14.1. Both spectral constants, simultaneous small $k,w$, and the moment threshold. (14.6) follows by integrating $M_2(t)=8\int_0^t(t-s)G(s)\,ds$. 窗口质量与极限谱尾均有相对常数，未断言谱密度存在。 | `variance.md` (3), (5a)–(5b), `scaling.md` (4) |
| [§15](tex/profile.tex) | (15.2) and (15.3) are open equivalent formulations. The second equality of (15.4) is conditional. 原题仍须判定完整函数等式，唯一可能尺度与必要的常数检验不构成判定。 | `limit.md` (8), `variance.md` (6), Atlas 98 |

## Limit order · 极限次序

1. Take $L\to\infty$ at each fixed integer site and real time, using every spin configuration. Only afterwards form spatial sums and the late-time quantities. 先做固定位置、时间的全迹热力学极限。
2. For each carrier identity fix all spins, rapidities and list lengths before sending endpoints to infinity. In §6 the exponent loss fixes the layer count and the tensor degree. 载体吸收率无需对所有标签一致。
3. In Sections 9 and 12 keep the limiting radii positive and the lists finite. A repeated slot has exactly the same microscopic label. The other limiting parameters are separated. 第 9 节只用物理动量和有限个相位，无需同时构造不可数多个快度坐标。
4. At fixed $0<\xi<1$ let $N\to\infty$ with $b=\lceil\xi\sqrt N\rceil$, then let $\xi\downarrow0$ using (13.4). The proof compares two values of $N$ to the same auxiliary radius. 不交换微分与弱极限，不假定固定列表的常数对 $\xi$ 一致。
5. The real-time quotient converges locally uniformly even at zero. Its extension yields $M_2$, and the integral for $M_1$ uses a uniform bound near zero and $O(p^{-2})$ at infinity. Neither moment is inserted as a Schwartz test. 空间相关无须逐点非负。

The last passage uses the stronger comparison of unitary phases in (12.10) directly. The earlier route via an integrated $9/8$-moment bound, the growing-degree error estimate and the separate rapidity-path construction are unnecessary for this proof. No asserted formula for a stochastic process or effective gas enters.

最后一步直接使用式 (12.10) 的酉相位比较。先前只控制动量包的 $9/8$ 阶矩论证、随阶数增长的误差估计和快度轨道构造均不作为本文前提。本文没有把有效气体或随机过程的公式作为量子动力学等价性的依据。

## Provenance · 来源版本

The source version is pinned independently of later changes to the working manuscripts. The first two entries distinguish the official question from preliminary bounds. The remaining entries describe stages of a single argument. Short file names in the table above refer to the last proof snapshot unless indicated otherwise.

固定版本用于核对来源，外部手稿后续变更不会自动改变本文。早期手稿只作沿革记录。上表短文件名默认对应最后一份证明快照。

| Source / 来源 | Fixed identifier / 固定标识 | Scope / 范围 |
| --- | --- | --- |
| Theoretical Physics Research Atlas, Problem 98 | `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` | Statement of 23 October 2026. The local question matches this version byte for byte. 题面文件的 SHA-256 为 `fde951b00335e811a01270925465392119bc8ef0c546d1c3165a3c4a741d0173`。 |
| Earlier XXX research manuscript / 旧稿 | `ab41c25f91c1c3522ef7be2568fd4ddf98aee507` | The earlier assessment covered `ffb75ec87e9565b0686ca72854157f53cb4a99f7`. The manuscript at the version on the left includes the next revision. Its bounds for $M_2$ had exponents $5/7$ and $12/7$ up to logarithms, and $8/7$ on a time window. No inference here uses the earlier integral representation or its asymptotics. 旧稿中的时间平均下界没有用作逐时界。 |
| Moment argument / 幂次稿 | `a5b919c543fc5fee5c9519ab4034b0121c69d95a` | Direct microscopic proof leading to Sections 1–7. 初始证明仅给出对数阶。 |
| Frequency range / 频率域修订 | `b51635161a9f3b210ed880687c882b7c7ca0f72e` | The restriction $0<w\le1$ in the earlier spectral tail estimate is retained in (7.5). The all-$w$ bound (14.8) is derived separately. 另取精确的球谐 Gram 因子。 |
| Translation and localization / 平移与局部化 | `bcec106ae8094b506bb846a2c8b2014f176b0f52` | The fixed-degree estimates apply for each finite list. 平移迭代次数与自旋允许同时增大。 |
| Fixed spatial scale / 固定尺度稿 | `b53c4a7895888185c7a47e7baaedfa5ced888127` | Physical momentum intervals, the first moment and a limit on Schwartz tests. 本版的区间收敛本身不提供零动量二阶系数。 |
| Extension through zero / 零点延拓 | `7937b08e3e4598ee7f4ae3d8a69b2b71ad5ffc94` | First-slot and fixed-list estimates. The correction concerning general weights on a singular measure is avoided by factoring the physical test weight explicitly in (9.9). 只使用有限坐标。 |
| Proof snapshot / 采用的证明快照 | `de4ca5e2e56da87a172eaddd30cff91f703cf707` | Zero-momentum positivity and the joint tails in `variance.md`, including (5a)–(5b). The single-carrier argument yields (13.6) without a hypothesis on the tail of the limiting frequency law. 方差正性不依赖另行研究的轨道表示。 |

## Verification · 核实范围

* **Paper argument / 纸面论证**　The statements are submitted for mathematical review. The derivations have been checked on paper, including the low-degree truncation, the common-cut permutation and its reverse, the order of all limiting operations, and the passage through zero momentum. These checks do not constitute external certification. 本文提出可独立审阅的证明，不将审阅前的手稿列作已确证定理。
* **Exact example / 精确例**　[The finite calculation](example.py) uses rational matrix entries in a polynomial spin basis with a weighted adjoint. It checks a swap at unequal spins, the three vector components, the one-site trace pairing and the phase coefficients in (5.8). Two physical sites and auxiliary dimensions $2,3,2,2$ give the same reversed source of squared norm $16/243$ before subtraction. The front source changes from zero to squared norm $1/8$. 例子不检验随长度一致的界、热力学极限或大时间极限。
* **Independent reading / 独立复读**　The earlier review note (SHA-256 `04c5216fedf2adf81e9eae18e31eb602f4f3c3cf3f93b209a0799bbd244f562b`) covered the logarithmic bounds at `a5b919c` and the fixed-scale argument at `b53c4a7`. The quotient at zero, its positive limit and the spectral constants in Sections 12–14 use later derivations checked separately in preparing this version. 早期复读记录的范围止于固定尺度增补。本文另行核对了零点延拓、二阶矩正性与谱常数，不将这些后续推导归入早期复读结论。
* **Formal statement / 形式化陈述**　The statement snapshot `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` specifies the ring as `n + 3`, every bond as half the swap minus one quarter of the identity, and a full normalized trace. Its status is `Drafted`. The two recorded passes on 26 November 2026 concern the formulation only. In `Definition.lean`, `hamiltonian` and `finiteCorrelation` correspond to (1.1)–(1.2). In `Profile.lean`, `ProfileData.normalizedDensity` corresponds to (15.1). In `Challenge.lean`, `stationary_kpz_scaling` asks for profile data, the thermodynamic limit, summability and one scale for all complex Schwartz tests. The declaration ends with `sorry`. 题面审查通过只说明陈述已核对，不是解答通过。
* **Proof status / 证明状态**　No Lean proof of the article is included. No Lean build, checker replay or Comparator acceptance is claimed for any of these theorems. The manuscript and its finite example require none of those tools. 矩与谱的定理均属纸面证明，未在此形式化。编译通过的对象是四份 TeX 稿件。未运行 Lean，未作 Comparator 重放，也没有本文证明获其接受的记录。未把外部库中的局域动力学或有限链公式记作本文定理的形式化。
