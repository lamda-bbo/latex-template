# LAMDA-BBO 英文论文模板

[查看三页 PDF](preview.pdf) · [编辑样稿](main.tex) · [查看样式](lamda-bbo.sty) · [来源与版权](NOTICE.md)

这份 A4 单栏模板适合用英文撰写技术报告或预印本。第一页展示标题、摘要、资源链接和双子图，第二页展示定理、证明和统计图，第三页展示表格、提示框、参考文献和附录。样稿中的作者、单位和邮箱均为占位内容，数值来自公式和模拟。

本仓库基于 v2 配色和版式，使用文字页眉，未附机构图形标识。仓库未授予整套模板开源许可。请在已有授权范围内使用，分享或移交文件前请阅读 [NOTICE](NOTICE.md)。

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

**Overleaf**　确认可将文件交给该服务处理后，在项目面板选择 **New project → Existing project (.zip)**。建议先解压 GitHub 下载包，再把内层目录中的文件和文件夹一起压成 ZIP，使 `main.tex` 位于 ZIP 根目录。保留 `figures/` 的相对路径。将主文件设为 `main.tex`，编译器选 **pdfLaTeX**，点击 **Recompile**。参见 [Overleaf 上传说明](https://docs.overleaf.com/managing-projects-and-files/uploading-a-project)。

样稿已用 TeX Live 2026 的 pdfLaTeX 和 BibTeX 在本地验证。正常编译无需 Python、外部图片、系统字体或 shell escape。精简环境如报缺少 `.sty` 或 `.def`，可用 `tlmgr search --global --file 文件名` 查找所属包。常见的补充包有 `montserrat`、`ly1`、`lm`、`pgf`、`tcolorbox`、`caption` 和 `cleveref`。若引用显示问号，请检查 `references.bib` 和引用键，完成 BibTeX 及随后的两次 pdfLaTeX 编译。

## 从空白稿开始

把 `lamda-bbo.sty` 和以下 `main.tex` 放在同一目录，运行 `pdflatex main.tex` 即可开始。无需复制样稿的图表和文献库。

~~~tex
\documentclass[10pt,a4paper]{article}
\usepackage{lamda-bbo}
\title{Your Paper Title}
\author{First Author \and Second Author}
\BBOaffiliation{Your Department, Your University}
\BBOcontact{\texttt{author@example.org}}
\BBOresources{\BBOlink{\BBOcode}{https://example.org/}{Project}}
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

| 要改的内容 | 位置和用法 |
| --- | --- |
| 标题与署名 | 在 `main.tex` 中修改 `\title`、`\author`、单位和联系信息，同时更新 `\hypersetup` 中的 PDF 标题、作者、主题和关键词。删除两个 `\clearpage` 可恢复自然分页。 |
| 页眉与资源行 | 用 `\BBOmarks{}` 隐藏页眉文字，或用 `\BBOmarks{\textsf{Your Lab}}` 替换。单位、联系信息和资源行可分别省略。`\BBOlink{图标}{网址}{显示文字}` 的图标可选 `\BBOcode`、`\BBOgroup`、`\BBOuniversity` 或留空。匿名稿还需检查链接、致谢与 PDF 元数据。 |
| 图表 | `figures/overview.tex` 包含两幅 TikZ 子图。可将任一 `\resizebox` 块改为 `\includegraphics[width=.9\linewidth]{figures/your-file.pdf}`。两张表的 `\BBOrows{...}` 可替换为普通表格行。图表的 `\label` 写在 `\caption` 之后。 |
| 公式与提示框 | 用 `\Cref{...}` 交叉引用。样式提供 `theorem`、`lemma`、`definition`、`proof` 和 `takeaway` 环境。`\begin{takeaway}[Scope] ... \end{takeaway}` 可自定标题。摘要和提示框保持在同一页，适合短段落。 |
| 文献 | 在 `references.bib` 中维护条目。`\citet{...}` 将作者写进句子，`\citep{...}` 生成括号式引用。 |
| 配色 | `lamda-bbo.sty` 中的 `BBOHeading`、`BBOAccent`、`BBOTint`、`BBOInk` 分别控制标题 `#562695`、链接与线条 `#7538C3`、底色 `#F5F1FA` 和正文 `#201D25`。统计图配色在脚本中单独设置。 |

## 在本地添加已获授权的标识

默认页眉直接排印 “LAMDA-BBO”。若已取得两项图形的使用许可，可自行建立 `assets/`，放入校标 `nju-emblem.pdf` 和裁好白边的组标 `lamda-bbo.jpg`，再在 `\usepackage{lamda-bbo}` 后加入以下内容。缺任一文件时保留文字页眉。

~~~tex
\IfFileExists{assets/nju-emblem.pdf}{%
  \IfFileExists{assets/lamda-bbo.jpg}{%
    \BBOmarks{\includegraphics[height=14mm]{assets/nju-emblem.pdf}%
      \hspace{5mm}\includegraphics[height=13.5mm]{assets/lamda-bbo.jpg}}%
  }{}%
}{}
~~~

本地 `assets/` 由 Git 忽略。手动打包、上传 Overleaf 或分享编译后的 PDF 仍会带出相应素材或图形，请先确认使用范围。标识出处和限制见 [NOTICE](NOTICE.md)。

## 复现示例数据（可选）

示例在区间 `[0,1]` 上独立均匀抽样，损失为 `|x − 0.5|`。随机种子为 11079，共 200 轮，每轮 40 次查询。每轮用同一串查询点比较五个容差。容差为 0.020 时，161 轮在预算内命中，39 轮未命中。箱线图只统计命中轮次，堆叠图保留所有轮次。数据只用于演示排版，不能据此评判真实任务上的算法性能。

在独立的 Python 3.12 虚拟环境中可按下列方式重建统计图与表格。

~~~sh
python -m pip install matplotlib==3.10.0
python scripts/make_figures.py
~~~

这会覆盖 `figures/success.pdf`、`figures/timing.pdf`、`figures/success-rows.tex` 和 `figures/trace-rows.tex`。修改随机种子或模拟参数后，请同步更新 `figures/overview.tex` 的六个点、正文、图注和提示框中的数字，再编译检查。
