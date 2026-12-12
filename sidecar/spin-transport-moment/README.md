# Spin transport moments in the XXX chain · XXX 链的自旋输运矩

**Anonymous manuscript for review · 匿名审阅稿**

| Language / 语言 | Article / 论文 | Significance / 重要性说明 |
| --- | --- | --- |
| 中文 | [无限温度 XXX 链中自旋输运矩的对数阶幂律](output/pdf/paper-zh.pdf) · 51 页 · [TeX](tex/paper-zh.tex) | [说明](output/pdf/significance-zh.pdf) · 2 页 · [TeX](tex/significance-zh.tex) |
| English | [Power laws on the logarithmic scale for spin transport moments in the infinite-temperature XXX chain](output/pdf/paper-en.pdf) · 56 pages · [TeX](tex/paper-en.tex) | [Significance](output/pdf/significance-en.pdf) · 2 pages · [TeX](tex/significance-en.tex) |

## Result · 结论

The paper proposes a microscopic proof for the full infinite-temperature trace of the spin-$1/2$ XXX chain. The thermodynamic limit at each fixed site and time precedes the spatial sums. The moments $M_j(t)=4\sum_x |x|^j C(x,t)$ retain the sign of the two-point function. At every sufficiently large real time the proposed bounds give

$$
M_1(t)=t^{2/3+o(1)},\qquad M_2(t)=t^{4/3+o(1)}.
$$

The paper also gives a proposed proof that the two ratios to the pure powers tend to finite positive constants $C_1,D_*$, and that there is a nontrivial spatial limit on Schwartz tests. The limiting probability law in Theorem 1.3 is on the frequency side. **Equality of the spatial limit with the stationary Prähofer–Spohn profile is open.** Equation (15.3) specifies the remaining comparison at the only possible scale.

本文从自旋 $1/2$ XXX 链的无限温度全迹出发，在固定位置和时间先取热力学极限，再对相关函数保留符号求矩。定理 1.1 给出上述两个逐时对数阶幂律。定理 1.3 进一步提出两个矩的正首项系数与 Schwartz 测试下的非平凡空间极限。概率律在频率一侧。空间极限是否等于平稳 Prähofer–Spohn 剖面仍未判定。式 (15.3) 给出了唯一可能的尺度下须核对的函数等式。

## Reading guide · 审阅入口

* [Proof map / 证明对照](PROOF.md) covers the exact source versions, each limit order and the scope of verification. The proof uses the snapshot `de4ca5e2`. Sections 1–7 give the logarithmic powers independently of the later limit argument. 第 4、5 节处理低张量阶与公共切口消去，第 6 节给出逐时下界。第 12、13 节控制零点处的商并推出两个常数，第 14 节求谱常数，第 15 节给出原题与局限。
* [Prior work / 文献对照](PRIOR.md) compares previous results and corrections at fixed versions. The theorem statements are for independent review. 原题按题号、名称和版本注明，阅读论文无需访问原题库或先前手稿。本文没有主张优先权。
* [Use and attribution / 使用与归属](NOTICE.md) describes the review copy, sources and font licences. 本版供审阅。

No proof of these results has been formalized here. The recorded checks of the formal question concern the statement alone. Neither a Lean build of the proof nor Comparator acceptance is claimed. 本稿没有将题面审查、排版成功或有限算例列为定理的形式核验。

## Reproduction · 独立重现

Copy this directory with its relative layout. Only [tex/](tex/) is needed to build the documents. The language entry files select shared formulas and bilingual prose. References are included in [reference.tex](tex/reference.tex). The checked PDFs were built with XeLaTeX in TeX Live 2025 and latexmk 4.87. A full TeX Live installation includes the required fonts, `xeCJK`, `unicode-math` and `amsthm`. The last package supplies the theorem environments when the optional local style is absent.

按原相对目录复制即可独立阅读和重现。只需 [tex/](tex/) 即可编译四份文档，无需下载数据或运行证明工具。中英文入口共用展示公式与编号。以下是在独立环境中逐份重建的命令，产物进入 `tex/.aux/`，不会覆盖审阅版。

```sh
cd tex
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
latexmk -norc -xelatex -outdir=.aux -halt-on-error -interaction=nonstopmode -file-line-error paper-zh.tex
latexmk -norc -xelatex -outdir=.aux -halt-on-error -interaction=nonstopmode -file-line-error paper-en.tex
latexmk -norc -xelatex -outdir=.aux -halt-on-error -interaction=nonstopmode -file-line-error significance-zh.tex
latexmk -norc -xelatex -outdir=.aux -halt-on-error -interaction=nonstopmode -file-line-error significance-en.tex
cd ..
```

[SHA256SUMS](SHA256SUMS) identifies the files in this copy. A different TeX installation may change pagination and PDF bytes. The [finite calculation](example.py) requires Python 3.10 or newer and uses rational arithmetic. Both Python scripts can also be run directly with `python3 -B` in place of `uv run --no-project python -B`. The [document check](check.py) uses Poppler's `pdfinfo`, `pdffonts` and `pdftotext`. With `--build` it also compares the rebuilt label numbers, citations and bibliography, and checks the final TeX logs. Run the last command only after building all four files.

校验表对应随附文件。不同排版环境的分页与 PDF 字节可能不同。有限算例应显示反序源相消前的平方范数为 $16/243$。它只检查有限矩阵，不检验渐近估计。最后一行用于四份文档全部重建后检查日志和双语对应。

```sh
shasum -a 256 -c SHA256SUMS
uv run --no-project python -B example.py
uv run --no-project python -B check.py
uv run --no-project python -B check.py --build
```
