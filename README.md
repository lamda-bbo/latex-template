# LAMDA-BBO 英文论文模板

[查看三页 PDF](preview.pdf) · [编辑样稿](main.tex) · [查看样式](lamda-bbo.sty) · [来源与版权](NOTICE.md)

这份 A4 单栏模板适合用英文撰写技术报告或预印本。第一页展示标题、摘要、资源链接和双子图，第二页展示定理、证明和统计图，第三页展示表格、提示框、参考文献和附录。样稿中的作者、单位和邮箱均为占位内容，数值来自公式和模拟。

本模板沿用 v2 配色和版式。首页默认显示南京大学校标和 LAMDA-BBO 组标，两份原图随仓库提供。仓库未授予整套模板开源许可。两枚标识的权利归各自权利人所有，使用或分享前请阅读 [NOTICE](NOTICE.md)。

## 编译完整样稿

**本地**　用已获仓库访问权限的账户下载并解压 GitHub 的 **Code → Download ZIP**，或运行 `gh repo clone lamda-bbo/latex-template`。进入含 `main.tex` 的目录，在装有 TeX Live 的环境中运行以下命令。

~~~sh
latexmk -pdf main.tex
~~~

输出为 `main.pdf`。仓库中的 `preview.pdf` 是发布时的预览，重新编译不会更新它。没有 latexmk 时按以下顺序运行。

~~~sh
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
~~~

**Overleaf**　确认可将文件交给该服务处理后，在项目面板选择 **New project → Existing project (.zip)**。建议先解压 GitHub 下载包，再把内层目录中的文件和文件夹一起压成 ZIP，使 `main.tex` 位于 ZIP 根目录。保留 `assets/` 和 `figures/` 的相对路径。将主文件设为 `main.tex`，编译器选 **pdfLaTeX**，点击 **Recompile**。参见 [Overleaf 上传说明](https://docs.overleaf.com/managing-projects-and-files/uploading-a-project)。

样稿已用 TeX Live 2026 的 pdfLaTeX 和 BibTeX 在本地验证。正常编译无需 Python、外部图片、系统字体或 shell escape。精简环境如报缺少 `.sty` 或 `.def`，可用 `tlmgr search --global --file 文件名` 查找所属包。常见的补充包有 `montserrat`、`ly1`、`lm`、`pgf`、`tcolorbox`、`caption` 和 `cleveref`。若引用显示问号，请检查 `references.bib` 和引用键，完成 BibTeX 及随后的两次 pdfLaTeX 编译。

## 从空白稿开始

把 `lamda-bbo.sty`、`assets/` 目录和以下 `main.tex` 放在同一目录，运行 `pdflatex main.tex` 即可开始。无需复制样稿的图表和文献库。

~~~tex
\documentclass[10pt,a4paper]{article}
\usepackage{lamda-bbo}
\title{Your Paper Title}
\author{First Author \and Second Author}
\BBOaffiliation{Your Department, Your University}
\BBOcontact{\texttt{author@example.org}}
% Demo links only. Replace these URLs before submission.
\BBOresources{%
  \BBOlink{\BBOgithub}{https://example.com/\#github}{GitHub}\quad
  \BBOlink{\BBOhuggingface}{https://example.com/\#hugging-face}{Hugging Face}\quad
  \BBOlink{\BBOproject}{https://example.com/\#project-page}{Project Page}}
\hypersetup{pdftitle={Your Paper Title},pdfauthor={First Author, Second Author}}
\begin{document}
\maketitle
\begin{abstract}
State the problem, approach, evidence and limitations.
\end{abstract}
\section{Introduction}
Describe the research question and the main contribution.
\end{document}
~~~

## 修改样稿

**投稿前请替换摘要中的三个演示链接。** GitHub、Hugging Face 和 Project Page 分别指向 `https://example.com/#github`、`https://example.com/#hugging-face` 和 `https://example.com/#project-page`。在 `main.tex` 开头的 `\BBOresources{...}` 中，依次把各项 `\BBOlink` 的第二个参数改为代码仓库、模型或数据集页面、项目主页的实际网址。网址中的 `#` 在 LaTeX 源码里写成 `\#`。删除不需要的条目及多余的 `\quad`，或删除整段 `\BBOresources{...}` 隐藏资源行。

| 要改的内容 | 位置和用法 |
| --- | --- |
| 标题与署名 | 在 `main.tex` 中修改 `\title`、`\author`、单位和联系信息，同时更新 `\hypersetup` 中的 PDF 标题、作者、主题和关键词。删除两个 `\clearpage` 可恢复自然分页。 |
| 资源行 | `\BBOlink{图标}{网址}{显示文字}` 的图标可选 `\BBOgithub`、`\BBOhuggingface`、`\BBOproject` 或留空。单位、联系信息和资源行可分别省略。匿名稿还需检查页眉、链接、致谢与 PDF 元数据。 |
| 图表 | `figures/overview.tex` 包含两幅 TikZ 子图。可将任一 `\resizebox` 块改为 `\includegraphics[width=.9\linewidth]{figures/your-file.pdf}`。两张表的 `\BBOrows{...}` 可替换为普通表格行。图表的 `\label` 写在 `\caption` 之后。 |
| 公式与提示框 | 用 `\Cref{...}` 交叉引用。样式提供 `theorem`、`lemma`、`definition`、`proof` 和 `takeaway` 环境。`\begin{takeaway}[Scope] ... \end{takeaway}` 可自定标题。摘要和提示框保持在同一页，适合短段落。 |
| 文献 | 在 `references.bib` 中维护条目。`\citet{...}` 将作者写进句子，`\citep{...}` 生成括号式引用。 |
| 配色 | `lamda-bbo.sty` 中的 `BBOHeading`、`BBOAccent`、`BBOTint`、`BBOInk` 分别控制标题 `#562695`、链接与线条 `#7538C3`、底色 `#F5F1FA` 和正文 `#201D25`。统计图配色在脚本中单独设置。 |

## 首页双标识

默认页眉左侧为 [南京大学校标](assets/nju-emblem.pdf)，由 [NJUVisual](https://github.com/nju-lug/NJUVisual) 导出为矢量 PDF。右侧为 [LAMDA-BBO 组标](assets/lamda-bbo.jpg)，取自 [LAMDA-BBO 的 GitHub 组织头像](https://github.com/lamda-bbo)。两枚标识保留原色和宽高比，高度分别为 14 mm 和 13.5 mm，间距为 5 mm。样式只在排版时裁去组标白边。

如需更换单位或匿名投稿，可在 `\usepackage{lamda-bbo}` 后加入下列命令之一。

- `\BBOmarks{}` 隐藏两枚标识。
- `\BBOmarks{\textsf{Your Lab}}` 改用文字。
- `\BBOmarks{\includegraphics[height=14mm]{assets/my-logo.pdf}}` 改用已获授权的图形。

隐藏页眉不会从源码包或已有的 `preview.pdf` 中移除标识。向外分享时请检查实际打包内容和新编译的 PDF，遵循[标识使用说明](NOTICE.md#标识与机构名称)。

## 复现示例数据（可选）

示例在区间 `[0,1]` 上独立均匀抽样，损失为 `|x − 0.5|`。随机种子为 11079，共 200 轮，每轮 40 次查询。每轮用同一串查询点比较五个容差。容差为 0.020 时，161 轮在预算内命中，39 轮未命中。箱线图只统计命中轮次，堆叠图保留所有轮次。数据只用于演示排版，不能据此评判真实任务上的算法性能。

在独立的 Python 3.12 虚拟环境中可按下列方式重建统计图与表格。

~~~sh
python -m pip install matplotlib==3.10.0
python scripts/make_figures.py
~~~

这会覆盖 `figures/success.pdf`、`figures/timing.pdf`、`figures/success-rows.tex` 和 `figures/trace-rows.tex`。修改随机种子或模拟参数后，请同步更新 `figures/overview.tex` 的六个点、正文、图注和提示框中的数字，再编译检查。
