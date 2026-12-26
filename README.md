# Realization and descent for relative pivotal heights

Zirun Nie · Qiuzhen College, Tsinghua University  
Version 1.0 · 26 December 2026

[Paper](paper.pdf) · [Standalone LaTeX source](paper.tex) · [Finite checks](finite_checks.py) · [Recorded output](finite_checks.txt)

This preprint addresses the questions in §§10.3 and 10.5 of Ce Shen, [*Relative Pivotal Heights and Local-to-Global Obstructions in Fusion Categories*](https://hexagonmath.org/2612.03244v1). A matching height records the smallest power of two that kills the slope of a single pivotal structure compatible with all the selected module categories. Infinite height means that no common matched pivot exists.

## Results

Let \(V\) be a finite set. Every monotone function \(f:2^V\to\mathbb Z_{\ge 0}\cup\{\infty\}\) with \(f(\varnothing)=0\) occurs as a matching height under each of two conditions separately.

- Theorem 2.1 realizes it over a modular fusion category. The selected modules come from connected étale algebras.
- Theorem 3.1 realizes it over a fusion category for which every Morita dual admits a spherical structure. The construction uses a bound on the twists of small local modules after condensation.
- Theorem 4.1 imposes both conditions at once for every such function with values in \(\{0,1,2,\infty\}\). These are exactly the possible values for the family of bases in that theorem. The general joint classification remains open.
- Theorem 5.3 gives a Čech obstruction at every threshold on a connected cover, independent of the regular object. Corollary 5.4 recovers the entire relative height from the restriction maps for the edges and vertices of any spanning tree. Proposition 5.5 gives rank bounds.

## 中文检索

本文研究融合范畴的匹配高度、相对枢轴高度与 Morita 对偶的球面结构，回答 Ce Shen 第 10.3 节分别提出的两个实现问题和第 10.5 节的交叠相容性问题。任意归一化单调函数都能在模张量底范畴上实现，也能在每个 Morita 对偶均有球面结构的条件下实现。两项条件同时成立时，本文给出所有取值在零、一、二与无穷中的归一化单调函数的实现。一般的双条件分类仍然开放。

## Reproduction

Compile `paper.tex` with XeLaTeX three times. The source uses Times New Roman and TeX Gyre Termes Math. The displayed labels and bibliography are contained in the source.

```sh
xelatex -no-shell-escape -halt-on-error paper.tex
xelatex -no-shell-escape -halt-on-error paper.tex
xelatex -no-shell-escape -halt-on-error paper.tex
python finite_checks.py
```

The optional Python program uses the standard library of Python 3.10 or later, with assertions enabled. It checks the two finite Heisenberg group calculations, actions on explicitly enumerated Lagrangian graphs in six examples, 352 systems of matching equations on selected labels and 63 modular exponents. The small primes test the plane lemma alone. The later size estimates use arbitrarily large primes. The category-theoretic arguments are proved in the paper. The program supplies finite checks and is separate from those proofs.

## Citation

```bibtex
@misc{Nie2026RelativePivotalHeights,
  author = {Nie, Zirun},
  title = {Realization and descent for relative pivotal heights},
  year = {2026},
  month = dec,
  note = {Version 1.0, 26 December 2026}
}
```

## Rights

Copyright © 2026 Zirun Nie. All rights reserved. This notice covers the manuscript, its LaTeX source, the finite-check program and the accompanying files. No additional license is granted.

## Problem and version links

[Ce Shen, §§10.3 and 10.5](https://hexagonmath.org/pdf/2612.03244v1#page=29) · [Paper page](https://ghoulrabbit.github.io/relative-pivotal-heights/) · [Version 1.0](https://github.com/GhoulRabbit/relative-pivotal-heights/tree/v1.0) · [Citation](CITATION.cff)

Which matching heights can occur over a modular base or when every Morita dual is spherical? Every normalized monotone function on a finite power set with values in the nonnegative integers and infinity occurs in each setting separately. Under both restrictions together we realize all such functions with values in {0, 1, 2, ∞}. A Čech obstruction at each threshold recovers relative height from the overlap data.

匹配高度能否在模范畴底上，或在所有 Morita 对偶均有球面结构时，实现任意归一化单调函数？分别给出完整实现和不依赖正则对象的下降判据。
